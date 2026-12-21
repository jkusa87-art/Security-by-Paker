from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from shared.brand import NAMES
from desktop.i18n import STRINGS
NSIS={"en":"ENGLISH","pl":"POLISH","de":"GERMAN","fr":"FRENCH","es":"SPANISH","it":"ITALIAN",
      "pt":"PORTUGUESEBR","nl":"DUTCH","cs":"CZECH","sk":"SLOVAK","uk":"UKRAINIAN","ru":"RUSSIAN","tr":"TURKISH","zh":"SIMPCHINESE"}
# Existing 14 safety caveats, localized product names, plus localized preview errors.
ERRORS={
"en":("64-bit Windows required.","Choose a new or empty preview directory."),
"pl":("Wymagany 64-bitowy Windows.","Wybierz nowy lub pusty folder wersji testowej."),
"de":("64-Bit-Windows erforderlich.","Wählen Sie einen neuen oder leeren Testordner."),
"fr":("Windows 64 bits requis.","Choisissez un dossier de test nouveau ou vide."),
"es":("Se requiere Windows de 64 bits.","Elige una carpeta de prueba nueva o vacía."),
"it":("È richiesto Windows a 64 bit.","Scegli una cartella di prova nuova o vuota."),
"pt":("É necessário Windows de 64 bits.","Escolha uma pasta de teste nova ou vazia."),
"nl":("64-bits Windows vereist.","Kies een nieuwe of lege testmap."),
"cs":("Je vyžadován 64bitový Windows.","Vyberte novou nebo prázdnou testovací složku."),
"sk":("Vyžaduje sa 64-bitový Windows.","Vyberte nový alebo prázdny testovací priečinok."),
"uk":("Потрібна 64-розрядна Windows.","Виберіть нову або порожню тестову папку."),
"ru":("Требуется 64-разрядная Windows.","Выберите новую или пустую тестовую папку."),
"tr":("64 bit Windows gereklidir.","Yeni veya boş bir test klasörü seçin."),
"zh":("需要 64 位 Windows。","请选择新的或空的测试目录。")}
# New conflict messages are localized in PL/EN; other languages use English.
LOCKED={
    "en":("A file cannot be updated. Close AI Security by Paker and wait for any active scan to finish, then choose Retry. If the problem persists, cancel and check file permissions.",
          "A file could not be written. Setup stopped. Close the app and retry the installation; do not use an incomplete installation."),
    "pl":("Nie można zaktualizować pliku. Zamknij Ochronę AI by Paker, poczekaj na zakończenie skanowania i wybierz Ponów próbę. Jeśli problem nie ustąpi, przerwij i sprawdź uprawnienia do pliku.",
          "Nie udało się zapisać pliku. Instalacja została przerwana. Zamknij program i ponów instalację; nie używaj niekompletnej instalacji.")
}
def esc(s):
    if any(c in s for c in "\r\n\0"):raise ValueError("invalid NSIS string")
    return s.replace("$","$$").replace('"','$\\"')
lines=["; Generated family name and preview messages. Do not edit by hand."]
for lang,nsis in NSIS.items():
    for key,value in (("T_APP",NAMES[lang]),("T_WARNING",STRINGS[lang]["warning"]),("T_X64",ERRORS[lang][0]),("T_DIRECTORY",ERRORS[lang][1]),("T_LOCKED",LOCKED.get(lang,LOCKED["en"])[0]),("T_WRITE_FAILED",LOCKED.get(lang,LOCKED["en"])[1])):
        lines.append(f'LangString {key} ${{LANG_{nsis}}} "{esc(value)}"')
lines.append("!macro ClearPreviewShortcuts")
for name in sorted(set(NAMES.values())):
    lines.append(f'  Delete "${{GROUP}}\\{esc(name)}.lnk"')
lines.append("!macroend")
(ROOT/"installer/brand.nsh").write_text("\n".join(lines)+"\n",encoding="utf-8-sig")
p=ROOT/"installer/preview.nsi"
p.write_text(p.read_text(encoding="utf-8-sig"),encoding="utf-8-sig")
