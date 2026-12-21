# Menedżer haseł — 0.6.0-alpha (tylko fikcyjne dane)

## Co faktycznie działa
- Oddzielny proces Python/Tk na Windows/Linux: dodaj, edytuj, usuń wpis
  kopii roboczej; nazwa, login, adres jako zwykły tekst, hasło.
- Zapis nowej zaszyfrowanej kopii `.pakervault`, odczyt po podaniu hasła
  głównego. Niewłaściwe hasło, podmienione dane lub błędny format są odrzucane.
- Hasło w polu maskowane, wyświetlenie na 15 sekund; 5 minut bezczynności
  czyści kopię roboczą i zamyka okno. Jeśli trwa modalny dialog, wynik jest
  ignorowany, a zamknięcie okna zostaje odroczone do powrotu z dialogu.
  Niezapisane zmiany przepadają; systemowy dialog hasła może pozostać widoczny.
- Osobny proces ogranicza przypadkowe mieszanie danych ze skanerem; nie
  stanowi bariery uprawnień systemu. Nie ma połączenia z AI, skanerem ani
  chmurą. Dane nie występują w argumentach procesu, logach lub raportach.

## Format eksperymentalny PAKER-VLT v1
Użyto biblioteki cryptography (nie własnej implementacji szyfrów).
Format binarny: magic/version (9+1 bajtów), losowa sól 16 B, losowy nonce
12 B, szyfrogram wraz z pełnym tagiem 16 B. Cały nagłówek jest AAD.
Argon2id: 64 MiB, 3 iteracje, 4 lanes, 32-bajtowy klucz AES-256-GCM;
parametry są stałe dla v1, a nie odczytywane z nieufnego pliku.
Każdy zapis tworzy nową sól oraz nonce za pomocą systemowego CSPRNG.
Hasło główne 16–1024 znaki (dokładne UTF-8 bez normalizacji); długość
nie jest dowodem odpowiedniej entropii. Brak odzyskiwania hasła.
Maks. 200 wpisów, 1 MiB jawnego JSON w RAM; ścisły schemat, limity pól,
odrzucanie duplikatów kluczy, błędnych wersji i nieprawidłowego UTF-8.
Plik nie jest wykonywany, a wartość adresu nie jest otwierana.

## Zapis
Zapis jest celowo tylko do nowej nazwy. Zaszyfrowany plik tymczasowy w tym
samym katalogu, flush/fsync, publikacja poprzez os.link bez nadpisywania.
System plików bez hard-link nie jest obsługiwany. Nie ma automatycznego
usuwania starych kopii; starsze kopie mogą nadal zawierać usunięte z nowej
wersji wpisy. Ograniczony odczyt plików regularnych, odrzucanie symlinków
i punktów reparse. Nie deklarujemy odporności na złośliwe procesy lokalne,
wyścigi z wrogim systemem plików ani gwarancji trwałości awarii zasilania.
USUNIĘCIE wpisu z kopii roboczej nie usuwa go z poprzednich plików.

## Uruchomienie ze źródeł
W środowisku testowym, z oficjalnym Pythonem i Tk:
```sh
python -m pip install -r requirements-vault.txt
python -m desktop.vault_app pl
```
lub z głównego programu: Menedżer haseł — wersja testowa.
Brak biblioteki lub wsparcia Argon2id powoduje odmowę działania.

## Czego nie ma
Niezależnego audytu, interoperacyjności KDBX, ochrony na przejętym komputerze,
pamięci bezpiecznie zerowanej, zabezpieczenia zrzutów ekranu, blokady systemowej,
biometrii, autofill, synchronizacji, importu przeglądarek, sejfu Android/iOS,
ochrony przeciwko podmianie całej bazy albo przywróceniu starszej kopii.
Nie ma automatycznej obsługi schowka; zwykłe mechanizmy OS mogą nadal
odczytywać widoczny tekst, wpisy, klawiaturę i schowek. Python/Tk nie pozwala
gwarantować wymazania tajemnic z pamięci. NIE używać rzeczywistych haseł
ani danych osobowych w tej wersji, nawet jeżeli testy przeszły.

## Źródła techniczne
- https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/
- https://cryptography.io/en/stable/hazmat/primitives/aead/
- https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
