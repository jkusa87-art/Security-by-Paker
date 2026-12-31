# Ochrona AI i Kontrola rodzicielska by Paker 0.25.0-beta.1

Drugi skaner, ochrona przed oszustwami i kontrola rodzicielska na Windows. Działa obok Twojego antywirusa i go nie zastępuje. Darmowy, bez konta.

> Wersja beta. Zostaw włączony Microsoft Defender lub inny antywirus. Skuteczności nie badało niezależne laboratorium.

## Co robi

- **Szybki skan** Pobranych i Pulpitu oraz skan plików, folderów i pendrive'ów.
- **Dwa silniki:** Microsoft Defender wbudowany w Windows i, po zgodzie na pobranie, ClamAV.
- **Kwarantanna:** groźny plik znika z folderu i nie może się uruchomić. Możesz go przywrócić albo usunąć na zawsze.
- **Czy to oszustwo?** Sprawdza wklejone wiadomości, linki i polecenia. Rozpoznaje m.in. wyłudzenia BLIK oraz fałszywe CAPTCHA, które każą wkleić polecenie do Windows (ClickFix).
- **Blokada stron oszustów** w całym Windows, włączana za Twoją zgodą. Korzysta z filtrów DNS4EU i Quad9.
- **Autostart:** pokazuje, co uruchamia się z systemem i co warto sprawdzić.
- **Kontrola rodzicielska** (osobna część, do wyboru w instalatorze): limity czasu, gier i stron na koncie dziecka, raport dla rodzica i PIN.
- **Historia skanów**, „Skanuj” pod prawym przyciskiem myszy, jasny i ciemny motyw, 14 języków.

## Prywatność

Pliki, wiadomości i adresy są sprawdzane na Twoim komputerze i nie są wysyłane. Program łączy się z internetem dopiero po Twojej zgodzie, żeby pobrać ClamAV, jego bazę i listę fałszywych stron CERT Polska. Microsoft Defender działa według własnych ustawień w Windows. [Szczegóły](PRIVACY.md).

## Czego nie robi

- Nie chroni w czasie rzeczywistym i nie blokuje uruchamianych programów. To zadanie Twojego antywirusa.
- Nie sprawdza zawartości archiwów z hasłem ani plików większych niż 512 MB. ClamAV pomija pliki powyżej 100 MB.
- Brak wykrycia nie jest gwarancją, że plik jest bezpieczny.

## Uruchomienie ze źródeł

Python 3.11 lub nowszy z Tk:

```sh
python -m desktop.app
python -m shared "plik.txt"
python -m unittest discover -s tests
```

Zależności opcjonalne: `requirements-vault.txt`, `requirements-yara.txt`, `requirements-indicators.txt`.

## Dokumentacja

[Kontrole gotowości](docs/BETA_READINESS.md) · [Zmiany w 0.25](docs/ZMIANY_0.25.md) · [Android](android/README.md) · [Historia wersji](docs/HISTORIA_WERSJI.md) · [Testy](docs/TESTS.md)

Wydawca: PakerSoft, [pakersoft.com](https://pakersoft.com/). Licencja GPL-3.0-only, bez gwarancji.
