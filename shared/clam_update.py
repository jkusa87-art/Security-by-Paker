"""Opt-in updater for the separately installed trusted Windows FreshClam.

No files, messages, hashes or URLs submitted. FreshClam downloads its public
data and tests it; Paker separately checks local metadata, not signatures.
"""
from __future__ import annotations
from dataclasses import dataclass
import os
from pathlib import Path
import subprocess
import tempfile
import time
from .clam_database import database_status
from .clam_worker import (managed_database, MANUAL_INTERVAL, FAILURE_INTERVAL, RETRY_INTERVAL,
                          COOLDOWN_EXIT, CACHE_INVALID_EXIT, WORKER_ERROR_EXIT,
                          FRESHCLAM_PHASES, FRESHCLAM_REASONS, freshclam_error_reason)
from .worker_launch import worker_command, child_environment

AUTO_INTERVAL = 6 * 3600
TIMEOUT = 1800  # the first download is large; slow links need more than 10 minutes
OUTPUT_LIMIT = 1024 * 1024

def retry_delay(state):
    """Seconds before this session may start another update after `state`."""
    if state=="off":
        return 0
    if state in ("cancelled","cooldown"):
        # The worker keeps its own durable pause and refuses without network access.
        return RETRY_INTERVAL
    if state in ("updated","current","connection_failed","timeout","engine_setup_failed"):
        return MANUAL_INTERVAL
    return FAILURE_INTERVAL


@dataclass(frozen=True)
class UpdateResult:
    state: str
    database: Path | None = None
    exit_code: int | None = None
    diagnostic: str | None = None


def worker_diagnostic(output):
    # Accept only the final fixed-token diagnostic emitted by our wrapper.
    # Never carry raw FreshClam output, paths or filenames into the GUI.
    for line in reversed(output.splitlines()):
        if not line.startswith(b"PAKER_FRESHCLAM_DIAG:"):
            continue
        try:
            _, phase, reason = line.decode("ascii").split(":")
        except (UnicodeError, ValueError):
            return None
        if phase in FRESHCLAM_PHASES and reason in FRESHCLAM_REASONS:
            return phase + ":" + reason
        return None
    return None

def result_for(code, output, previous, database):
    if code==COOLDOWN_EXIT:
        return UpdateResult("cooldown",exit_code=code)
    if code==CACHE_INVALID_EXIT:
        return UpdateResult("cache_invalid",exit_code=code,diagnostic=worker_diagnostic(output))
    if code==WORKER_ERROR_EXIT:
        return UpdateResult("worker_failed",exit_code=code,diagnostic=worker_diagnostic(output))
    if code != 0:
        # Official FreshClam 1.5.x FC_EFORBIDDEN/FC_ERETRYLATER.
        # Recognize descriptive diagnostics from other versions too.
        if code in (17,18) or any(marker in output.lower() for marker in
            (b"403",b"429",b"503",b"1020",b"cool-down",b"cooldown",b"rate limit")):
            state="limited"
        else:
            state={5:"connection_failed",7:"validation_failed",8:"validation_failed",
                   9:"config_failed"}.get(code,"failed")
        return UpdateResult(state,exit_code=code)
    current=database_status(database)
    if current.state!="recent_header":
        return UpdateResult("incomplete")
    if previous and previous.daily and current.daily.version<previous.daily.version:
        return UpdateResult("incomplete")
    if previous and previous.state=="recent_header" and previous.identity and previous.identity==current.identity:
        return UpdateResult("current",database)
    return UpdateResult("updated",database)

def update_database(clamscan, stop=None, *, probe=False, timeout=TIMEOUT):
    if os.name!="nt":
        return UpdateResult("unsupported")
    try:
        if stop is not None and stop.is_set():
            return UpdateResult("cancelled")
        previous=None
        if not probe:
            try: previous=database_status(managed_database())
            except FileNotFoundError: pass
            except (ValueError,OSError) as exc:
                return UpdateResult("cache_invalid",diagnostic="precheck:"+freshclam_error_reason(exc))
        command,cwd=worker_command("clam",Path(__file__).with_name("clam_worker.py"),
                                   ["freshclam","probe" if probe else "update",str(clamscan)])
        with tempfile.TemporaryFile() as output:
            with subprocess.Popen(command,cwd=cwd,env=child_environment(),shell=False,
                                  stdin=subprocess.DEVNULL,stdout=output,stderr=output,
                                  creationflags=subprocess.CREATE_NO_WINDOW) as proc:
                start=time.monotonic()
                while proc.poll() is None:
                    cancelled=stop is not None and stop.is_set()
                    too_long=time.monotonic()-start>timeout
                    too_much=os.fstat(output.fileno()).st_size>OUTPUT_LIMIT
                    if cancelled or too_long or too_much:
                        proc.kill() # Windows job also terminates FreshClam
                        proc.wait()
                        return UpdateResult("cancelled" if cancelled else "output_limit" if too_much else "timeout")
                    time.sleep(.1)
                code=proc.returncode
            output.seek(0)
            data=output.read(OUTPUT_LIMIT+1)
        if stop is not None and stop.is_set():
            return UpdateResult("cancelled")
        if len(data)>OUTPUT_LIMIT:
            return UpdateResult("output_limit")
        if probe:
            return UpdateResult("probe_ok" if code==0 and b"clamav" in data.lower() else "failed",exit_code=code if code else None)
        if code!=0:
            return result_for(code,data,previous,None)
        return result_for(code,data,previous,managed_database())
    except (OSError,ValueError,KeyError):
        return UpdateResult("failed")
