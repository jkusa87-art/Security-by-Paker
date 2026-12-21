"""Standalone YARA subprocess. Invoked with -I; no filenames or sample paths.
Protocol: two big-endian uint32 lengths, ASCII source then bytes. Bounded JSON
reply. Only explicitly chosen trusted text rules; no modules, no includes.
"""
import json
import re
import struct
import sys

MAX_SOURCE=128*1024
MAX_SAMPLE=16*1024*1024
MAX_RULES=12
PIN="4.5.4"
IDENT=re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}\Z")


def limits():
    # POSIX limits are a secondary guard, not a sandbox.
    if sys.platform.startswith("linux"):
        import resource
        resource.setrlimit(resource.RLIMIT_AS,(512*1024*1024,512*1024*1024))
        resource.setrlimit(resource.RLIMIT_CPU,(6,6))
        resource.setrlimit(resource.RLIMIT_FSIZE,(16*1024,16*1024))


def allowed(source):
    return (0<len(source)<=MAX_SOURCE
            and all(c in "\r\n\t" or 32<=ord(c)<=126 for c in source)
            and re.search(r"\b(?:import|include)\b",source,re.ASCII|re.IGNORECASE) is None)


def reply(status,**kwargs):
    sys.stdout.write(json.dumps({"status":status,**kwargs},ensure_ascii=True,separators=(",",":")))
    sys.stdout.flush()


def main():
    try:limits()
    except Exception:
        reply("worker_limit_failed");return
    if len(sys.argv)!=2 or sys.argv[1] not in ("compile","scan"):
        reply("invalid_input");return
    mode=sys.argv[1]
    raw=sys.stdin.buffer
    try:
        lengths=raw.read(8)
        if len(lengths)!=8:
            reply("invalid_input");return
        n,m=struct.unpack("!II",lengths)
        if not 0<n<=MAX_SOURCE or m>MAX_SAMPLE or mode=="compile" and m!=0:
            reply("invalid_input");return
        s=raw.read(n);sample=raw.read(m)
        if len(s)!=n or len(sample)!=m or raw.read(1):
            reply("invalid_input");return
        source=s.decode("ascii")
        if not allowed(source):
            reply("invalid_input");return
    except (OSError,ValueError,UnicodeError,struct.error):
        reply("invalid_input");return
    try:
        import yara
    except (ImportError,OSError):
        reply("unavailable");return
    if getattr(yara,"__version__",None)!=PIN:
        reply("version_mismatch");return
    try:
        rules=yara.compile(source=source,includes=False,error_on_warning=True)
    except Exception:
        reply("compile_error");return
    if mode=="compile":
        reply("ready");return
    names=[]
    def on_match(info):
        # Never output string instances, metadata, or bytes. Rule ID only.
        name=info.get("rule")
        if type(name) is not str or IDENT.fullmatch(name) is None:
            raise ValueError("rule identifier")
        if name not in names:names.append(name)
        return yara.CALLBACK_ABORT if len(names)>=MAX_RULES else yara.CALLBACK_CONTINUE
    try:
        rules.match(data=sample,timeout=3,callback=on_match,which_callbacks=yara.CALLBACK_MATCHES)
        reply("match" if names else "no_match",rules=names,bounded=len(names)>=MAX_RULES)
    except yara.TimeoutError:
        reply("scan_timeout")
    except Exception:
        reply("scan_error")


if __name__=="__main__":
    main()
