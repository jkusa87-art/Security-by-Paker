from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from shared.brand import FULL_NAMES, NAMES
from desktop.i18n import STRINGS
from desktop.i18n_parental import text as parental
from desktop.pages_copy import PAGES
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
LOCKED={
    'de':('Eine Datei kann nicht aktualisiert werden. Schließen Sie das Programm und warten Sie, bis der Scan endet, dann wählen Sie Wiederholen. Hilft das nicht, brechen Sie ab und prüfen Sie die Dateirechte.',
          'Eine Datei konnte nicht geschrieben werden. Die Installation wurde abgebrochen. Schließen Sie das Programm und installieren Sie erneut.'),
    'fr':('Un fichier ne peut pas être mis à jour. Fermez le programme, attendez la fin de l’analyse, puis choisissez Réessayer. Si le problème persiste, annulez et vérifiez les droits du fichier.',
          'Un fichier n’a pas pu être écrit. L’installation est arrêtée. Fermez le programme et recommencez l’installation.'),
    'es':('No se puede actualizar un archivo. Cierra el programa, espera a que termine el análisis y elige Reintentar. Si sigue igual, cancela y comprueba los permisos del archivo.',
          'No se pudo escribir un archivo. La instalación se ha detenido. Cierra el programa y vuelve a instalar.'),
    'it':('Impossibile aggiornare un file. Chiudi il programma, attendi la fine della scansione e scegli Riprova. Se il problema resta, annulla e controlla i permessi del file.',
          'Impossibile scrivere un file. Installazione interrotta. Chiudi il programma e ripeti l’installazione.'),
    'pt':('Não foi possível atualizar um arquivo. Feche o programa, espere o fim da verificação e escolha Repetir. Se continuar, cancele e verifique as permissões do arquivo.',
          'Não foi possível gravar um arquivo. A instalação parou. Feche o programa e instale de novo.'),
    'nl':('Een bestand kan niet worden bijgewerkt. Sluit het programma, wacht tot de scan klaar is en kies Opnieuw. Blijft het probleem, annuleer dan en controleer de bestandsrechten.',
          'Een bestand kon niet worden geschreven. De installatie is gestopt. Sluit het programma en installeer opnieuw.'),
    'cs':('Soubor nelze aktualizovat. Zavřete program, počkejte na konec kontroly a zvolte Opakovat. Pokud potíže trvají, zrušte instalaci a ověřte oprávnění k souboru.',
          'Soubor se nepodařilo zapsat. Instalace se zastavila. Zavřete program a instalaci zopakujte.'),
    'sk':('Súbor sa nedá aktualizovať. Zatvorte program, počkajte na koniec kontroly a zvoľte Opakovať. Ak problém trvá, zrušte inštaláciu a overte oprávnenia k súboru.',
          'Súbor sa nepodarilo zapísať. Inštalácia sa zastavila. Zatvorte program a inštaláciu zopakujte.'),
    'uk':('Не вдається оновити файл. Закрийте програму, дочекайтеся кінця перевірки й виберіть «Повторити». Якщо не допоможе, скасуйте встановлення й перевірте права на файл.',
          'Не вдалося записати файл. Встановлення зупинено. Закрийте програму й повторіть встановлення.'),
    'ru':('Не удаётся обновить файл. Закройте программу, дождитесь конца проверки и выберите «Повторить». Если не поможет, отмените установку и проверьте права на файл.',
          'Не удалось записать файл. Установка остановлена. Закройте программу и повторите установку.'),
    'tr':('Bir dosya güncellenemiyor. Programı kapatın, taramanın bitmesini bekleyin ve Yeniden Dene’yi seçin. Sorun sürerse iptal edip dosya izinlerini denetleyin.',
          'Bir dosya yazılamadı. Kurulum durduruldu. Programı kapatıp kurulumu yineleyin.'),
    'zh':('无法更新某个文件。请关闭程序，等待扫描结束，然后选择重试。如果问题仍然存在，请取消并检查文件权限。',
          '无法写入某个文件。安装已停止。请关闭程序并重新安装。'),
    "en":("A file cannot be updated. Close AI Security by Paker and wait for any active scan to finish, then choose Retry. If the problem persists, cancel and check file permissions.",
          "A file could not be written. Setup stopped. Close the app and retry the installation; do not use an incomplete installation."),
    "pl":("Nie można zaktualizować pliku. Zamknij Ochronę AI by Paker, poczekaj na zakończenie skanowania i wybierz Ponów próbę. Jeśli problem nie ustąpi, przerwij i sprawdź uprawnienia do pliku.",
          "Nie udało się zapisać pliku. Instalacja została przerwana. Zamknij program i ponów instalację; nie używaj niekompletnej instalacji.")
}
# Choice of parts: title, scanner description, "choose one", parental part failed, remove it too?
PARTS={
"en":("What do you want to install?","Virus scan, quarantine and scam check.","Choose at least one part.","Parental Control was not turned on. You can do it later in the program, on the Children page.","Also remove Parental Control? Its rules, report and PIN will be deleted."),
"pl":("Co chcesz zainstalować?","Skan wirusów, kwarantanna i sprawdzanie oszustw.","Wybierz co najmniej jedną część.","Kontrola rodzicielska nie została włączona. Możesz to zrobić później w programie, na stronie Dzieci.","Usunąć też Kontrolę rodzicielską? Jej limity, raport i PIN zostaną skasowane."),
"de":("Was möchten Sie installieren?","Virenscan, Quarantäne und Betrugsprüfung.","Wählen Sie mindestens einen Teil.","Die Kindersicherung wurde nicht eingeschaltet. Das geht später im Programm auf der Seite Kinder.","Auch die Kindersicherung entfernen? Regeln, Bericht und PIN werden gelöscht."),
"fr":("Que voulez-vous installer ?","Analyse antivirus, quarantaine et détection des arnaques.","Choisissez au moins une partie.","Le contrôle parental n’a pas été activé. Vous pourrez le faire plus tard dans le programme, page Enfants.","Supprimer aussi le contrôle parental ? Ses règles, son rapport et le PIN seront effacés."),
"es":("¿Qué quieres instalar?","Análisis de virus, cuarentena y detección de estafas.","Elige al menos una parte.","El control parental no se activó. Puedes hacerlo más tarde en el programa, en la página Niños.","¿Quitar también el control parental? Se borrarán sus reglas, el informe y el PIN."),
"it":("Che cosa vuoi installare?","Scansione antivirus, quarantena e controllo delle truffe.","Scegli almeno una parte.","Il controllo parentale non è stato attivato. Puoi farlo più tardi nel programma, nella pagina Bambini.","Rimuovere anche il controllo parentale? Regole, rapporto e PIN saranno eliminati."),
"pt":("O que você quer instalar?","Verificação de vírus, quarentena e detecção de golpes.","Escolha pelo menos uma parte.","O controle parental não foi ativado. Você pode fazer isso depois no programa, na página Crianças.","Remover também o controle parental? As regras, o relatório e o PIN serão apagados."),
"nl":("Wat wil je installeren?","Virusscan, quarantaine en oplichtingscontrole.","Kies minstens één onderdeel.","Ouderlijk toezicht is niet ingeschakeld. Dat kan later in het programma, op de pagina Kinderen.","Ook ouderlijk toezicht verwijderen? De regels, het rapport en de pincode worden gewist."),
"cs":("Co chcete nainstalovat?","Kontrola virů, karanténa a kontrola podvodů.","Vyberte alespoň jednu část.","Rodičovská kontrola nebyla zapnuta. Můžete to udělat později v programu na stránce Děti.","Odebrat i rodičovskou kontrolu? Její pravidla, přehled a PIN budou smazány."),
"sk":("Čo chcete nainštalovať?","Kontrola vírusov, karanténa a kontrola podvodov.","Vyberte aspoň jednu časť.","Rodičovská kontrola nebola zapnutá. Môžete to urobiť neskôr v programe na stránke Deti.","Odstrániť aj rodičovskú kontrolu? Jej pravidlá, prehľad a PIN sa vymažú."),
"uk":("Що ви хочете встановити?","Перевірка на віруси, карантин і перевірка на шахрайство.","Виберіть принаймні одну частину.","Батьківський контроль не ввімкнено. Це можна зробити пізніше в програмі на сторінці «Діти».","Видалити також батьківський контроль? Його правила, звіт і PIN буде стерто."),
"ru":("Что вы хотите установить?","Проверка на вирусы, карантин и проверка на мошенничество.","Выберите хотя бы одну часть.","Родительский контроль не включён. Это можно сделать позже в программе на странице «Дети».","Удалить и родительский контроль? Его правила, отчёт и PIN будут стёрты."),
"tr":("Ne kurmak istiyorsunuz?","Virüs taraması, karantina ve dolandırıcılık denetimi.","En az bir bölüm seçin.","Ebeveyn denetimi açılmadı. Bunu daha sonra programdaki Çocuklar sayfasından yapabilirsiniz.","Ebeveyn denetimi de kaldırılsın mı? Kuralları, raporu ve PIN’i silinir."),
"zh":("您想安装什么？","病毒扫描、隔离和诈骗检查。","请至少选择一个部分。","家长控制未启用。您可以稍后在程序的“儿童”页面中启用。","是否同时删除家长控制？其规则、报告和 PIN 将被清除。")}
def esc(s):
    if any(c in s for c in "\r\n\0"):raise ValueError("invalid NSIS string")
    return s.replace("$","$$").replace('"','$\\"')
lines=["; Generated family name and preview messages. Do not edit by hand."]
for lang,nsis in NSIS.items():
    for key,value in (("T_APP",NAMES[lang]),("T_WARNING",STRINGS[lang]["warning"]),("T_X64",ERRORS[lang][0]),("T_DIRECTORY",ERRORS[lang][1]),("T_LOCKED",LOCKED.get(lang,LOCKED["en"])[0]),("T_WRITE_FAILED",LOCKED.get(lang,LOCKED["en"])[1]),
                      ("T_FULL",FULL_NAMES[lang]),("T_PARTS",PARTS[lang][0]),("T_PART_AI",NAMES[lang].removesuffix(" by Paker")),("T_PART_AI_SUB",PARTS[lang][1]),
                      ("T_PART_KR",PAGES[lang]["t_parent"]),("T_PART_KR_SUB",PAGES[lang]["t_parent_sub"]+" "+parental("Windows will ask for consent. A small service then watches the time, even when this program is closed.",lang)),
                      ("T_PICK",PARTS[lang][2]),("T_KR_FAILED",PARTS[lang][3]),("T_KR_REMOVE",PARTS[lang][4]),("T_SET_PIN",parental("Set the parent PIN",lang))):
        lines.append(f'LangString {key} ${{LANG_{nsis}}} "{esc(value)}"')
lines.append("!macro ClearPreviewShortcuts")
for name in sorted(set(NAMES.values())):
    lines.append(f'  Delete "${{GROUP}}\\{esc(name)}.lnk"')
lines.append("!macroend")
(ROOT/"installer/brand.nsh").write_text("\n".join(lines)+"\n",encoding="utf-8-sig")
p=ROOT/"installer/preview.nsi"
p.write_text(p.read_text(encoding="utf-8-sig"),encoding="utf-8-sig")
