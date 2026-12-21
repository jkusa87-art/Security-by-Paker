# Paker AI Engine — model card 0.2.0-alpha

**Status: badawczy, niewalidowany jako detektor złośliwego oprogramowania.**
Nazwa produktu: AI Security by Paker. Wewnętrzny tryb: AI Lab.

## Co działa faktycznie
- Model: wytrenowana regresja logistyczna; 20 liczbowych cech z pełnego
  histogramu bajtów (16 przedziałów, znormalizowana entropia, udział ASCII,
  udział zera i udział najczęstszego bajtu).
- Cel modelu: rozróżnienie sztucznych profili bajtów bardziej uporządkowanych
  i bardziej losowych; oba zbiory są nieszkodliwe. Klasa 1 nie oznacza malware.
- Dane: 1200 profili treningowych i 400 osobno generowanych profili testowych
  (inny, ustalony seed). Żadnej próbki złośliwej ani danych użytkownika.
- Wykonanie: Python/JVM, te same wytrenowane wagi, brak zależności ML na
  komputerze użytkownika, brak chmury. Model ma 20 wag i bias.
- Wynik 0–1 to syntetyczna ocena klasy profilu, **nie prawdopodobieństwo
  infekcji**, nie poziom ochrony ani wynik wykrywania malware.
- Zakres: wyłącznie pliki 64 B–8 MiB. Zmiana pliku w toku skanowania
  unieważnia zaobserwowany wynik; limity nie są traktowane jako brak zagrożeń.
- Zaimportowane modele research to wyłącznie dane JSON, nie pickle/ONNX kod
  ani pliki wykonywalne; ograniczenie rozmiaru, jawna kolejność cech,
  liczby skończone, zakaz deklaracji `validated_for_malware: true`, sprawdzany
  SHA-256. Hash nie zastępuje niezależnego zaufania i podpisu wydawcy.

## Wynik testu syntetycznego
Patrz ai-demo-metrics.json: 396/400 trafień, 4 błędy.
Nie wolno używać tej liczby w reklamie skuteczności ochrony. Nie została
zmierzona czułość ani swoistość dla złośliwego oprogramowania.

## Odtwarzanie treningu deweloperskiego
Wymaga Python z NumPy i scikit-learn (lokalnie sprawdzono sklearn 1.8.0).
Model jest dostarczony w źródłach, nie trzeba trenować go podczas instalacji.

```sh
python -m dev.train_ai --out new-demo.json --metrics new-metrics.json
```

Skrypt składa skalowanie do wag modelu, sprawdza zgodność z przenośnym
runtime i eksportuje dane liczbowe. Odtworzenie dokładnego hasha wymaga
zgodności wersji środowiska; nie nadpisuj zatwierdzonego modelu bez kontroli.
`python -m dev.export_android_model` generuje Java wyłącznie z lokalnego
modelu demo o zgodnym wbudowanym skrócie.

## Walidacja na danych rzeczywistych (następny etap)
Zbiór badawczy EMBER2024 udostępnia cechy/etykiety ponad 3,2 mln plików,
m.in. PE Windows i APK. Dane nie wymagają uruchamiania malware.
Repozytorium i karty modeli:
- https://github.com/FutureComputing4AI/EMBER2024
- https://arxiv.org/abs/2506.05074
- https://huggingface.co/joyce8/EMBER2024-benchmark-models

Przed użyciem sprawdzić licencje danych, modelu i zależności, zatwierdzić
źródło i wersję. Nie pobrano ani nie trenowano na EMBER2024 w tym wydaniu.
Własny prototyp używa jedynie ułamka informacji EMBER (histogramu
pełnego pliku; **nie** jest zgodny z pełnym modelem `thrember`).
Po kuracji, typach plików, czasowym podziale i usunięciu duplikatów
można użyć lokalnego trenera na osobnych plikach JSONL z polami
`sha256`, `histogram` (256 liczników), `label` (0/1).

```sh
python -m dev.train_ai --train train-curated.jsonl --test test-curated.jsonl --model-id paker-research-pe-v1 --dataset-note "source; license; PE; chronological split" --out research.json --metrics research-metrics.json
python -m shared --ai-research-model research.json --model-sha256 <SHA256_z_research-metrics> path/to/authorized/file
```

Nie uruchamiać polecenia z dosłownym placeholderem; zastąp go rzeczywistym
skrótem znanego modelu. CLI zapisuje score tylko jako badawcze pole
`ai_analysis`, nigdy zamiast wyniku skanera. Nie importuj do produktu
niezweryfikowanych modeli ani niesprawdzonych plików. Trener kontroluje
powtórzone SHA-256, kształt danych i limity; nie może sam potwierdzić
prawdziwości etykiet, chronologii lub licencji. Rozdziela pliki poza zakresem
64 B–8 MiB; odsetek odpadających danych należy skwantyfikować przed
wyciąganiem wniosków z benchmarku.

## Kryteria wdrożenia AI jako ochrony
1. Prawdziwe dane z jasną licencją oraz rozłączne czasowo zbiory train,
   validation i test. Osobny model/zakres dla PE i APK lub jawnie potwierdzony
   wspólny model. Dedup po SHA-256 oraz rodzinie/pochodzeniu; zapobiec
   przeciekowi etykiet. Ustalić i udokumentować koszt analizy.
2. Pomiar czułości, precyzji, false-positive rate, niepewności, abstencji
   i skuteczności dla nowych rodzin zagrożeń. Test nieszkodliwych programów
   w tym własnych by Paker, plików podpisanych i niepodpisanych.
3. Porównanie z ClamAV/bazą hash i niezależnym klasyfikatorem; ocena
   rzeczywistej dodatkowej wartości AI bez wyłączania innej ochrony.
4. Walidacja na osobnym zbiorze, progi ustalone na validation, dokumentacja
   limitów i aktualności; audyt parserów, odporności, bezpiecznych aktualizacji
   i podpisów modelu. Model statyczny nie oznacza ochrony w czasie rzeczywistym.
5. Zatwierdzony model może dostarczać oddzielną przesłankę do weryfikacji.
   Żadnych automatycznych blokad czy kasowania wyłącznie na podstawie
   niepotwierdzonego predykcyjnego wyniku. Nie maskować rozbieżności silników.
6. Dopiero po tych krokach w materiałach marketingowych deklarować
   zweryfikowany AI malware detection; nie obiecywać przewagi bez testów.
