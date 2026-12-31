# Prywatność / Privacy — 0.25.0-beta.1

## Windows i Linux: stan od 0.21
- Pliki, wiadomości, linki i polecenia są analizowane lokalnie. Program ich nie wysyła. Brak telemetrii i konta.
- Skan Microsoft Defender uruchamia program wbudowany w Windows. Defender ma własne ustawienia, w tym ochronę w chmurze i przesyłanie próbek, które zmienisz w Zabezpieczeniach Windows. Skan Defenderem wyłączysz w Ustawieniach.
- Na dysku zapisujemy: ustawienia, historię skanów (data, rodzaj i liczby, bez nazw plików), skróty SHA-256 plików oznaczonych jako znane oraz kwarantannę (treść pliku, jego dawną ścieżkę i nazwę zagrożenia). Historię i znane pliki wyczyścisz w programie, a pliki z kwarantanny usuniesz na jej stronie.
- Pilnowanie schowka jest domyślnie wyłączone. Po włączeniu tekst schowka jest sprawdzany w pamięci przy otwartym programie; nie jest zapisywany ani wysyłany.
- Lista autostartu jest tylko odczytywana. Wpis „Skanuj” w menu Windows powstaje dopiero po włączeniu i dotyczy bieżącego użytkownika.
- ClamAV, jego baza i lista CERT Polska pobierają się po zgodzie, którą można cofnąć. Dostawcy widzą adres IP i metadane żądania.
- Blokada stron oszustów jest domyślnie wyłączona. Po włączeniu Windows pyta o adresy stron usługi DNS4EU (UE) i Quad9 (Szwajcaria). Widzą one adres IP i nazwy odwiedzanych stron, ale nie ich treść. Zapytania nie przechodzą przez PakerSoft. Gdy blokada działa, program co 5 minut sprawdza, czy filtr odpowiada, i odczytuje z ustawień przeglądarek tylko tryb szyfrowanego DNS.
- Kontrola rodzicielska jest osobną, dobrowolną częścią. Limity, czas i raport (nazwy używanych programów i czas z ostatnich 30 dni) zostają na tym komputerze w folderze `%ProgramData%\Paker Parental Control`, do którego zwykłe konta nie mają dostępu. Odwiedzane strony, wpisywany tekst i obraz ekranu nie są zapisywane. Dziecko widzi informację, że rodzic zna czas i nazwy programów. Filtr 18+ kieruje zapytania o adresy stron do DNS4EU, gdy dziecko jest zalogowane. Odinstalowanie usuwa te dane.
- Pasek na dole pokazuje inne programy Paker. Lista jest wbudowana. Świeżą listę i nowe obrazki program pobiera z pakersoft.com raz na uruchomienie i tylko po tej samej zgodzie na pobieranie. Kliknięcia nie są liczone.

**EN:** All analysis is local; nothing you check is uploaded by the app. The optional Microsoft Defender pass runs the scanner built into Windows, which follows your own Windows cloud-protection settings. Stored locally: settings, scan history (counts only), hashes of files marked as known, and quarantined files with their original path. Clipboard checking is off by default and never saved or sent. Downloads need revocable consent. Scam site blocking is off by default; when you turn it on, Windows sends site name lookups to DNS4EU and Quad9, which see your IP address and site names, not content. Nothing passes through PakerSoft. Parental Control is a separate, optional part: rules, time and the report (app names and time for 30 days) stay on this computer in a folder closed to standard accounts; visited sites, typed text and screen images are not recorded, the child is told what the parent can see, and uninstalling deletes the data. Its 18+ filter sends site lookups to DNS4EU while the child is signed in. The bottom bar shows other Paker programs from a built-in list; with that same consent it is refreshed from pakersoft.com once per start. Clicks are not counted.

## Wcześniejszy opis / earlier description (0.20.0-beta.1)
Program analizuje wyłącznie pliki wskazane w systemowym selektorze lub ścieżki
podane w CLI. Analizy są lokalne. Od 0.12 opcjonalne pobieranie baz wyłącznie po świadomym
włączeniu przez użytkownika desktop. Brak telemetrii, konta, przesyłania
próbek, skrótów, adresów sprawdzanych stron i list aplikacji.
Wybrany przez użytkownika zewnętrzny silnik ClamAV jest osobnym programem;
należy używać zaufanej instalacji i sprawdzać jego ustawienia. Aktualizacja
baz FreshClam jest odrębnym, świadomym działaniem. Androidowy dostawca
dokumentów może niezależnie pobierać plik z chmury, jeśli użytkownik wybierze
taki dokument.

Desktop zapamiętuje język, motyw, odwołalną decyzję o pobieraniu i ustawienia lokalnych silników w pliku preferencji; Android zapisuje język i motyw, zgody na publiczne bazy, lokalną listę skrótów i opcjonalny numer zaufanej osoby, wyłącznie lokalnie.
Historia skanowania i zaimportowana niepodpisana lista skrótów na desktopie są w pamięci. Android od versionCode 24 przechowuje ręcznie importowaną listę skrótów i etykiet w prywatnym katalogu no-backup. Nie przechowuje ścieżki pierwotnego pliku listy ani jej komentarzy. Użytkownik może zastąpić lub usunąć listę; nie jest ona wysyłana.
Podpisana baza jest zapisywana lokalnie zgodnie z opisem 0.11. Raport
eksportowany na żądanie zawiera ścieżki, skróty i wyniki; może zawierać dane
wrażliwe. Nie udostępniaj raportu bez sprawdzenia. Android: brak trwałych
pozwoleń do URI, aplikacja nie zapisuje próbek. System lub dostawca plików może
mieć własną historię wyboru.

AI Lab analizuje histogram bajtów w tym samym lokalnym strumieniu, co SHA-256,
bez zapisywania zawartości ani cech wejściowych. Domyślnie wyłączony na Androidzie; w kandydacie desktopowym domyślnie włączany, jeśli dostępny, z możliwością wyłączenia.
Opcjonalny raport obejmuje wersję modelu i eksperymentalny wynik, nie
pełny histogram. Żaden wynik, cecha lub plik nie trafia do sieci.

## Current candidate — summary (EN)
The app computes selected-file hashes and analyzes user-provided links and
messages locally; no telemetry, accounts, sample uploads or automatic
message/call monitoring. Windows can provision the pinned official ClamAV
engine, refresh its managed signature cache and fetch the CERT Polska bulk
warning list after the user's revocable consent. Public providers receive
normal request metadata (including IP), not analyzed file hashes, URLs or
messages. Automatic refresh is limited to open application sessions. Android
may remember consent for the CERT list and optionally use a manually imported
local hash list; the PHF1 signed feed is disabled without a production key.
No Android broad storage or sensitive permissions; INTERNET is declared.
Android local preferences include presentation, consent and an optional trusted
number; users control calls/messages via system apps. Password generation is
local; the experimental Windows vault and isolation-copy tools are for harmless
fictional data only, pending independent review. Other OS components, selected
file providers, keyboards, and external applications have their own behavior.
See the detailed historical descriptions and the current Windows configuration
below. Neither platform provides full real-time antivirus protection.

## Historia zmian prywatności / privacy history (historical descriptions)

## Moduły 0.3
Adresy i świadomie przekazane wiadomości są przetwarzane lokalnie, bez historii,
treści w raporcie ani sieci. Nie odczytujemy automatycznie SMS, powiadomień,
komunikatorów, dźwięku rozmów ani kontaktów. Android pozwala ręcznie przekazać
tekst; analiza dopiero po naciśnięciu przycisku. Opcjonalna prośba o pomoc
zawiera wyłącznie stały, ogólny tekst; systemowy wybór odbiorcy i wysłanie
pozostają decyzją użytkownika. Klawiatura, schowek i aplikacja udostępniająca
mogą niezależnie przetwarzać dane. Nie wysyłać prawdziwych kodów.
Generator haseł nie zapisuje wyników, nie ma sejfu i nie zbiera loginów.
Obiektów String/str w pamięci nie można niezawodnie wyzerować; wyczyszczenie
pola nie gwarantuje wymazania RAM. Prototyp nie jest przeznaczony do haseł
kont krytycznych. Android blokuje zwykłe zrzuty na ekranie generatora i Anti-Scam,
ale system i zewnętrzne klawiatury mają własne mechanizmy.

0.4: APK Inspect odczytuje wyłącznie deklarowane metadane wskazanego pliku,
niczego nie wypakowuje. Moduł weryfikacji podpisanych danych działa offline,
nie instaluje plików. Demo WWW analizuje tekst w przeglądarce bez wysyłania,
analityki i zapisu historii; po analizie pole zostaje wyczyszczone.
Hosting może niezależnie rejestrować zwykłe żądania strony. Nie wprowadzaj
prawdziwych danych osobowych, kodów, loginów ani haseł.

0.5: rozszerzono lokalne reguły i dodano ogólne wskazówki zależne od kategorii.
Wynik zawiera identyfikatory reguł i porad, nie treść wiadomości. Brak nowych
uprawnień, automatycznego nasłuchiwania, wysyłania wiadomości lub historii.

0.6: prototyp desktopowego sejfu działa w oddzielnym procesie. Używać wyłącznie
fikcyjnych danych. Login, nazwa, adres i hasło są szyfrowane w całości w każdej
nowej kopii; plik i nazwa pliku pozostają na dysku. Nie usuwamy starszych kopii.
Nic nie jest przesyłane do AI, skanera ani chmury. Odczytane dane są w pamięci
Python/Tk do zablokowania okna; nie gwarantujemy ich fizycznego wymazania
ani ochrony przed innymi lokalnymi procesami. Brak importu, autofill i Androida.

0.7: Ochrona rodziny nie monitoruje innych osób i nie czyta historii SMS,
połączeń, kontaktów ani mikrofonu. Lista kontrolna działa wyłącznie w pamięci.
Na Androidzie jeden numer zaufanej osoby zapisuje się po świadomym
potwierdzeniu w lokalnych prywatnych preferencjach aplikacji (bez osobnego
szyfrowania; backup aplikacji wyłączony). Można go usunąć. Dopiero po kolejnym
potwierdzeniu użytkownika wybrany numer oraz stały ogólny komunikat trafiają
do aplikacji telefonu lub wiadomości. Wysłanie/połączenie pozostaje działaniem
użytkownika. Inna aplikacja ma własne zasady przetwarzania danych. Desktop
i WWW nie zapisują numeru ani nie otwierają automatycznie komunikatorów.

0.8: Monitorowanie folderu odczytuje metadane i treść plików z jednego
świadomie wybranego folderu desktop po rozpoczęciu przez użytkownika.
Nie wchodzi do podfolderów, nie przegląda innych lokalizacji, nie przesyła
danych ani nie tworzy własnej historii na dysku. Opcjonalny wcześniej
wybrany zewnętrzny ClamAV działa według własnej konfiguracji. System plików,
zewnętrzny silnik i dostawcy synchronizacji mają własne mechanizmy; nie
można zagwarantować, że dowolny zamontowany system plików jest lokalny.
Kończymy monitorowanie po zamknięciu okna; dane wyników są w pamięci procesu
(ostatnie 250, liczniki wcześniejszych), bez gwarancji fizycznego wymazania.
Brak uprawnień, usług, automatycznego startu, kwarantanny i telemetrii.

0.9: Szyfrowana kopia izolacyjna odczytuje wyłącznie świadomie wybrany
wynik manualnego skanowania. Kontener zawiera zaszyfrowane bajty treści
i SHA-256, nie oryginalną nazwę ani ścieżkę. Użytkownik wybiera hasło,
nazwę i miejsce zapisu; brak zapisu hasła, usług sieciowych, historii i
automatycznego udostępniania. Weryfikacja odszyfrowuje w pamięci, nie zapisuje
pliku jawnego. Odzyskanie na wyraźne polecenie tworzy nieszyfrowany plik i
tymczasowy plik podczas zapisu; przy awarii jego pozostałość może pozostać
na dysku. Pamięć procesu, swap i kopie systemowe pozostają poza gwarancją.
Nie usuwa, nie przenosi, nie blokuje oryginalnego pliku i nie zmienia jego
uprawnień. Nie jest piaskownicą ani produkcyjną kwarantanną.

0.10: Analiza nazw i nagłówków odbywa się w pamięci, z tego samego odczytu
co SHA-256. Opcjonalny adapter YARA odczytuje świadomie wskazany lokalny
plik reguł i przekazuje jego tekst oraz maks. 16 MiB bajtów badanej próbki
do pomocniczego procesu na tym samym komputerze przez stdin, bez ścieżki
próbki. Nie wywołuje sieci ani poleceń powłoki, nie zapisuje próbek.
Odpowiedź zawiera wyłącznie ograniczone identyfikatory dopasowanych reguł,
status i identyfikator hasha zbioru; nie zapisuje dopasowanych ciągów.
Opcjonalny silnik jest odrębną biblioteką i nie jest sandboxem. System
operacyjny, RAM/swap, lokalny dostawca plików oraz obcy silnik pozostają
poza gwarancją prywatności. Nie instalujemy biblioteki automatycznie.

0.11: Po świadomym imporcie podpisana baza skrótów, klucz publiczny,
odcisk, manifest i podpis pozostają w jednym lokalnym pliku stanu.
Nie zawiera ścieżek skanowanych plików ani historii skanów. Brak
transmisji i telemetrii. Stan nie jest szyfrowany; dostęp dziedziczy
uprawnienia katalogu systemowego. Nie umieszczać w nim prywatnych danych.
Baza nie jest kopiowana do raportów; tylko dopasowana etykieta, wersja
i SHA-256 danych. Nie ma produkcyjnego klucza ani dostawcy.

0.12: Dwa opcjonalne mechanizmy pobierania danych na komputerze.
Lista Ostrzeżeń: po wyrażeniu zgody w danej sesji pobranie zbiorcze HTTPS
z hole.cert.pl/domains/v2/domains.txt i kolejne co 5 minut. Zbiór jest
w pamięci i wyłączany po zamknięciu programu lub ręcznej rezygnacji.
Aktualizator podpisanej bazy: po wybraniu/potwierdzeniu publicznego
źródła HTTPS pobiera najwyżej trzy znane pliki (manifest.json,
manifest.sig, indicators.tsv). Nie zapisuje adresu wydawcy do preferencji.
Obaj dostawcy widzą zwykłe metadane żądania (np. IP), ale nie otrzymują
treści sprawdzanych wiadomości, adresów takich linków, skrótów plików,
plików, identyfikatorów urządzeń, kontaktów ani danych logowania.
Brak automatycznej komunikacji po starcie, jeżeli użytkownik nie włączy
listy albo nie zleci aktualizacji. Bez cookies, proxy, redirectów,
analityki, przechowywania pobranych domen na dysku i historii. System,
DNS, dostawca sieci oraz procesy z dostępem do pamięci mogą mieć własną
widoczność. Tylko Windows/Linux; Android i demo WWW bez tych funkcji.


0.13: Android — od kandydata 0.20.0-beta.1, użytkownik może świadomie raz włączyć Listę Ostrzeżeń przy pierwszym uruchomieniu albo w Bazach lub na ekranie wiadomości. Zapisujemy jedynie dwie wartości logiczne: pokazanie propozycji i zgodę. Uprawnienie INTERNET dla modułu CERT służy
do jawnego pobrania zbiorczej listy przez HTTPS z podanego wyżej źródła.
Dostawca widzi zwykłe metadane połączenia, nie sprawdzane dane. Systemowe
kotwice zaufania TLS, brak przesyłania plików i treści wiadomości,
brak dostępu do SMS, mikrofonu, powiadomień i innych aplikacji.
Wyjście z ostatniego obsługiwanego ekranu zatrzymuje aktualizację i anuluje pracę; zakończenie połączenia może wymagać timeoutu. Świeża publiczna lista może pozostać w RAM i być ponownie użyta. Cofnięcie zgody usuwa listę i zatrzymuje pracę. Tylko po uprzedniej zgodzie następuje automatyczne pobranie przy otwarciu widocznego obsługiwanego ekranu; brak usługi w tle i zapisu domen na dysku.
WWW nie aktualizuje podpisanych baz skrótów. Kandydat Android versionCode 25
ma odrębny, domyślnie nieaktywny mechanizm PHF1. Dopóki niezależny klucz
wydawcy nie jest przypięty w kodzie, nie wykonuje żadnego połączenia dla tego
modułu. Po skonfigurowaniu klucza i osobnej zgodzie publiczna koperta jest
pobierana wyłącznie metodą GET z jednego stałego adresu HTTPS GitHub Pages,
bez parametrów, przekierowań, plików, skrótów użytkownika i wiadomości.
Zapisuje publiczną podpisaną kopertę w prywatnym katalogu no-backup, zgodę
i czas ostatniej próby. Koperta jest ponownie weryfikowana przed użyciem i
zachowana po cofnięciu zgody wyłącznie w celu zachowania dolnej granicy
wersji; cofnięcie zgody wyłącza pobrania i użycie koperty. Odświeżanie tylko
na widocznym głównym ekranie, bez usługi w tle, co najmniej 6 godzin między
próbami, normalnie 24 godziny. Serwer widzi adres IP połączenia. Nie
skonfigurowano produkcyjnego klucza ani źródłowej aktualnej bazy.


0.16: lokalna kontrola nagłówków main/daily ClamAV odczytuje maksymalnie
512 bajtów z każdego z dwóch plików. Nie wysyła danych i nie aktualizuje baz.
Wynik stanu nagłówka nie jest kryptograficzną weryfikacją. /
Local ClamAV metadata checks read at most 512 bytes from each of the two
main/daily signature files; no uploads, database updating or independent
cryptographic authentication is performed.


0.17: Ujawnione atrybutem niedostępne pliki chmurowe są pomijane, bez
obietnicy zgodności ze wszystkimi dostawcami. Raport zawiera lokalne
liczniki wykonania i ograniczeń; komunikaty wyjątków dodatkowych warstw
nie zawierają treści próbki, jedynie typ błędu. /
Disclosed offline/cloud placeholders are skipped on a best-effort basis.
Reports add local execution counts; optional layer errors retain only an
exception type, not raw exception messages or sample content.

0.18: opcjonalny FreshClam na Windows po odrębnej zgodzie. Dostawca
publicznych baz widzi IP, dane DNS i metadane połączenia. Paker nie
przesyła plików, skrótów, wiadomości ani analizowanych adresów.
Pobierane bazy i stan FreshClam pozostają lokalnie w katalogu
`%LOCALAPPDATA%\Security-by-Paker\clamav-managed`. Autoaktualizacja
działa tylko w otwartej sesji po zgodzie, nie jako usługa.

0.18: optional Windows FreshClam downloads with separate consent.
The public database provider receives IP, DNS and connection metadata.
Paker does not upload files, hashes, messages or inspected URLs.
Downloaded databases and FreshClam state remain in the per-user local
cache. Auto-updates are session-only, not a background service.

0.19: trwały lokalny plik `freshclam-attempt-2.json` zawiera wyłącznie
dwie liczby czasu (ostatnia próba i najwcześniejsza kolejna próba).
Nie zawiera plików, ścieżek, wiadomości, adresów ani historii skanowania.
Stan ponowień monitorowania pozostaje w pamięci otwartej sesji.

0.19: the updater's local `freshclam-attempt-2.json` stores only two
timestamps; monitor retries remain session-memory only.

Zmiany niewydane: monitoring procesów Windows tylko po świadomej zgodzie.
W pamięci otwartego okna: dostępne nazwy, PID, czas utworzenia, ścieżki
wykonywalne i sygnały do sprawdzenia. Nie czyta linii poleceń, pamięci,
automatycznie treści plików, połączeń ani innych wiadomości. W ręcznej analizie wiadomości
używa tylko faktu, czy świeża obserwacja zawierała nazwę narzędzia zdalnej
pomocy; nic nie łączy ani nie wysyła na zewnątrz. Zatrzymanie czyści widok
i kończy sesję monitorowania, bez trwałego zapisu historii.

Unreleased: explicit local Windows process review uses accessible executable
names, IDs, creation times, paths and hints in session memory only.
No process memory, command lines, automatic file reads, connections, background
message reading, transmission or persistent history. A manual message review can
display an additional caution from the recent opted-in observation.

Kolejne prace niewydane: w trakcie sesji w pamięci pozostaje maksymalnie 50
skróconych wskazań (nazwa, PID, sygnały i czas obserwacji; bez ścieżek).
Po zatrzymaniu lub zamknięciu historia monitoringu znika. Po odrębnej zgodzie
można przeskanować jeden wskazany plik lokalny na dysku stałym; wynik trafia
do zwykłego widoku skanowania na dotychczasowych zasadach. Brak automatycznej
wysyłki lub skanowania pamięci procesu.

Unreleased: at most 50 minimal review events (name, PID, hints and time)
are retained in session memory, without paths. They are cleared on stop.
A separately confirmed scan of one executable on a fixed local drive uses
the existing scan results view and privacy controls; no memory scan or upload.

Kolejny pakiet niewydany: analiza wiadomości nie wymaga nowych uprawnień.
Android czyści pole tekstowe i wynik również po przejściu ekranu w tło.
WWW czyści dane przy opuszczeniu strony; zmiana języka zachowuje jedynie
ostatni lokalny wynik (identyfikatory reguł i wskazówek, bez treści).
Windows przyjmuje wielowierszowy tekst w oknie bez historii edycji i po
analizie zwraca jedynie wynik reguł oraz ewentualnego lokalnego sprawdzenia
listy ostrzeżeń. Limit 8192 jednostek UTF-16 nie powoduje cichego obcinania.
Historia procesów przechowuje dodatkowo czas utworzenia do deduplikacji
tożsamości w RAM; nie przechowuje ścieżek i znika po zatrzymaniu.

Unreleased: Android clears input and result when the screen stops. Web clears
the review and checklist on page exit; locale changes retain only sanitized
local result IDs. Desktop reviews multiline input and returns only analysis
results without raw input history. The size limit is not silent truncation.
Process history retains creation time in RAM for deduplication, not paths.

### Kandydat 0.20.0-beta.1 — automatyczna konfiguracja Windows

Powyższe opisy poprzednich wersji są historyczne. W nowej konfiguracji
jednorazowa zgoda na automatyczne pobieranie oraz lokalne preferencje
włączenia silników zapisywane są w preferences.json jako wartości logiczne
(bez treści plików, adresów analizowanych stron i danych osobowych).
Dostawcy GitHub/ClamAV i CERT Polska widzą IP oraz techniczne metadane żądań,
ale nie otrzymują plików, skrótów badanych plików ani wiadomości.
Paczka oficjalnego ClamAV i rozpakowane pliki przechowywane są lokalnie w
%LOCALAPPDATA%/Security-by-Paker/clamav-engine-1.5.5. Przed podłączeniem
sprawdzamy przypięty SHA-256 archiwum oraz kompletność i integralność plików.
Weryfikacja nie jest izolacją przed innym procesem działającym z tymi samymi
uprawnieniami. Dane sygnatur pobiera wyłącznie oficjalny FreshClam do
oddzielnego cache aplikacji; dozwolone pliki, test baz i ograniczenia prób
pozostają bez zmian. Lista CERT jest w pamięci, zgoda na pobrania jest trwała
i odwołalna. Pozostałe moduły nadal mają osobne zgody i nie uruchamiają się
automatycznie jako monitorowanie. Wyłączenie pobrań nie usuwa lokalnych baz.
