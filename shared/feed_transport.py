"""Bounded HTTPS data-only downloader with an isolated time-limited worker.
No redirects, credentials, proxy, cookies, URL logging, or executable updates.
GPL-3.0-only.
"""
from __future__ import annotations
import http.client
import ipaddress
from pathlib import Path
import re
import socket
import ssl
import subprocess
import sys
import time
from urllib.parse import urlsplit

MAX_DOWNLOAD=32*1024*1024
MAX_URL=1024
TIMEOUT=25
IO_TIMEOUT=6
LABEL=re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
SEGMENT=re.compile(r"[a-zA-Z0-9._~-]+")


class DownloadError(ValueError):
    pass


def https_url(raw):
    if (not isinstance(raw,str) or not 1<=len(raw)<=MAX_URL or not raw.isascii()
            or any(not c.isprintable() or c.isspace() or c in "\\?#%@" for c in raw)):
        raise DownloadError("download_url_invalid")
    try:
        p=urlsplit(raw)
        host=p.hostname or ""
        if p.scheme!="https" or not p.netloc or p.netloc.lower()!=host or p.port is not None:
            raise ValueError()
        labels=host.split(".")
        if (len(host)>253 or len(labels)<2 or not all(LABEL.fullmatch(s) for s in labels)
                or not any(c.isalpha() for c in labels[-1])
                or labels[-1] in {"local","localhost","internal","invalid","test","onion"}):
            raise ValueError()
        path=p.path or "/"
        parts=path.split("/")
        if parts[0]!="" or any(s in (".","..") or not SEGMENT.fullmatch(s) for s in parts[1:-1]) or (parts[-1] and (parts[-1] in (".","..") or not SEGMENT.fullmatch(parts[-1]))):
            raise ValueError()
        return "https://"+host+path
    except (ValueError,UnicodeError) as e:
        raise DownloadError("download_url_invalid") from e


def _global(ip):
    a=ipaddress.ip_address(ip)
    # IPv4-mapped IPv6 addresses are evaluated as IPv4.
    if isinstance(a,ipaddress.IPv6Address) and a.ipv4_mapped is not None:
        a=a.ipv4_mapped
    return a.is_global and not (a.is_multicast or a.is_reserved or a.is_unspecified or a.is_link_local)


def _connect(host,context):
    # Resolve once, connect directly to vetted addresses, authenticate the
    # original hostname with SNI. Never send HTTP to a private DNS answer.
    addresses=socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)
    seen=set()
    for family,kind,proto,_,addr in addresses:
        if family not in (socket.AF_INET,socket.AF_INET6) or not _global(addr[0]) or addr in seen:
            continue
        seen.add(addr)
        if len(seen)>4:
            break
        sock=socket.socket(family,kind,proto)
        try:
            sock.settimeout(IO_TIMEOUT)
            sock.connect(addr)
        except OSError:
            sock.close()
            continue
        try:
            return context.wrap_socket(sock,server_hostname=host)
        except (OSError,ValueError):
            sock.close()
            # A TLS authentication error must not be bypassed.
            raise
    raise DownloadError("download_address_invalid")


def _fetch(raw,limit):
    url=https_url(raw)
    if type(limit) is not int or not 1<=limit<=MAX_DOWNLOAD:
        raise DownloadError("download_limit")
    p=urlsplit(url)
    context=ssl.create_default_context()
    context.minimum_version=ssl.TLSVersion.TLSv1_2
    conn=http.client.HTTPSConnection(p.hostname,443,timeout=IO_TIMEOUT,context=context)
    try:
        conn.sock=_connect(p.hostname,context)
        conn.request("GET",p.path,headers={"Accept-Encoding":"identity","Connection":"close","User-Agent":"AI-Security-by-Paker/0.12"})
        with conn.getresponse() as r:
            if r.status!=200:
                raise DownloadError("download_http_status")
            def single(name):
                vals=[v.strip() for k,v in r.getheaders() if k.lower()==name]
                if len(vals)>1:
                    raise DownloadError("download_headers")
                return vals[0] if vals else None
            encoding=single("content-encoding")
            length=single("content-length")
            transfer=single("transfer-encoding")
            if encoding is not None and encoding.lower()!="identity":
                raise DownloadError("download_encoding")
            if (length is None)==(transfer is None):
                raise DownloadError("download_framing")
            if transfer is not None and transfer.lower()!="chunked":
                raise DownloadError("download_framing")
            if length is not None:
                if not re.fullmatch(r"[0-9]{1,10}",length) or not 1<=int(length)<=limit:
                    raise DownloadError("download_limit")
            data=r.read(limit+1)
            if not 1<=len(data)<=limit or (length is not None and len(data)!=int(length)):
                raise DownloadError("download_incomplete")
            return data
    finally:
        conn.close()


def download(url,limit,*,stop=None):
    """Call only for an explicitly authorized data source; no input/file upload."""
    url=https_url(url)
    if type(limit) is not int or not 1<=limit<=MAX_DOWNLOAD:
        raise DownloadError("download_limit")
    if stop is not None and stop.is_set():
        raise DownloadError("download_cancelled")
    # Only the trusted worker writes to stdout; it bounds the response itself.
    # A wall-clock timeout covers DNS, TLS, headers and slow responses.
    from .worker_launch import worker_command,child_environment
    try:
        cmd,cwd=worker_command("feed",Path(__file__).resolve(),[url,str(limit)])
        process=subprocess.Popen(cmd,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                                 cwd=cwd,env=child_environment(),
                                 creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    except OSError:
        raise DownloadError("download_failed") from None
    deadline=time.monotonic()+TIMEOUT
    try:
        while True:
            if stop is not None and stop.is_set():
                raise DownloadError("download_cancelled")
            remaining=deadline-time.monotonic()
            if remaining<=0:
                raise DownloadError("download_timeout")
            try:
                raw,_=process.communicate(timeout=min(remaining,.25))
                if process.returncode!=0 or not 1<=len(raw)<=limit:
                    raise DownloadError("download_failed")
                if stop is not None and stop.is_set():
                    raise DownloadError("download_cancelled")
                return raw
            except subprocess.TimeoutExpired:
                continue
    finally:
        if process.poll() is None:
            process.kill()
            process.communicate()


def worker_main():
    try:
        if len(sys.argv)!=3:
            raise DownloadError("download_arguments")
        data=_fetch(sys.argv[1],int(sys.argv[2]))
        sys.stdout.buffer.write(data)
    except (OSError,ValueError,http.client.HTTPException):
        # No diagnostic URL, headers or downloaded contents.
        sys.exit(2)

if __name__=="__main__":
    worker_main()
