# Ochrona AI by Paker – 0.20.0-beta.1 (kandydat rozwojowy)

**Nie jest to wydanie produkcyjne ani zamiennik działającego antywirusa.**
Ta wersja jest gromadzona w gałęzi ai-security-development; stabilny katalog,
strona, aktualizacje i podpisy produkcyjne pozostają nienaruszone.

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
