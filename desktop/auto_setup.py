"""Automatic local engine provisioning; network access requires explicit consent."""
from __future__ import annotations

from dataclasses import dataclass
from shared.clam_database import database_status
from shared.clam_update import update_database, UpdateResult
from shared.clam_worker import managed_database
from shared.managed_engine import prepare
from shared.scanner import ClamAV


@dataclass
class SetupOptions:
    network: bool | None = None
    managed_clam: bool = True
    clam_refresh: bool = True
    cert: bool = True
    yara: bool = True
    ai: bool = True

    @classmethod
    def from_preferences(cls, data):
        values = data.get("auto_protection_v1", {})
        result = cls()
        if isinstance(values, dict):
            for key, value in values.items():
                if key in vars(result) and type(value) is bool:
                    setattr(result, key, value)
        return result

    def as_preferences(self):
        return vars(self).copy()


def provision_clam(network, refresh, stop, ready=None):
    """Attach a verified local engine, updating its managed DB only when allowed."""
    try:
        executable = prepare(network and refresh, stop)
        if executable is None:
            return None, UpdateResult("off")
        if stop.is_set():
            return None, UpdateResult("cancelled")
        database = managed_database(create=True)
        if update_database(executable, stop, probe=True, timeout=30).state != "probe_ok":
            return None, UpdateResult("engine_setup_failed")
        if ready is not None and database_status(database).state == "recent_header":
            ready(ClamAV(executable, database=database))
        result = update_database(executable, stop) if network and refresh else UpdateResult("off")
        if stop.is_set():
            return None, UpdateResult("cancelled")
        engine = ClamAV(executable, database=database)
        return engine, result
    except InterruptedError:
        return None, UpdateResult("cancelled")
    except Exception:
        # Fixed token only: never disclose local paths or download redirect tokens.
        return None, UpdateResult("engine_setup_failed")
