"""New sidebar/dashboard copy only; the existing translation catalogue is unchanged."""
_KEYS = ("ui_ready", "ui_local", "ui_files", "ui_folder", "ui_scanned")
_COPY = {
    "pl": ("Jesteś gotowy do skanowania", "Lokalna analiza • Bez wysyłania plików", "Skanuj pliki", "Skanuj folder", "Przeskanowane"),
    "en": ("Ready to scan", "Local analysis • No file uploads", "Scan files", "Scan folder", "Scanned"),
    "de": ("Bereit zum Scannen", "Lokale Analyse • Kein Datei-Upload", "Dateien scannen", "Ordner scannen", "Geprüft"),
    "fr": ("Prêt pour l’analyse", "Analyse locale • Sans envoi de fichiers", "Analyser les fichiers", "Analyser le dossier", "Analysés"),
    "es": ("Listo para analizar", "Análisis local • Sin subir archivos", "Analizar archivos", "Analizar carpeta", "Analizados"),
    "it": ("Pronto per la scansione", "Analisi locale • Nessun invio di file", "Scansiona file", "Scansiona cartella", "Scansionati"),
    "pt": ("Pronto para analisar", "Análise local • Sem envio de arquivos", "Analisar arquivos", "Analisar pasta", "Analisados"),
    "nl": ("Gereed om te scannen", "Lokale analyse • Geen uploads", "Scan bestanden", "Scan map", "Gescand"),
    "cs": ("Připraveno ke kontrole", "Místní analýza • Bez odesílání souborů", "Zkontrolovat soubory", "Zkontrolovat složku", "Zkontrolováno"),
    "sk": ("Pripravené na kontrolu", "Lokálna analýza • Bez odosielania súborov", "Skontrolovať súbory", "Skontrolovať priečinok", "Skontrolované"),
    "uk": ("Готово до сканування", "Локальний аналіз • Без надсилання файлів", "Сканувати файли", "Сканувати папку", "Проскановано"),
    "ru": ("Готово к сканированию", "Локальный анализ • Без отправки файлов", "Сканировать файлы", "Сканировать папку", "Просканировано"),
    "tr": ("Taramaya hazır", "Yerel analiz • Dosya yüklenmez", "Dosyaları tara", "Klasörü tara", "Taranan"),
    "zh": ("已准备好扫描", "本地分析 • 不上传文件", "扫描文件", "扫描文件夹", "已扫描"),
}
UI_STRINGS = {lang: dict(zip(_KEYS, values)) for lang, values in _COPY.items()}

# New first-run consent/setup copy; keep the existing translations intact.
_SETUP_KEYS = ("auto_title", "auto_enable", "auto_disable", "auto_retry", "auto_consent",
               "clam_update_engine_setup", "clam_update_engine_setup_failed", "yara_starter", "yara_starter_failed")
_SETUP = {
    "pl": (
        "Automatyczne przygotowanie ochrony", "Włącz automatyczną konfigurację",
        "Wyłącz automatyczne pobieranie", "Ponów przygotowanie ClamAV",
        "Czy automatycznie pobierać oficjalny silnik ClamAV i jego bazy sygnatur oraz Listę Ostrzeżeń CERT Polska? "
        "Pierwsze pobranie może potrwać kilka minut i zużyć kilkaset MB. Przy kolejnych uruchomieniach program będzie sprawdzał aktualizacje w czasie pracy. "
        "Dostawcy otrzymają adres IP i metadane żądań, ale nie Twoje pliki, skróty, wiadomości ani sprawdzane adresy. "
        "Możesz wyłączyć pobieranie w Silnikach i bazach. Nie uruchamiamy monitorowania w tle i nie zastępujemy obecnego antywirusa.",
        "Przygotowywanie oficjalnego ClamAV i bazy…",
        "Nie udało się przygotować ClamAV. Sprawdź połączenie lub wybierz zaufany silnik ręcznie.",
        "Wbudowane reguły YARA · sygnały do sprawdzenia",
        "Wbudowane reguły YARA niedostępne — sprawdź instalację.",
    ),
    "en": (
        "Automatic protection setup", "Enable automatic setup", "Disable automatic downloads", "Retry ClamAV setup",
        "Automatically download the official ClamAV engine and signatures plus the CERT Polska warning list? "
        "The first download may take several minutes and hundreds of MB. The app will check for updates during future sessions while open. "
        "Providers receive your IP and request metadata, not your files, hashes, messages or checked addresses. "
        "You can disable downloads in Engines and databases. No background monitoring is started; keep your existing antivirus enabled.",
        "Preparing official ClamAV and signatures…",
        "ClamAV setup failed. Check connectivity or select a trusted engine manually.",
        "Bundled YARA rules · review signals",
        "Bundled YARA rules unavailable — check installation.",
    ),
}
for _lang, _strings in UI_STRINGS.items():
    _strings.update(zip(_SETUP_KEYS, _SETUP.get(_lang, _SETUP["en"])))

for _lang, _strings in UI_STRINGS.items():
    _strings["yara_starter_enable"] = "Włącz wbudowane reguły YARA" if _lang == "pl" else "Enable bundled YARA rules"

for _lang, _strings in UI_STRINGS.items():
    _strings["ui_closing"] = "Zamykanie programu — proszę czekać…" if _lang == "pl" else "Closing application — please wait…"

from .pages_copy import PAGES as _PAGES
for _lang, _labels in _PAGES.items():
    UI_STRINGS[_lang].update(_labels)

from .i18n_family import apply as _apply_family
_apply_family(UI_STRINGS)
