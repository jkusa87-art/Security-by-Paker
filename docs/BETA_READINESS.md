# Ochrona AI by Paker – kontrole gotowości

> Aktualizacja 22.12.2026: właściciel polecił wydać 0.21.0-beta.1 jako publiczną wersję beta (wydanie wstępne, poza stabilnym kanałem Menedżera). Zmiany i ograniczenia: [ZMIANY_0.21](ZMIANY_0.21.md). Warunki stabilnego wydania poniżej nadal obowiązują.

## Stan 0.20.0-beta.1

**Nie jest to wydanie produkcyjne ani zamiennik działającego antywirusa.**
Zweryfikowane źródła przeniesiono do dedykowanego repozytorium
`jkusa87-art/AI-Security-by-Paker` i scalono do main. Aktywny katalog,
publiczne wydania oraz dotychczasowe klucze podpisujące pozostają nienaruszone.

| Kontrola | Realizacja / warunek przed wydaniem |
|---|---|
| 1. ClamAV | Adapter uruchamia jawnie wybrany silnik. CI pobiera oficjalne przypięte wydanie 1.5.5 i sprawdza nieszkodliwą sygnaturę oraz ostrożny wynik bez aktualnej bazy. |
| 2. YARA | Przypięty yara-python, kontrolowany lokalny silnik z limitami i testem faktycznego dopasowania w spakowanej aplikacji. Reguła CI nie jest produkcyjną bazą malware. |
| 3. Aktualizacje | Obsługa FreshClam, sprawdzanie lokalnej bazy, zgoda na publiczną listę CERT i testy podpisanych danych. Poprzedni realny test CDN nie powiódł się (50680074399); nie ponawiamy natychmiast. Brak produkcyjnego podpisanego kanału danych. |
| 4. Detekcja | dev/beta_quality.py: 160 zwykłych i 10 podejrzanych syntetycznych nazw plików oraz przykłady wiadomości. Wymagana niezależna ocena skuteczności i fałszywych alarmów. |
| 5. Wydajność | Pomiar lokalnego skanowania syntetycznego, ograniczenia rozmiaru/czasu, lżejsze odświeżanie GUI. Wymagane pomiary z prawdziwymi silnikami i na słabszych urządzeniach. |
| 6. Windows | CI Windows Server 2022 x64: źródła, GUI 14 języków × 3 motywy, spakowane silniki, instalacja, ponowna instalacja i bezpieczna dezinstalacja NSIS. Wymagane osobne Win10/11. |
| 7. Android | Zachowana tożsamość pakietu; CI kompilacja, lint, testowy podpis i emulator, aktualizacja z poprzedniego debug APK. Nie zastępuje testu na fizycznym telefonie ani sprawdzenia Play Protect. |
| 8. Prywatność | Bez wysyłania plików lub wiadomości; Android tylko INTERNET, brak dostępu do SMS, mikrofonu, powiadomień i Accessibility. Wyraźny wybór przy pobraniu publicznej listy. Bez automatycznego alarmu rodzinnego. Przegląd kodu i testy nie są niezależnym audytem. |
| 9. Instalacja | NSIS MUI2, 14 języków, instalacja per-user, odrębna tożsamość testowa, zachowanie cudzych plików, SHA256, plik wykazu zależności. Produkcyjne klucze i zgodność podpisów niezweryfikowane. |
| 10. Dystrybucja | wpis-do-apps.json jest wyłącznie szkicem (bez platform i pobrań). Publiczna publikacja jest zablokowana do przejścia kontroli. |

## Zgodność rodzinnego wyglądu
Nazwy PL/EN i 12 pozostałych języków, tryby systemowy/jasny/ciemny,
wspólne sterowanie językiem/motywem/ustawieniami i odnośniki do katalogu i
zgłoszeń. Na Androidzie przyciski 36dp, na Windows natywne kontrolki Tk,
w wersji WWW rodzinny skrypt motywu. Nie zmieniano ikon innych aplikacji;
dodano grafikę otrzymaną od właściciela (statyczna klatka 01, 5-klatkowa animacja WebP do katalogu). Strona analizatora nie pobiera
dynamicznych bannerów – sieć pozostaje zablokowana, linki otwierane jawnie.
Nazwy i nawigacja są lokalizowane; niektóre specjalistyczne komunikaty
korzystają z istniejącego fallbacku EN.

## Warunki blokujące
Zaliczenie wszystkich testów kandydata, testy Win10/11 i fizycznego Androida,
sprawne legalne źródło produkcyjnych sygnatur, zweryfikowany kanał podpisanych
aktualizacji, niezależna ocena detekcji i prywatności, produkcyjne podpisy oraz kompatybilność instalacji. Nie wyłączać Play Protect,
Defendera ani innych zabezpieczeń. Nie deklarować automatycznego monitorowania
komunikatorów lub rozmów, blokowania aplikacji zdalnych ani pełnej ochrony
w czasie rzeczywistym, zanim takie moduły nie zostaną rzeczywiście wdrożone.


## Najnowsze potwierdzone kontrole (21.12.2026)

- Migracja źródeł: PR #1, commit po scaleniu `6403a6f1011049cdffb6c5b80f2fbd7883e12266`.
  Pełne CI Windows/Linux/Android: przebiegi 50860394449 i 50860691492.
- Przygotowanie offline klucza PHF1: PR #3, commit po scaleniu
  `143bd34c5724e5621f8c89c5581dee4118ec5819`. Pełne CI: 50861874957 i
  50861881707, oba zaliczone. Nie utworzono klucza produkcyjnego.
- Podpisany RC25 (test-only): Paker-Menedzer run 50812231419; APK SHA-256
  `199a311e63e06be70c1ed6bd48103c25794d42ff37cdd6d8846d8d99aadb81a0`,
  nieprzebudowywany do tej kontroli. Test emulatora: rzeczywisty upgrade RC22→RC25,
  identyczny niezależnie przypięty certyfikat, zachowana zgoda CERT, poprawny
  package ID, versionCode 25, INTERNET i brak flagi debuggable. Właściciel
  potwierdził aktualizację na telefonie bez odinstalowania. Nie potwierdzono
  niezależnie certyfikatu na fizycznym urządzeniu; skan i Anti-Scam wymagają testu.
- Windows: rzeczywiste testy ClamAV i YARA na syntetycznych danych w instalatorze
  oraz testy blokady plików, reinstalacji i dezinstalacji. NSIS/MSIX bez podpisu
  produkcyjnego; brak fizycznego testu tego dokładnego instalatora na Win10/11.
- Lokalny pełny zestaw z narzędziem PHF1: 493 testy, 481 zaliczonych, 12 pominiętych,
  0 błędów. To nie jest niezależny pomiar skuteczności ochrony.

## Minimalna sesja testowa na fizycznym Androidzie (dotychczasowy RC25)

Nie wyłączaj Play Protect, nie odinstalowuj aplikacji i nie wykorzystuj
prawdziwych kodów, wiadomości, haseł ani danych osobowych. Nie instaluj nowego
APK do tego testu — chodzi o już zainstalowany podpisany RC25.

1. Skanowanie → Wybierz pliki: wybierz nieszkodliwy lokalny plik tekstowy,
   np. samodzielnie utworzony `paker-test.txt`. Oczekuj wyniku „Nieznany”,
   rozmiaru, szczegółów i braku awarii (brak trafienia nie jest zapewnieniem
   bezpieczeństwa). Nie zmieniaj swojej importowanej listy skrótów.
2. Narzędzia → Sprawdź podejrzaną wiadomość → wklej przykładowy fikcyjny tekst:
   „Hej, podeślesz mi kod BLIK? Muszę pilnie zapłacić. Oddam wieczorem.”
   Oczekuj silnych sygnałów oszustwa i zalecenia niezależnej weryfikacji.
   Nie wysyłaj tej wiadomości nikomu i nie podawaj prawdziwego kodu.
3. Opcjonalnie wpisz zwykły tekst „Spotkajmy się jutro o 15:00.”; oczekuj
   braku rozpoznanego wzorca, nie deklaracji bezpieczeństwa. Opuść ekran;
   tekst i wynik powinny zostać wyczyszczone.
4. Zmień motyw i język, wróć do Skanowanie oraz Bazy. Sprawdź, czy ustawienia
   CERT zachowały się po ponownym uruchomieniu. Nie wymuszaj pobierania.

Zapisz tylko PASS/FAIL dla pozycji, model urządzenia i wersję Androida (bez
ścieżek, numerów telefonu, prywatnej treści czy zrzutów chronionych ekranów).
Nie wymagamy dezaktywacji FLAG_SECURE. Ta próba nie jest testem skuteczności
na rzeczywistych zagrożeniach. Wszystkie osobne bramki produkcyjne nadal obowiązują.
