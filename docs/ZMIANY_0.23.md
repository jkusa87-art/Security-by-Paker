# Zmiany w 0.23.0-beta.1

## Naprawione
- Baza ClamAV mogła długo pozostać nieaktualna. Przerwanie pobierania (skan albo zamknięcie programu) blokowało następną próbę na 24 godziny. Teraz przerwa trwa 10 minut, po błędzie połączenia godzinę.
- Folder pozostały po przerwanym pobieraniu blokował każdą następną aktualizację. Program sam go usuwa.
- Pierwsze pobranie bazy może trwać do 30 minut (wcześniej 10), a skan go nie przerywa.
- Przycisk „Aktualizuj” zawsze odpowiada: pobiera bazę, podaje przyczynę błędu albo godzinę następnej próby. Nie pyta drugi raz o zgodę.
- Po przerwaniu skanu wynik pisze „Skan przerwany” i podaje prawdziwy powód. Wcześniej pisał o nieaktualnej bazie, a niedokończony plik liczył jako błąd.
- Brak bazy i nieaktualna baza to dwa osobne komunikaty. Przy wyniku jest przycisk pobrania lub aktualizacji.

## Zgodność ze standardem Paker
- Zaawansowane narzędzia przetłumaczone na 12 języków, które wcześniej były po angielsku: sejf haseł, monitor folderu, procesy, zaszyfrowane kopie, własne reguły YARA, podpisane bazy, komunikaty ClamAV i kontrola wiadomości. Razem 245 tekstów, w `desktop/i18n_tools.py`.
- Okna podłączania własnego ClamAV mają teksty w 14 językach (wcześniej tylko polski i angielski).
- Test pilnuje, żeby żaden dłuższy tekst tych narzędzi nie został po angielsku.
