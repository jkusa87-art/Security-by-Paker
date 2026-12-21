# Ochrona rodziny — 0.7.0-alpha

## Funkcje
- Tryb Seniora: większy tekst/przyciski, dostępne także z klawiatury,
  prosta lista sześciu pytań o sygnały typowe dla manipulacji.
- Tak = zatrzymaj się, zweryfikuj. Nie wiem = nie podejmuj działania na
  podstawie niepewnej informacji. Dopiero sześć odpowiedzi Nie daje
  „Nie zaznaczono sygnałów”, bez zapewnienia o bezpieczeństwie.
- Analiza wklejonego tekstu nadal wykorzystuje lokalne reguły, nie model
  językowy i nie nagranie rozmowy. Tryb Seniora nie ocenia tożsamości rozmówcy.
- Android: zapis jednego numeru wybranego świadomie przez użytkownika,
  potwierdzenie numeru i zgody na kontakt, możliwość wycofania poprzez
  usunięcie numeru. Walidacja składni 7–15 cyfr, opcjonalny plus, spacje i
  myślniki; to nie dowód tożsamości, własności czy typu numeru.
- Przed otwarciem systemowego dialera/SMS użytkownik widzi zapisany numer
  i w przypadku SMS stałą wiadomość. Zapisany numer jest ponownie sprawdzany.
  Nie jest wysyłany wynik, oryginał wiadomości, numer rozmówcy, kod BLIK,
  lokalizacja ani jakiekolwiek dane z telefonu. Brak wszelkich automatycznych
  alertów i raportów do osoby trzeciej.
- Desktop i WWW: gotowy ogólny tekst do ręcznego skopiowania. Brak zapisu
  numeru, automatycznego schowka lub zewnętrznych aplikacji. WWW pozwala
  zmienić odpowiedzi i język; domyślną odpowiedzią jest Nie wiem.

## Prywatność i ograniczenia
Brak uprawnień Androida do READ_SMS, SEND_SMS, READ_CONTACTS, CALL_PHONE,
READ_CALL_LOG, RECORD_AUDIO, Internetu czy accessibility. Nie ma background
service, listenera powiadomień, nagrywania, śledzenia lub zdalnego pulpitu.
Aktualny kontakt lokalny w prywatnych SharedPreferences nie jest osobno
szyfrowany; nie jest backupowany przez aplikację. Usunięcie wpisu nie usuwa
komunikacji już wysłanej przez innego dostawcę. Użytkownik sam podejmuje
decyzję o połączeniu lub wysłaniu SMS w systemowej aplikacji; mogą obowiązywać
opłaty operatora. Program nie potwierdza dostarczenia. Zapisany numer
nie identyfikuje zweryfikowanej tożsamości i może zostać zmieniony przez
osobę z dostępem do odblokowanego urządzenia. To pomoc w decyzji, nie system
ratunkowy, zastępstwo banku lub gwarancja wykrycia oszustwa.

Android używa dokumentowanego ACTION_DIAL i ACTION_SENDTO z smsto, lecz
pełnego APK i rzeczywistych aplikacji telefonu/SMS jeszcze nie przetestowano.
Testy rdzenia Java i kontraktu zasobów nie dowodzą zgodności wszystkich
telefonów. Przed produkcyjnym wydaniem potrzebne rzeczywiste testy,
dostępność (TalkBack, duże czcionki, gest Wstecz), audyt prywatności,
ewaluacja skuteczności i zgodność z zasadami Google Play.

## Źródła techniczne i edukacyjne
- https://developer.android.com/guide/components/intents-common
- https://support.google.com/googleplay/android-developer/answer/10208820
- https://cert.pl/szybkie-przelewy/
