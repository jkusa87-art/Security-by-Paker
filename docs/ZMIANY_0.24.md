# Zmiany w 0.24.2-beta.1

- Gdy na komputerze jest Kontrola rodzicielska by Paker, otworzysz ją przyciskiem na stronie „Narzędzia”.

# Zmiany w 0.24.1-beta.1

- Nowa ikona i animacja programu. Działanie bez zmian.

# Zmiany w 0.24.0-beta.1

- **Blokada stron oszustów.** Po włączeniu znane strony oszustów i wirusów nie otworzą się na tym komputerze, także po zamknięciu programu. Przełącznik jest na stronie „Oszustwa” i w „Stanie ochrony”.
- Windows szuka wtedy adresów stron przez filtr DNS4EU, a gdy nie odpowie, przez Quad9. To jedna reguła w Windows: ustawienia karty sieciowej zostają bez zmian, a wyłączenie blokady przywraca poprzedni stan.
- Adresy w sieci domowej (np. `.local`, `.lan`, `fritz.box`) działają jak dotąd.
- Program nie włączy blokady, gdy sieć nie przepuszcza filtra albo gdy adresami zarządza już firma lub VPN. Ostrzega też, gdy przeglądarka ma własny szyfrowany DNS i omija blokadę.
- Odinstalowanie programu usuwa blokadę (Windows prosi wtedy o zgodę administratora).

Pomiar z 30.12.2026: z 1538 działających stron z listy ostrzeżeń CERT Polska filtr DNS4EU zablokował 1531, a Quad9 1477. Lista zmienia się co kilka minut, więc wynik będzie się różnił.
