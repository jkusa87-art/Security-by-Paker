# Historia rozwoju (opisy archiwalne)

Tekst poniżej to dawne README do wersji 0.20.0-beta.1. Aktualny opis: [README](../README.md).

> Kandydat rozwojowy 0.20.0-beta.1 — [kontrole gotowości](BETA_READINESS.md). Nie jest wydaniem stabilnym.
Pierwszy **eksperymentalny skaner bezpieczeństwa na żądanie**, a nie pełny
antywirus. Projekt PakerSoft (jkusa87-art). Zostaw włączony Microsoft Defender,
Google Play Protect lub dotychczasowe zabezpieczenia. Brak konta i opłat.

## Windows / Linux (źródła)
Wymaga Python 3.11+ z Tkinter (w oficjalnym instalatorze Python dla Windows
jest to opcja Tcl/Tk). Rozpakuj ZIP i w folderze projektu uruchom
`run-windows.cmd` albo:

```sh
python -m desktop.app
```

Wybierz plik lub folder. Skaner odczytuje dane porcjami i oblicza SHA-256,
porównuje skrót z wbudowanym skrótem testowym EICAR i opcjonalną listą
lokalną. Wyniki są w pamięci, raport JSON zapisuje użytkownik na żądanie.
Program niczego nie usuwa, nie wykonuje plików i nie przesyła ich do sieci.

## Laboratorium AI
Na Androidzie domyślnie wyłączone, w kandydacie desktopowym domyślnie włączane, jeśli dostępne; można wyłączyć. Tryb eksperymentalny. Zaznacz **Laboratorium AI (eksperymentalne)**,
wybierz plik lub folder i zaznacz jego wynik, aby zobaczyć oddzielną analizę
lokalnego modelu. Wynik 0–1 to podobieństwo do syntetycznej klasy profili
o losowym charakterze, **nie prawdopodobieństwo malware**. Wysoki wynik
może dotyczyć zwykłego archiwum, zaszyfrowanego lub skompresowanego pliku,
a niski nie świadczy o bezpieczeństwie. AI Lab nie zmienia werdyktu,
nie usuwa plików i nie łączy się z siecią.

Model rzeczywiście wytrenowano (regresja logistyczna) na 1200 nieszkodliwych
profilach bajtów; niezależnie wygenerowane 400 profili służyło wyłącznie
do kontroli mechanizmu. Wagi są w małym pliku JSON, a inferencja nie wymaga
scikit-learn, internetu ani konta. Na Androidzie użyto tych samych wag
w wygenerowanym kodzie Java. Skaner przetwarza pełną zawartość pliku w
tym samym strumieniu co SHA-256, do 8 MiB w AI Lab; powyżej limitu
bazowe skanowanie działa niezależnie (do własnego limitu). Drobne pliki
poniżej 64 bajtów nie dostają oceny.

```sh
python -m shared --ai-demo "przyklad.txt"
```

[Dokumentacja AI, model card, trening na cechach badawczych](AI_MODEL.md).

Silnik ClamAV: opcjonalny. Zainstaluj ClamAV z oficjalnego źródła i przygotuj
aktualne bazy sygnatur zgodnie z dokumentacją. W programie wybierz
`Podłącz ClamAV` i wskaż **wyłącznie zaufany**, zainstalowany plik
`clamscan.exe` lub `clamscan`. Nie wskazuj pliku pobranego z przypadkowej
strony. Bez silnika brak trafienia skrótu daje status „Nieznany”.

- [ClamAV i aktualizacja baz](https://docs.clamav.net/manual/Usage/SignatureManagement.html)
- [Standard Paker](https://github.com/jkusa87-art/jkusa87-art.github.io/blob/main/STANDARD.md)

Tryb tekstowy:

```sh
python -m shared "przyklad.txt"
python -m shared --hash-list "lista.tsv" --clamav "C:\Program Files\ClamAV\clamscan.exe" --clamav-db "C:\ProgramData\ClamAV\database" "C:\Wybrany folder"
```

Lista TSV (UTF-8): jeden SHA-256 (64 znaki hex), tabulator, etykieta, na
wiersz. Komentarze rozpoczynają się od #. Importowane trafienia oznaczają
„Do weryfikacji”, nie automatycznie wirusa. Nie importuj list niewiadomego
pochodzenia. Lista znanych złych skrótów nie wykrywa nowych wariantów.
Nie dołączono aktualnej bazy malware ani klucza API.

CLI: 0 = każdy plik ma raport bez wykryć; 1 = co najmniej jedno zgłoszone
wykrycie, wpis do weryfikacji lub plik testowy; 2 = nieznany/niepełny/pominięty/
anulowany albo brak wyników. Raport zawiera dowody każdej warstwy.

## Android — kandydat RC25
Natywny interfejs z trzema widokami, wyborem motywu i języka. Skanowanie
wybranych plików przez systemowy selektor SAF: SHA-256, EICAR (test),
51 historycznych wskaźników i opcjonalna trwała lista ręczna. Brak ClamAV,
YARA, sejfu i skanowania zainstalowanych aplikacji na Androidzie. Brak
trafienia oznacza „Nieznany”, a nie potwierdzenie bezpieczeństwa. Jedyny
zadeklarowany dostęp to INTERNET dla opcjonalnych publicznych baz za zgodą;
PHF1 pozostaje wyłączony do konfiguracji klucza wydawcy. Nie żądamy dostępu
do całej pamięci, SMS, mikrofonu, powiadomień ani usług dostępności.
Pakiet `io.github.jkusa87art.security`, versionCode 25, versionName
`0.20.0-beta.1`. Podpisany kandydat testowy przeszedł aktualizację z RC22 na
emulatorze i według właściciela również na fizycznym telefonie. Nie jest
jeszcze publicznym wydaniem. [Android](android/README.md).

## Historia rozwoju (opisy historyczne, nie aktualny stan testów)

## Nowe moduły 0.3

- **Ochrona przed fałszywymi linkami** — rzeczywisty model statystyczny wytrenowany na publicznym zbiorze
  UCI PhiUSIIL. Analiza cech nazwy hosta offline, nie otwiera adresu. Niski
  sygnał nie oznacza bezpieczeństwa. Na zbiorze testowym czułość przy wysokim
  progu to 26,73%, odsetek fałszywych alarmów 1,73%. Nie zastępuje reputacji URL.
- **Ochrona przed oszustwami** — lokalne reguły kontekstowe: BLIK, wymuszanie płatności,
  podszywanie się pod bank i rodzinę, prośba o kod weryfikacyjny, zdalny dostęp.
  Polskie reguły, częściowo angielskie. Nie jest wytrenowanym modelem językowym.
  Tekst wklej ręcznie albo udostępnij z innej aplikacji Android. Brak monitoringu
  w tle. Prośba o pomoc otwiera systemowy wybór odbiorcy z ogólnym komunikatem
  bez treści rozmowy; użytkownik sam wybiera i wysyła.
- **Menedżer haseł** — w wersji 0.3 wyłącznie generator losowych haseł
  16–128 znaków. Brak sejfu, synchronizacji, autofill oraz importu haseł.
  Nie obsługujemy prawdziwych danych logowania na etapie alfa.

CLI (adres lub wiadomość z wejścia standardowego, bez umieszczania w argumentach
procesu): `python -m shared --url-stdin` albo `python -m shared --scam-stdin`.
Odczytaj ograniczenia i dane testowe w [docs/URL_MODEL.md](URL_MODEL.md)
oraz [docs/ANTI_SCAM_AND_VAULT.md](ANTI_SCAM_AND_VAULT.md).

## Stan rozwoju
- Rdzeń Python, CLI: sprawdzone lokalnie na Linux; aktualny rejestr: docs/TESTS.md.
- AI Lab: model wytrenowany i sprawdzony na syntetycznych profilach;
  brak walidacji wykrywania malware; AI URL to ograniczony, eksperymentalny model nazw hostów.
- GUI Tk: kod importowalny; bez testu okna (brak serwera graficznego).
- Adapter ClamAV: testy symulowane, bez zainstalowanego prawdziwego silnika.
- Android: skompilowano i przetestowano sam bezplatformowy moduł Java;
  nie sprawdzono manifestu i zasobów w procesie Android build.
- Brak ochrony w czasie rzeczywistym, kwarantanny, reputacji online, aktualizacji
  baz Paker, skanowania zainstalowanych aplikacji i testów skuteczności malware.
- Nie deklarować jako stabilnej wersji ani nie dodawać do publicznego katalogu,
  dopóki testy i wymagania standardu nie zostaną spełnione.

Plan techniczny i kryteria wydań: [docs/ROADMAP.md](ROADMAP.md).
Wyniki wykonanych testów: [docs/TESTS.md](TESTS.md).

Licencja projektu: GPL-3.0-only (przyjęta zgodnie z rodziną Paker), bez gwarancji.

## 0.4 — analiza APK, podpisane dane i demonstracja webowa
- APK Inspect (desktop oraz CLI): `python -m shared --apk-inspect plik.apk`.
  Ograniczony odczyt katalogu ZIP, bez wypakowywania pliku. Zwraca oznaki
  nieprawidłowej struktury, nie wynik weryfikacji podpisu i nie werdykt malware.
- Weryfikacja podpisanych danych wskaźnikowych Ed25519, opcjonalna biblioteka
  `cryptography` z `requirements-indicators.txt`. Wymaga oddzielnie zaufanego
  fingerprintu klucza, podpisu, manifestu, payload i minimalnej sekwencji.
  Nie pobiera, nie importuje ani nie aktualizuje baz automatycznie.
- Web Anti-Scam: katalog `web/`, reguły tego samego rdzenia eksportowane do
  JavaScript, bez wysyłania tekstu. Wersja publiczna ma zawierać źródła ZIP;
  w pliku szablonu HTML sumę SHA-256 wstrzykuje etap publikacji.
- Szczegóły: [docs/RELEASE_DATA_AND_APK.md](RELEASE_DATA_AND_APK.md).

## 0.5 — polskie nazwy i rozszerzona ochrona przed oszustwami
Nazwy widoczne w polskim interfejsie są po polsku: Ochrona przed oszustwami,
Ochrona przed fałszywymi linkami, Analiza plików APK, Generator haseł,
Menedżer haseł (w 0.5 planowany), Ochrona rodziny (planowana), Ochrona bankowości
i Ochrona przed zdalnym dostępem (obecnie tylko analiza wiadomości).
W angielskim interfejsie nazwy są angielskie. Marka i identyfikatory
techniczne pozostają niezmienione; inne języki używają angielskiego fallbacku
dla nowych modułów.
Nowe sygnały obejmują podejrzane dopłaty do przesyłek, obietnice pewnego
zysku i fałszywe komunikaty o koncie. Wynik zawiera wskazówkę adekwatną
do rodzaju zagrożenia. Decyzje i identyfikatory porad generowane są ze wspólnej
definicji dla Java, Python i JavaScript. Reguły nie rozumieją całej semantyki,
mogą się mylić i nie zastępują samodzielnej weryfikacji.
Przykłady są syntetyczne. Dokumentację schematów i zaleceń sprawdzono w CERT
Polska: https://cert.pl/szybkie-przelewy/ oraz
https://moje.cert.pl/komunikaty/2026/235/niepelne-dane-do-doreczenia-paczki-uwazaj-na-oszustow/
i https://moje.cert.pl/komunikaty/2026/182/prawdziwy-wizerunek-falszywa-inwestycja/.

## 0.6 — testowy Menedżer haseł
Na komputerze dodano osobny proces menedżera haseł z lokalnym szyfrowaniem
kopii `.pakervault` (Argon2id, AES-256-GCM). Obsługuje maks. 200 wpisów,
maskowanie hasła, automatyczną blokadę, zapis nowej kopii oraz odczyt.
Bez synchronizacji, importu przeglądarek, autofill i wersji sejfu na Androida.
Nie nadpisuje plików; starych kopii nie usuwa. **Tylko dane fikcyjne:** brak
niezależnego audytu i testu GUI w rzeczywistym środowisku Windows.
Uruchomienie ze źródeł: `python -m pip install -r requirements-vault.txt`,
następnie przycisk Menedżer haseł albo `python -m desktop.vault_app pl`.
[Ograniczenia, format i dokumentacja](VAULT_PREVIEW.md).

## 0.7 — Ochrona rodziny i Tryb Seniora
- Duże przyciski i większy tekst w polskim/angielskim widoku seniora.
- Sprawdzanie świadomie wklejonej wiadomości oraz sześciopytaniowa lista
  kontrolna rozmowy: Tak / Nie / Nie wiem. Nie jest to analiza audio.
  Nawet brak zaznaczonych sygnałów nie potwierdza bezpieczeństwa.
- Android (źródła): osobny nieeksportowany ekran seniora, zapis jednego
  numeru zaufanej osoby po potwierdzeniu przez użytkownika, możliwość usunięcia
  numeru. Po osobnym potwierdzeniu program otwiera aplikację telefonu (DIAL)
  albo szkic SMS ze stałym tekstem (SENDTO). Użytkownik sam dzwoni/wysyła.
  Bez uprawnień do kontaktów, SMS, połączeń, mikrofonu lub nasłuchiwania.
- Windows/Linux i WWW: lista kontrolna oraz ogólny tekst do ręcznego
  przekazania. Strona niczego nie wysyła ani nie zapisuje. Nie ma
  automatycznego alarmu rodzinnego, zdalnej kontroli ani podsłuchu.
[Zakres i prywatność modułu](FAMILY_PROTECTION.md).

## 0.8 — Monitorowanie folderu (Windows/Linux)
Nowa opcja Monitorowanie folderu: użytkownik wybiera jeden folder (np.
Pobrane), świadomie uruchamia kontrolę i może ją zatrzymać. Istniejące,
nowe oraz zmienione pliki są skanowane po dwóch zgodnych obserwacjach
metadanych. Wykorzystuje te same zaznaczone silniki: SHA-256, wybraną listę
lokalnych skrótów, opcjonalnie zaufany ClamAV i eksperymentalny model AI Lab.
Nie skanuje podfolderów, pomija dowiązania, nieregularne pliki i rozpoznane
obiekty offline. Limit 1000 wpisów i 64 MiB/pliku; 8 plików na cykl.
Nie blokuje uruchamiania, niczego nie usuwa, nie uruchamia się przy starcie
systemu; ostatnie 250 wyników pozostaje wyłącznie w pamięci okna. Bez
ClamAV i własnych aktualnych baz brak trafienia oznacza nieznany stan.
Brak pełnego testu Windows, pełnej ochrony on-access i prawdziwego testu ClamAV.
[Dokumentacja i ograniczenia monitorowania](FOLDER_MONITOR.md).

## 0.9 — Szyfrowana kopia izolacyjna (prototyp)
Z manualnego skanera wybierz wynik „Zgłoszone wykrycie”, „Do weryfikacji”
lub „Plik testowy”, o znanym skrócie SHA-256 i rozmiarze do 16 MiB. Zapis
kopii ponownie weryfikuje bajty i zapisuje je w formacie .paker-isolated
(Argon2id + AES-256-GCM z losową solą i nonce). Nie zmienia oryginału.
Przycisk Sprawdź kopię weryfikuje uwierzytelnienie i skrót bez zapisu
odszyfrowanych danych. Odzyskaj kopię zapisuje po świadomej decyzji nowy
nieszyfrowany plik .paker-recovered, nigdy nie odtwarza oryginalnej nazwy
ani nie uruchamia pliku. Żadnego nadpisywania, automatycznego usuwania czy
przenoszenia. Wymaga opcjonalnego `requirements-vault.txt`; brak fallbacku.
**To nie jest kwarantanna oryginału; tylko nieszkodliwe dane testowe!**
Pozostaw działającą ochronę systemową. [Format i ograniczenia](ISOLATION_COPY.md).

## 0.10 — Analiza plików i opcjonalne reguły YARA
Domyślnie skaner desktop i monitor folderu analizują ograniczony nagłówek
pliku i nazwę. Ostrzeżenia: PE/ELF-podobny nagłówek w pliku nazwanym jak
dokument/multimedia, podwójne rozszerzenia dokument + aktywne rozszerzenie,
oraz znaki zmiany kierunku tekstu w nazwie. To **sygnały do weryfikacji**,
nie rozpoznanie malware; brak sygnału nie oznacza bezpiecznego pliku.
Opcjonalny adapter YARA pracuje na dokładnie tych samych bajtach co SHA-256,
do 16 MiB, w oddzielnym procesie z limitem czasu; tylko świadomie wybrany
plik ASCII .yar/.yara do 128 KiB, bez include/import.
Wymagany osobno zainstalowany `yara-python==4.5.4` w środowisku aplikacji
(`python -m pip install -r requirements-yara.txt`). Przykład wyłącznie
nieszkodliwej reguły: `examples/harmless-demo.yar`. Nie jest bazą zagrożeń.
Przycisk Wczytaj reguły YARA; CLI: `python -m shared --yara-rules examples/harmless-demo.yar plik-testowy.txt`.
Brak silnika lub problem kompilacji powoduje odmowę konfiguracji, brak
dopasowania pozostaje nieznanym stanem, trafienie oznacza do weryfikacji.
**Nie przetestowano rzeczywistego silnika YARA w środowisku autora wydania:
pobranie pakietu zakończyło się timeoutem.** Testy protokołu i symulacji
oraz lokalna analiza nagłówków są wykonane. [Zakres i ograniczenia](DETECTION_LAYERS.md).

## 0.11 — Podpisana baza zagrożeń (Windows/Linux)
Wybierz **Importuj podpisaną bazę** po instalacji opcjonalnego
`requirements-indicators.txt`. Pierwszy import wymaga niezależnie
zweryfikowanego klucza publicznego Ed25519, odcisku SHA-256 i minimalnego
numeru wersji. Kolejne przyjmują tylko ten sam klucz i wyższy numer.
Limit 16 MiB oraz 100 tys. unikalnych skrótów; kontrola podpisu, treści,
terminu ważności i zapisu lokalnego. Po wygaśnięciu baza nie jest używana,
a skan zgłasza niepełną analizę. Trafienia w skanerze i monitorze folderu
wymagają weryfikacji; nie są dowodem malware. Nie dołączono klucza
produkcyjnego ani bazy rzeczywistych zagrożeń. Bez sieci, bez automatycznych
aktualizacji, bez importu na Androidzie. [Format i ograniczenia](SIGNED_FEEDS.md).

## 0.12 — Aktualizacje danych i reputacja domen
**Lista Ostrzeżeń CERT Polska** (Windows/Linux): po świadomym wybraniu
„Włącz listę ostrzeżeń” aplikacja pobiera publiczną listę aktywnych domen
v2, następnie odświeża ją co pięć minut w czasie tej sesji. Dane zostają
w pamięci. Sprawdź link z AI oraz Ochrona przed oszustwami (jawne linki
HTTP(S) w ręcznie wklejonym tekście, do 20) korzystają z lokalnego
zbioru. Dopasowanie domeny lub rzeczywistej domeny nadrzędnej jest
dodatkowym ostrzeżeniem, nie potwierdzeniem oszustwa. IP i nieobsługiwane
nazwy nie są sprawdzane. Brak dopasowania nie oznacza bezpieczeństwa.
Lista wygasa po 5 min od pobrania; brak/awaria źródła są widoczne.
To nie blokowanie DNS, przeglądarki, SMS ani monitor rozmów. Brak
integracji Android/WWW. **Nie ma partnerstwa ani rekomendacji CERT Polska.**

**Aktualizuj podpisaną bazę**: z jawnie wybranego publicznego źródła HTTPS
aplikacja pobiera manifest i podpis, uwierzytelnia je względem wcześniej
lokalnie przypiętego klucza, sprawdza wersję i ważność, dopiero potem
pobiera dane z ustalonej ścieżki. Identyczny aktualny manifest nie
powoduje pobrania TSV ani zmiany lokalnej bazy. Błędne dane nie zastępują
wcześniejszej bazy. Brak produkcyjnego wydawcy podpisanych skrótów.
Oba mechanizmy pobierają dane, nie oprogramowanie. Brak przesyłania
sprawdzanych linków, wiadomości, plików lub skrótów. Pełne połączenie
produkcyjne nie było testowane (ograniczenia sieci środowiska).
[Opis techniczny i ograniczenia](NETWORK_FEEDS.md).


## 0.13 — Lista Ostrzeżeń na Androidzie
- W ekranie sprawdzania adresu i wiadomości można włączyć publiczną Listę Ostrzeżeń CERT Polska.
- Od kandydata 0.20.0-beta.1 jednorazowa, odwoływalna zgoda zapamiętywana lokalnie; pobieranie zbiorcze co 5 minut tylko na widocznych obsługiwanych ekranach. Świeża publiczna lista jest współdzielona w RAM.
- Dopasowanie domen i subdomen odbywa się w pamięci, bez wysyłania treści i adresów użytkownika. Nie ma blokowania stron ani monitorowania innych aplikacji.
- Limit 16 MiB / 250 000 wierszy i do 20 linków w wiadomości. Wygaśnięcie, brak danych oraz nieobsługiwane adresy są jawnie sygnalizowane.
- Testy czystego kodu Java, w tym symulowane odpowiedzi HTTPS. Brak testu rzeczywistej usługi i urządzenia Android w tym środowisku; wydanie źródłowe, nie instalator.
- [Szczegóły i ograniczenia](ANDROID_WARNING_LIST.md).


## 0.14 — Budowanie instalatorów testowych

Wersja źródłowa dodaje osobne punkty wejścia aplikacji GUI i procesów
pomocniczych do pakowania Windows. Skrypty `dev/build_windows.py` i
`packaging/preview.iss` budują niepodpisany instalator testowy x64 z lokalnym
uruchomieniem, testem syntetycznych reguł YARA, modelu, sejfu i sprawdzeniem
instalacji/deinstalacji w środowisku CI. W pakiecie testowym ClamAV pozostaje
niedostępny do czasu audytu integracji z zamrożonym środowiskiem Python;
w źródłach jest bez zmian. Instalacja wyłącznie per użytkownik, bez
automatycznego uruchamiania i bez wyłączania zabezpieczeń systemowych.
Android: kompilacja debug, lint oraz niepodpisany wariant release; tylko
artefakt debug do testów CI, nie do dystrybucji jako aktualizacja.

Wydanie źródłowe nie jest gotowym, podpisanym instalatorem. Wyniki CI należy
sprawdzić przed przypisaniem jakiegokolwiek pliku do katalogu aplikacji Paker.
Szczegóły: [pakiety testowe](BUILD_PREVIEW.md).

## 0.14.1 — Tożsamość plików Windows
Pierwszy przebieg CI 0.14 potwierdził kompilację i lint Androida, lecz
zablokował Windows na testach tożsamości plików. Poprawka używa systemowych
danych uchwytu Windows (numer woluminu, 128-bitowy identyfikator pliku,
rozmiar i czasy zapisu/zmiany) zarówno dla ścieżki, jak i otwartego
deskryptora. Nie pomija kontroli podmiany pliku; brak metadanych oznacza
odmowę. Poprawiono też UTF-8 i JDK 17 w CI.


## 0.15.0 — Opcjonalny ClamAV w instalatorze Windows
Wybierz świadomie zaufany, oddzielnie zainstalowany silnik i katalog jego
aktualnych sygnatur. Silnik nie jest częścią instalatora Paker. Odseparowany
proces Windows przywraca domyślną ścieżkę DLL i używa obiektu Job do
zakończenia drzewa procesów. Nie aktualizujemy bazy samodzielnie. Brak lub
błąd silnika oznacza niepełny skan. Test CI używa wyłącznie nieszkodliwych
sygnatur syntetycznych, nie stanowi pomiaru ochrony przed malware.


## 0.16.0 — Stan baz sygnatur i bezpieczny wynik skanowania
W Windows/Linux wybierz zaufany silnik i katalog jego sygnatur. Przycisk
„Sprawdź bazę sygnatur” pokazuje deklarowaną datę i wersję bazy dziennej.
Sprawdzamy maksymalnie 512 bajtów nagłówka plików main/daily CVD lub CLD;
to kontrola metadanych, nie niezależna weryfikacja kryptograficzna.
Przy braku głównej lub dziennej bazy, podwójnych plikach CVD/CLD,
niepoprawnym nagłówku, przyszłej dacie, bazie daily starszej niż 7 dni
lub zmianie podczas skanowania, brak trafienia oznacza **niepełny skan**.
Trafienie pozostaje widoczne. Silnik musi zgłosić niezerową liczbę
sygnatur i jednoznaczne podsumowanie skanowania. W Windows odmawiamy
uruchamiania z dysków sieciowych/mapowanych lub wymiennych; w Linux
anulowanie zabija grupę procesu. Limit wyjścia jest sprawdzany po rozmiarze
pliku, również gdy silnik jeszcze działa. Przycisk odłączenia silnika
działa bez restartu. Paker nie aktualizuje baz; użyj oficjalnego FreshClam.
Testy nagłówków wykorzystują syntetyczne metadane; test silnika w CI
wykorzystuje prawdziwy ClamAV z nieszkodliwą sygnaturą lokalną, nie pełną
aktualną bazę produkcyjną. Nie zastępuje używanego antywirusa.


## 0.17.0 — Niezawodność skanowania i raport kompletności
Skaner ogranicza liczbę odwiedzonych elementów (50 000, również puste
foldery) niezależnie od limitu 10 000 wyników i głębokości 64. Sygnalizuje
pusty wybór, zmianę katalogu w trakcie przeglądania i pomija ujawnione
atrybutami Windows pliki niedostępne lokalnie; nie gwarantuje zachowania
każdego dostawcy chmurowego. Przed i po analizie sprawdzamy tożsamość
pliku także dla skanu samych skrótów. Awaria lub nieprawidłowa odpowiedź
warstwy nie usuwa niezależnego trafienia; skan kolejnych plików trwa.
Błąd eksperymentalnego modelu AI pozostaje oddzielony od werdyktu.
Raport JSON zachowuje schemat 1 i dodaje podsumowanie liczby skrótów,
stanów i niepełnych wyników; nie jest to dowód bezpieczeństwa. GUI
pokazuje podsumowanie PL/EN i stan niepełnego skanu. Wiersz poleceń
wymaga jawnego katalogu sygnatur `--clamav-db` wraz z `--clamav`.
Nie pobieramy automatycznie plików z chmury ani baz antywirusowych.
Kontrole metadanych ograniczają zwykłe wyścigi; nie są pełnym sandboxem.

## 0.18.0 — Opcjonalna aktualizacja ClamAV (Windows)

Po świadomym wskazaniu oficjalnego ClamAV można wybrać osobny lokalny
katalog `%LOCALAPPDATA%\Security-by-Paker\clamav-managed` lub wcześniej
przygotowaną zewnętrzną bazę. Przycisk **Aktualizuj ClamAV** wymaga zgody
na pobranie publicznych sygnatur przez zainstalowany obok `freshclam.exe`.
Po sukcesie FreshClam i kontroli aktualności nagłówka Paker przełącza
skaner na własny katalog. Nie zmienia wskazanej zewnętrznej bazy.
Autoaktualizacja jest opcjonalna i tylko w czasie otwartej sesji (co
najmniej sześć godzin między próbami, 24 godziny po błędzie/anulowaniu).
Nie uruchamiamy usługi, nie instalujemy silnika, nie obchodzimy ograniczeń
CDN. FreshClam testuje bazy według własnego mechanizmu; kontrola Paker
nie jest ich uwierzytelnieniem kryptograficznym. Po przerwaniu mogą
pozostać pliki robocze; aplikacja odmawia aktualizacji przy nieznanych
plikach zamiast je usuwać. Brak automatycznej dystrybucji i podpisu
produkcyjnego. Android nie ma tego modułu.

## 0.19.0 — Niezawodność aktualizacji i monitorowania

Aktualizator Windows rozróżnia czas, nadmiar logu, ograniczenie dostawcy,
lokalny okres oczekiwania oraz uszkodzoną strukturę katalogu/stan.
FreshClam działa z opcją ograniczającą raportowanie postępu, zachowując
kody błędów. Przed dostępem do sieci worker zapisuje stan oczekiwania
w osobnym małym pliku lokalnym; awaria/anulowanie nie pozwala na natychmiastowe
ponawianie prób po ponownym otwarciu programu. Nie zastępuje to mechanizmu
cooldown FreshClam. Po powodzeniu i aktualności nagłówka można użyć
także niezmienionej bazy; nie nazywamy tego nowym pobraniem.

Monitor jednego wybranego folderu ponawia przejściowe błędy odczytu/silnika
najwyżej dwa razy (30 i 120 s), bez ponawiania stałych ograniczeń i bez
blokowania wykonania pliku. Zmiana tożsamości pliku resetuje jego kolejkę.
Widok PL/EN sygnalizuje liczbę oczekujących na ponowienie.

## Zmiany deweloperskie — jeszcze niewydane

- Eksperymentalny monitoring procesów Windows na żądanie, bez usługi w tle,
  bez pamięci procesów, linii poleceń, automatycznego skanowania plików ani blokowania.
- Wskazówki dotyczą znanych nazw narzędzi zdalnej pomocy, domyślnego katalogu
  pobranych plików, katalogów tymczasowych i systemowych nazw poza spodziewaną
  lokalizacją. Nie są werdyktem zagrożenia. PID wraz z czasem utworzenia
  rozróżnia obserwacje. Lista ograniczona; nie wykrywa wszystkich krótkotrwałych
  procesów ani nie potwierdza aktywnego zdalnego połączenia.
- Przy ręcznej analizie wiadomości o zdalnym dostępie świeża obserwacja
  takiej nazwy może pokazać dodatkową wskazówkę. Nie jest to dowód powiązania
  procesu z wiadomością. Po zatrzymaniu dane lokalne są czyszczone z widoku.
- Rozwój w osobnej gałęzi; bez nowego instalatora ani wydania po każdej zmianie.

### Kolejny pakiet prac — kontrola procesów i antyoszustwa

- Rotacja kolejności odczytu zwykłych procesów, ograniczony priorytet znanych
  nazw i ostrożniejsza identyfikacja nowych obserwacji przy niepełnym odczycie.
- Dwie dodatkowe wskazówki: pliki wykonywalne przypominające dokumenty
  (np. podwójne rozszerzenie) oraz domyślne ścieżki Autostartu. To heurystyki,
  nie wykrycia złośliwego oprogramowania.
- Wyszukiwanie po nazwie/PID, filtrowanie, sortowanie i maksymalnie 50 skróconych
  wskazań w pamięci otwartej sesji (bez ścieżek w historii).
- Po 12 sekundach bez świeżych danych wskazanie staje się nieaktualne.
  Użytkownik może oddzielnie zatwierdzić skan pojedynczego pliku z dysku stałego;
  program sprawdza PID, czas utworzenia i ścieżkę przed odczytem i po nim.
  Skan nie potwierdza zawartości załadowanej pamięci ani nie blokuje procesu.
- Antyoszustwa PL/EN na Windows, Androidzie i WWW rozpoznają więcej próśb
  o zdalny dostęp, połączenie, udostępnienie ekranu i wyłudzenie danych
  uwierzytelniających wraz z konkretną instrukcją postępowania.
  Analiza pozostaje lokalna i uruchamiana ręcznie, bez czytania komunikatorów.

## Kolejne 50 zmian (niewydane)

Dodano 20 scenariuszy antyoszustw PL/EN, dziesięć rozszerzeń kontroli nazw
i nagłówków plików oraz ulepszenia ręcznej analizy wiadomości, w tym
wielowierszowe pole Windows, limity długości, osobne wskazówki i czyszczenie
danych w aplikacji Android i demo WWW. Pełny zakres: [50 zmian](DEVELOPMENT_BATCH_50.md).
Są to reguły i wskazówki do sprawdzenia, nie potwierdzone wykrycia zagrożenia.
Kolejna wersja nie jest wydawana w tym pakiecie.

## Kandydat 0.20.0-beta.1 — automatyczne przygotowanie ochrony (Windows)

Przy pierwszym uruchomieniu lokalne reguły startowe YARA oraz eksperymentalne
Laboratorium AI są domyślnie włączane, jeśli ich komponenty są dostępne.
Reguły startowe dają tylko sygnały do sprawdzenia, nie potwierdzają złośliwości.
SHA-256 i test EICAR zawsze działają lokalnie. Po jednorazowej, odwołalnej
zgodzie program sam pobierze przypiętą oficjalną paczkę Windows x64 ClamAV
1.5.5 z GitHub, sprawdzi SHA-256, nazwy plików i zawartość całej paczki,
rozpakuje pakiet z zachowaniem układu dostawcy (bez symboli debugowania),
a następnie użyje FreshClam do przygotowania osobnego lokalnego katalogu baz.
Pobranie może trwać kilka minut; nie potrzeba administratora ani ręcznej
instalacji ClamAV. Przypięty silnik weryfikowany jest ponownie przed podłączeniem
w kolejnych sesjach. Nową wersję silnika dostarcza kolejna zweryfikowana
aktualizacja aplikacji. Bazy aktualizowane są przez FreshClam zgodnie z limitami
dostawcy i trwałym okresem oczekiwania po nieudanej próbie. Lista Ostrzeżeń CERT
Polska jest pobierana zbiorczo i odświeżana podczas otwartej aplikacji.
Odmowę lub wyłączenie automatycznego pobierania program zapamiętuje;
można zmienić decyzję w „Silniki i bazy”. Brak internetu, nieaktualne bazy,
błąd instalacji i odrzucenie cache nie są przedstawiane jako pełna ochrona.
Nie ma produkcyjnego podpisanego kanału własnych skrótów; pozostaje świadomy
import z przypiętym kluczem. Nie włączamy automatycznego skanowania prywatnych
danych, usług, monitorowania ani blokowania. Pozostaw obecny antywirus aktywny.

Interaktywny instalator domyślnie zaznacza uruchomienie aplikacji po
zakończeniu instalacji. Można je odznaczyć; instalacja cicha nie uruchamia okna.
