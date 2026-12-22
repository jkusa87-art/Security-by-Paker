# Zmiany w 0.21.0-beta.1 (Windows i Linux)

## Szybsze skanowanie
Silnik ClamAV (`clamd`) startuje raz na cały skan i dostaje treść plików przez lokalne gniazdo. Wcześniej baza wczytywała się od nowa dla każdego pliku. Pomiar na syntetycznej bazie 3 mln sygnatur: ok. 5,1 s na plik wcześniej, ok. 6 s startu i 0,35 ms na mały plik teraz. Na Windows Server 2022 z prawdziwą bazą (22.12.2026): pobranie silnika i baz 21 s, skan 142 plików 14 s, w tym ok. 11 s startu silnika. Gdy `clamd` nie wystartuje, działa dawny, wolniejszy tryb.
Demon nasłuchuje wyłącznie na 127.0.0.1 i kończy się razem ze skanem.

## Kwarantanna
Plik trafia do `%LOCALAPPDATA%\Security-by-Paker\quarantine`. Oryginał jest usuwany dopiero po odczytaniu kopii i porównaniu SHA-256 z wynikiem skanu. W Windows usuwa go ten sam wyłączny uchwyt, którym plik sprawdzono. Kopia jest przekodowana, a nie zaszyfrowana: ma uniemożliwić przypadkowe uruchomienie. Pliki z folderu Windows nie są przenoszone. Przywracanie nie nadpisuje plików i zachowuje znacznik „pobrano z internetu”.

## Microsoft Defender jako drugi silnik
Program uruchamia `MpCmdRun.exe -Scan -ScanType 3 -File … -DisableRemediation`, czyli tylko wykrywanie. Błąd Defendera nie jest pokazywany jako czysty wynik.

## Nowe w ochronie przed oszustwami
Reguły ClickFix rozpoznają polecenia pobierające i uruchamiające kod oraz instrukcje „Win + R, Ctrl + V”. Pilnowanie schowka jest domyślnie wyłączone i działa tylko przy otwartym programie.

## Pozostałe
Nowy układ okna, historia skanów (same liczby), pliki oznaczone jako znane (nigdy nie ukrywają wykrycia wirusa), przegląd autostartu, „Skanuj” w menu Windows (tylko dla bieżącego użytkownika), skan pendrive'ów. Nowe teksty są w 14 językach.
Pliki z hasłem i za duże są teraz „niesprawdzone”, a nie „podejrzane”.

## Znane ograniczenia
- Część starszych, zaawansowanych komunikatów poza polskim i angielskim nadal jest po angielsku.
- Instalator nie ma jeszcze podpisu cyfrowego, więc Windows SmartScreen może ostrzegać.
- Testy na Windows wykonano w GitHub Actions (Windows Server 2022), nie na zwykłym komputerze z Windows 10/11.
