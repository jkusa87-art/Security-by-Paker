"""Fixed Windows-only launcher for a user-selected trusted ClamAV installation.

The launcher, not the GUI, restores the Windows DLL search directory. A
non-inheritable kill-on-close job contains the launcher and its children.
Scanning is offline. The fixed FreshClam mode may download public signatures
only after explicit GUI consent; never executes a shell or requests elevation.
"""
from __future__ import annotations
import ctypes
from contextlib import contextmanager
import hashlib
import json
import time
import tempfile
from ctypes import wintypes
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
if __package__:
    from .windows_paths import windows_part_is_reserved
else:
    # The source worker is launched as a standalone script with -I. Load
    # only the fixed sibling module; do not broaden the isolated import path.
    from runpy import run_path
    windows_part_is_reserved = run_path(
        str(Path(__file__).with_name("windows_paths.py"))
    )["windows_part_is_reserved"]


def local_path(value, directory=False):
    """Refuse relative, device, UNC, ADS and reparse-point paths."""
    p=Path(value)
    if not p.is_absolute() or len(p.drive)!=2 or p.drive[1]!=":" or ":" in str(p)[2:]:
        raise ValueError("invalid_local_path")
    if any(windows_part_is_reserved(part) for part in p.parts[1:]):
        raise ValueError("invalid_local_path")
    # Drive letters can point to mapped network or removable volumes.
    # Restrict the optional external scanner and its inputs to fixed local drives.
    if os.name=="nt":
        k=ctypes.WinDLL("kernel32",use_last_error=True)
        k.GetDriveTypeW.argtypes=[wintypes.LPCWSTR]
        k.GetDriveTypeW.restype=wintypes.UINT
        if k.GetDriveTypeW(p.anchor)!=3:  # DRIVE_FIXED
            raise ValueError("non_fixed_drive")
    for item in (p,*p.parents):
        info=item.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info,"st_file_attributes",0)&0x400:
            raise ValueError("reparse_path")
    mode=p.lstat().st_mode
    if not (stat.S_ISDIR(mode) if directory else stat.S_ISREG(mode)):
        raise ValueError("invalid_path_type")
    return p


def windows_job():
    """Contain self before starting the engine, avoiding an orphan-child race."""
    k=ctypes.WinDLL("kernel32",use_last_error=True)
    class Basic(ctypes.Structure):
        _fields_=[("PerProcessUserTimeLimit",ctypes.c_longlong),
                  ("PerJobUserTimeLimit",ctypes.c_longlong),
                  ("LimitFlags",wintypes.DWORD),
                  ("MinimumWorkingSetSize",ctypes.c_size_t),
                  ("MaximumWorkingSetSize",ctypes.c_size_t),
                  ("ActiveProcessLimit",wintypes.DWORD),
                  ("Affinity",ctypes.c_size_t),
                  ("PriorityClass",wintypes.DWORD),
                  ("SchedulingClass",wintypes.DWORD)]
    class IO(ctypes.Structure):
        _fields_=[(n,ctypes.c_ulonglong) for n in ("ReadOperationCount","WriteOperationCount",
                    "OtherOperationCount","ReadTransferCount","WriteTransferCount","OtherTransferCount")]
    class Extended(ctypes.Structure):
        _fields_=[("BasicLimitInformation",Basic),("IoInfo",IO),
                  ("ProcessMemoryLimit",ctypes.c_size_t),("JobMemoryLimit",ctypes.c_size_t),
                  ("PeakProcessMemoryUsed",ctypes.c_size_t),("PeakJobMemoryUsed",ctypes.c_size_t)]
    k.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR]
    k.CreateJobObjectW.restype=wintypes.HANDLE
    k.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD]
    k.SetInformationJobObject.restype=wintypes.BOOL
    k.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE]
    k.AssignProcessToJobObject.restype=wintypes.BOOL
    k.GetCurrentProcess.restype=wintypes.HANDLE
    k.CloseHandle.argtypes=[wintypes.HANDLE]
    k.CloseHandle.restype=wintypes.BOOL
    k.SetDllDirectoryW.argtypes=[wintypes.LPCWSTR]
    k.SetDllDirectoryW.restype=wintypes.BOOL
    if not k.SetDllDirectoryW(None):
        raise ctypes.WinError(ctypes.get_last_error())
    job=k.CreateJobObjectW(None,None)
    if not job:
        raise ctypes.WinError(ctypes.get_last_error())
    limits=Extended()
    limits.BasicLimitInformation.LimitFlags=0x2000 # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if not k.SetInformationJobObject(job,9,ctypes.byref(limits),ctypes.sizeof(limits)) or not k.AssignProcessToJobObject(job,k.GetCurrentProcess()):
        error=ctypes.get_last_error()
        k.CloseHandle(job)
        raise ctypes.WinError(error)
    # Do NOT explicitly close this handle while self is still in the job.
    # The OS closes it at process exit, also terminating remaining descendants.
    return job


# This configuration is controlled by Paker, not read from the selected engine
# directory or supplied by the UI. FreshClam performs its own database checks.
FRESHCLAM_CONFIG = """DatabaseMirror database.clamav.net
MaxAttempts 1
ConnectTimeout 30
ReceiveTimeout 60
TestDatabases yes
ScriptedUpdates yes
Bytecode yes
"""
_ALLOWED_DB_FILES = {"freshclam.dat"}
for _stem in ("main","daily","bytecode"):
    for _suffix in (".cvd",".cld"):
        _ALLOWED_DB_FILES.update((_stem+_suffix,_stem+_suffix+".sign"))

# FreshClam 1.5.x stores detached CVD signatures using the database version,
# e.g. main-63.cvd.sign. These are not database archives or arbitrary rules.
# Keep the filename allowlist narrow and bound the size of detached signatures.
_VERSIONED_CVD_SIGNATURE = re.compile(r"(?:main|daily|bytecode)-[1-9][0-9]{0,9}\.cvd\.sign\Z", re.ASCII)
_MAX_DETACHED_SIGNATURE = 128 * 1024
# FreshClam works in <database>/tmp.<10 hex digits> and removes it on exit. A
# cancelled update kills the process, so the folder can stay behind.
_INTERRUPTED_DOWNLOAD = re.compile(r"tmp\.[0-9a-f]{10}\Z", re.ASCII)


def allowed_database_name(name):
    normalized=name.lower()
    return normalized in _ALLOWED_DB_FILES or _VERSIONED_CVD_SIGNATURE.fullmatch(normalized) is not None


def managed_database(create=False):
    """Fixed, per-user cache. Never update the selected external DB directory."""
    if os.name!="nt":
        raise ValueError("windows_only")
    root=local_path(os.environ["LOCALAPPDATA"],directory=True)
    for name in ("Security-by-Paker","clamav-managed"):
        root=root/name
        if create:
            root.mkdir(exist_ok=True)
        local_path(str(root),directory=True)
    # Reject unexpected files, directories, junctions and hardlinks rather than
    # risk replacing user data. Do not remove anything on failure.
    for i,entry in enumerate(root.iterdir()):
        if i>=32:
            raise ValueError("unexpected_database_entry")
        if _INTERRUPTED_DOWNLOAD.fullmatch(entry.name):
            local_path(str(entry),directory=True)
            continue
        if not allowed_database_name(entry.name):
            raise ValueError("unexpected_database_entry")
        local_path(str(entry))
        info=entry.lstat()
        if info.st_nlink!=1:
            raise ValueError("linked_database_entry")
        if entry.name.lower().endswith(".sign") and not 0<info.st_size<=_MAX_DETACHED_SIGNATURE:
            raise ValueError("invalid_detached_signature_size")
    return root


def remove_interrupted_downloads(root):
    """Delete only FreshClam's own leftover work folders. Call under update_lock."""
    for entry in list(root.iterdir()):
        if _INTERRUPTED_DOWNLOAD.fullmatch(entry.name):
            shutil.rmtree(local_path(str(entry),directory=True),ignore_errors=True)


@contextmanager
def update_lock():
    """Serialize Paker FreshClam workers for this user's local database."""
    k=ctypes.WinDLL("kernel32",use_last_error=True)
    k.CreateMutexW.argtypes=[ctypes.c_void_p,wintypes.BOOL,wintypes.LPCWSTR]
    k.CreateMutexW.restype=wintypes.HANDLE
    k.WaitForSingleObject.argtypes=[wintypes.HANDLE,wintypes.DWORD]
    k.WaitForSingleObject.restype=wintypes.DWORD
    k.ReleaseMutex.argtypes=[wintypes.HANDLE]
    k.ReleaseMutex.restype=wintypes.BOOL
    k.CloseHandle.argtypes=[wintypes.HANDLE]
    k.CloseHandle.restype=wintypes.BOOL
    root=local_path(os.environ["LOCALAPPDATA"],directory=True)
    suffix=hashlib.sha256(os.path.normcase(str(root)).encode()).hexdigest()
    handle=k.CreateMutexW(None,False,"Local\\PakerFreshClam_"+suffix)
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    acquired=False
    try:
        acquired=k.WaitForSingleObject(handle,0) in (0,0x80)
        if not acquired:
            raise ValueError("update_already_running")
        yield
    finally:
        if acquired:
            k.ReleaseMutex(handle)
        k.CloseHandle(handle)


# These constants are also imported by the GUI. A worker-side durable guard
# applies across app restarts, including process crashes and cancelled updates.
MANUAL_INTERVAL = 3600
FAILURE_INTERVAL = 24 * 3600
RETRY_INTERVAL = 600  # interrupted by the user, not refused by the provider
WORKER_ERROR_EXIT = 74
COOLDOWN_EXIT = 75
CACHE_INVALID_EXIT = 76
# Version 0.22 also wrote a 24 h pause for interrupted updates into the old file.
OLD_ATTEMPT_NAME = "freshclam-attempt.json"
ATTEMPT_NAME = "freshclam-attempt-2.json"
CONNECTION_EXITS = (5,)

# Only fixed reason identifiers cross the worker boundary. Raw exception
# messages can contain local paths; never display or log them here.
FRESHCLAM_PHASES = frozenset({"engine", "job", "environment", "probe", "mutex", "precheck",
                              "reserve", "config", "download", "postcheck", "commit"})
FRESHCLAM_REASONS = frozenset({"invalid_local_path", "non_fixed_drive", "reparse_path",
    "invalid_path_type", "unexpected_database_entry", "linked_database_entry", "invalid_detached_signature_size",
    "update_already_running", "invalid_attempt_state", "changed_attempt_state",
    "invalid_attempt_delay", "missing_fixed_configuration", "windows_only", "os_error",
    "value_error", "missing_environment"})


def freshclam_error_reason(exc):
    if isinstance(exc, OSError):
        return "os_error"
    if isinstance(exc, KeyError):
        return "missing_environment"
    return str(exc) if str(exc) in FRESHCLAM_REASONS else "value_error"


def freshclam_failure(phase, exc, code=WORKER_ERROR_EXIT):
    if phase in FRESHCLAM_PHASES:
        print(f"PAKER_FRESHCLAM_DIAG:{phase}:{freshclam_error_reason(exc)}", file=sys.stderr, flush=True)
    return code


def attempt_state(path):
    """Fixed small state file; reject links/hardlinks/malformed values."""
    try:
        info=path.lstat()
    except FileNotFoundError:
        return None
    local_path(str(path))
    if info.st_nlink!=1 or info.st_size>256:
        raise ValueError("invalid_attempt_state")
    with path.open("rb") as f:
        opened=os.fstat(f.fileno())
        if (opened.st_dev,opened.st_ino,opened.st_size)!=(info.st_dev,info.st_ino,info.st_size):
            raise ValueError("changed_attempt_state")
        data=f.read(257)
    if len(data)>256:
        raise ValueError("invalid_attempt_state")
    obj=json.loads(data)
    if not isinstance(obj,dict) or set(obj)!={"attempt","next"}:
        raise ValueError("invalid_attempt_state")
    a,b=obj["attempt"],obj["next"]
    if type(a) is not int or type(b) is not int or not (0<a<b<=a+FAILURE_INTERVAL):
        raise ValueError("invalid_attempt_state")
    return a,b


def attempt_allowed(path,now):
    state=attempt_state(path)
    # Clock rollback does not permit a new attempt.
    return state is None or now>=state[1]


def record_attempt(path,now,delay):
    if delay not in (RETRY_INTERVAL,MANUAL_INTERVAL,FAILURE_INTERVAL):
        raise ValueError("invalid_attempt_delay")
    attempt_state(path) # do not replace unrelated, malformed or linked data
    tmp=None
    try:
        with tempfile.NamedTemporaryFile(mode="wb",dir=path.parent,prefix="freshclam-state-",delete=False) as f:
            tmp=Path(f.name)
            f.write(json.dumps({"attempt":now,"next":now+delay},separators=(",",":")).encode("ascii"))
            f.flush()
            os.fsync(f.fileno())
        attempt_state(path)
        os.replace(tmp,path)
        tmp=None
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def freshclam_command(exe,config,database,*,probe=False):
    if config is None or database is None:
        raise ValueError("missing_fixed_configuration")
    command=[str(exe),"--config-file="+str(config),"--datadir="+str(database)]
    if probe:
        command.append("--version")
    else:
        command.append("--quiet") # suppress download progress; retain errors and exit status
    return command


def freshclam(args):
    if os.name!="nt" or len(args)!=2 or args[0] not in ("probe","update"):
        return 2
    phase="engine"
    try:
        scanner=local_path(args[1])
        if scanner.name.lower()!="clamscan.exe":
            return 2
        exe=local_path(str(scanner.parent/"freshclam.exe"))
        phase="job"
        job=windows_job()
        phase="environment"
        root=local_path(os.environ["SystemRoot"],directory=True)
        env=os.environ.copy()
        for key in list(env):
            upper=key.upper()
            if upper.startswith(("_PYI_","PYINSTALLER_")) or upper in {
                "CVD_CERTS_DIR","CLAMAV_CVD_CERTS_DIR","HTTP_PROXY","HTTPS_PROXY",
                "ALL_PROXY","NO_PROXY","SSL_CERT_FILE","SSL_CERT_DIR","CURL_CA_BUNDLE"}:
                env.pop(key,None)
        env["PATH"]=os.pathsep.join(map(str,(root/"System32",root,exe.parent)))
        env["LC_ALL"]=env["LANG"]="C"
        def run(command):
            return subprocess.run(command,cwd=str(exe.parent),env=env,shell=False,
                                  stdin=subprocess.DEVNULL,close_fds=True,
                                  creationflags=subprocess.CREATE_NO_WINDOW).returncode
        if args[0]=="probe":
            # 1.5.5 parses its config even for --version. Supply our fixed
            # config and an empty disposable directory, not the vendor default.
            phase="probe"
            local=local_path(os.environ["LOCALAPPDATA"],directory=True)
            with tempfile.TemporaryDirectory(prefix="paker-freshclam-probe-",dir=local) as tmp:
                config=Path(tmp)/"freshclam.conf"
                config.write_text(FRESHCLAM_CONFIG,encoding="ascii")
                database=Path(tmp)/"db"
                database.mkdir()
                return run(freshclam_command(exe,config,database,probe=True))
        phase="mutex"
        with update_lock():
            phase="precheck"
            try:
                database=managed_database(create=True)
                state=database.parent/ATTEMPT_NAME
                if not attempt_allowed(state,int(time.time())):
                    return COOLDOWN_EXIT
                remove_interrupted_downloads(database)
            except (OSError,ValueError) as exc:
                return freshclam_failure(phase,exc,CACHE_INVALID_EXIT)
            # Reserve a short pause before any network access: a cancelled or
            # killed update must not permit an immediate retry on restart.
            phase="reserve"
            record_attempt(state,int(time.time()),RETRY_INTERVAL)
            old=database.parent/OLD_ATTEMPT_NAME
            try:
                if attempt_state(old) is not None:
                    old.unlink()
            except (OSError,ValueError):
                pass  # not our file; it no longer matters
            # Config is outside the database; no user-controlled config lines.
            phase="config"
            with tempfile.TemporaryDirectory(prefix="paker-freshclam-",
                                             dir=database.parent) as tmp:
                config=Path(tmp)/"freshclam.conf"
                config.write_text(FRESHCLAM_CONFIG,encoding="ascii")
                phase="download"
                result=run(freshclam_command(exe,config,database))
            if result==0:
                phase="postcheck"
                managed_database() # reject unexpected post-update contents
                phase="commit"
                record_attempt(state,int(time.time()),MANUAL_INTERVAL)
            else:
                phase="commit"
                record_attempt(state,int(time.time()),
                               MANUAL_INTERVAL if result in CONNECTION_EXITS else FAILURE_INTERVAL)
            return result
    except (OSError,ValueError,KeyError) as exc:
        return freshclam_failure(phase,exc)


CLAMD_CONFIG = """TCPSocket {port}
TCPAddr 127.0.0.1
Foreground yes
AlertEncrypted yes
AlertExceedsMax yes
StreamMaxLength 101M
MaxThreads 2
SelfCheck 0
"""


def daemon(args):
    """Loopback clamd beside the selected clamscan, alive only for one scan."""
    if os.name!="nt" or len(args)!=3 or re.fullmatch(r"[1-9][0-9]{3,4}",args[2]) is None or int(args[2])>65535:
        return 2
    try:
        scanner=local_path(args[0])
        if scanner.name.lower()!="clamscan.exe":
            return 2
        exe=local_path(str(scanner.parent/"clamd.exe"))
        database=local_path(args[1],directory=True)
        job=windows_job()
        root=local_path(os.environ["SystemRoot"],directory=True)
        env=os.environ.copy()
        for key in list(env):
            if key.upper().startswith(("_PYI_","PYINSTALLER_")) or key.upper() in ("CVD_CERTS_DIR","CLAMAV_CVD_CERTS_DIR"):
                env.pop(key,None)
        env["PATH"]=os.pathsep.join(map(str,(root/"System32",root,exe.parent)))
        env["LC_ALL"]=env["LANG"]="C"
        local=local_path(os.environ["LOCALAPPDATA"],directory=True)
        base=local/"Security-by-Paker"
        base.mkdir(exist_ok=True)
        # One fixed small file, rewritten each time: a killed worker leaves no litter.
        config=local_path(str(base),directory=True)/"clamd-session.conf"
        if os.path.lexists(config):
            local_path(str(config))
        config.write_text(CLAMD_CONFIG.format(port=int(args[2])),encoding="ascii")
        return subprocess.run([str(exe),"--config-file="+str(config),"--datadir="+str(database)],
                              cwd=str(exe.parent),env=env,shell=False,stdin=subprocess.DEVNULL,
                              stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True,
                              creationflags=subprocess.CREATE_NO_WINDOW).returncode
    except (OSError,ValueError,KeyError):
        return 2


def main(args=None):
    args=sys.argv[1:] if args is None else args
    if len(args)==4 and args[0]=="daemon":
        return daemon(args[1:])
    if len(args)==3 and args[0]=="freshclam":
        return freshclam(args[1:])
    if os.name!="nt" or len(args)!=3:
        return 2
    try:
        exe=local_path(args[0])
        if exe.name.lower()!="clamscan.exe":
            return 2
        target=local_path(args[1])
        database=local_path(args[2],directory=True)
        job=windows_job()
        root=Path(os.environ["SystemRoot"])
        if not root.is_absolute():
            return 2
        env=os.environ.copy()
        env["PATH"]=os.pathsep.join(map(str,(root/"System32",root,exe.parent)))
        env["LC_ALL"]=env["LANG"]="C"
        for key in list(env):
            if key.startswith("_PYI_") or key.startswith("PYINSTALLER_"):
                env.pop(key,None)
        command=[str(exe),"--infected","--alert-exceeds-max=yes","--alert-encrypted=yes",
                 "--database="+str(database),str(target)]
        return subprocess.run(command,cwd=str(exe.parent),env=env,shell=False,
                              stdin=subprocess.DEVNULL,close_fds=True,
                              creationflags=subprocess.CREATE_NO_WINDOW).returncode
    except (OSError,ValueError,KeyError):
        return 2

if __name__=="__main__":
    sys.exit(main())
