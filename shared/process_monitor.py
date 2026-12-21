"""Read-only, session-only Windows process snapshots; not an on-access monitor.

Uses documented Toolhelp and limited-information process handles. No memory
reads, command lines, network, process control, file execution or automatic disk scans.
Names/paths provide review hints only; absence of a hint is not a safety verdict.
"""
from __future__ import annotations

from dataclasses import dataclass
from collections import deque
import ntpath
import os
import time

MAX_PROCESSES = 1024
MAX_QUERY_SECONDS = 1.5
POLL_SECONDS = 5.0
MAX_CONTEXT_AGE = 12.0
MAX_PATH = 32768
MAX_REVIEW_EVENTS = 50
DOCUMENT_EXTENSIONS = frozenset({".pdf",".doc",".docx",".xls",".xlsx",".png",".jpg",".jpeg",".txt",".zip"})
REMOTE_SUPPORT_NAMES = frozenset({
    "anydesk.exe", "teamviewer.exe", "teamviewer_service.exe", "rustdesk.exe",
    "quickassist.exe", "ultraviewer.exe", "ultraviewer_service.exe",
    "supremo.exe", "screenconnect.clientservice.exe", "screenconnect.windowsclient.exe",
    "splashtopstreamer.exe", "srmanager.exe",
})
SYSTEM_NAMES = frozenset({
    "lsass.exe", "csrss.exe", "services.exe", "winlogon.exe", "smss.exe", "svchost.exe",
})


class ProcessMonitorError(Exception):
    """Stable UI code without raw process names or paths."""


@dataclass(frozen=True)
class ProcessInfo:
    pid: int
    name: str
    path: str | None = None
    created: int | None = None


@dataclass(frozen=True)
class ProcessSnapshot:
    entries: tuple[ProcessInfo, ...]
    truncated: bool = False
    query_limited: bool = False
    next_offset: int = 0


@dataclass(frozen=True)
class ProcessFinding:
    process: ProcessInfo
    signals: tuple[str, ...]
    newly_observed: bool
    limited: bool


@dataclass(frozen=True)
class ProcessReport:
    findings: tuple[ProcessFinding, ...]
    truncated: bool
    query_limited: bool
    observed: int
    flagged: int
    limited: int
    observed_at: float
    events: tuple = ()


@dataclass(frozen=True)
class ReviewEvent:
    pid: int
    name: str
    signals: tuple[str, ...]
    observed_at: float
    created: int


def local_windows_path(path):
    """Normalize strings for lexical hints only; never resolve or open a path."""
    if not isinstance(path, str) or not path or len(path) >= MAX_PATH or "\x00" in path:
        return None
    drive, tail = ntpath.splitdrive(path)
    if len(drive) != 2 or not drive[0].isascii() or not drive[0].isalpha() or drive[1] != ":":
        return None
    if not tail.startswith(("\\", "/")) or ":" in tail:
        return None
    return ntpath.normcase(ntpath.normpath(path))


def under(path, directory):
    base = local_windows_path(directory)
    if path is None or base is None or ntpath.dirname(base)==base:
        return False
    # Compare complete components; Downloads-old is not Downloads.
    try:
        return ntpath.commonpath((path,base))==base and path!=base
    except ValueError:
        return False


def assess(info, *, windows_dir=None, temporary_dirs=(), downloads_dir=None, startup_dirs=()):
    """Conservative explainable heuristics; no trust inference or malware verdict."""
    name = ntpath.basename(info.name).casefold()
    path = local_windows_path(info.path)
    signals = []
    # The snapshot name also works without a path. It never authenticates the app.
    if name in REMOTE_SUPPORT_NAMES:
        signals.append("remote_support")
    stem,suffix=ntpath.splitext(name)
    if suffix==".exe" and ntpath.splitext(stem)[1] in DOCUMENT_EXTENSIONS:
        signals.append("document_like_executable")
    if path is not None and ntpath.basename(path).casefold()==name:
        if any(under(path,p) for p in temporary_dirs):
            signals.append("temporary_location")
        if under(path,downloads_dir):
            signals.append("downloads_location")
        if any(under(path,p) for p in startup_dirs):
            signals.append("startup_location")
        # A system-like name outside expected Windows directories is a review
        # hint only: OEM/custom installs can differ. No trust for matching paths.
        if name in SYSTEM_NAMES and local_windows_path(windows_dir):
            expected=(ntpath.join(windows_dir,"System32"),ntpath.join(windows_dir,"SysWOW64"))
            if not any(ntpath.dirname(path)==local_windows_path(p) for p in expected):
                signals.append("system_name_location")
    return tuple(signals)


def current_locations():
    """Default directories are approximate hints; redirected Downloads may differ."""
    win=os.environ.get("SystemRoot") if os.name=="nt" else None
    profile=os.environ.get("USERPROFILE") if os.name=="nt" else None
    local=os.environ.get("LOCALAPPDATA") if os.name=="nt" else None
    temp=(os.environ.get("TEMP"),os.environ.get("TMP"),
          ntpath.join(win,"Temp") if win else None,
          ntpath.join(local,"Temp") if local else None)
    startup_suffix=r"Microsoft\Windows\Start Menu\Programs\Startup"
    roots=(os.environ.get("APPDATA"),os.environ.get("PROGRAMDATA")) if os.name=="nt" else ()
    startup=tuple(ntpath.join(p,startup_suffix) for p in roots if local_windows_path(p))
    return dict(windows_dir=win,temporary_dirs=tuple(p for p in temp if local_windows_path(p)),
                downloads_dir=ntpath.join(profile,"Downloads") if profile else None,startup_dirs=startup)


class ProcessTracker:
    """Bounded previous identities and a minimal in-memory review timeline."""
    def __init__(self, locations=None):
        self.locations=current_locations() if locations is None else locations
        self.previous=None
        self.previous_pids=set()
        self.previous_complete=False
        self.previous_signals={}
        self.events=deque(maxlen=MAX_REVIEW_EVENTS)

    def observe(self,snapshot):
        entries=snapshot.entries[:MAX_PROCESSES]
        keys={(p.pid,p.created) for p in entries if p.created is not None and p.created>0}
        prior_stamps={pid:stamp for pid,stamp in (self.previous or ())}
        now=time.monotonic()
        rows=[]
        current_signals={}
        for p in entries:
            key=(p.pid,p.created)
            path=local_windows_path(p.path)
            limited=(p.created is None or p.created<=0 or path is None or
                     ntpath.basename(path).casefold()!=ntpath.basename(p.name).casefold())
            signals=assess(p,**self.locations)
            # Missing metadata on the preceding poll is not evidence of a newly
            # launched process. PID reuse with two verifiable distinct stamps is.
            new=(self.previous is not None and key in keys and
                 (p.pid in prior_stamps and prior_stamps[p.pid]!=p.created or
                  self.previous_complete and p.pid not in self.previous_pids))
            rows.append(ProcessFinding(p,signals,new,limited))
            # Only known creation-time identities enter the session timeline.
            # No path or command line is retained in history.
            if key in keys and signals:
                current_signals[key]=signals
                if (self.previous_signals.get(key)!=signals and not any(
                        e.pid==p.pid and e.created==p.created and e.signals==signals for e in self.events)):
                    self.events.appendleft(ReviewEvent(p.pid,p.name,signals,now,p.created))
        self.previous=keys
        self.previous_pids={p.pid for p in entries}
        self.previous_complete=not snapshot.truncated and len(snapshot.entries)<=MAX_PROCESSES
        self.previous_signals=current_signals
        rows.sort(key=lambda r:(not bool(r.signals),not r.newly_observed,r.process.name.casefold(),r.process.pid))
        return ProcessReport(tuple(rows),not self.previous_complete,
                             snapshot.query_limited,len(rows),
                             sum(bool(r.signals) for r in rows),sum(r.limited for r in rows),now,tuple(self.events))


def select_findings(report,query="",mode="all",order="review"):
    """View-only filtering/sort; summary always uses the unfiltered snapshot."""
    if report is None:
        return ()
    needle=query.strip().casefold()[:256]
    rows=[r for r in report.findings
          if (not needle or needle in r.process.name.casefold() or needle==str(r.process.pid))
          and (mode=="all" or mode=="review" and r.signals or mode=="new" and r.newly_observed
               or mode=="limited" and r.limited)]
    if order=="pid":
        rows.sort(key=lambda r:r.process.pid)
    elif order=="name":
        rows.sort(key=lambda r:(r.process.name.casefold(),r.process.pid))
    return tuple(rows)


def prioritized_entries(entries,offset=0):
    """Rotate the ordinary group across polls so high PIDs aren't always last."""
    priority=REMOTE_SUPPORT_NAMES|SYSTEM_NAMES
    priority_rows=sorted((p for p in entries if p.name.casefold() in priority),key=lambda p:p.pid)
    primary=priority_rows[:32]
    rest=sorted(priority_rows[32:]+[p for p in entries if p.name.casefold() not in priority],key=lambda p:p.pid)
    if rest:
        n=offset%len(rest)
        rest=rest[n:]+rest[:n]
    return primary+rest


def remote_message_warning(message_result,report,now=None):
    """Correlate only an explicit local message check with a fresh observation.

    Does not identify the app, caller, session or connection; never treats the
    correlation as proof of fraud. A stale/absent report never generates a hint.
    """
    if report is None:
        return False
    now=time.monotonic() if now is None else now
    if not 0<=now-report.observed_at<=MAX_CONTEXT_AGE:
        return False
    patterns=set(message_result.get("patterns",()))
    if not patterns.intersection({"remote_access_pressure","remote_access_request"}):
        return False
    return any("remote_support" in row.signals for row in report.findings)


def _windows_api():
    if os.name!="nt":
        raise ProcessMonitorError("unsupported")
    import ctypes
    from ctypes import wintypes

    k=ctypes.WinDLL("kernel32",use_last_error=True)
    class Entry(ctypes.Structure):
        _fields_=[("dwSize",wintypes.DWORD),("cntUsage",wintypes.DWORD),
                  ("th32ProcessID",wintypes.DWORD),("th32DefaultHeapID",ctypes.c_size_t),
                  ("th32ModuleID",wintypes.DWORD),("cntThreads",wintypes.DWORD),
                  ("th32ParentProcessID",wintypes.DWORD),("pcPriClassBase",wintypes.LONG),
                  ("dwFlags",wintypes.DWORD),("szExeFile",wintypes.WCHAR*260)]

    k.CreateToolhelp32Snapshot.argtypes=[wintypes.DWORD,wintypes.DWORD]
    k.CreateToolhelp32Snapshot.restype=wintypes.HANDLE
    k.Process32FirstW.argtypes=[wintypes.HANDLE,ctypes.POINTER(Entry)]
    k.Process32FirstW.restype=wintypes.BOOL
    k.Process32NextW.argtypes=k.Process32FirstW.argtypes
    k.Process32NextW.restype=wintypes.BOOL
    k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD]
    k.OpenProcess.restype=wintypes.HANDLE
    k.GetProcessTimes.argtypes=[wintypes.HANDLE]+[ctypes.POINTER(wintypes.FILETIME)]*4
    k.GetProcessTimes.restype=wintypes.BOOL
    k.QueryFullProcessImageNameW.argtypes=[wintypes.HANDLE,wintypes.DWORD,wintypes.LPWSTR,ctypes.POINTER(wintypes.DWORD)]
    k.QueryFullProcessImageNameW.restype=wintypes.BOOL
    k.CloseHandle.argtypes=[wintypes.HANDLE]
    k.CloseHandle.restype=wintypes.BOOL

    return ctypes,wintypes,k,Entry


def _query_image(ctypes,wintypes,k,p):
    if p.pid<=0:
        return p
    h=k.OpenProcess(0x1000,False,p.pid) # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return p
    try:
        created,exited,kernel,user=(wintypes.FILETIME() for _ in range(4))
        if not k.GetProcessTimes(h,*(ctypes.byref(x) for x in (created,exited,kernel,user))):
            return p
        stamp=(int(created.dwHighDateTime)<<32)|int(created.dwLowDateTime)
        length=wintypes.DWORD(MAX_PATH)
        buf=ctypes.create_unicode_buffer(MAX_PATH)
        if not k.QueryFullProcessImageNameW(h,0,buf,ctypes.byref(length)):
            return ProcessInfo(p.pid,p.name,None,stamp or None)
        image=buf.value
        if ntpath.basename(image).casefold()!=p.name.casefold():
            return p
        return ProcessInfo(p.pid,p.name,image,stamp or None)
    finally:
        k.CloseHandle(h)


def query_process_image(pid,name):
    ctypes,wintypes,k,_=_windows_api()
    return _query_image(ctypes,wintypes,k,ProcessInfo(pid,name))


def verify_process_image(expected,lookup=None):
    """Revalidate selected PID, creation time and path without reading a file."""
    path=local_windows_path(expected.path)
    if not path or not expected.created or expected.pid<=0:
        return False
    try:current=(lookup or query_process_image)(expected.pid,expected.name)
    except (OSError,ValueError,ProcessMonitorError):return False
    return (current is not None and current.pid==expected.pid and current.created==expected.created
            and current.name.casefold()==expected.name.casefold()
            and local_windows_path(current.path)==path
            and ntpath.basename(path)==expected.name.casefold())


def fixed_local_image(path):
    if os.name!="nt" or not local_windows_path(path):
        return False
    import ctypes
    from ctypes import wintypes
    k=ctypes.WinDLL("kernel32",use_last_error=True)
    k.GetDriveTypeW.argtypes=[wintypes.LPCWSTR]
    k.GetDriveTypeW.restype=wintypes.UINT
    return k.GetDriveTypeW(ntpath.splitdrive(path)[0]+chr(92))==3


def scan_observed_image(info, *, hashes=None, clam=None, stop=None, ai_model=None, yara=None, signed_feed=None):
    """User-requested single file scan, never a scan of process memory.
    Revalidate identity before and after the file read; no directory traversal.
    The on-disk executable may differ from the loaded bytes, even if PID matches.
    """
    from .scanner import scan_file, Result, Evidence, cancelled
    def incomplete():
        return Result(str(info.path or ""),"incomplete",evidence=[Evidence("Paker","incomplete","process_identity_changed")])
    cancelled(stop)
    if not fixed_local_image(info.path) or not verify_process_image(info):
        return incomplete()
    result=scan_file(info.path,hashes,clam,stop,ai_model=ai_model,yara=yara,signed_feed=signed_feed)
    if result.state=="cancelled":
        return result
    cancelled(stop)
    return result if verify_process_image(info) else incomplete()


def windows_snapshot(stop=None, *, offset=0):
    """Bounded read-only Windows process metadata. Rotate ordinary PID groups."""
    ctypes,wintypes,k,Entry=_windows_api()
    def stopped():
        return stop is not None and stop.is_set()

    if stopped():
        raise ProcessMonitorError("cancelled")
    snap=k.CreateToolhelp32Snapshot(0x00000002,0) # TH32CS_SNAPPROCESS only
    if not snap or snap==ctypes.c_void_p(-1).value:
        raise ProcessMonitorError("snapshot")
    entries=[]
    truncated=False
    try:
        item=Entry()
        item.dwSize=ctypes.sizeof(Entry)
        ok=k.Process32FirstW(snap,ctypes.byref(item))
        while ok:
            if stopped():
                raise ProcessMonitorError("cancelled")
            if len(entries)>=MAX_PROCESSES:
                truncated=True
                break
            entries.append(ProcessInfo(int(item.th32ProcessID),str(item.szExeFile)))
            item.dwSize=ctypes.sizeof(Entry)
            ok=k.Process32NextW(snap,ctypes.byref(item))
        if not ok and ctypes.get_last_error()!=18: # ERROR_NO_MORE_FILES
            raise ProcessMonitorError("snapshot")
    finally:
        k.CloseHandle(snap)
    # Query known remote-support/system-like names first; ordinary inaccessible
    # entries still appear in the report. Never request VM_READ or terminate.
    prefix=min(32,sum(p.name.casefold() in (REMOTE_SUPPORT_NAMES|SYSTEM_NAMES) for p in entries))
    entries=prioritized_entries(entries,offset)
    deadline=time.monotonic()+MAX_QUERY_SECONDS
    query_limited=False
    result=[]
    attempted=0
    for i,p in enumerate(entries):
        if stopped():
            raise ProcessMonitorError("cancelled")
        if time.monotonic()>=deadline:
            query_limited=True
            result.append(p)
            continue
        result.append(_query_image(ctypes,wintypes,k,p))
        if i>=prefix:
            attempted+=1
    return ProcessSnapshot(tuple(result),truncated,query_limited,offset+max(1,attempted))
