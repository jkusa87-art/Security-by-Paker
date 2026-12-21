# Analiza plików i adapter YARA — 0.10.0-alpha

## Domyślna warstwa sygnałów (bez zależności)
Skaner korzysta z pierwszych maksymalnie 64 KiB tego samego odczytu,
z którego wyliczono SHA-256. Nie wykonuje pliku, nie wypakowuje archiwów.
Sygnały są odrębnymi dowodami "review", nie potwierdzonym wykryciem:
- nazwa z kierunkowymi znakami Unicode (mogą być także używane legalnie);
- podwójne rozszerzenie, gdzie dokument/multimedia poprzedza rozszerzenie
  aktywnego pliku (np. .pdf.exe, .jpg.lnk);
- ograniczony nagłówek PE-like/ELF-like w pliku z rozszerzeniem dokumentu,
  multimediów lub archiwum. Walidacja kilku pól i granic nagłówka nie jest
  walidacją całej struktury wykonywalnej, podpisu ani zachowania.

Nie bada wszystkich rozszerzeń, typów plików, pakowania, skryptów,
strumieni alternatywnych ani nazw maskowanych innymi technikami. "Brak
sygnału" nie oznacza braku malware. Przykłady testowe nie zawierają
wykonywalnego kodu; wyłącznie syntetyczne nagłówki i nieszkodliwy tekst.

## Opcjonalny adapter YARA
Użytkownik sam instaluje wymagany pakiet (pinned 4.5.4 w tym prototypie)
i wskazuje zaufany plik .yar/.yara. ASCII do 128 KiB, brak bajtów NUL,
niedrukowalnych znaków i słów import/include nawet w komentarzach lub
ciągach; świadomie konserwatywny podzbiór. Kompilacja z includes=False,
error_on_warning=True. Nie importujemy binarnych plików reguł ani
nie pobieramy cudzych baz; brak automatycznych aktualizacji i licencji
baz sygnatur. Hash SHA-256 identyfikuje źródło reguł, nie dowodzi
autentyczności ani jakości. Błędna nowa konfiguracja nie zastępuje
wcześniejszej działającej konfiguracji w tej sesji.

Na żądanie badamy pełne bajty próbek maks. 16 MiB, nie częściowe wycinki,
z tego samego odczytu co SHA-256. Większy plik otrzymuje niepełny wynik
dla tej warstwy. Nowy proces na próbkę: Python -I, stały skrypt, bez
shell/argv z danymi użytkownika, binarny protokół z dwiema długościami i
bajtami źródła oraz próbki. Żadne ścieżki próbki nie są przekazywane
silnikowi. Proces zwraca jedynie ograniczony JSON (8 KiB), maks. 12
identyfikatorów reguł, bez dopasowanych ciągów i metadanych. Weryfikacja
schematu odpowiedzi, odmowa przy błędzie, nieznanej wersji lub braku
silnika. Dopasowanie oznacza "review" (nigdy automatyczne usunięcie);
brak trafień oznacza "unknown" tej warstwy. Błąd/limit daje "incomplete".
Inne warstwy zachowują niezależne wyniki; zmiana pliku podczas skanowania
unieważnia wcześniejsze wyniki jak w pozostałym skanerze.

Limit skanu biblioteki 3 s, limit procesu 8 s, kooperacyjne anulowanie
ze zatrzymaniem dziecka, ograniczenie liczby odpowiedzi. Linux dodatkowo
RLIMIT_AS 512 MiB, CPU 6 s i FSIZE 16 KiB, odmowa przy błędzie ustawienia.
Na Windows brak twardego limitu pamięci, jedynie ograniczenia wejścia,
wyjścia i czasu. To NIE jest sandbox; kod biblioteki działa jako zwykły
użytkownik, nie administrator. Nie jest to ochrona przed aktywnym
lokalnym przeciwnikiem ani gwarancja bezpiecznego parsera. Nie uruchamiaj
na nieznanych regułach lub rzeczywistym malware poza izolowanym labem.
Kompilacja jest powtarzana na próbkę, może być kosztowna; monitor folderu
jest okresowy, nie pre-execution. Adapter nie jest dostępny na Androidzie/WWW.

## Testy i ograniczenia wydania
Oficjalny pakiet yara-python nie był dostępny; próba pobrania 4.5.4 przez
pip zakończyła się timeoutem files.pythonhosted.org. Rzeczywisty proces
zweryfikowano jedynie pod kątem prawidłowej odmowy przy braku biblioteki.
Testy protokołu procesu, błędów, limitów, anulowania, kompilacji i
dopasowania wykonano z atrapami i nieszkodliwymi danymi. Test realnego
silnika jest warunkowy i pominięty lokalnie; dodano przypięte wymaganie
do workflow źródłowego, ale nie uruchomiono go w niezależnym repo projektu.
Nie zatwierdzono żadnego prawdziwego zbioru reguł, benchmarku malware,
audytu parsera ani odporności na obciążenie na Windows.

Dokumentacja API i pakiet:
https://yara.readthedocs.io/en/latest/yarapython.html
https://pypi.org/project/yara-python/4.5.4/
