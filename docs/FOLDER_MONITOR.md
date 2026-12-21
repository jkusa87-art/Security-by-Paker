# Monitorowanie folderu — 0.8.0-alpha

## Użytkowanie
1. W desktopowej aplikacji wybierz Monitorowanie folderu / Folder monitoring.
2. Wybierz niewielki folder i sprawdź, który silnik jest skonfigurowany.
3. Potwierdź odczyt bezpośrednio znajdujących się w nim plików. Nie wybieraj
   całego dysku ani lokalizacji z danymi wrażliwymi.
4. Odczekaj co najmniej dwa przebiegi. Status pokazuje ostatnią obserwację:
   liczbę plików, kandydatów w kolejce, jeszcze niestabilnych i pominiętych.
5. Sprawdź wyniki, liczniki ostrzeżeń/testów oraz nieznane/niepełne/pominięte.
   Nawet brak ostrzeżenia nie oznacza bezpiecznego pliku.
6. Zatrzymaj lub zamknij okno. Zatrzymywanie może czekać na operację I/O.
   Ponowne uruchomienie zaczyna od nowa i czyści dotychczasowe wyniki.

## Implementacja i granice
- Jedna lokalizacja, bez rekursji, bez tworzenia usługi lub autostartu.
  Windows tylko dysk zgłaszany jako DRIVE_FIXED; nie gwarantuje to wykrycia
  wszystkich systemów plików zdalnych lub synchronizowanych. Linux nie
  weryfikuje rodzaju montowania; wybieraj rzeczywiście lokalne katalogi.
- Enumeracja maksymalnie 1000 wpisów (łącznie z podfolderami). Przy
  przekroczeniu lub utracie tożsamości katalogu monitor zatrzymuje się i
  informuje o braku aktywnej kontroli. Nie kontynuuje na cicho uciętej liście.
- Metadane plików (urządzenie, inode/ID, rozmiar, mtime i ctime) w dwóch
  kolejnych obserwacjach; po skanowaniu kontrola, czy nie nastąpiła typowa
  zmiana. Jeżeli nastąpiła, wynik nie jest przypisywany do zmienionej wersji.
  Pomijanie wcześniej sprawdzonych wersji; ponowna kontrola po zmianie
  metadanych. Nie wykryje każdej zmiany, m.in. takiej zachodzącej i znikającej
  między obserwacjami, ani wyścigów ścieżek w obecności przeciwnika.
- Po zakończeniu pojedynczego cyklu przerwa 2 s; do 8 plików na cykl, limit
  64 MiB na plik. Czas zależy od liczby plików, dysku i zewnętrznego silnika.
  Pierwszy cykl tylko zbiera metadane; wielkość kolejki jest ograniczona
  dokumentowanym limitem. Nie jest to gwarantowany czas wykrycia.
- Dowiązania, punkty reparse, podfoldery, specjalne obiekty i rozpoznane
  flagi offline/recall są pomijane. Gdy plik jest nieczytelny lub za duży,
  jego wynik jest niepełny/pominięty; nie ma automatycznej zmiany uprawnień.
  Nieudane skanowanie bez zmiany metadanych zapisuje wynik na potrzeby sesji;
  ponowny start pozwala ponownie sprawdzić plik.
- Skaner nie wykonuje plików, nie blokuje uruchamiania, nie usuwa, nie
  kwarantannuje i nie zmienia ustawień systemowego antywirusa. Zewnętrzny
  ClamAV musi pochodzić ze świadomie wybranej zaufanej instalacji.
  SHA-256 bez aktualnej bazy lub silnika nie jest wystarczającą ochroną.
  AI Lab nadal eksperymentalny; jego wynik nie jest werdyktem.
- Jeden worker z ograniczoną kolejką komunikatów i kooperacyjnym anulowaniem.
  Nie pozwala równolegle rozpocząć skanu manualnego ani zmienić silnika
  w tym samym oknie głównym. Wyniki ograniczone do 250 ostatnich; licznik
  zachowuje liczbę wyników z całej sesji. Bez zapisu na dysk i bez chmury.
- Istniejące wyniki są historyczne: po zatrzymaniu lub błędzie UI oznacza
  je jako takie. Nigdy nie oznaczają aktualnie bezpiecznego systemu.

## Plan produkcyjny
Potrzebne rzeczywiste testy Windows, długie testy wydajności i wyścigów,
ocena systemów plików i uśpienia, testy ClamAV oraz audyt bezpieczeństwa.
Dokumentacja techniczna: Python os.stat/lstat
https://docs.python.org/3/library/os.html oraz Windows ReadDirectoryChangesW
https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-readdirectorychangesw
jako kierunek przyszłej integracji zdarzeniowej, nie funkcja obecnej wersji.
