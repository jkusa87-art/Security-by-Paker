# Zmiany w 0.22.0-beta.1 (Windows i Linux)

## Naprawione
- Na polskim Windows program uruchamiał się po angielsku. Teraz rozpoznaje język Windows w 14 językach.
- Pobieranie bazy ClamAV blokowało skanowanie i wybór języka. Skan działa od razu, a w tym czasie używa Defendera i reguł lokalnych.
- Gdy na dysku jest aktualna baza, ClamAV działa od startu. Skan przerywa odświeżanie bazy; program wraca do niego po 10 minutach.

## Zgodność ze standardem Paker
- Trzy okrągłe przyciski w prawym górnym rogu: język z flagą, motyw i ustawienia.
- Pasek banerowy na dole okna.
- 157 tekstów głównych ekranów przetłumaczonych na 12 języków, które wcześniej były po angielsku.
- Instalator: animowana ikona na ekranie powitalnym, wszystkie własne komunikaty w 14 językach, wydawca pakersoft.com.

## Znane odstępstwa
- Zaawansowane narzędzia (sejf haseł, monitor folderu, procesy, zaszyfrowane kopie, własne reguły i listy) mają komunikaty tylko po polsku i angielsku.
- Instalator instaluje program dla bieżącego użytkownika, bez uprawnień administratora, a nie w Program Files.
- Brak podpisu cyfrowego.
