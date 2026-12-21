# Droga do AI Security by Paker 1.0
Cel: niezależny bezpłatny produkt offline z opcjonalnymi dodatkami reputacyjnymi,
wielowarstwowym wykrywaniem oraz mierzalną skutecznością. Nie obiecujemy
przewagi nad innymi antywirusami bez niezależnych testów.

## Warstwy
| Warstwa | Stan alfa | Cel |
|---|---|---|
| SHA-256, EICAR, lokalna TSV | działa | podpisane, wersjonowane i licencjonowane aktualizacje IOC, termin ważności i wycofywanie |
| ClamAV | adapter desktop; symulowane testy | prawdziwe testy, jawna świeżość bazy, lokalny clamd dla wydajności |
| YARA / YARA-X | 0.10: opcjonalny adapter YARA, test protokołu, rzeczywisty silnik niedostępny w środowisku testowym | wyłącznie zatwierdzone reguły, limit czasu i pamięci |
| Android APK | plik wybierany przez SAF, hash | struktura, podpis certyfikatu, uprawnienia, split APK; ostrożna analiza statyczna |
| Reputacja URL | AI Link: model tekstowy hosta; brak reputacji | lokalna/zakontraktowana baza, ochrona prywatności, bez pobierania adresu na próbę |
| VirusTotal / MetaDefender | wyłączone, brak połączeń | tylko legalnie licencjonowane adaptery, najpierw skrót, osobna zgoda przed każdą transmisją |
| AI Lab / uczenie maszynowe | 0.2: model syntetyczny, wspólny runtime Python/Java; oddzielna ocena | walidacja EMBER2024, ocena błędów i podpisy modeli; dopiero potem sygnał bezpieczeństwa |
| Heurystyka i klasyfikacja malware | 0.10: lokalne sygnały nazw oraz nagłówków, bez walidacji skuteczności malware | mierzalne reguły, wyjaśnienie dowodu, odróżnienie PUA/heurystyki od sygnatur |
| Ochrona w czasie rzeczywistym | 0.8: monitoring jednego wybranego folderu desktop, okresowy, bez blokowania przed uruchomieniem | niezależnie audytowane mechanizmy OS; bez wyłączania Defender, SmartScreen, Play Protect |
| Kwarantanna | 0.9: szyfrowana kopia i weryfikacja/odzyskiwanie; oryginał pozostaje na miejscu | autoryzacja użytkownika, weryfikacja tożsamości pliku, bezpieczne odzyskiwanie bez wykonywania |
| Anti-Scam | lokalna analiza ręcznie przekazanego tekstu, reguły kontekstowe | testy semantycznego modelu, zgodne z OS opcjonalne alerty |
| Menedżer haseł | generator i testowe zaszyfrowane kopie desktop 0.6; brak audytu | oddzielony i audytowany sejf, autofill, passkeys |
| Asystent Paker | niezaimplementowany | wyłącznie do wyjaśnienia wyników i bezpiecznych funkcji zarejestrowanych |

## Etapy i bramki wydania
1. 0.1: wspólny model wyników, tryb offline, UI prototypowe, testy podstawowe.
2. 0.2: wykonano AI Lab, trening syntetyczny i testy zgodności platform.
   Nadal wymagane pomiary z prawdziwym ClamAV, benchmark malware,
   dedykowany proces skanowania z ograniczeniami zasobów i podpisane aktualizacje;
   instalacja Windows i build Android, przeprowadzone testy GUI i urządzeń.
3. 0.3: wykonano AI Link, lokalne reguły Anti-Scam, generator haseł.
   Następnie APK analysis, YARA, kontrola wersji i cofania baz; wydajność i duże
   archiwa. Widoczność zainstalowanych aplikacji dopiero po uzasadnieniu,
   deklaracji zgodnej z zasadami Androida i Google Play, bez przesyłania listy.
4. 0.4: URL/reputacja. Uzgodnić licencje i limity; jawny stan offline/timeout,
   brak kluczy w repozytorium i APK, bez wycieku skrótów czy nazw plików.
   Publiczne API VirusTotal nie może służyć jako substytut antywirusa:
   https://docs.virustotal.com/reference/intro/getting-started .
   Nie wykupujemy usług ani nie przekazujemy danych na podstawie tego planu.
5. 0.5: kwarantanna z możliwością przywracania, odmowa przy niepewnej tożsamości
   plików, potwierdzenia, testy zablokowanych plików, braku miejsca i błędów.
6. 0.9: rozsądna ochrona on-access na Windows po odrębnym audycie,
   bez sterowników jądra na etapie alfa; testy regresji, fałszywych alarmów,
   skuteczności na kontrolowanym zbiorze, odporności parserów i pod obciążeniem.
7. 1.0: podpisane binaria i manifesty, NSIS MUI2, klucz Android w sekretach
   wydawcy, zachowanie identyfikatora pakietu; SHA256SUMS, stabilne nazwy
   artefaktów, test instalacji/aktualizacji/deinstalacji, dopiero potem katalog.

## Model decyzji
- `detected`: silnik raportuje dopasowanie sygnatury; może to być fałszywy alarm.
- `review`: lista lokalna, heurystyka, zaszyfrowany lub limitowany obiekt.
- `test`: kontrolowana sygnatura testowa.
- `no_detections`: silnik zgłosił brak wykryć dla tego przebiegu, nie gwarancja.
- `unknown`: brak silnika i brak trafienia znanego skrótu.
- `incomplete`: błąd, niepotwierdzony przebieg, zmiana pliku lub limit zbioru.
- `skipped`: nieobsługiwany lub nadmiernie duży plik, link.
- `cancelled`: operację przerwano.
Priorytet wykrycia nie zaciera stanu innych warstw; raport przechowuje dowody.
AI Lab oraz modele research mają status eksperymentalny i pozostają poza agregacją.
Nie wolno używać wyników jako dowodu, że plik jest bezpieczny do uruchomienia.

## Znane ryzyka i ograniczenia prototypu
- Nie jest odpornym sandboxem; zewnętrzny ClamAV działa z uprawnieniami
  zwykłego użytkownika. Nie uruchamiać aplikacji jako administratora.
- Weryfikacja metadanych wykrywa typowe zmiany w trakcie skanowania, nie
  daje kryptograficznej gwarancji tożsamości w przypadku wyścigów ścieżek
  i świadomego przeciwnika na tym samym komputerze.
- Brak własnej aktualnej bazy złośliwych skrótów; lista EICAR to test.
- Skanowanie ClamAV osobno dla każdego pliku jest kosztowne. Jego świeżość
  nie jest niezależnie potwierdzana przez prototyp.
- Wybór motywu systemowego desktop śledzi Windows; Linux używa jasnego jako
  fallback. Android podąża za systemem, ręczny wybór jeszcze nie istnieje.
- 14 języków ma teksty głównego UI; komunikaty systemowe, techniczne
  kody dowodów, dialog wyboru/exe i część etykiet pozostają w języku
  systemu lub angielskim. Nie wykonano korekty native speakerów.
- Nie gotowe: standardowy pasek okrągłych przycisków, wspólne ikony,
  baner, NSIS, ręczne ustawienia Androida, integracja katalogu i asystenta.
- Baner/aktualizacje muszą respektować tryb offline i transparentność
  bezpieczeństwa; nie wprowadzimy stałego połączenia w alfa.

## Bezpieczne wydania
Wymagany audyt dostawców, licencji, podpisów i SBOM. Testy z próbkami tylko
w izolowanej autoryzowanej infrastrukturze; na obecnym etapie wyłącznie
nieszkodliwe dane, hash EICAR i symulacje. Testy wydajności i skuteczności
przed jakimikolwiek marketingowymi porównaniami do ESET/Bitdefender/Defender.

## 0.5.0-alpha
Wdrożono spójne polskie i angielskie etykiety, dodatkowe reguły płatności
i generowane warunki decyzyjne dla trzech runtime. W produkcji nadal wymagane:
testy na reprezentatywnych danych oszustw, ocena błędów, podpisane instalatory,
osobny audyt sejfu i zgodność z zasadami Androida przed jakimkolwiek
opcjonalnym dostępem do powiadomień. Brak monitorowania w tle.

## 0.6.0-alpha
Dodano testowe zaszyfrowane kopie desktopowego menedżera haseł, osobny proces,
walidację formatu, odmowę nadpisania i blokadę bezczynności. Produkcyjne
przechowywanie prawdziwych danych pozostaje poza zakresem do czasu audytu
i testów systemowych; preferowane pozostaje rozważenie audytowanego formatu
interoperacyjnego. Następny etap: testy GUI i Androida, integracja certyfikowanej
dystrybucji oraz ochrona rodziny bez przekazywania treści rozmów.

## 0.7.0-alpha
Wdrożono Tryb Seniora, ręczne sprawdzenie rozmowy i ogólny komunikat pomocy,
oraz źródła Androida do lokalnej konfiguracji zaufanego numeru i otwierania
systemowej aplikacji telefonu/SMS po potwierdzeniu. Nie dodano żadnych
uprawnień ani monitoringu. Następne etapy: testy urządzeń i dostępności,
ocena rzeczywistych fałszywych alarmów, ewentualny tryb głosowy wyłącznie
na wyraźne polecenie i po testach, bez przekazywania treści rozmów.

## 0.8.0-alpha
Wdrożono opcjonalne okresowe monitorowanie pojedynczego folderu, lokalnie
w procesie desktopowym. Nie zastępuje on-access, nie zatrzymuje procesu
uruchamiania pliku, nie jest usługą i nie wymaga administratora. Przyszłe
real-time: audyt mechanizmu Windows (np. zdarzenia zmian katalogu z
odtwarzaniem po przepełnieniu bufora i pomiarami obciążenia); pełna integracja
z systemem tylko przez udokumentowane uprawnienia i zewnętrzny audyt.

## 0.9.0-alpha
Dodano szyfrowaną kopię izolacyjną z weryfikacją skrótu, uwierzytelnionym
formatem, sprawdzeniem bez zapisu odszyfrowanej treści i opcjonalnym
odzyskiwaniem do niestandardowego rozszerzenia. Nie zmieniamy oryginału.
Następny etap prawdziwej kwarantanny wymaga udowodnienia tożsamości
obiektów przez uchwyty systemowe i atomowej zmiany stanu bez utraty danych,
audytu oraz testów Windows na NTFS. Nie wdrażamy ukończonej na ślepo
operacji usuwania po porównaniu ścieżki czy skrótu.

## 0.10.0-alpha
Wdrożono domyślne sygnały nazw/nagłówków PE-like/ELF-like, z osobną
ewidencją i bez automatycznego werdyktu malware. Dodano opcjonalny adapter
YARA z ograniczonym protokołem procesu, jawnie wybranymi regułami ASCII,
odmową import/include i limitami. Brak rzeczywistego silnika w lokalnym
środowisku (pobranie pakietu zakończyło się timeoutem). Dalsze kroki:
rzeczywisty build i test CI Windows/Linux z pakietem, audyt reguł i licencji,
pomiar wydajności i fałszywych alarmów; nie reklamujemy skuteczności bez
reprezentatywnych testów.

## 0.11.0-alpha
Manual signed feed import and persistent local sequence floor, one
explicitly pinned issuer, bounded TSV and expiration checks in desktop,
CLI and folder monitor. No production issuer, automatic updating,
trusted monotonic storage, or Android feed. Next: independently audited
trust bootstrap/rotation and licensed data sources; signed builds and
actual OS/engine testing remain gates before any production claim.

## 0.12.0-alpha
Session-only CERT Polska domain list, local URL/message warning checks
and explicit HTTPS signed-hash database updater. Real loopback TLS and
synthetic tests; production feed interoperability, platform build and
independent audit remain gates. Next: verify production downloads in
supported environment, Android consent/network lifecycle and signed
installers; no background message monitoring without platform-compliant
consent and review.


0.13: Android local warning-list lookup added (source preview). Next gates: actual endpoint and UI lifecycle on devices; release build and signing; independent detection evaluation.


0.14: isolated build validation for Windows and Android; gate stable distribution on production signatures, device tests, real endpoint/engine tests, licensing and detection audit.
