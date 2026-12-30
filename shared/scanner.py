"""Read-only local file triage. GPL-3.0-only; see LICENSE.txt."""
from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import signal
import subprocess
import tempfile
import threading
import time
from dataclasses import asdict, dataclass, field
from collections import Counter
from contextlib import closing, contextmanager, nullcontext
from .worker_launch import worker_command, child_environment
from .clam_database import database_status, negative_scan_status
from .file_identity import path_stat,descriptor_stat
from .windows_paths import windows_part_is_reserved
from .ai import AI_LIMIT, Analysis
from .file_signals import HEADER_LIMIT, inspect_name_header
from pathlib import Path
from typing import Iterable, Iterator

VERSION = "0.24.1-beta.1"
MAX_BYTES = 512 * 1024 * 1024
MAX_YARA_BYTES = 16 * 1024 * 1024
MAX_FILES = 10_000
MAX_VISITS = 50_000
CHUNK = 1024 * 1024
EICAR_SHA = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
SHA_RE = re.compile(r"[0-9a-f]{64}")
STATES = ("detected", "review", "test", "incomplete", "unknown", "no_detections", "skipped", "cancelled")


@dataclass(frozen=True)
class Evidence:
    engine: str
    state: str
    code: str
    detail: str = ""


@dataclass
class Result:
    path: str
    state: str
    size: int | None = None
    sha256: str | None = None
    evidence: list[Evidence] = field(default_factory=list)
    ai_analysis: Analysis | None = None

    def json(self):
        return asdict(self)


class StopScan(Exception):
    pass


class SkipFile(Exception):
    pass


class WalkLimit(Exception):
    pass


@dataclass
class WalkBudget:
    remaining: int

    def visit(self):
        if self.remaining<=0:
            raise WalkLimit()
        self.remaining-=1


def cancelled(flag):
    if flag is not None and flag.is_set():
        raise StopScan()


def is_link(s):
    return stat.S_ISLNK(s.st_mode) or bool(
        getattr(s, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    )


def offline(s):
    # Best-effort skip of disclosed offline/recall placeholders before any data open.
    return bool(getattr(s,"st_file_attributes",0)&(0x1000|0x40000|0x400000))


def unchanged(a, b):
    return (a.st_dev, a.st_ino, a.st_size, a.st_mtime_ns, a.st_ctime_ns) == (
        b.st_dev, b.st_ino, b.st_size, b.st_mtime_ns, b.st_ctime_ns)


def normal_path(path):
    # Refuse Windows device, UNC and alternate-data-stream paths.
    # Check before abspath as well: Windows may normalize trailing dots/spaces.
    raw = os.fspath(path)
    if os.name == "nt":
        original = Path(raw)
        parts = original.parts[1:] if original.anchor else original.parts
        if str(original).startswith(chr(92) * 2) or any(
            windows_part_is_reserved(part) for part in parts
        ):
            raise SkipFile("device_path")
    # Do not resolve symlinks before checking them.
    p = Path(os.path.abspath(raw))
    if os.name == "nt":
        if str(p).startswith(chr(92) * 2) or any(
            windows_part_is_reserved(part) for part in p.parts[1:]
        ):
            raise SkipFile("device_path")
    return p


def check_parents(p: Path):
    # Refuse directory junctions and links, even as intermediate components.
    for parent in reversed(p.parents):
        s = parent.lstat()
        if offline(s):
            raise SkipFile("offline_placeholder")
        if is_link(s) or not stat.S_ISDIR(s.st_mode):
            raise SkipFile("linked_path")


def file_stat(p):
    check_parents(p)
    # lstat first: some recall flags are available only in directory metadata.
    probe=p.lstat()
    if offline(probe):
        raise SkipFile("offline_placeholder")
    if is_link(probe) or not stat.S_ISREG(probe.st_mode):
        raise SkipFile("not_regular")
    s = path_stat(p)
    if offline(s):
        raise SkipFile("offline_placeholder")
    if is_link(s) or not stat.S_ISREG(s.st_mode):
        raise SkipFile("not_regular")
    return s


def read_digest(p: Path, limit=MAX_BYTES, stop=None, histogram=None, prefix=None, sample=None):
    before = file_stat(p)
    if before.st_size > limit:
        raise SkipFile("size_limit")
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    fd = os.open(p, flags)
    with os.fdopen(fd, "rb") as f:
        opened = descriptor_stat(f.fileno())
        if offline(opened) or is_link(opened) or not stat.S_ISREG(opened.st_mode) or not unchanged(before, opened):
            raise SkipFile("changed")
        sha = hashlib.sha256()
        size = 0
        while True:
            cancelled(stop)
            chunk = f.read(CHUNK)
            if not chunk:
                break
            size += len(chunk)
            if size > limit:
                raise SkipFile("size_limit")
            sha.update(chunk)
            if prefix is not None and len(prefix)<HEADER_LIMIT:
                prefix.extend(chunk[:HEADER_LIMIT-len(prefix)])
            if sample is not None and opened.st_size<=MAX_YARA_BYTES and size<=MAX_YARA_BYTES:
                sample.extend(chunk)
            if histogram is not None and opened.st_size <= AI_LIMIT and size <= AI_LIMIT:
                histogram.update(chunk)
        closed = descriptor_stat(f.fileno())
        if size != opened.st_size or not unchanged(opened, closed):
            raise SkipFile("changed")
    require_unchanged(p,before)
    return sha.hexdigest(), size, before


def require_unchanged(path,before):
    try:
        if unchanged(before,file_stat(path)):
            return
    except (OSError,SkipFile):
        pass
    raise SkipFile("changed")


def local_hashes(path: Path) -> dict[str, str]:
    """Strict, bounded, user-selected TSV: SHA256<TAB>label. Never a trusted allowlist."""
    p = normal_path(path)
    s = file_stat(p)
    if s.st_size > 16 * 1024 * 1024:
        raise ValueError("Hash list exceeds 16 MiB")
    with p.open("rb") as f:
        data = f.read(16 * 1024 * 1024 + 1)
    if len(data) > 16 * 1024 * 1024:
        raise ValueError("Hash list exceeds 16 MiB")
    result = {}
    for number, line in enumerate(data.decode("utf-8-sig").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split("\t")
        digest = parts[0].strip().lower()
        if len(parts) != 2 or not SHA_RE.fullmatch(digest) or not parts[1].strip() or len(parts[1]) > 160:
            raise ValueError(f"Invalid hash list row {number}")
        label = parts[1].strip()
        if any(ord(c) < 32 or ord(c) == 127 for c in label):
            raise ValueError(f"Invalid label at row {number}")
        if digest in result and result[digest] != label:
            raise ValueError(f"Conflicting duplicate hash at row {number}")
        result[digest] = label
    return result


def hash_evidence(digest, hashes):
    if digest == EICAR_SHA:
        return Evidence("SHA-256", "test", "eicar")
    if digest in hashes:
        return Evidence("SHA-256", "review", "local_match", hashes[digest])
    return Evidence("SHA-256", "unknown", "no_hash_match")


def aggregate(evidence):
    present = {e.state for e in evidence}
    # A positive finding survives another engine's failure. Unknown is never clean.
    for state in ("detected", "review", "test", "cancelled", "incomplete", "skipped", "no_detections", "unknown"):
        if state in present:
            return state
    return "incomplete"


class ClamAV:
    """Optional external, explicitly selected trusted installation. No remediation or network."""
    def __init__(self, executable: Path, timeout=120, database=None):
        p = normal_path(executable)
        # Standard installations may be symlinked; require a real executable
        # and a known basename. User is responsible for trusting its publisher.
        if p.name.lower() not in ("clamscan", "clamscan.exe") or not p.is_file():
            raise ValueError("Select installed clamscan or clamscan.exe")
        if not os.access(p, os.X_OK):
            raise ValueError("Scanner is not executable")
        self.executable = p
        self.database = normal_path(database) if database is not None else None
        if os.name == "nt":
            from .clam_worker import local_path
            local_path(str(p))
            if p.name.lower()!="clamscan.exe" or self.database is None:
                raise ValueError("Select clamscan.exe and its trusted signature directory")
            local_path(str(self.database),directory=True)
        elif self.database is not None and not self.database.is_dir():
            raise ValueError("Invalid signature directory")
        self.timeout = timeout
        self.last_database_status=database_status(self.database)
        self._batch = False
        self._session = None
        self._session_db = None

    @contextmanager
    def batch(self):
        """Load signatures once for all files scanned inside this block."""
        if self._batch or self.database is None:
            yield self
            return
        self._batch = True
        try:
            yield self
        finally:
            self._batch = False
            session, self._session = self._session, None
            if session is not None:
                session.close()

    def _batch_scan(self, path, stop):
        from .clam_session import ClamSession, SessionError, STREAM_LIMIT, parse_reply
        if Path(path).stat().st_size > STREAM_LIMIT:
            return Evidence("ClamAV", "incomplete", "engine_size_limit")
        for _attempt in range(2):
            try:
                if self._session is None:
                    self._session_db = database_status(self.database)
                    self._session = ClamSession(self.executable, self.database).start(stop)
                kind, name = parse_reply(self._session.scan(path, stop))
                break
            except SessionError as exc:
                cancelled(stop)
                if self._session is None:
                    # No usable daemon here: keep the slower one-shot engine.
                    self._batch = False
                    return None
                if str(exc) == "size_limit":
                    return Evidence("ClamAV", "incomplete", "engine_size_limit")
                # A sample may have crashed or stalled the engine. Use a new
                # process for the next attempt or file.
                session, self._session = self._session, None
                session.close()
        else:
            return Evidence("ClamAV", "incomplete", "engine_error", "session")
        after = database_status(self.database)
        self.last_database_status = after
        if kind == "found":
            return self.finding([name])
        if kind == "clean":
            reason = negative_scan_status(self._session_db, after)
            return Evidence("ClamAV", "incomplete", reason) if reason else Evidence("ClamAV", "no_detections", "engine_no_match")
        return Evidence("ClamAV", "incomplete", "engine_unverified")

    def scan(self, path: Path, stop=None):
        cancelled(stop)
        if self._batch:
            evidence = self._batch_scan(path, stop)
            if evidence is not None:
                return evidence
        before_db=database_status(self.database)
        self.last_database_status=before_db
        command = [str(self.executable), "--infected", "--alert-exceeds-max=yes",
                   "--alert-encrypted=yes", str(path)]
        env = child_environment()
        cwd = str(self.executable.parent)
        if os.name == "nt":
            try:
                command,cwd=worker_command("clam",Path(__file__).with_name("clam_worker.py"),
                                           [str(self.executable),str(path),str(self.database)])
            except OSError:
                return Evidence("ClamAV","incomplete","engine_error","worker_missing")
        elif self.database is not None:
            command.insert(-1,"--database="+str(self.database))
        env["LC_ALL"] = "C"
        env["LANG"] = "C"
        # Capture bounded output in an unnamed temporary file, not the sample.
        try:
            with tempfile.TemporaryFile() as output:
                with subprocess.Popen(command, shell=False, stdin=subprocess.DEVNULL,
                                      stdout=output, stderr=output, env=env,
                                      cwd=cwd, start_new_session=os.name!="nt",
                                      creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)) as proc:
                    start = time.monotonic()
                    try:
                        while proc.poll() is None:
                            cancelled(stop)
                            if time.monotonic() - start > self.timeout or os.fstat(output.fileno()).st_size > 1024 * 1024:
                                self._terminate(proc)
                                proc.wait()
                                return Evidence("ClamAV", "incomplete", "engine_limit")
                            time.sleep(.05)
                    except StopScan:
                        self._terminate(proc)
                        proc.wait()
                        raise
                    code = proc.returncode
                output.seek(0)
                data = output.read(1024 * 1024 + 1)
            if len(data) > 1024 * 1024:
                return Evidence("ClamAV", "incomplete", "engine_limit")
            cancelled(stop)
            evidence=self.interpret(code, data.decode("utf-8", errors="replace"))
            after_db=database_status(self.database)
            self.last_database_status=after_db
            # A positive observation is still useful with stale signatures.
            # A negative observation without a current/rechecked DB is incomplete.
            if evidence.state=="no_detections":
                reason=negative_scan_status(before_db,after_db)
                if reason:
                    return Evidence("ClamAV","incomplete",reason)
            return evidence
        except OSError as exc:
            return Evidence("ClamAV", "incomplete", "engine_error", type(exc).__name__)

    @staticmethod
    def _terminate(proc):
        if os.name=="nt":
            proc.kill()  # worker's Job Object contains descendants
        else:
            try: os.killpg(proc.pid,signal.SIGKILL)
            except ProcessLookupError: pass

    @staticmethod
    def finding(findings):
        detail = "; ".join(findings)[:300]
        # Password-protected or oversized content was not examined. That is a
        # coverage gap, not a suspicious file.
        if findings and all("Encrypted" in name for name in findings):
            return Evidence("ClamAV", "incomplete", "engine_encrypted", detail)
        if findings and all("Limits.Exceeded" in name for name in findings):
            return Evidence("ClamAV", "incomplete", "engine_size_limit", detail)
        if findings and not any("Encrypted" in name or "Limits.Exceeded" in name
                               or "Heuristics" in name or "PUA." in name for name in findings):
            # Any EICAR result is a test, not real malware.
            if all("eicar" in name.lower() for name in findings):
                return Evidence("ClamAV", "test", "eicar", detail)
            # Keep false-positive caveat in UI/docs.
            return Evidence("ClamAV", "detected", "engine_match", detail)
        return Evidence("ClamAV", "review", "engine_alert", detail)

    @staticmethod
    def interpret(code, output):
        # Exits alone are not sufficient: encrypted/oversized archives and
        # skipped files must never be treated as clean, nor as confirmed malware.
        if code == 1:
            findings = [line.rsplit(": ", 1)[-1][:-6].strip()
                        for line in output.splitlines() if line.endswith(" FOUND")]
            return ClamAV.finding(findings)
        if code == 0:
            # Require one unambiguous summary and an engine reporting nonzero signatures.
            # Restrict numeric fields to bounded ASCII digits; duplicate fields fail closed.
            def values(label):
                return re.findall(r"(?m)^"+label+r":[ \t]*([0-9]{1,10})[ \t\r]*$",output)
            scanned,infected,known=values("Scanned files"),values("Infected files"),values("Known viruses")
            errors=values("Total errors")
            if (scanned==["1"] and infected==["0"] and len(known)==1 and int(known[0])>0
                    and errors in ([],["0"])
                    and not re.search(r"(?im)\b(?:warning|error|skipped|not scanned)\b", output)):
                return Evidence("ClamAV", "no_detections", "engine_no_match")
            return Evidence("ClamAV", "incomplete", "engine_unverified")
        return Evidence("ClamAV", "incomplete", "engine_error", f"exit {code}")


def checked_evidence(engine, action):
    """Isolate a failed optional layer. Never turn its error into no-match."""
    try:
        evidence=action()
        if (not isinstance(evidence,Evidence) or evidence.engine!=engine or evidence.state not in STATES
                or not isinstance(evidence.code,str) or not 1<=len(evidence.code)<=100
                or not isinstance(evidence.detail,str) or len(evidence.detail)>4096):
            return Evidence(engine,"incomplete","layer_invalid_reply")
        return evidence
    except (StopScan,SkipFile,MemoryError):
        raise
    except Exception as exc:
        # Exception messages may contain sample content/paths; retain type only.
        return Evidence(engine,"incomplete","layer_error",type(exc).__name__[:100])


def experimental_analysis(model,counts,size):
    try:
        value=model.evaluate(counts,size)
        if not isinstance(value,Analysis):
            raise ValueError("invalid_analysis")
        return value
    except (StopScan,SkipFile,MemoryError):
        raise
    except Exception:
        # AI is experimental; failure does not alter aggregate security evidence.
        return Analysis("unavailable","incomplete","unknown",code="analysis_error")


def scan_file(path, hashes=None, clam=None, stop=None, max_bytes=MAX_BYTES, ai_model=None, yara=None, signed_feed=None):
    raw = os.fspath(path)
    result = Result(raw, "incomplete")
    try:
        cancelled(stop)
        p = normal_path(path)
        result.path = str(p)
        histogram = Counter() if ai_model is not None else None
        prefix=bytearray()
        sample=bytearray() if yara is not None else None
        digest, size, before = read_digest(p, max_bytes, stop, histogram, prefix, sample)
        result.sha256, result.size = digest, size
        result.evidence.append(hash_evidence(digest, hashes or {}))
        if signed_feed is not None:
            result.evidence.append(checked_evidence("Paker signed DB",lambda:signed_feed.evidence(digest)))
            require_unchanged(p,before)
        try:
            signals=inspect_name_header(p.name,bytes(prefix))
            for code,detail in signals:
                result.evidence.append(Evidence("Paker File","review",code,detail))
        except (StopScan,SkipFile,MemoryError):
            raise
        except Exception as exc:
            result.evidence.append(Evidence("Paker File","incomplete","layer_error",type(exc).__name__[:100]))
        if yara is not None:
            cancelled(stop)
            if size>MAX_YARA_BYTES or len(sample)!=size:
                result.evidence.append(Evidence("YARA","incomplete","yara_size_limit"))
            else:
                result.evidence.append(checked_evidence("YARA",lambda:yara.scan(bytes(sample),stop)))
            require_unchanged(p,before)
        if ai_model is not None:
            counts = [histogram[i] for i in range(256)] if size <= AI_LIMIT else None
            result.ai_analysis = experimental_analysis(ai_model,counts,size)
            require_unchanged(p,before)
        if clam:
            cancelled(stop)
            # Check the snapshot before launching the path-based engine as well as after.
            require_unchanged(p,before)
            result.evidence.append(checked_evidence("ClamAV",lambda:clam.scan(p,stop)))
            require_unchanged(p,before)
        else:
            result.evidence.append(Evidence("ClamAV", "unknown", "engine_disabled"))
        cancelled(stop)
        # Also required for hash-only scans and when optional layers fail.
        require_unchanged(p,before)
        result.state = aggregate(result.evidence)
    except StopScan:
        result.state = "cancelled"
        result.evidence.append(Evidence("Paker", "cancelled", "cancelled"))
    except SkipFile as exc:
        # Changed file invalidates all earlier observations on this path.
        code = str(exc)
        result.state = "incomplete" if code == "changed" else "skipped"
        result.sha256 = None
        result.size = None
        result.ai_analysis = None
        result.evidence = [Evidence("Paker", result.state, code)]
    except OSError as exc:
        result.state = "incomplete"
        result.sha256 = None
        result.size = None
        result.ai_analysis = None
        result.evidence = [Evidence("Paker", "incomplete", "read_error", type(exc).__name__)]
    return result


def directory_state(p):
    check_parents(p)
    probe=p.lstat()
    if offline(probe):
        raise SkipFile("offline_placeholder")
    if is_link(probe) or not stat.S_ISDIR(probe.st_mode):
        raise SkipFile("linked_path")
    info=path_stat(p)
    if offline(info) or is_link(info) or not stat.S_ISDIR(info.st_mode):
        raise SkipFile("linked_path")
    return info


def require_same_directory(p,initial):
    try:
        if unchanged(initial,directory_state(p)):
            return
    except (OSError,SkipFile):
        pass
    raise SkipFile("directory_changed")


def candidates(paths: Iterable[Path], stop=None, depth=0, budget=None) -> Iterator[Path | Result]:
    """Bounded traversal. Count every visited node, including empty directories."""
    if budget is None:
        budget=WalkBudget(MAX_VISITS)
    for raw in paths:
        cancelled(stop)
        budget.visit()
        try:
            p = normal_path(raw)
            check_parents(p)
            s = p.lstat()
            if offline(s):
                raise SkipFile("offline_placeholder")
            if is_link(s):
                raise SkipFile("linked_path")
            if stat.S_ISDIR(s.st_mode):
                if depth >= 64:
                    yield Result(str(p), "incomplete", evidence=[Evidence("Paker", "incomplete", "depth_limit")])
                    continue
                initial=directory_state(p)
                # Recheck before each child and after traversal. Directory edits/replacement
                # invalidate coverage, but not already recorded independent file evidence.
                with os.scandir(p) as entries:
                    for entry in entries:
                        cancelled(stop)
                        require_same_directory(p,initial)
                        yield from candidates([Path(entry.path)], stop, depth+1,budget)
                require_same_directory(p,initial)
            else:
                yield p
        except SkipFile as exc:
            reason=str(exc)
            state="incomplete" if reason=="directory_changed" else "skipped"
            yield Result(str(raw),state,evidence=[Evidence("Paker",state,reason)])
        except (OSError,RecursionError) as exc:
            yield Result(str(raw), "incomplete", evidence=[Evidence("Paker", "incomplete", "read_error", type(exc).__name__)])


def scan_paths(paths, hashes=None, clam=None, stop=None, max_files=MAX_FILES, max_bytes=MAX_BYTES, ai_model=None, yara=None, signed_feed=None, *, max_visits=MAX_VISITS):
    with clam.batch() if isinstance(clam, ClamAV) else nullcontext():
        yield from _scan_paths(paths, hashes, clam, stop, max_files, max_bytes, ai_model, yara, signed_feed, max_visits)


def _scan_paths(paths, hashes, clam, stop, max_files, max_bytes, ai_model, yara, signed_feed, max_visits):
    count = 0
    try:
        # Explicit close unwinds scandir handles when a limit or cancellation stops a walk.
        with closing(candidates(paths,stop,budget=WalkBudget(max_visits))) as targets:
            for target in targets:
                cancelled(stop)
                if count >= max_files:
                    yield Result("", "incomplete", evidence=[Evidence("Paker", "incomplete", "file_limit")])
                    return
                count += 1
                result=target if isinstance(target, Result) else scan_file(target, hashes, clam, stop, max_bytes, ai_model, yara, signed_feed)
                yield result
                if result.state=="cancelled":
                    return
        cancelled(stop)
        if count==0:
            yield Result("", "incomplete", evidence=[Evidence("Paker","incomplete","empty_selection")])
    except WalkLimit:
        yield Result("", "incomplete", evidence=[Evidence("Paker", "incomplete", "visit_limit")])
    except StopScan:
        yield Result("", "cancelled", evidence=[Evidence("Paker", "cancelled", "cancelled")])


def summarize(results):
    """Execution summary, not a safety verdict; positive findings may be partial."""
    counts={state:0 for state in STATES}
    limited=hashed=total=0
    cancelled_found=False
    for result in results:
        total+=1
        counts[result.state]=counts.get(result.state,0)+1
        if result.sha256 is not None:
            hashed+=1
        states={result.state,*[e.state for e in result.evidence]}
        if states&{"incomplete","skipped","cancelled"}:
            limited+=1
        if "cancelled" in states:
            cancelled_found=True
    return {"execution_status":"cancelled" if cancelled_found else "incomplete" if limited or not total else "finished",
            "result_count":total,"hashed_files":hashed,"limited_results":limited,
            "state_counts":counts,"safety_verdict":False}


def report(results):
    items=list(results)
    return {"schema": 1, "version": VERSION, "mode": "local-on-demand",
            "summary":summarize(items),"results": [r.json() for r in items]}
