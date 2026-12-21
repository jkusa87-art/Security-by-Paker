# Android — wbudowane historyczne wskaźniki SHA-256

Kandydat versionCode 23 dodaje dwa stałe skróty z oficjalnego raportu
[Hexed Noodle, NCSC, 26 lipca 2021, tabela Metadata](https://www.ncsc.gov.uk/static-assets/documents/malware-analysis-reports/hexed-noodle/NCSC-MAR-Hexed-Noodle.pdf).
Źródło: © Crown copyright 2021. Contains public sector information licensed under the Open Government Licence v3.0.
[Licencja](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
[Warunki NCSC](https://www.ncsc.gov.uk/section/about-this-website/terms-and-conditions).
Brak powiązania z NCSC ani jego rekomendacji.

- Dwa dokładne skróty SHA-256 znajdują się w HashScanner.java i są dostępne bez sieci po instalacji.
- To **nie jest bieżąca baza zagrożeń**. Nie wdrożono automatycznych aktualizacji skrótów.
- Nie zawiera plików malware ani adresów infrastruktury przestępczej.
- Trafienie daje wynik Do sprawdzenia, nigdy automatyczne usunięcie.
- Brak trafienia nadal oznacza Nieznany. EICAR jest osobno oznaczony jako test.
- Od kandydata versionCode 24 import własnej listy jest trwały w prywatnym katalogu no-backup, nie może przesłonić wbudowanego źródła. Nie jest listą zweryfikowaną przez wydawcę.
- Lista CERT Polska jest odrębnym, aktualizowanym źródłem domen i nie jest bazą plików.
- Rozbudowa bazy wymaga zweryfikowanego prawa do dystrybucji, osobno autoryzowanego
  źródła, podpisanego manifestu, weryfikacji integralności, ograniczeń rozmiaru,
  kontroli wieku i wycofywania wskaźników. Nie oznaczać tej funkcji jako gotowej.

## Lokalna lista ręczna (versionCode 24)

- Ręczny import TSV zastępuje poprzednią listę dopiero po weryfikacji formatu i atomowym zapisie. Pusty import jest odrzucany; osobny przycisk usuwa listę po potwierdzeniu.
- Zapisywany jest wyłącznie kanoniczny TSV (skróty, etykiety, bez ścieżki źródła i komentarzy), w kontenerze z nagłówkiem, rozmiarem i SHA-256. Weryfikacja integralności przy każdym wczytaniu wykrywa przypadkowe uszkodzenie, nie zapewnia autentyczności przeciw procesowi mogącemu zapisać ten katalog.
- Limit 16 MiB, 100 000 unikatowych wpisów, 101 000 wierszy i 1 024 jednostki UTF-16 na wiersz; brak znaków sterujących i formatujących w etykietach. Import odbywa się w tle; skaner czeka na wczytanie listy.
- Dane są zapisywane z fsync i atomową zamianą w katalogu aplikacji bez mechanizmu nieatomowego zapisu awaryjnego; awaria zasilania lub uszkodzenie całego katalogu nie są objęte gwarancją. Anulowanie przed punktem zatwierdzenia nie nadpisuje listy. Po zatwierdzeniu operacja jest traktowana jako udana.
- Uszkodzony stan nie jest aktywowany, interfejs wyświetla problem. Dotychczasowe ustawienia CERT i AI Lab pozostają odrębne. Nie zapisujemy wyników skanowania.
- W versionCode 24 nie ma automatycznie pobieranej, podpisanej bazy dynamicznej. Lista ręczna nie może udawać aktualnej komercyjnej ochrony.

## Zbiór badawczy ESET (versionCode 24)

Dodatkowe 49 skrótów z pięciu katalogów (AridSpy, GREF/BadBazaar, Kamran,
GravityRAT, NGate) w [repozytorium badawczym ESET](https://github.com/eset/malware-ioc).
Zachowano oryginalne pliki, licencję BSD-2-Clause oraz identyfikatory Git blob
w `third_party/eset-ioc/sources.json`. Pełna licencja jest również wbudowana
w aplikację. Dane to wskaźniki badań dotyczących Androida, a nie gwarancja,
że każdy wariant APK będzie wykryty. Razem z NCSC: 51 unikatowych skrótów
dostępnych offline; każdy trafiony plik otrzymuje tylko status do sprawdzenia.

Po ręcznym przeglądzie nowego źródłowego zestawu i przypięciu nowego blobu
`python dev/export_android_indicators.py` odtwarza kod, a `--check` wykrywa
zmianę danych bez przeglądu albo niespójny kod. Nie pobiera próbek, nie
pobiera danych na telefon i nie podszywa się pod aktualizowaną bazę ESET.


## PHF1 — podpisana baza Android (versionCode 25)

Oddzielna koperta danych: big-endian magic PHF1 (4 bajty), sequence (8),
issued UTC seconds (8), expires UTC seconds (8), rozmiar TSV (4), TSV UTF-8
(do 4 MiB), długość podpisu (2), podpis DER ECDSA P-256/SHA-256 (do 80).
Podpis obejmuje cały nagłówek i TSV, a nie sam skrót. Klucz publiczny SPKI
przypięty w SignedFeedPolicy; minimum sequence jest niezależnie przypięte.
SHA256withECDSA jest obsługiwany także poniżej Android API 33. To inny format
niż desktopowy Ed25519; nie używa klucza APK. Brak wykonywalnych danych.
Przed parsowaniem TSV sprawdzany jest podpis. Wymagana ważność <= 14 dni.
Równa wersja z identycznymi polami i mapą jest bezoperacyjnym sukcesem;
równa wersja z inną zawartością lub niższa wersja jest odrzucana. Wygasła
koperta jest nadal weryfikowana w celu zachowania dolnej granicy wersji.
Podpis i ważność sprawdzane przy wczytaniu, a ważność przed każdym skanem.
Migawka wybrana na początku skanu nie zmienia się w trakcie.
Wbudowana baza, podpisana i ręczna (w tej kolejności) dają wynik do
sprawdzenia; brak trafienia pozostaje nieznany. Nie jest to pełny antywirus.

Aktualizacja: jawna odrębna zgoda, publiczny HTTPS GET ze stałego adresu,
bez redirectów, proxy aplikacyjnego, danych użytkownika i telemetrii.
Limit transferu, limit 30 s plus operacyjny timeout odczytu/połączenia,
brak ponowienia przed upływem 6 godzin (zwykle 24 godziny). Bez pracy w tle.
Atomowy zapis z fsync; błędy pozostawiają poprzednią kopertę. Uszkodzenie
koperty wstrzymuje aktualizację zamiast resetować licznik. Wyłączenie
zatrzymuje użycie bazy, zachowuje publiczną kopertę wyłącznie jako floor.
Nie chroni przed usunięciem danych aplikacji, modyfikacją przez uprzywilejowany
proces, cofnięciem systemowego zegara, kompromitacją klucza albo awarią
całego urządzenia. Rotacja kluczy wymaga niezależnie sprawdzonej wersji
aplikacji i planu migracji stanu; nie przyjmujemy klucza z pobieranej koperty.

**Stan produkcyjny: zablokowany.** Pusty publiczny SPKI w SignedFeedPolicy
uniemożliwia zarówno pobieranie, jak i aktywację. Testy używają wyłącznie
krótkotrwałych kluczy syntetycznych. Nie wstawiać klucza testowego do APK.
Przed aktywacją: osobny klucz P-256 w zatwierdzonym magazynie podpisywania,
potwierdzony niezależnie odcisk SHA-256 SPKI i początkowa sekwencja; przegląd
licencji i aktualności każdego źródła; odizolowany podpis zatwierdzonego
TSV; podpisany artefakt z kontrolą wersji i daty opublikowany pod stałym
adresem; audyt oraz test rzeczywistej aktualizacji na urządzeniu.

Offline publisher `dev/sign_android_feed.py` przyjmuje wyłącznie sprawdzony
kanoniczny TSV i już istniejący zaszyfrowany klucz PKCS#8 P-256, weryfikuje
oczekiwany odcisk SPKI i tworzy nową kopertę. Nie generuje kluczy, nie
pobiera danych ani nie publikuje. Wpisywanie hasła przez getpass, nigdy w
argumentach. Nie przechowywać prywatnego klucza w repozytorium lub artefakcie.

### Kontrola publikacji offline

Przed podpisaniem wymagane jest podanie niezależnie zatwierdzonego
`--reviewed-tsv-sha256` (dokładne bajty, bez automatycznego pobrania).
Pierwsze wydanie wymaga jawnego `--initial --sequence 1`. Każde następne
wymaga `--previous-feed` (ostatnia publicznie wydana koperta) i
`--previous-feed-sha256` z niezależnego rejestru wydań, poprawnego podpisu
tej koperty tym samym kluczem, numeru dokładnie +1 i niecofniętego czasu
wydania. Wygasła koperta nadal zachowuje dolną granicę sekwencji.
Przed zapisem nowa koperta jest ponownie weryfikowana wraz z zatwierdzonym
skrótem TSV. Istniejący plik wyjściowy nie jest nadpisywany.

Te kontrole nie zastępują chronionego, niezależnego rejestru ostatniej
publikacji: operator musi potwierdzić, że wskazany poprzednik jest
rzeczywiście ostatnim publicznym wydaniem. Nie używać trybu initial w
celu resetowania sekwencji ani powtórnego wydania. Nie ma jeszcze
produkcyjnego klucza ani automatycznego publikowania.

### Jednorazowe przygotowanie klucza wydawcy (offline)

Narzędzie `dev/provision_android_feed_key.py` można uruchomić **tylko na
zaufanym komputerze właściciela, w trybie offline i poza CI**, z zainstalowaną
biblioteką cryptography. Uruchom polecenie z katalogu głównego repozytorium. Wskaż nowy, nieistniejący katalog w istniejącym,
zaszyfrowanym i ograniczonym do właściciela magazynie poza repozytorium:

```powershell
py -3.12 -m dev.provision_android_feed_key --output-dir "X:\Bezpieczny-magazyn\Paker-PHF1"
```

Własnoręcznie potwierdź jednorazowe utworzenie i wpisz silne hasło
(nie w argumentach, nie w czacie). Narzędzie zapisuje zaszyfrowany PKCS#8 P-256,
sprawdza możliwość odszyfrowania oraz tworzy publiczny DER i JSON z odciskiem.
Nie nadpisuje istniejącego katalogu, nie pobiera ani nie wysyła danych.
Uprawnienia katalogu na Windows zależą od zabezpieczenia wybranego rodzica.
Zabezpiecz kopię odzyskiwania klucza i hasła osobno. Jeśli zapis przerwie się,
nie używaj niekompletnego zestawu; sprawdź stan na komputerze właściciela.

Do niezależnego przeglądu przekazuj **wyłącznie `feed-public.json`** i potwierdzony
osobnym kanałem odcisk SPKI SHA-256. Prywatny PEM oraz hasło nigdy nie trafiają
do repozytorium, logów, artefaktów CI ani asystenta. Nie używać klucza z testów.
Prawdziwy klucz produkcyjny nie został jeszcze utworzony ani wpisany do APK.
