# Ochrona AI by Paker – kandydat do kontrolowanego pilota 0.20.0-beta.1

Nie jest to stabilny antywirus ani zamiennik ochrony systemowej. Numer wersji
pozostaje bez zmian podczas wewnętrznych poprawek. Kandydat ma odświeżony
interfejs desktopowy i nie zmienia logiki detekcji ani uprawnień Androida.

## Tekst roboczy karty produktu

**PL – Ochrona AI by Paker (beta)**
Lokalny skaner bezpieczeństwa i narzędzia pomocnicze. Sprawdzaj wybrane pliki,
foldery, adresy URL i podejrzane wiadomości. Korzystaj z opcjonalnych silników
lokalnych, listy ostrzeżeń CERT Polska (po wyraźnej zgodzie), generatora haseł
i eksperymentalnego sejfu. Funkcje AI są eksperymentalne i nie stanowią
gwarancji bezpieczeństwa. Aplikacja nie zastępuje zainstalowanego antywirusa,
nie zapewnia ochrony całego urządzenia w czasie rzeczywistym i nie przechwytuje
automatycznie wiadomości ani rozmów telefonicznych.

**EN – AI Security by Paker (beta)**
Local security scanner and supporting tools. Review selected files, folders,
URLs and suspicious messages. Optional local engines, opt-in Polish CERT
warning list, password generator and experimental vault. AI features are
experimental and do not guarantee safety. This app does not replace an
installed antivirus, provide device-wide real-time protection, or
automatically intercept messages or telephone calls.

## Bramka dystrybucji

- Źródła i artefakty: dokładny SHA-256, jawne rozróżnienie testu i produkcji.
- Windows: rzeczywisty build x64, źródła na Python 3.15, skan w spakowanej
  aplikacji, instalacja, ponowna instalacja i bezpieczna dezinstalacja.
  MSIX z tożsamością rozwojową nie jest zgłoszeniem do Store.
- Microsoft Store: użyć tylko rzeczywistej tożsamości i Publisher
  przypisanych temu produktowi w Partner Center. Nie wymuszać zaufania
  ani nie podpisywać wydań testowym certyfikatem.
- Android: zachować package ID i historię podpisu produkcyjnego; sprawdzić
  instalację/aktualizację na fizycznym urządzeniu oraz Play Protect.
- Testy fizyczne Windows 10/11 i Android, sprawdzenie baz i niezależna ocena
  skuteczności, prywatności, bezpieczeństwa i licencji; wyniki syntetyczne
  nie dowodzą skuteczności antywirusowej.
- Publiczny katalog Menedżera Paker pozostaje bez automatycznych pobrań,
  dopóki dla danej platformy nie istnieje zweryfikowany artefakt i zapis
  decyzji o dopuszczeniu. Nie zmieniamy konfiguracji ochrony systemu.
