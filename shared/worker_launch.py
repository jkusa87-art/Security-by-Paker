"""Fixed child entry points for source and Windows preview bundles."""
from __future__ import annotations
import os
import sys
from pathlib import Path

def frozen():
    return bool(getattr(sys, "frozen", False))

def child_environment():
    env = os.environ.copy()
    if frozen():
        # A separate bootloader application must start with its own bundle state.
        env["PYINSTALLER_RESET_ENVIRONMENT"]="1"
    return env

def worker_command(kind, script, args):
    if kind not in {"feed", "yara", "clam"}:
        raise ValueError("unknown_worker")
    if not frozen():
        return [sys.executable, "-I", str(script), *args], str(Path(script).parent)
    worker=Path(sys.executable).resolve().parent/"worker"/"PakerSecurityWorker.exe"
    if not worker.is_file():
        raise OSError("worker_missing")
    return [str(worker),kind,*args],str(worker.parent)

def vault_command(language):
    if frozen():
        return [sys.executable,"--vault",language],str(Path(sys.executable).resolve().parent)
    return [sys.executable,"-m","desktop.vault_app",language],str(Path(__file__).resolve().parents[1])
