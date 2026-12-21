# Szyfrowana kopia izolacyjna — 0.9.0-alpha
## Zakres
Prototyp kopii pliku wskazanego przez manualne skanowanie jako wykrycie,
do weryfikacji lub plik testowy. **Nie przenosi oryginału do kwarantanny.**
Używaj tylko nieszkodliwych danych testowych. Nie zastępuje systemowej
ochrony, która może rzeczywiście zablokować lub przenieść zagrożenie.
Nie wyłączaj ani nie obchodź antywirusa. Nie uruchamiaj odzyskanego pliku.

Przy zapisie użytkownik potwierdza źródło, wybiera nową nazwę i lokalizację
oraz wpisuje dwukrotnie hasło (16–1024 znaków, niepuste). Program ponownie
czyta maks. 16 MiB z regularnego pliku. Weryfikuje metadane odczytu oraz
zgodność rozmiaru i SHA-256 z wybranym wynikiem. To zgodność treści, nie
dowód tożsamości obiektu; przy różnicy zapis odmówiony. Nie wykonuje
ani nie zmienia danych źródłowych. Dowiązania, punkty reparse, urządzenia,
rozpoznane obiekty offline i podmienione ścieżki są odrzucane na tyle,
na ile wykrywają je standardowe odczyty metadanych. Nie jest to ochrona
przed aktywnym przeciwnikiem lub wrogim systemem plików.

## Format i bezpieczeństwo
- Własny, eksperymentalny format `.paker-isolated`: nagłówek magic/version,
  16-bajtowa losowa sól, 12-bajtowy losowy nonce; nagłówek jest AAD.
- Klucz 32 bajty wyprowadzany Argon2id, pamięć 64 MiB, 3 iteracje i 4 lanes,
  stałe parametry v1; AES-256-GCM z 16-bajtowym tagiem. Implementacja
  przy użyciu biblioteki cryptography (wymagania jak dla sejfu), nie
  samodzielna implementacja prymitywów. Payload: 32 bajty SHA-256 + treść.
  Brak oryginalnej ścieżki, nazwy, metadanych systemowych lub timestamp.
- Kontener uwierzytelnia dane przy użyciu hasła, nie jest podpisem wydawcy
  ani dowodem, że plik jest bezpieczny. Błędne hasło lub zmieniony tag,
  nonce, sól, nagłówek czy szyfrogram skutkuje odrzuceniem. Limit rozmiaru
  sprawdzany przed odczytem; brak niezabezpieczonego fallbacku.
- Weryfikacja kopii nie zapisuje jawnego pliku; odszyfrowane bajty są w RAM.
  Odzyskanie wymaga osobnego ostrzeżenia i decyzji, wybiera nową ścieżkę
  z rozszerzeniem `.paker-recovered`. Nie przywraca oryginalnej nazwy,
  ADS, ACL, podpisu opakowania ani innych metadanych. Nie otwiera pliku.
- Zapis do pliku tymczasowego w tym samym katalogu, fsync i link
  bez nadpisywania. System plików musi obsługiwać linki twarde; brak
  zastępczej metody nadpisującej. Odzyskiwanie zapisuje plaintext również
  do tymczasowego pliku z niestandardowym rozszerzeniem; przy przerwaniu
  procesu/zasilania pozostałość może zostać na dysku. Nazwa i nieobecny
  cel są ponownie weryfikowane, lecz nie gwarantujemy odporności na
  wrogi lokalny system plików. Nie gwarantujemy usunięcia danych z RAM,
  swap, kopii systemowych lub synchronizacji wybranego katalogu.
- Hasło i kopie pozostają wyłącznie po stronie użytkownika, brak chmury.
  Nigdy nie zapisujemy haseł w repozytorium lub preferencjach.
  Na Windows ACL zależy od systemu i katalogu docelowego.
- Limit 16 MiB dotyczy danych źródłowych; narzut kontenera jest stały.
  W trakcie szyfrowania/odszyfrowania może być zajęte więcej pamięci, w tym
  pamięć KDF. UI wykonuje pojedynczą operację modalnie; nie jest to usługa.

## Co z prawdziwą kwarantanną?
Nie wykonano bezpiecznego przenoszenia oryginału, nie modyfikujemy praw,
nie usuwamy pliku po jego skopiowaniu i nie deklarujemy pełnej izolacji.
Prawdziwy mechanizm wymaga weryfikacji tej samej otwartej tożsamości,
spójności danych, braku nadpisania i możliwości odzyskania po błędzie,
testów zablokowanych plików oraz przeanalizowania linków, strumieni,
dostępnych praw i nieprzewidzianych przerw. Punktem odniesienia dla
przyszłych testów Windows są dokumentowane uchwyty i operacje:
https://learn.microsoft.com/windows/win32/api/fileapi/nf-fileapi-setfileinformationbyhandle
i https://learn.microsoft.com/windows/win32/api/winbase/ns-winbase-file_rename_info .
Nie dodano destrukcyjnego fallbacku opartego na ścieżkach.
