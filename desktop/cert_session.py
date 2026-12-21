"""Session-only opt-in refresh. UI thread owns state; worker only downloads.
GPL-3.0-only.
"""
from __future__ import annotations
import queue
import threading
import time
from shared.cert_feed import fetch_cert,FRESH_SECONDS


class CertSession:
    def __init__(self):
        self.enabled=False
        self.snapshot=None
        self.failed=False
        self.next_due=0
        self._generation=0
        self._stop=None
        self._thread=None
        self._results=queue.Queue()

    @property
    def busy(self):
        return self._thread is not None and self._thread.is_alive()

    def enable(self):
        if self.enabled:
            return
        self._generation+=1
        self.enabled=True
        self.next_due=0
        self.failed=False
        self.tick()

    def disable(self):
        self.enabled=False
        self.snapshot=None
        self.failed=False
        self._generation+=1
        if self._stop is not None:
            self._stop.set()

    def tick(self):
        while True:
            try:gen,snapshot=self._results.get_nowait()
            except queue.Empty:break
            if gen==self._generation and self.enabled:
                self.failed=snapshot is None
                if snapshot is not None:
                    self.snapshot=snapshot  # replace; never union removed entries
        now=time.monotonic()
        if not self.enabled or self.busy or now<self.next_due:
            return
        self.next_due=now+FRESH_SECONDS
        stop=threading.Event()
        self._stop=stop
        gen=self._generation
        def worker():
            try:snapshot=fetch_cert(stop=stop)
            except Exception:snapshot=None
            self._results.put((gen,snapshot))
        # Non-daemon: on ordinary window close, stop and wait for download
        # cancellation; never leave an orphaned refresh worker at exit.
        self._thread=threading.Thread(target=worker,daemon=False)
        self._thread.start()

    def status(self):
        if not self.enabled:
            return "off"
        if self.snapshot is not None:
            return self.snapshot.status()
        return "loading" if self.busy else "unavailable"
