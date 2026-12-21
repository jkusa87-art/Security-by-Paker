# Podpisane bazy zagrożeń / Signed threat database — 0.11 alpha

Eksperyment offline z pojedynczym, świadomie wybranym wydawcą skrótów.
Brak wbudowanego klucza zaufania i rzeczywistych wskaźników złośliwego
oprogramowania. Nie używać jako zastępstwa ochrony systemowej.

## Import
- Zainstaluj opcjonalne wymagania: `python -m pip install -r requirements-indicators.txt`.
- W aplikacji: Importuj podpisaną bazę / Import signed database.
- Przy pierwszym imporcie wybierz surowy 32-bajtowy klucz publiczny
  Ed25519 i podaj jego SHA-256 oraz minimalną sekwencję uzyskane z
  **niezależnie uwierzytelnionego źródła**. Sam podpis nie dowodzi
  wiarygodności wydawcy ani jakości jego danych.
- Wybierz manifest JSON, osobny 64-bajtowy podpis oraz dane TSV.
  Format manifestu: [RELEASE_DATA_AND_APK.md](RELEASE_DATA_AND_APK.md).
- Dane: UTF-8 bez BOM, LF/CRLF, jeden małymi literami SHA-256 i jedna
  drukowalna etykieta (1–160 znaków) rozdzielone tabulatorem; puste
  wiersze lub drukowalne komentarze z # w kolumnie pierwszej. Duplikaty
  niedopuszczalne, do 100 000 skrótów, 101 000 wierszy ogółem i 16 MiB. Brak listy wyjątków.
- Aktualizacja wymaga wcześniejszego przypiętego klucza oraz sekwencji
  ściśle większej niż ostatnia. Nie ma rotacji klucza ani przycisku
  resetu. Wygasła baza pozostaje lokalnym punktem odniesienia wersji.

## Storage and scan
Default: LOCALAPPDATA/AI-Security-by-Paker/indicators on Windows;
~/.local/share/AI-Security-by-Paker/indicators otherwise.
The single bounded envelope contains the original manifest, signature,
key, expected pin, floor and payload. The signature is rechecked on
reload. Updates use an exclusive local lock directory, same-directory
temporary file, fsync, no-clobber hard link for first write, and replace
for subsequent writes. The filesystem must support hard links and
replacement. Missing state in an existing store, malformed data, linked
paths, or inaccessible state cause incomplete evidence. No automatic
lock breaking or recovery; a crash may require diagnosing the store.
Do not delete the store to bypass rollback checks.

A scan uses a frozen snapshot, refreshed at the next scan/monitor start.
Validity is checked for each hashed file. If expired, not yet valid or
invalid, report incomplete; matching hash requires review; no match is
unknown, not safe. Existing monitor result history is not recomputed.
CLI for a previously imported store:
```sh
python -m shared --signed-feed-store "/path/to/indicators" "file.txt"
```
An explicitly selected but absent store gives incomplete evidence.
Old `--verify-indicators` mode still reports verification only.

## Boundaries
This is protection against ordinary accidental/stale or wrongly signed
imports relative to a retained trustworthy local state. Not protection
against a process with write access to the store or clock, rollback of
the entire directory, administrator, filesystem races by an attacker,
or all power failures. No trusted external clock, independent secure
monotonic storage, issuer revocation, key rotation, download, production
trust provisioning, Android implementation, or real malware coverage
test. No secrets generated or distributed. Only synthetic benign
indicators and ephemeral test keys are used in automated tests.

Implementation uses the existing cryptography Ed25519 verifier and
Python local filesystem operations (not a custom signing algorithm):
https://cryptography.io/en/stable/hazmat/primitives/asymmetric/ed25519/
https://docs.python.org/3/library/os.html#os.replace

## Update in 0.12
The original manual import remains. A separate explicitly authorized
HTTPS data-only updater for already-pinned stores is described in
[NETWORK_FEEDS.md](NETWORK_FEEDS.md). It never bootstraps trust from a
network key. No production hash issuer or automatic signed hash schedule.
