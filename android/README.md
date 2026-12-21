# Android — kandydat 0.20.0-beta.1 (RC25, versionCode 25)
Natywny projekt Java, Android SDK 35, JDK 17, Gradle 8.9 / AGP 8.7.3.
Pakiet `io.github.jkusa87art.security`; do wewnętrznych testów można użyć
`gradle :app:assembleDebug` z tego folderu. Debug nie jest podpisem wydania.
Skanuje wyłącznie strumień pliku wybranego w systemowym selektorze.
51 historycznych wskaźników SHA-256, test EICAR i lokalna lista ręczna
(od versionCode 24 w prywatnym katalogu no-backup, jej zastąpienie lub usunięcie
wymaga działania użytkownika). Bez ClamAV, YARA, skanowania zainstalowanych
aplikacji i gwarancji wykrywania malware. Brak trafienia = Nieznany.
INTERNET służy wyłącznie opcjonalnej Liście Ostrzeżeń CERT Polska i konfiguracji
PHF1; osobna zgoda, PHF1 nieaktywny bez klucza wydawcy. Brak innych uprawnień
w manifeście. Dostawca dokumentów może niezależnie udostępniać pliki z chmury.
14 zasobów językowych z ręcznym wyborem lub ustawieniem systemowym, motyw
jasny/ciemny/systemowy; brakujące tłumaczenia mogą korzystać z angielskiego.
Opcjonalne AI Lab jest modelem syntetycznych profili, nie werdyktem malware.
Aktualny kandydat przechodzi pełne CI Android API 35 (build, lint, testy UI,
przechowywania, transportu i baz). Podpisany RC25 przeszedł aktualizację z RC22
na emulatorze i właściciel potwierdził aktualizację bez odinstalowania na telefonie.
Nie jest wydaniem publicznym; fizyczne testy skanu i analizy wiadomości oraz
pozostałe bramki wydania wymagają potwierdzenia. [Stan](../docs/BETA_READINESS.md).

## Historia rozwoju (opisy historyczne)

0.3: AI Link uses the bundled numerical model on ASCII hostnames (IPv6 and raw
Unicode refused on Android; Punycode accepted). Anti-Scam opens when the user
pastes or shares text, then explicitly analyzes it. Help sharing uses a fixed
generic message and system chooser. A local generator uses SecureRandom.
No password vault, background monitor, new sensitive permissions or network.
New module UI is Polish and English (other languages fall back to English).
No full Android build or device test yet.

0.5: Polish and English names and advice resources are generated from the same
source as the desktop and web UI. Rule conditions, advice IDs and limits are
shared with Python and JavaScript. No new permissions or background monitoring.

0.6: desktop-only experimental vault; Android remains a generator and scanner.
No new permissions, vault synchronization or Android credential access.

0.7: manual senior/family screen and local trusted number, confirmation before
opening the system dialer or SMS composer. No direct calls, automatic sending,
new permissions or background monitoring. APK/device verification pending.

0.14: compile/lint/debug and unsigned release build in CI; debug certificate is disposable, not a production update signature. Partial locales intentionally fall back to English.

## Zasada aktualizacji APK (od kandydata z versionCode 22)
Pilota (.pilot) i produkcję podpisujemy odrębnymi, stałymi, chronionymi kluczami.
`assemblePilot` i `assembleRelease` pozostają niepodpisane; debug jest wyłącznie
do wewnętrznych testów. Nie wolno dystrybuować APK podpisanego losowym debugowym
kluczem ani przechowywać prywatnego klucza w źródłach, artefaktach lub cache CI.
Przed każdą dystrybucją sprawdzić rzeczywiście wydane poprzednie APK i kandydata:
`python dev/verify_android_upgrade.py --tools /path/to/build-tools/35.0.0 --channel pilot --certificate-sha256 PIN previous.apk candidate.apk`.
PIN to niezależnie zatwierdzony odcisk certyfikatu kanału; nie odczytujemy go
automatycznie z kandydata. Potem instalacja `adb install -r` i kontrola zachowania
danych, ustawień i uprawnień. Weryfikacja rzeczywistej aktualizacji podpisanego RC22→RC25 w CI zakończyła się
sukcesem; publiczne wydanie nadal wymaga weryfikacji kompletnego kandydata. Piloty 21 podpisane różnymi kluczami jednorazowymi nie
są aktualizowalne przez nowy klucz; nie obchodzić zabezpieczeń Androida.
