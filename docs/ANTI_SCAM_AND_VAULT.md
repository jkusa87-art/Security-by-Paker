# Anti-Scam i Password Vault — decyzje 0.3
## Ochrona użytkownika, nie monitoring innych osób
- Alfa: tekst wklejony/udostępniony świadomie, analiza na urządzeniu po kliknięciu.
  Reguły kombinacji sygnałów (BLIK, przelewy, presja, podszywanie się, zdalny
  dostęp, kody) to heurystyki, NIE model językowy. Pojedyncze słowo nie
  daje silnego alarmu. Polskie reguły + część angielskich, bez benchmarku
  rzeczywistych oszustw. Nie traktować braku trafienia jako bezpieczeństwa.
- Zaufana osoba: użytkownik sam otwiera systemowe udostępnienie stałej prośby
  o kontakt. Żadna treść rozmowy, numer, kod lub alert nie trafia automatycznie
  do osoby trzeciej. Nie wdrażamy narzędzia nadzoru nad dorosłym.
- Etap kolejny: projekt jasnych osobnych opt-inów, odwołanie zgody, prawdziwa
  informacja o aktywności, wyłączony domyślnie. Ocenimy systemowy Notification
  Listener tylko dla jawnie wybranych komunikatorów i tylko dostępnych
  powiadomień; dostęp systemowy może być szerszy niż filtr aplikacji, więc
  wymagana osobna informacja, audyt, minimalizacja i brak utrwalania treści.
  Nie wyciągamy SMS z powiadomień w celu obejścia zasad Play.
  Dostęp do SMS wymaga roli lub zaakceptowanego wyjątku anty-smishing;
  wyjątek wymaga wykazanej ochrony. Nie implementujemy jeszcze uprawnień.
- Android 15+ redaguje m.in. kody OTP dla niezaufanych słuchaczy. Nie obchodzimy
  tego. Nie instalujemy accessibility, przechwytywania audio/screen/keyloggera.
  Ochrona rozmów może korzystać ze zgodnego z OS call screening/reputacji
  numerów i instrukcji użytkownika, nie z potajemnego nagrywania połączeń.
- Docelowy model językowy tylko lokalny; trening/ewaluacja na licencjonowanym
  materiale, z pomiarami fałszywych alarmów, bez zbierania prywatnych czatów.
  W Trybie Seniora duże przyciski, dostępność, proste komunikaty i głosowe
  ostrzeżenia po osobnych testach; brak zdalnego dostępu do danych.
- Źródła: https://support.google.com/googleplay/android-developer/answer/10208820
  (SMS); https://support.google.com/googleplay/android-developer/answer/10144311
  (zgoda); https://support.google.com/googleplay/android-developer/answer/9888380
  (monitoring); https://developer.android.com/about/versions/15/behavior-changes-all
  (ochrona OTP).

## Password Vault
- Alfa: generator haseł 16–128 znaków, domyślnie 24, Python secrets oraz Java
  SecureRandom, bez stałego klucza lub niestandardowej kryptografii, wynik
  tylko w pamięci/polu interfejsu. Nie ma repozytorium tajemnic ani autofill.
- Wersja docelowa: oddzielony proces/komponent (preferowane osobne uprawnienia
  i osobny pakiet) z audytowanym formatem sejfu, np. KDBX 4 albo sprawdzoną
  biblioteką envelope encryption. Wybór dopiero po analizie licencji i audycie.
  Losowy klucz danych, uwierzytelnione szyfrowanie, oddzielne klucze, KDF
  Argon2id z parametrami dobranymi pomiarem, Android Keystore/biometria
  jako dodatkowy mechanizm odblokowania. Bez wymyślania własnej kryptografii.
- Autofill/Credential Manager przez udokumentowane interfejsy systemowe,
  z potwierdzeniem domeny i pochodzenia aplikacji, dopiero po testach.
  Sejf nie eksportuje haseł do AI, skanera, raportów, logów, telemetrii.
  AI może wyjaśniać lokalne rekomendacje bez otrzymania loginu/hasła.
- Zaszyfrowane kopie zapasowe, import dopiero po walidacji i osobnej zgodzie,
  brak cichej synchronizacji. Audyt modelu zagrożeń: skompromitowany system,
  fałszywy autofill, utrata i podmiana kopii, uszkodzenie bazy, pamięć i schowek.
  Nie wdrażamy przechowywania prawdziwych danych przed audytem.
- Źródła: https://developer.android.com/identity/autofill ;
  https://developer.android.com/identity/sign-in/credential-provider ;
  https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html .

### Aktualizacja 0.6
Eksperymentalne, zaszyfrowane kopie do testów z fikcyjnymi danymi działają
na desktopie w osobnym procesie, przy użyciu biblioteki cryptography.
Nadal nie wdrażamy magazynu prawdziwych haseł. Format v1 i granice opisane
w [VAULT_PREVIEW.md](VAULT_PREVIEW.md).
