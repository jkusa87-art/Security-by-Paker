"""Read-only field test of the existing Paker-owned ClamAV database.
GPL-3.0-only. No network, updater, private file scan, or cooldown reset.
Uses the previously downloaded pinned portable ClamAV ZIP in a fresh directory.
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
sys.dont_write_bytecode=True
from shared.clam_worker import managed_database, attempt_state, ATTEMPT_NAME
from shared.clam_database import database_status
from shared.scanner import ClamAV

CLAM_DIGEST="90169f5e551010bfbd0208b50d9b2fa8988ef396cccbd46b0cc8cae03e22a4a4"
PILOT=re.compile(r"Paker-Pilot-[0-9a-f]{32}",re.I)


def say(message):
    print(message,flush=True)


def plain(p, directory=False):
    try:
        info=p.lstat()
        return (stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode)) and not (getattr(info,"st_file_attributes",0)&0x400)
    except OSError:
        return False


def verified_engine(local,work):
    candidates=[]
    for folder in local.iterdir():
        if PILOT.fullmatch(folder.name) and plain(folder,True):
            archive=folder/"ClamAV.zip"
            if plain(archive) and 0<archive.stat().st_size<=300*1024*1024:
                candidates.append(archive)
    for archive in sorted(candidates,key=lambda p:p.stat().st_mtime,reverse=True)[:20]:
        with archive.open("rb") as f:
            if hashlib.file_digest(f,"sha256").hexdigest()!=CLAM_DIGEST:
                continue
        # Verify the exact private copy that is extracted.
        copy=work/"engine.zip"
        h=hashlib.sha256()
        with archive.open("rb") as source,copy.open("xb") as output:
            while block:=source.read(1024*1024):
                h.update(block);output.write(block)
        if h.hexdigest()!=CLAM_DIGEST:
            raise ValueError("engine_archive_changed")
        with zipfile.ZipFile(copy) as z:
            z.extractall(work/"engine")
        engines=list((work/"engine").rglob("clamscan.exe"))
        if len(engines)!=1 or not plain(engines[0]):
            raise ValueError("engine_archive_layout")
        return engines[0]
    raise ValueError("verified_engine_archive_missing")


def main():
    if os.name!="nt" or not os.environ.get("LOCALAPPDATA"):
        raise SystemExit("Test wymaga Windows i LOCALAPPDATA")
    local=Path(os.environ["LOCALAPPDATA"])
    say("=== PAKER: SPRAWDZENIE POBRANYCH BAZ, BEZ SIECI ===")
    try:
        cache=managed_database()
        say("[OK] Katalog bazy i dozwolone pliki podpisow sprawdzone.")
        status=database_status(cache)
        say("Stan naglowka bazy: "+status.state)
        if status.daily:
            say("Wersja daily: "+str(status.daily.version))
        state=attempt_state(cache.parent/ATTEMPT_NAME)
        say("[OK] Stan ograniczenia ponawiania zachowany: "+("zapisany" if state else "brak zapisu"))
        if status.state!="recent_header":
            say("[NIEPOTWIERDZONY] Brak aktualnego naglowka; nie ponawiam pobierania.")
            return 2
        with tempfile.TemporaryDirectory(prefix="Paker-Db-Recheck-",dir=local) as folder:
            work=Path(folder)
            say("Weryfikacja posiadanej paczki ClamAV i rozpakowanie lokalne...")
            engine=verified_engine(local,work)
            sample=work/"harmless.txt"
            sample.write_text("Paker: zwykly dokument do testu kontrolnego",encoding="utf-8")
            say("Uruchamianie ClamAV z juz pobranymi bazami; tylko plik testowy...")
            result=ClamAV(engine,timeout=120,database=cache).scan(sample)
            say("Wynik: "+result.state+" / "+result.code)
            if result.state!="no_detections":
                say("[NIEPOTWIERDZONY] Nie uzyskano oczekiwanego wyniku pliku kontrolnego.")
                return 2
        say("[OK] ClamAV zaladowal baze i zeskanowal nieszkodliwy plik.")
        say("Brak wykrycia nie stanowi gwarancji bezpieczenstwa.")
        say("Tryb tylko lokalny; nie pobierano ponownie baz i nie zmieniono stanu aktualizatora.")
        say("Python: "+sys.version.split()[0])
        say("YARA dostepna w interpreterze: "+("TAK" if importlib.util.find_spec("yara") else "NIE"))
        say("Cryptography dostepna w interpreterze: "+("TAK" if importlib.util.find_spec("cryptography") else "NIE"))
        return 0
    except (OSError,ValueError,KeyError) as exc:
        # Do not publish exception paths; fixed error identifiers only.
        safe={"engine_archive_changed","engine_archive_layout","verified_engine_archive_missing",
              "unexpected_database_entry","linked_database_entry","invalid_detached_signature_size",
              "invalid_attempt_state","changed_attempt_state","invalid_local_path","reparse_path",
              "invalid_path_type","non_fixed_drive"}
        reason=str(exc) if isinstance(exc,ValueError) and str(exc) in safe else type(exc).__name__
        say("[NIEPOTWIERDZONY] "+reason)
        return 2


if __name__=="__main__":
    raise SystemExit(main())
