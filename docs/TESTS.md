# Rejestr kontroli — 0.2.0-alpha, 20.12.2026
## Faktycznie wykonane lokalnie
- Python 3.12/Linux: 57 testów unittest, wszystkie zaliczone (34 poprzednie + 23 nowe).
  Hashowanie, listy lokalne, testowy hash EICAR, limity, anulowanie,
  symlinki, FIFO, brak pliku, zmiany podczas skanu, hierarchia wyników,
  JSON, 14 słowników, symulowane kody ClamAV, uruchomienie kontrolowanego
  procesu testowego i jego limit czasu.
- Java 21: kompilacja przenośnego HashScanner.java z source/target 17,
  22 sprawdzenia zaliczone (8 poprzednich + 14 nowych, w tym 3 wyniki golden z Python, granice i brak wpływu AI na werdykt; poprawny SHA-256, rozmiar, unknown, match,
  błędny format, konflikt oraz anulowanie). Uwaga: runtime kompilatora
  ostrzegł o braku system modules path dla source 17; nie jest to build APK.
- CLI: skan nieszkodliwego pliku bez silnika zwrócił prawidłowy JSON, stan unknown i kod wyjścia 2.
- Trening modelu: 1200 syntetycznych profili, niezależny seed na 400 profili
  testowych. Macierz pomyłek 199/1/3/197; 396/400 profili poprawnie
  sklasyfikowanych. To nie jest skuteczność antywirusa. Ponowny trening
  odtworzył identyczny SHA-256 modelu; maksymalna różnica między sklearn
  i eksportowaną inferencją: 9.44e-16.
- CLI z modelem: wysoki wynik profilu (>0.99) nie zmienił statusu unknown
  i kodu wyjścia 2. Kontrola integralności wag, odrzucanie NaN, niezgodnych
  formatów i fałszywej deklaracji walidacji.
- Test research: trening i import oddzielnego modelu na dwóch nieszkodliwych
  listach histogramów, niezależne zbiory po 120 rekordów. Wyłącznie test
  potoku danych, bez prawdziwych etykiet malware.
- Python compileall (rdzeń i desktop), 17 XML Android poprawnych składniowo.
## Niewykonane
- Rzeczywiste ClamAV, świeże bazy, skuteczność na zbiorze malware, izolacja.
- Okno Tk/Windows, instalacja, rzeczywiste motywy, tłumaczenia UX.
- Android Gradle build, AAPT/lint, emulator i urządzenie, gest Wstecz,
  wydajność i uprawnienia w praktyce.
- Weryfikacja podpisów, testy NSIS, Play Protect i SmartScreen.
Nie publikowano ani nie podpisywano instalatorów. Żadna próbka malware
ani plik użytkownika nie została wysłana na zewnątrz.


# 0.3.0-alpha — kontynuacja, 20.12.2026
- Python: 82 testy unittest zaliczone (w tym 17 URL, 5 Anti-Scam, 3 generator).
  Test pojedynczych słów, kombinacji kontekstowych, zwykłych wypowiedzi,
  granic, braku sieci/treści w wynikach i interfejsu CSPRNG. Nie jest to
  benchmark antyfraudowy. 
- Java przenośna: 22 + 37 + 118 = 177 sprawdzeń zaliczonych (rdzeń hash/AI Lab,
  URL z wartościami golden, Anti-Scam, generator). Kompilator Java 21,
  source/target 17; ostrzeżenie o modules path. Nie Android Gradle build.
- 17 plików XML parsowalnych; Python compileall przeszedł.
- Rzeczywiste dane UCI: trening i rozdzielenie grup, eksport, porównanie
  inferencji; pierwszy model odrzucony z powodu artefaktów danych, liczby
  końcowego modelu patrz URL_MODEL.md. Nie wolno reklamować ich jako
  skuteczności antywirusa.
- Niewykonane: GUI, APK, urządzenia, realny ClamAV, testy malware i rzeczywistych
  oszustw, ocena Android permission policy po implementacji przyszłych
  uprawnień. Sejf nie istnieje. Niczego nie podpisano ani nie opublikowano.

# 0.4.0-alpha — 20.12.2026
- Python: 102 testy zaliczone (82 wcześniejsze + 8 APK + 11 Ed25519/CLI +
  1 parytet JavaScript/Python na 13 przykładach Anti-Scam). Backend crypto
  cryptography 50.0.0. Klucze wygenerowane wyłącznie w RAM do testów; nie są
  kluczami produkcyjnymi. Wadliwy podpis, klucz, hash, sekwencja,
  czas ważności, zduplikowane pola manifestu i błędny format są odrzucane.
- APK: test normalnych metadanych i błędów, duplikatów, traversal w nazwach,
  symlinku, limitu wpisów; zakaz ekstrakcji sprawdzony mockiem.
  To wyłącznie nieszkodliwe syntetyczne ZIP-y, nie prawdziwy podpis lub malware.
- Node 24: 15 sprawdzeń rdzenia demo (13 golden, 2 limity); JS syntax check.
- Java 21 source/target 17: 177 sprawdzeń, ostrzeżenie o modules path.
- 17 XML parsowalnych; Python compileall przeszedł.
- Niewykonane: pełny build i test Android APK, Windows GUI/instalator,
  testy ClamAV lub malware, rzeczywistej skuteczności Anti-Scam, produkcyjna
  podpisana dystrybucja i automatyczna aktualizacja. Strona demo nie udaje
  instalatora; źródła i ograniczenia udostępniane osobno.

# 0.5.0-alpha — 20.12.2026
- Python: 106 testów unittest zaliczonych (w tym 31 przykładów i testy
  zgodności trzech runtime, tłumaczenia PL/EN i zasoby Androida).
- Python / Java / JavaScript: zgodność statusu, kodów reguł, sygnałów i porad
  na 31 przykładowych wiadomościach. Java i Node odrzuciły także 6 pustych lub
  zbyt długich wejść analogicznie do Python. Przykłady syntetyczne, bez
  reprezentatywnego zbioru rzeczywistych oszustw.
- Rdzeń Java: 22 + 37 + 118 = 177 sprawdzeń zaliczonych; source/target 17,
  ostrzeżenie o modules path; 17 XML poprawnych składniowo.
- Node: test kontraktu DOM (symulowany DOM, nie renderowanie) dla PL i EN,
  12 przebiegów przykładów, sprawdzenie etykiet, porad i czyszczenia pola.
  JS syntax check oraz Python compileall zaliczone.
- Niewykonane: pełny build APK, Windows GUI/EXE, testy urządzeń i
  rzeczywistej skuteczności wykrywania; żadnych podpisanych instalatorów.

# 0.6.0-alpha — 20.12.2026
- Python: 131 testów unittest zaliczonych (106 wcześniejszych + 19 testów
  kryptografii, formatu, plików i etykiet + 6 testów stanu UI z atrapami).
  Rzeczywista biblioteka cryptography 50.0.0: szyfrowanie i odszyfrowanie
  fikcyjnych wpisów, błędne hasło, podmieniona sól/nonce/szyfrogram/tag,
  zbyt duże lub błędne pliki, odrzucanie niepoprawnego schematu po
  uwierzytelnieniu, brak nadpisania i brak nieszyfrowanego fallbacku.
  Testy przeprowadzono wyłącznie na syntetycznych sekretach w katalogach
  tymczasowych. Nie jest to formalny audyt bezpieczeństwa.
- Testy stanu okna: zatwierdzenie/edycja wpisu, usunięcie tylko po decyzji,
  brak zapisu niezatwierdzonego formularza, maskowanie i czyszczenie stanu,
  wygaśnięcie podczas dialogu, odmowa zapisu po wygaśnięciu. Mocki Tk,
  bez renderowania okna. Próba uruchomienia izolowanego Xorg zakończyła
  się błędem utworzenia gniazd nasłuchu; test realnego GUI niewykonany.
- Java: 177 sprawdzeń przenośnego rdzenia, kompilator z source/target 17
  (ostrzeżenie modules path); 17 XML składniowo poprawnych. Test kontraktu
  DOM WWW PL/EN i 12 przebiegów przykładów, JS syntax i compileall zaliczone.
- Niewykonane: audyt sejfu, rzeczywiste Windows GUI i instalator, Android
  Gradle/APK i emulator/urządzenie, ponieważ brak lokalnego Android SDK
  i Gradle. Sejf nie działa na Androidzie ani w przeglądarce. Nie podpisano
  ani nie wydano instalatorów. Zmodyfikowano workflow źródłowy, ale nie
  wykonano go w oddzielnym repozytorium projektu.

# 0.7.0-alpha — 20.12.2026
- Python: 141 testów unittest zaliczonych (131 wcześniejszych + 7 nowych
  testów rdzenia, tłumaczeń, ograniczeń i parytetu + 3 testy stanu okna
  seniora z atrapami). Wszystkie 729 kombinacji sześciu odpowiedzi
  zgodne w Python, Java i JavaScript; sprawdzono również błędne wejścia
  oraz walidację numeru w Java i Python. Wyłącznie syntetyczne dane.
- Node: test symulowanego DOM PL/EN — 12 przebiegów analizy wiadomości,
  przełącznik Trybu Seniora i 6 przebiegów listy kontrolnej. JS syntax
  check i Python compileall zaliczone; 17 XML poprawnych składniowo.
- Java: 177 sprawdzeń przenośnego rdzenia, poza parytetem rodzinnym.
- Brak pełnego builda Android APK, testów urządzeniowych (w tym SMS,
  dialera i TalkBack), rzeczywistego GUI Windows, testu skuteczności
  na reprezentatywnych oszustwach oraz niezależnego audytu bezpieczeństwa.
  Bez monitoringu, automatycznych alertów, prawdziwych SMS-ów czy połączeń
  w testach. Źródła nie są podpisanymi instalatorami.

# 0.8.0-alpha — 20.12.2026
- Python: 164 testy unittest zaliczone (141 wcześniejszych + 18 testów
  monitorowania i 5 testów stanu UI z atrapami). Rzeczywiste, nieszkodliwe
  pliki w katalogach tymczasowych: istniejący/nowy/zmieniony/usunięty plik,
  zmiana nazwy, niestabilne metadane, zmiana podczas lub przed skanowaniem,
  pomijanie podfolderów i dowiązań, utrata/podmiana katalogu, limit zbioru,
  partii i rozmiaru, anulowanie, rzeczywisty wątek z cyklami (skrócony
  interwał testowy), flagi offline i kopia konfiguracji. Potwierdzono brak
  modyfikacji plików przez monitor w kontrolowanych przypadkach.
- Mocki UI: odmowa zgody nie uruchamia wątku, historia 250 i liczniki,
  zakończenie dopiero po zatrzymaniu workera, widoczny błąd zakresu oraz
  komplet etykiet PL/EN. Nie renderowano rzeczywistego GUI.
- Node: test symulowanego DOM PL/EN i JS syntax check zaliczone.
  Python compileall oraz parsowanie 17 XML zaliczone. Java przenośny rdzeń:
  177 sprawdzeń poprawnych, oprócz parytetu testowanego przez unittest.
- Niewykonane: testy na Windows/NTFS, zamontowanych systemach plików,
  wydajności i wyścigów z przeciwnikiem, GUI, prawdziwego ClamAV lub malware,
  build i test Android APK, instalatory i podpisanie. Nie jest to produkt
  on-access ani audyt bezpieczeństwa.

# 0.9.0-alpha — 20.12.2026
- Python: 191 testów unittest zaliczonych (164 wcześniejsze + 20 nowych
  testów kopii szyfrowanej i 7 nowych testów stanu dialogów/tłumaczeń).
  Rzeczywista biblioteka cryptography: nieszkodliwe dane syntetyczne,
  rzeczywiste pliki tymczasowe. Utworzenie/weryfikacja/odzyskanie, zgodność
  SHA-256, oryginał i szyfrowana kopia niezmienione; różna sól/nonce,
  odmowa przy zmianie treści o tym samym rozmiarze i zmianie rozmiaru,
  nieprawidłowym wyniku, błędnym haśle, uszkodzonym nagłówku/szyfrogramie,
  nadmiernym rozmiarze, nieprawidłowym rozszerzeniu, braku backendu,
  powtórnym zapisie, kolizji podczas linkowania, błędzie zapisu,
  dowiązaniach i pustym nieszkodliwym pliku. Weryfikacja bez zapisu
  odszyfrowanej treści. Brak danych prawdziwych użytkowników lub malware.
- Mocki dialogów: odmowa/cancel, różne hasła, potwierdzenie, komunikat
  sukcesu tylko po poprawnym wyniku, brak sukcesu przy błędzie
  uwierzytelnienia, sprawdzenie bez wyboru wyjścia, tłumaczenia PL/EN.
- Java przenośny rdzeń: 177 sprawdzeń poprawnych, oprócz parytetu w unittest.
  Node: symulowany DOM PL/EN, 12 przykładów wiadomości i 6 przebiegów
  listy kontrolnej; potwierdzono nazwy i ograniczenia nowego modułu.
  JS syntax, Python compileall oraz parsowanie 17 XML zaliczone.
- Niewykonane: testy realnego GUI Windows, testy NTFS/ACL/ADS i
  przerw zasilania, testy z wrogim lokalnym systemem plików, niezależny
  audyt formatu i bezpieczeństwa, prawdziwa kwarantanna (oryginał
  niezmieniany), realne ClamAV/malware, pełny Android build/urządzenia,
  podpisane instalatory. Nie jest to produkt on-access ani sandbox.

# 0.10.0-alpha — 20.12.2026
- Python: 232 testy unittest, 231 zaliczonych i 1 pominięty. W tym 191
  wcześniejszych + 16 testów nowych sygnałów/propagacji, 19 testów
  adaptera/protokołu YARA (18 zaliczonych, jeden realny silnik pominięty)
  oraz 6 testów stanu UI/CLI i tłumaczeń. Nieszkodliwe, niewykonywalne
  syntetyczne nagłówki PE-like/ELF-like, błędne granice, zwykłe pliki,
  podwójne rozszerzenia, Unicode, ograniczony nagłówek, zachowanie SHA-256,
  propagacja do skanowania i monitorowania, limit próbki, zmiana podczas
  analizy. Reguła przykładowa dopasowuje wyłącznie nieszkodliwy tekst.
- YARA: weryfikacja formatu/limitów pliku reguł i odpowiedzi, odmowa
  dowiązań, błędnej konfiguracji, zmiany statusu, zachowanie starej
  konfiguracji, zgoda, odłączenie. Rzeczywiste procesy na syntetycznym
  kontrolnym skrypcie sprawdzają protokół, timeout, zakończenie, limit
  odpowiedzi. Atrapą API yara zweryfikowano flags kompilacji, callback,
  limity i brak ujawnienia dopasowanych ciągów. Rzeczywisty proces skryptu
  produkcyjnego potwierdził kontrolowaną odmowę przy braku biblioteki.
  Próba instalacji yara-python==4.5.4: connection-timeout podczas pobrania
  metadanych z files.pythonhosted.org; brak realnej kompilacji/dopasowania.
- Java przenośny rdzeń: 177 sprawdzeń poprawnych, oprócz parytetu unittest.
  Node: symulowany DOM PL/EN i testy nowych etykiet, 12 przykładów
  wiadomości i 6 przebiegów listy kontrolnej. JS syntax, Python compileall
  i parsowanie 17 XML zaliczone.
- Niewykonane: testy realnego YARA, Windows GUI/NTFS, pomiar wydajności,
  benchmark malware i fałszywych alarmów, niezależny audyt parsera,
  pełny Android build/urządzenia, podpisane instalatory. Workflow
  źródłowy uwzględnia opcjonalny pakiet, ale nie został niezależnie
  uruchomiony na GitHubie. Wersja alfa, nie pełny antywirus on-access.

# 0.11.0-alpha — 20.12.2026
- Python: 259 testów, 258 zaliczonych, 1 pominięty (rzeczywisty YARA
  niedostępny). Pierwsza pełna regresja wykryła nieaktualne atrapy
  stanu interfejsu; zaktualizowano je i powtórzono regresję. 27 nowych
  testów feed/CLI/stanu UI. Rzeczywista kryptografia Ed25519 i klucze
  efemeryczne; tylko nieszkodliwy tekst. Pierwsze przypięcie, odrzucanie
  niezgodnego klucza, podpisu, hasha, czasu, starszej/równej sekwencji,
  aktualizacja po wygaśnięciu, limity i format, stan uszkodzony/brakujący,
  dowiązania, blokada importu, błąd zastąpienia, zachowanie starej bazy,
  skaner, monitor, CLI, tłumaczenia, świadoma zgoda i obsługa błędu UI.
  Po dodatkowym ograniczeniu liczby wszystkich wierszy i doprecyzowaniu
  flagi imported ponownie zaliczono 27 testów nowych funkcji.
- Rdzeń Java: 177 sprawdzeń; Node: testy symulowanego DOM PL/EN,
  12 przykładów wiadomości i 6 przebiegów checklisty; składnia JS,
  Python compileall i parsowanie 17 XML poprawne.
- Nie wykonano testów rzeczywistych baz malware, produkcyjnego wydawcy,
  rzeczywistego YARA, ClamAV, pełnego Windows GUI/NTFS, testów Android
  build/urządzenia, zaufanego zegara, niezależnego audytu ani podpisu
  instalatora. Import podpisanych baz tylko na desktop/CLI. Testy
  stanów UI nie zastępują testów graficznych. Źródła, nie instalator.

# 0.12.0-alpha — 20.12.2026
- Python: 298 testów, 297 zaliczonych, 1 pominięty (rzeczywisty YARA
  niedostępny). Pierwsza regresja po implementacji: 293, 292 zaliczone;
  następnie dodano 5 testów interfejsu/CLI. Jeden test miał niepełną
  atrapę stanu bazy, uzupełniono ją i powtórzono pełny zestaw, bez błędów.
  39 nowych testów: ograniczenia HTTPS/ścieżek/publicznego DNS,
  limit czasu procesu, odmowa startu przy anulowaniu, lokalny TLS
  (prawdziwy serwer loopback, efemeryczny certyfikat, zaufany i błędny
  hostname, niezaufany certyfikat, status 301, kodowanie, ramkowanie,
  limity, chunked), poprawne i odrzucone aktualizacje Ed25519
  (podpis/wersja przed payload, brak pobrania przy niezmienionej bazie,
  błędny payload, wygasanie, zmiana pinu, anulowanie, brak stanu),
  parser domen, granice etykiet, subdomeny i userinfo, prywatność
  i limit jawnych linków, włączenie/wyłączenie sesji, wygasanie, zastąpienie
  domen oraz stany UI i izolacja trybu CLI.
- Java przenośny rdzeń: 177 sprawdzeń. JS: testy symulowanego DOM PL/EN,
  12 przykładów wiadomości i 6 przebiegów checklisty; po zmianie
  opisu źródła ponowne testy JS poprawne. Python compileall,
  parsowanie 17 XML poprawne.
- Użyto nieszkodliwych domen przykładowych, efemerycznych kluczy
  podpisu/TLS i lokalnego serwera testowego; nie testowano połączenia
  aplikacji z produkcyjnym endpointem CERT (sieć wykonawcza ograniczona),
  rzeczywistej listy, rzeczywistych zagrożeń, GUI Windows, pełnego Android
  build/urządzenia, YARA/ClamAV i niezależnego audytu. Brak produkcyjnego
  wydawcy podpisanych skrótów lub instalatora. Kod źródłowy, nie wydanie
  instalacyjne. 


0.13 portable Android: CertWarningListTest.java (63 checks including mocked HTTPS responses); device, live endpoint and release-signed APK remain unverified.


0.14: fixed child launch unit tests, packaged Windows smoke/install/uninstall and Android compiler/lint gates. Build inputs and logs are separate from claimed results.
