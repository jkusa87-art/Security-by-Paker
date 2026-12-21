# 0.4.0-alpha — APK Inspect i weryfikacja danych
## Struktura APK
Odczyt centralnego katalogu ZIP poprzedzony limitem 10 000 wpisów i 4 MiB
katalogu; limit pliku 512 MiB. Obsługa zwykłego ZIP, odmowa ZIP64/wielodyskowego,
danych dopisanych poza EOCD i niezgodnych offsetów. Reguły: brak manifestu,
duplikaty, kolizje wielkości liter, niejednoznaczne ścieżki, symlinki, szyfrowanie,
nietypowa kompresja/rozmiary. Wyłącznie deklarowane metadane. Nie czyta i nie
wypakowuje zawartości wpisów. Nie gwarantuje prawidłowej struktury wszystkich
lokalnych nagłówków, CRC, manifestu ani DEX. Obecność META-INF/*RSA lub ciągu
APK Sig Block 42 NIE potwierdza podpisu. Wynik zawsze signature_status=unverified.
Oficjalny apksigner verify będzie oddzielną warstwą:
https://developer.android.com/tools/apksigner. Brak SDK/apksigner w tym środowisku.
Stosować tylko na plikach wybranych przez użytkownika; nie poddawać parsera
działaniu niesprawdzonych archiwów w uprzywilejowanym procesie.
## Odłączony podpis listy wskaźników
Opcjonalne wymagania: `pip install -r requirements-indicators.txt`.
CLI:
```
python -m shared --verify-indicators manifest.json --payload indicators.tsv --signature manifest.sig --public-key publisher.raw --key-sha256 TRUSTED_SHA256 --min-sequence N
```
Manifest UTF-8 JSON, maks. 16 KiB, dokładnie format, kind, sequence, issued_utc,
expires_utc, payload_size, payload_sha256; format paker-indicators-v1,
kind sha256-tsv, sekwencja dodatnia, czas UTC YYYY-MM-DDTHH:MM:SSZ, ważność max
30 dni, payload max 16 MiB. Odłączony podpis 64 bajty obejmuje kontekst
`PAKER-INDICATORS-V1\0` i dokładne oryginalne bajty manifestu; klucz 32 bajty.
Czytelnik jawnie wskazuje niezależnie zaufany SHA-256 klucza i min. sekwencję.
Flaga verified_signature_and_payload oznacza autentyczność względem TEGO klucza,
nie skuteczność wydawcy ani prawdziwość danych. Payload nie jest importowany,
uruchamiany ani rozpakowywany. Brak klucza produkcyjnego, zaufanego czasu,
trwałego high-water mark, rotacji/odwołań, podpisu instalatora i automatycznego
aktualizatora. Przed aktywacją dystrybucji potrzeba niezależnego audytu i
ceremonii kluczowej poza repozytorium. Klucze testowe są generowane w pamięci.
## Web demo
Zbuduj JS: `python dev/export_web_scam.py`. Strona ma CSP zabraniające
połączeń skryptów, brak formularza przesyłającego lub analityki; wejście jest
czyszczone po analizie. Przeglądarka / rozszerzenia / system mogą mieć własną
historię, nie wprowadzać prawdziwych danych. Demo to reguły, nie ML.
Polski i angielski, wersja alfa. Publikowany ZIP zawiera kod, nie instalator.

## Uzupełnienie 0.11
Pierwotna powyższa komenda CLI nadal wyłącznie weryfikuje. Nowy ręczny
import z przypięciem klucza i lokalnym high-water mark opisano w
[SIGNED_FEEDS.md](SIGNED_FEEDS.md). Nie ma produkcyjnej dystrybucji.
