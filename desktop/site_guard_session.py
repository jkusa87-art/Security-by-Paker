"""Keeps slow scam-site-blocking work away from the window. GPL-3.0-only."""
from __future__ import annotations

import queue
import threading
import time

from shared import site_guard

CHECK_SECONDS = 300


class SiteGuardSession:
    def __init__(self, guard=site_guard):
        self.guard = guard
        self.state = guard.state()
        self.busy = False
        self.answers = True
        self.browsers = []
        self.next_check = 0
        self._results = queue.Queue()

    def refresh(self):
        self.state = self.guard.state()

    def _start(self, work):
        self.busy = True

        def run():
            try:
                result = work()
            except Exception:
                result = "d_fail"
            self._results.put(result)
        # Daemon: an unanswered Windows prompt must not keep a closed app alive.
        threading.Thread(target=run, daemon=True).start()

    def change(self, enabled):
        self._start(lambda: self.guard.switch(enabled))

    def tick(self):
        """(something finished, message key to show once or None)"""
        done, problem = False, None
        try:
            result = self._results.get_nowait()
        except queue.Empty:
            pass
        else:
            self.busy = False
            done = True
            self.refresh()
            if isinstance(result, tuple):
                self.answers, self.browsers = result
            else:
                problem = result
                self.next_check = 0
        now = time.monotonic()
        if not self.busy and now >= self.next_check:
            self.next_check = now + CHECK_SECONDS
            self.refresh()
            if self.state == "on":
                self._start(lambda: (self.guard.reachable(), self.guard.bypassing()))
        return done, problem

    def note(self, tr):
        if self.state == "other":
            return tr("d_other")
        if self.state != "on":
            return ""
        if not self.answers:
            return tr("d_down")
        return "\n".join(tr("d_browser").format(name=name) for name in self.browsers)
