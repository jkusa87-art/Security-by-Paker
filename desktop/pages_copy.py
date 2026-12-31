"""Texts of the redesigned pages in all 14 family languages, one line per key."""
KEYS = """n_start n_scam n_quar n_hist n_tools
s_quick s_ready s_ready_sub s_nodb s_nodb_sub s_getdb s_setup s_setup_sub s_old s_update s_clean s_last s_action s_show
s_usb s_usb_none s_msg s_check s_local s_status s_av s_on s_off s_attention s_db s_fresh s_missing s_def s_cert s_enable
r_progress r_def r_none r_again r_virus r_susp r_virus_text r_test_text r_quar r_folder r_keep r_ok r_ok_text r_ok_weak
r_fail r_fail_text r_details r_more
w_disguise w_name w_script w_list w_engine
q_sub q_empty q_restore q_delete q_restore_ask q_delete_ask
q_changed q_in_use q_access q_system_file q_destination_exists q_missing q_other
h_empty h_row h_clear
c_title c_label c_idle c_bad c_warn c_ok c_ok_sub c_why c_do c_trap c_trap_why c_trap_do c_cmd_why c_cmd_do
c_call c_call_sub c_call_btn c_clip c_clip_sub
t_startup t_startup_sub t_open t_ok t_look t_command t_temporary t_unusual_folder t_script t_none
g_look g_def g_menu g_menu_label g_adv g_adv_sub g_ignored g_clear g_back
b_note
t_parent t_parent_sub n_family""".split()

_TEXT = {
"pl": """Start
Oszustwa
Kwarantanna
Historia
Narzędzia
Szybki skan
Gotowy do skanowania
Szybki skan sprawdza Pobrane i Pulpit.
Brakuje bazy wirusów
Bez niej program sprawdza tylko nazwy i budowę plików.
Pobierz bazę
Przygotowuję bazę wirusów
To może potrwać kilka minut. Możesz dalej korzystać z programu.
Baza wirusów jest nieaktualna
Aktualizuj
Nie znaleziono zagrożeń
Ostatni skan: {when}, pliki: {count}
Pliki do decyzji: {count}
Pokaż
Skanuj pendrive
Nie znaleziono podłączonego pendrive’a.
Dostałeś dziwną wiadomość albo link?
Sprawdź
Treść zostaje na Twoim komputerze.
Stan ochrony
Antywirus systemu
Włączony
Wyłączony
Wymaga uwagi
Baza wirusów ClamAV
Aktualna
Brak
Skan Microsoft Defender
Fałszywe strony (CERT Polska)
Włącz
Sprawdzone pliki: {count}
Microsoft Defender sprawdza te same pliki…
Wybierz, co sprawdzić.
Skanuj ponownie
Wykryto wirusa
Podejrzany
{engine} rozpoznaje w tym pliku zagrożenie: {name}. Nie uruchamiaj go.
To nieszkodliwy plik EICAR do testowania antywirusów.
Przenieś do kwarantanny
Pokaż w folderze
Znam ten plik, zostaw
Bez zastrzeżeń: {count}
Żaden silnik niczego w nich nie wykrył.
Sprawdzono tylko nazwy i budowę tych plików, bez bazy wirusów.
Nie udało się sprawdzić: {count}
Pliki z hasłem, zbyt duże, używane przez inny program albo zapisane tylko w chmurze.
Wszystkie pliki i szczegóły
Pokazano pierwsze {count}. Pozostałe są na liście plików.
Udaje dokument lub zdjęcie, a jest programem.
Nazwa pliku ukrywa jego prawdziwy rodzaj.
Zawiera polecenia typowe dla złośliwych skryptów.
Jest na wczytanej liście podejrzanych plików.
Silnik ClamAV zaleca ostrożność.
Pliki w kwarantannie nie mogą się uruchomić.
Kwarantanna jest pusta.
Przywróć
Usuń na zawsze
Przywrócić ten plik w poprzednie miejsce? Może być groźny.
Usunąć ten plik na zawsze? Tego nie da się cofnąć.
Plik zmienił się po skanie. Przeskanuj go ponownie.
Plik jest używany. Zamknij program, który go otworzył.
Brak uprawnień do tego pliku.
To plik systemu operacyjnego. Bez niego komputer mógłby przestać działać, dlatego zostaje na miejscu.
W tym miejscu jest już plik o tej nazwie. Wybierz inne.
Nie ma już tego pliku albo folderu.
Nie udało się wykonać tej operacji.
Nie było jeszcze żadnego skanu.
Pliki: {count} · Wykryte: {detected} · Podejrzane: {review}
Wyczyść historię
Czy to oszustwo?
Wklej wiadomość, adres strony lub polecenie
Wynik pojawi się tutaj.
To wygląda na oszustwo
Zachowaj ostrożność
Nie rozpoznano znanego oszustwa
To nie gwarancja. Jeśli ktoś prosi o pieniądze lub kod, zadzwoń do niego na znany Ci numer.
Co nas zaniepokoiło
Co zrobić
To pułapka: polecenie uruchamia wirusa
Ktoś każe wkleić polecenie do Windows. Prawdziwa CAPTCHA nigdy tego nie robi.
Nie wklejaj go i zamknij tę stronę. Jeśli polecenie zostało już uruchomione, przeskanuj komputer, a hasła zmień na innym urządzeniu.
To polecenie pobiera coś z internetu.
Uruchom je tylko wtedy, gdy ufasz jego źródłu.
Ktoś dzwoni i prosi o pieniądze lub instalację programu?
Odpowiedz na kilka krótkich pytań o tę rozmowę.
Sprawdź rozmowę
Ostrzegaj o groźnych poleceniach w schowku
Działa, gdy program jest otwarty. Schowek nie jest zapisywany ani wysyłany.
Autostart
Zobacz, co uruchamia się razem z komputerem.
Otwórz
Bez uwag
Warto sprawdzić
Uruchamia ukryte polecenie
Działa z folderu tymczasowego
Działa z folderu pobranych plików
Uruchamia skrypt
Brak programów w autostarcie.
Wygląd i język
Sprawdzaj też Microsoft Defenderem
„Skanuj” po kliknięciu pliku prawym przyciskiem
Skanuj w Ochronie AI
Zaawansowane
Silniki, reguły i bazy danych
Pliki oznaczone jako znane: {count}
Wyczyść
Wróć
Wersja beta. Zostaw włączony swój antywirus.
Kontrola rodzicielska
Limity czasu, gier i stron na koncie dziecka.
Dzieci""",
"en": """Home
Scams
Quarantine
History
Tools
Quick scan
Ready to scan
Quick scan checks Downloads and Desktop.
Virus database missing
Without it, only file names and structure are checked.
Get database
Preparing the virus database
This can take a few minutes. You can keep using the app.
Virus database is out of date
Update
No threats found
Last scan: {when}, files: {count}
Files to review: {count}
Show
Scan USB drive
No USB drive found.
Got a strange message or link?
Check
The text stays on your computer.
Protection status
System antivirus
On
Off
Needs attention
ClamAV virus database
Up to date
Missing
Microsoft Defender scan
Fake websites (CERT Polska)
Turn on
Files checked: {count}
Microsoft Defender is checking the same files…
Choose what to scan.
Scan again
Virus found
Suspicious
{engine} recognises a threat in this file: {name}. Do not open it.
This is the harmless EICAR file for testing antivirus software.
Move to quarantine
Show in folder
I know this file, keep it
Nothing found: {count}
No engine found anything in them.
Only names and structure were checked, without a virus database.
Could not be checked: {count}
Password-protected, too large, in use by another program, or stored only in the cloud.
All files and details
Showing the first {count}. The rest are in the file list.
Pretends to be a document or picture but is a program.
The file name hides its real type.
Contains commands typical of malicious scripts.
It is on the imported list of suspicious files.
The ClamAV engine advises caution.
Files in quarantine cannot run.
Quarantine is empty.
Restore
Delete forever
Restore this file to its original place? It may be dangerous.
Delete this file forever? This cannot be undone.
The file changed after the scan. Scan it again.
The file is in use. Close the program that opened it.
No permission to access this file.
This is an operating system file. The computer might stop working without it, so it stays in place.
A file with this name already exists there. Choose another place.
This file or folder no longer exists.
The operation could not be completed.
No scans yet.
Files: {count} · Found: {detected} · Suspicious: {review}
Clear history
Is this a scam?
Paste a message, web address or command
The result will appear here.
This looks like a scam
Be careful
No known scam recognised
This is not a guarantee. If someone asks for money or a code, call them on a number you already know.
What worried us
What to do
It’s a trap: this command runs malware
Someone wants you to paste a command into Windows. A real CAPTCHA never does that.
Do not paste it, and close that page. If the command has already run, scan the computer and change your passwords on another device.
This command downloads something from the internet.
Run it only if you trust its source.
Is someone calling to ask for money or to install a program?
Answer a few short questions about the call.
Check the call
Warn about dangerous commands in the clipboard
Works while the app is open. The clipboard is never saved or sent.
Startup programs
See what starts together with the computer.
Open
Nothing unusual
Worth checking
Runs a hidden command
Runs from a temporary folder
Runs from a downloads folder
Runs a script
No startup programs.
Appearance and language
Also check with Microsoft Defender
“Scan” in the file right-click menu
Scan with AI Security
Advanced
Engines, rules and databases
Files marked as known: {count}
Clear
Back
Beta version. Keep your antivirus turned on.
Parental control
Time, game and website limits for the child's account.
Children""",
"de": """Start
Betrug
Quarantäne
Verlauf
Werkzeuge
Schnellscan
Bereit zum Scannen
Der Schnellscan prüft Downloads und Desktop.
Virendatenbank fehlt
Ohne sie werden nur Name und Aufbau der Dateien geprüft.
Datenbank laden
Virendatenbank wird vorbereitet
Das kann einige Minuten dauern. Sie können weiterarbeiten.
Virendatenbank ist veraltet
Aktualisieren
Keine Bedrohungen gefunden
Letzter Scan: {when}, Dateien: {count}
Zu prüfende Dateien: {count}
Anzeigen
USB-Stick scannen
Kein USB-Stick gefunden.
Seltsame Nachricht oder Link erhalten?
Prüfen
Der Text bleibt auf Ihrem Computer.
Schutzstatus
System-Virenschutz
Ein
Aus
Achtung nötig
ClamAV-Virendatenbank
Aktuell
Fehlt
Microsoft Defender-Scan
Gefälschte Websites (CERT Polska)
Einschalten
Geprüfte Dateien: {count}
Microsoft Defender prüft dieselben Dateien…
Wählen Sie, was gescannt werden soll.
Erneut scannen
Virus gefunden
Verdächtig
{engine} erkennt in dieser Datei eine Bedrohung: {name}. Nicht öffnen.
Das ist die harmlose EICAR-Datei zum Testen von Virenscannern.
In Quarantäne verschieben
Im Ordner anzeigen
Ich kenne die Datei, behalten
Ohne Befund: {count}
Keine Engine hat darin etwas gefunden.
Nur Name und Aufbau wurden geprüft, ohne Virendatenbank.
Nicht prüfbar: {count}
Passwortgeschützt, zu groß, von einem Programm verwendet oder nur in der Cloud gespeichert.
Alle Dateien und Details
Die ersten {count} werden angezeigt. Der Rest steht in der Dateiliste.
Gibt sich als Dokument oder Bild aus, ist aber ein Programm.
Der Dateiname verbirgt den wahren Typ.
Enthält Befehle, die für schädliche Skripte typisch sind.
Steht auf der importierten Liste verdächtiger Dateien.
Die ClamAV-Engine rät zur Vorsicht.
Dateien in Quarantäne können nicht starten.
Die Quarantäne ist leer.
Wiederherstellen
Endgültig löschen
Datei am alten Ort wiederherstellen? Sie kann gefährlich sein.
Datei endgültig löschen? Das lässt sich nicht rückgängig machen.
Die Datei hat sich nach dem Scan geändert. Bitte erneut scannen.
Die Datei wird verwendet. Schließen Sie das Programm, das sie geöffnet hat.
Keine Berechtigung für diese Datei.
Das ist eine Systemdatei. Ohne sie könnte der Computer ausfallen, daher bleibt sie an ihrem Platz.
Dort gibt es bereits eine Datei mit diesem Namen. Wählen Sie einen anderen Ort.
Diese Datei oder dieser Ordner existiert nicht mehr.
Der Vorgang konnte nicht abgeschlossen werden.
Noch keine Scans.
Dateien: {count} · Gefunden: {detected} · Verdächtig: {review}
Verlauf löschen
Ist das Betrug?
Nachricht, Webadresse oder Befehl einfügen
Das Ergebnis erscheint hier.
Das sieht nach Betrug aus
Seien Sie vorsichtig
Kein bekannter Betrug erkannt
Das ist keine Garantie. Wer Geld oder einen Code verlangt, den rufen Sie unter einer bekannten Nummer an.
Was uns aufgefallen ist
Was zu tun ist
Eine Falle: Der Befehl startet Schadsoftware
Jemand will, dass Sie einen Befehl in Windows einfügen. Ein echtes CAPTCHA tut das nie.
Nicht einfügen und die Seite schließen. Wurde der Befehl schon ausgeführt, scannen Sie den Computer und ändern Sie Passwörter auf einem anderen Gerät.
Dieser Befehl lädt etwas aus dem Internet.
Führen Sie ihn nur aus, wenn Sie der Quelle vertrauen.
Ruft jemand an und will Geld oder eine Programminstallation?
Beantworten Sie einige kurze Fragen zum Anruf.
Anruf prüfen
Vor gefährlichen Befehlen in der Zwischenablage warnen
Aktiv, solange die App offen ist. Die Zwischenablage wird nie gespeichert oder gesendet.
Autostart
Sehen Sie, was mit dem Computer startet.
Öffnen
Unauffällig
Prüfenswert
Führt einen versteckten Befehl aus
Startet aus einem temporären Ordner
Startet aus einem Download-Ordner
Startet ein Skript
Keine Autostart-Programme.
Aussehen und Sprache
Auch mit Microsoft Defender prüfen
„Scannen“ im Rechtsklickmenü von Dateien
Mit KI-Sicherheit scannen
Erweitert
Engines, Regeln und Datenbanken
Als bekannt markierte Dateien: {count}
Leeren
Zurück
Betaversion. Lassen Sie Ihren Virenschutz eingeschaltet.
Kindersicherung
Zeit-, Spiele- und Website-Limits für das Konto des Kindes.
Kinder""",
"fr": """Accueil
Arnaques
Quarantaine
Historique
Outils
Analyse rapide
Prêt pour l’analyse
L’analyse rapide vérifie Téléchargements et Bureau.
Base antivirus absente
Sans elle, seuls le nom et la structure des fichiers sont vérifiés.
Obtenir la base
Préparation de la base antivirus
Cela peut prendre quelques minutes. Vous pouvez continuer à utiliser l’application.
La base antivirus est obsolète
Mettre à jour
Aucune menace trouvée
Dernière analyse : {when}, fichiers : {count}
Fichiers à examiner : {count}
Afficher
Analyser une clé USB
Aucune clé USB trouvée.
Un message ou un lien étrange ?
Vérifier
Le texte reste sur votre ordinateur.
État de la protection
Antivirus du système
Activé
Désactivé
À vérifier
Base antivirus ClamAV
À jour
Absente
Analyse Microsoft Defender
Faux sites (CERT Polska)
Activer
Fichiers vérifiés : {count}
Microsoft Defender vérifie les mêmes fichiers…
Choisissez quoi analyser.
Analyser à nouveau
Virus détecté
Suspect
{engine} reconnaît une menace dans ce fichier : {name}. Ne l’ouvrez pas.
C’est le fichier EICAR inoffensif servant à tester les antivirus.
Mettre en quarantaine
Afficher dans le dossier
Je connais ce fichier, garder
Rien à signaler : {count}
Aucun moteur n’y a rien trouvé.
Seuls le nom et la structure ont été vérifiés, sans base antivirus.
Non vérifiés : {count}
Protégés par mot de passe, trop volumineux, utilisés par un programme ou stockés seulement dans le cloud.
Tous les fichiers et détails
Les {count} premiers sont affichés. Le reste est dans la liste.
Se fait passer pour un document ou une image, mais c’est un programme.
Le nom du fichier cache son vrai type.
Contient des commandes typiques de scripts malveillants.
Il figure sur la liste importée de fichiers suspects.
Le moteur ClamAV conseille la prudence.
Les fichiers en quarantaine ne peuvent pas s’exécuter.
La quarantaine est vide.
Restaurer
Supprimer définitivement
Restaurer ce fichier à son emplacement d’origine ? Il peut être dangereux.
Supprimer ce fichier définitivement ? Cette action est irréversible.
Le fichier a changé depuis l’analyse. Analysez-le à nouveau.
Le fichier est utilisé. Fermez le programme qui l’a ouvert.
Accès à ce fichier refusé.
C’est un fichier du système. L’ordinateur pourrait ne plus fonctionner sans lui, il reste donc en place.
Un fichier du même nom existe déjà ici. Choisissez un autre emplacement.
Ce fichier ou dossier n’existe plus.
L’opération n’a pas pu aboutir.
Aucune analyse pour l’instant.
Fichiers : {count} · Détectés : {detected} · Suspects : {review}
Effacer l’historique
Est-ce une arnaque ?
Collez un message, une adresse web ou une commande
Le résultat s’affichera ici.
Cela ressemble à une arnaque
Soyez prudent
Aucune arnaque connue reconnue
Ce n’est pas une garantie. Si l’on vous demande de l’argent ou un code, appelez la personne à un numéro que vous connaissez.
Ce qui nous a alertés
Que faire
C’est un piège : cette commande lance un virus
On vous demande de coller une commande dans Windows. Un vrai CAPTCHA ne fait jamais cela.
Ne la collez pas et fermez la page. Si la commande a déjà été lancée, analysez l’ordinateur et changez vos mots de passe sur un autre appareil.
Cette commande télécharge quelque chose sur Internet.
Lancez-la seulement si vous faites confiance à sa source.
On vous appelle pour de l’argent ou pour installer un programme ?
Répondez à quelques questions courtes sur l’appel.
Vérifier l’appel
Avertir des commandes dangereuses dans le presse-papiers
Actif quand l’application est ouverte. Le presse-papiers n’est ni enregistré ni envoyé.
Démarrage
Voyez ce qui se lance avec l’ordinateur.
Ouvrir
Rien d’inhabituel
À vérifier
Lance une commande cachée
S’exécute depuis un dossier temporaire
S’exécute depuis un dossier de téléchargements
Lance un script
Aucun programme au démarrage.
Apparence et langue
Vérifier aussi avec Microsoft Defender
« Analyser » dans le menu du clic droit
Analyser avec Sécurité IA
Avancé
Moteurs, règles et bases de données
Fichiers marqués comme connus : {count}
Effacer
Retour
Version bêta. Gardez votre antivirus activé.
Contrôle parental
Limites de temps, de jeux et de sites pour le compte de l’enfant.
Enfants""",
"es": """Inicio
Estafas
Cuarentena
Historial
Herramientas
Análisis rápido
Listo para analizar
El análisis rápido revisa Descargas y Escritorio.
Falta la base de virus
Sin ella solo se revisan el nombre y la estructura de los archivos.
Obtener la base
Preparando la base de virus
Puede tardar unos minutos. Puedes seguir usando la aplicación.
La base de virus está desactualizada
Actualizar
No se encontraron amenazas
Último análisis: {when}, archivos: {count}
Archivos por revisar: {count}
Mostrar
Analizar memoria USB
No se encontró ninguna memoria USB.
¿Has recibido un mensaje o enlace extraño?
Comprobar
El texto se queda en tu ordenador.
Estado de la protección
Antivirus del sistema
Activado
Desactivado
Requiere atención
Base de virus de ClamAV
Al día
Falta
Análisis de Microsoft Defender
Webs falsas (CERT Polska)
Activar
Archivos revisados: {count}
Microsoft Defender está revisando los mismos archivos…
Elige qué analizar.
Analizar de nuevo
Virus detectado
Sospechoso
{engine} reconoce una amenaza en este archivo: {name}. No lo abras.
Es el archivo inofensivo EICAR para probar antivirus.
Mover a cuarentena
Mostrar en la carpeta
Conozco este archivo, conservar
Sin hallazgos: {count}
Ningún motor encontró nada en ellos.
Solo se revisaron el nombre y la estructura, sin base de virus.
No se pudieron revisar: {count}
Con contraseña, demasiado grandes, en uso por otro programa o guardados solo en la nube.
Todos los archivos y detalles
Se muestran los primeros {count}. El resto está en la lista.
Finge ser un documento o una imagen, pero es un programa.
El nombre del archivo oculta su tipo real.
Contiene órdenes típicas de scripts maliciosos.
Está en la lista importada de archivos sospechosos.
El motor ClamAV aconseja precaución.
Los archivos en cuarentena no pueden ejecutarse.
La cuarentena está vacía.
Restaurar
Eliminar para siempre
¿Restaurar este archivo en su lugar original? Puede ser peligroso.
¿Eliminar este archivo para siempre? No se puede deshacer.
El archivo cambió después del análisis. Analízalo de nuevo.
El archivo está en uso. Cierra el programa que lo abrió.
Sin permiso para acceder a este archivo.
Es un archivo del sistema. Sin él el ordenador podría dejar de funcionar, así que se queda en su sitio.
Ya existe un archivo con ese nombre. Elige otro lugar.
Este archivo o carpeta ya no existe.
No se pudo completar la operación.
Aún no hay análisis.
Archivos: {count} · Detectados: {detected} · Sospechosos: {review}
Borrar historial
¿Es una estafa?
Pega un mensaje, una dirección web o una orden
El resultado aparecerá aquí.
Esto parece una estafa
Ten cuidado
No se reconoció ninguna estafa conocida
No es una garantía. Si alguien te pide dinero o un código, llámale a un número que ya conozcas.
Qué nos preocupó
Qué hacer
Es una trampa: esta orden ejecuta un virus
Alguien quiere que pegues una orden en Windows. Un CAPTCHA real nunca hace eso.
No la pegues y cierra esa página. Si ya se ejecutó, analiza el ordenador y cambia tus contraseñas en otro dispositivo.
Esta orden descarga algo de internet.
Ejecútala solo si confías en su origen.
¿Alguien llama para pedir dinero o que instales un programa?
Responde unas preguntas breves sobre la llamada.
Comprobar la llamada
Avisar de órdenes peligrosas en el portapapeles
Funciona con la aplicación abierta. El portapapeles nunca se guarda ni se envía.
Programas de inicio
Mira qué se inicia con el ordenador.
Abrir
Nada extraño
Conviene revisar
Ejecuta una orden oculta
Se ejecuta desde una carpeta temporal
Se ejecuta desde una carpeta de descargas
Ejecuta un script
No hay programas de inicio.
Aspecto e idioma
Comprobar también con Microsoft Defender
«Analizar» en el menú del botón derecho
Analizar con Seguridad IA
Avanzado
Motores, reglas y bases de datos
Archivos marcados como conocidos: {count}
Borrar
Volver
Versión beta. Mantén tu antivirus activado.
Control parental
Límites de tiempo, juegos y sitios web para la cuenta del niño.
Niños""",
"it": """Home
Truffe
Quarantena
Cronologia
Strumenti
Scansione rapida
Pronto per la scansione
La scansione rapida controlla Download e Desktop.
Manca il database dei virus
Senza, vengono controllati solo nome e struttura dei file.
Scarica database
Preparazione del database dei virus
Può richiedere alcuni minuti. Puoi continuare a usare l’app.
Il database dei virus non è aggiornato
Aggiorna
Nessuna minaccia trovata
Ultima scansione: {when}, file: {count}
File da valutare: {count}
Mostra
Scansiona chiavetta USB
Nessuna chiavetta USB trovata.
Hai ricevuto un messaggio o link strano?
Controlla
Il testo resta sul tuo computer.
Stato della protezione
Antivirus di sistema
Attivo
Disattivato
Richiede attenzione
Database virus ClamAV
Aggiornato
Mancante
Scansione Microsoft Defender
Siti falsi (CERT Polska)
Attiva
File controllati: {count}
Microsoft Defender sta controllando gli stessi file…
Scegli cosa controllare.
Ripeti scansione
Virus trovato
Sospetto
{engine} riconosce una minaccia in questo file: {name}. Non aprirlo.
È il file innocuo EICAR per provare gli antivirus.
Metti in quarantena
Mostra nella cartella
Conosco questo file, tienilo
Nessun problema: {count}
Nessun motore ha trovato qualcosa.
Controllati solo nome e struttura, senza database dei virus.
Non controllati: {count}
Protetti da password, troppo grandi, in uso da un altro programma o solo nel cloud.
Tutti i file e i dettagli
Mostrati i primi {count}. Gli altri sono nell’elenco.
Finge di essere un documento o un’immagine, ma è un programma.
Il nome del file nasconde il suo vero tipo.
Contiene comandi tipici di script dannosi.
È nell’elenco importato di file sospetti.
Il motore ClamAV consiglia prudenza.
I file in quarantena non possono avviarsi.
La quarantena è vuota.
Ripristina
Elimina per sempre
Ripristinare il file nella posizione originale? Può essere pericoloso.
Eliminare il file per sempre? Non si può annullare.
Il file è cambiato dopo la scansione. Ripeti la scansione.
Il file è in uso. Chiudi il programma che lo ha aperto.
Nessun permesso per questo file.
È un file di sistema. Senza di esso il computer potrebbe non funzionare, quindi resta al suo posto.
Esiste già un file con questo nome. Scegli un’altra posizione.
Questo file o cartella non esiste più.
Impossibile completare l’operazione.
Ancora nessuna scansione.
File: {count} · Rilevati: {detected} · Sospetti: {review}
Cancella cronologia
È una truffa?
Incolla un messaggio, un indirizzo web o un comando
Il risultato apparirà qui.
Sembra una truffa
Fai attenzione
Nessuna truffa nota riconosciuta
Non è una garanzia. Se qualcuno chiede soldi o un codice, chiamalo a un numero che già conosci.
Cosa ci ha insospettito
Cosa fare
È una trappola: il comando avvia un virus
Qualcuno vuole farti incollare un comando in Windows. Un vero CAPTCHA non lo fa mai.
Non incollarlo e chiudi la pagina. Se il comando è già stato eseguito, scansiona il computer e cambia le password su un altro dispositivo.
Questo comando scarica qualcosa da internet.
Eseguilo solo se ti fidi della fonte.
Qualcuno chiama per soldi o per far installare un programma?
Rispondi a poche brevi domande sulla chiamata.
Controlla la chiamata
Avvisa di comandi pericolosi negli appunti
Funziona con l’app aperta. Gli appunti non vengono mai salvati né inviati.
Avvio automatico
Guarda cosa si avvia insieme al computer.
Apri
Niente di insolito
Da controllare
Esegue un comando nascosto
Si avvia da una cartella temporanea
Si avvia da una cartella di download
Esegue uno script
Nessun programma all’avvio.
Aspetto e lingua
Controlla anche con Microsoft Defender
“Scansiona” nel menu del tasto destro
Scansiona con Sicurezza IA
Avanzate
Motori, regole e database
File segnati come noti: {count}
Svuota
Indietro
Versione beta. Tieni attivo il tuo antivirus.
Controllo parentale
Limiti di tempo, giochi e siti per l’account del bambino.
Bambini""",
"pt": """Início
Golpes
Quarentena
Histórico
Ferramentas
Verificação rápida
Pronto para analisar
A verificação rápida analisa Downloads e Área de trabalho.
Falta a base de vírus
Sem ela, só o nome e a estrutura dos arquivos são verificados.
Obter a base
Preparando a base de vírus
Pode levar alguns minutos. Você pode continuar usando o aplicativo.
A base de vírus está desatualizada
Atualizar
Nenhuma ameaça encontrada
Última verificação: {when}, arquivos: {count}
Arquivos para decidir: {count}
Mostrar
Verificar pendrive
Nenhum pendrive encontrado.
Recebeu uma mensagem ou link estranho?
Verificar
O texto fica no seu computador.
Estado da proteção
Antivírus do sistema
Ativado
Desativado
Requer atenção
Base de vírus ClamAV
Atualizada
Ausente
Verificação do Microsoft Defender
Sites falsos (CERT Polska)
Ativar
Arquivos verificados: {count}
O Microsoft Defender está verificando os mesmos arquivos…
Escolha o que verificar.
Verificar novamente
Vírus encontrado
Suspeito
{engine} reconhece uma ameaça neste arquivo: {name}. Não o abra.
É o arquivo inofensivo EICAR para testar antivírus.
Mover para quarentena
Mostrar na pasta
Conheço este arquivo, manter
Sem problemas: {count}
Nenhum mecanismo encontrou algo neles.
Só o nome e a estrutura foram verificados, sem base de vírus.
Não foi possível verificar: {count}
Com senha, grandes demais, em uso por outro programa ou guardados só na nuvem.
Todos os arquivos e detalhes
Mostrando os primeiros {count}. O restante está na lista.
Finge ser documento ou imagem, mas é um programa.
O nome do arquivo esconde seu tipo real.
Contém comandos típicos de scripts maliciosos.
Está na lista importada de arquivos suspeitos.
O mecanismo ClamAV recomenda cautela.
Arquivos em quarentena não podem ser executados.
A quarentena está vazia.
Restaurar
Excluir para sempre
Restaurar este arquivo no local original? Pode ser perigoso.
Excluir este arquivo para sempre? Não é possível desfazer.
O arquivo mudou após a verificação. Verifique-o novamente.
O arquivo está em uso. Feche o programa que o abriu.
Sem permissão para acessar este arquivo.
É um arquivo do sistema. Sem ele o computador pode parar de funcionar, por isso fica no lugar.
Já existe um arquivo com esse nome. Escolha outro local.
Este arquivo ou pasta não existe mais.
Não foi possível concluir a operação.
Nenhuma verificação ainda.
Arquivos: {count} · Detectados: {detected} · Suspeitos: {review}
Limpar histórico
Isto é um golpe?
Cole uma mensagem, um endereço ou um comando
O resultado aparecerá aqui.
Isto parece um golpe
Tenha cuidado
Nenhum golpe conhecido reconhecido
Não é uma garantia. Se alguém pedir dinheiro ou um código, ligue para um número que você já conhece.
O que nos preocupou
O que fazer
É uma armadilha: este comando executa um vírus
Alguém quer que você cole um comando no Windows. Um CAPTCHA real nunca faz isso.
Não cole e feche a página. Se o comando já foi executado, verifique o computador e troque as senhas em outro aparelho.
Este comando baixa algo da internet.
Execute-o só se confiar na origem.
Alguém liga pedindo dinheiro ou para instalar um programa?
Responda a algumas perguntas curtas sobre a ligação.
Verificar a ligação
Avisar sobre comandos perigosos na área de transferência
Funciona com o aplicativo aberto. A área de transferência nunca é salva nem enviada.
Inicialização
Veja o que inicia junto com o computador.
Abrir
Nada incomum
Vale verificar
Executa um comando oculto
Executa de uma pasta temporária
Executa de uma pasta de downloads
Executa um script
Nenhum programa na inicialização.
Aparência e idioma
Verificar também com o Microsoft Defender
“Verificar” no menu do botão direito
Verificar com Segurança IA
Avançado
Mecanismos, regras e bases de dados
Arquivos marcados como conhecidos: {count}
Limpar
Voltar
Versão beta. Mantenha seu antivírus ativado.
Controlo parental
Limites de tempo, jogos e sites na conta da criança.
Crianças""",
"nl": """Start
Oplichting
Quarantaine
Geschiedenis
Hulpmiddelen
Snelle scan
Klaar om te scannen
De snelle scan controleert Downloads en Bureaublad.
Virusdatabase ontbreekt
Zonder database worden alleen naam en opbouw van bestanden gecontroleerd.
Database ophalen
Virusdatabase wordt voorbereid
Dit kan enkele minuten duren. U kunt de app blijven gebruiken.
Virusdatabase is verouderd
Bijwerken
Geen bedreigingen gevonden
Laatste scan: {when}, bestanden: {count}
Te beoordelen bestanden: {count}
Tonen
USB-stick scannen
Geen USB-stick gevonden.
Een vreemd bericht of een vreemde link gekregen?
Controleren
De tekst blijft op uw computer.
Beveiligingsstatus
Antivirus van het systeem
Aan
Uit
Vraagt aandacht
ClamAV-virusdatabase
Actueel
Ontbreekt
Microsoft Defender-scan
Valse websites (CERT Polska)
Inschakelen
Gecontroleerde bestanden: {count}
Microsoft Defender controleert dezelfde bestanden…
Kies wat u wilt scannen.
Opnieuw scannen
Virus gevonden
Verdacht
{engine} herkent een bedreiging in dit bestand: {name}. Open het niet.
Dit is het onschuldige EICAR-bestand om antivirus te testen.
Naar quarantaine
Tonen in map
Ik ken dit bestand, behouden
Niets gevonden: {count}
Geen enkele engine vond er iets in.
Alleen naam en opbouw zijn gecontroleerd, zonder virusdatabase.
Niet te controleren: {count}
Met wachtwoord, te groot, in gebruik door een programma of alleen in de cloud opgeslagen.
Alle bestanden en details
De eerste {count} worden getoond. De rest staat in de lijst.
Doet zich voor als document of foto, maar is een programma.
De bestandsnaam verbergt het echte type.
Bevat opdrachten die typisch zijn voor schadelijke scripts.
Staat op de geïmporteerde lijst met verdachte bestanden.
De ClamAV-engine raadt voorzichtigheid aan.
Bestanden in quarantaine kunnen niet starten.
De quarantaine is leeg.
Herstellen
Definitief verwijderen
Dit bestand op de oude plek herstellen? Het kan gevaarlijk zijn.
Dit bestand definitief verwijderen? Dit kan niet ongedaan worden gemaakt.
Het bestand is na de scan gewijzigd. Scan het opnieuw.
Het bestand is in gebruik. Sluit het programma dat het opende.
Geen toegang tot dit bestand.
Dit is een systeembestand. Zonder dit bestand werkt de computer misschien niet meer, dus het blijft staan.
Er staat daar al een bestand met deze naam. Kies een andere plek.
Dit bestand of deze map bestaat niet meer.
De bewerking is niet gelukt.
Nog geen scans.
Bestanden: {count} · Gevonden: {detected} · Verdacht: {review}
Geschiedenis wissen
Is dit oplichting?
Plak een bericht, webadres of opdracht
Het resultaat verschijnt hier.
Dit lijkt op oplichting
Wees voorzichtig
Geen bekende oplichting herkend
Dit is geen garantie. Vraagt iemand om geld of een code, bel dan op een nummer dat u al kent.
Wat ons opviel
Wat te doen
Een valstrik: deze opdracht start een virus
Iemand wil dat u een opdracht in Windows plakt. Een echte CAPTCHA doet dat nooit.
Plak de opdracht niet en sluit de pagina. Is de opdracht al uitgevoerd, scan dan de computer en wijzig uw wachtwoorden op een ander apparaat.
Deze opdracht downloadt iets van internet.
Voer de opdracht alleen uit als u de bron vertrouwt.
Belt iemand om geld of om een programma te installeren?
Beantwoord enkele korte vragen over het gesprek.
Gesprek controleren
Waarschuwen voor gevaarlijke opdrachten op het klembord
Werkt zolang de app open is. Het klembord wordt nooit opgeslagen of verzonden.
Opstartprogramma’s
Bekijk wat samen met de computer start.
Openen
Niets bijzonders
De moeite waard om te controleren
Voert een verborgen opdracht uit
Start vanuit een tijdelijke map
Start vanuit een downloadmap
Start een script
Geen opstartprogramma’s.
Weergave en taal
Ook controleren met Microsoft Defender
‘Scannen’ in het rechtsklikmenu
Scannen met AI-beveiliging
Geavanceerd
Engines, regels en databases
Als bekend gemarkeerde bestanden: {count}
Wissen
Terug
Bètaversie. Laat uw antivirus ingeschakeld.
Ouderlijk toezicht
Limieten voor tijd, games en websites op het account van het kind.
Kinderen""",
"cs": """Domů
Podvody
Karanténa
Historie
Nástroje
Rychlá kontrola
Připraveno ke kontrole
Rychlá kontrola prověří Stažené soubory a Plochu.
Chybí virová databáze
Bez ní se kontrolují jen názvy a struktura souborů.
Stáhnout databázi
Připravuje se virová databáze
Může to trvat několik minut. Aplikaci můžete dál používat.
Virová databáze je zastaralá
Aktualizovat
Žádné hrozby nenalezeny
Poslední kontrola: {when}, soubory: {count}
Soubory k rozhodnutí: {count}
Zobrazit
Zkontrolovat USB disk
Žádný USB disk nebyl nalezen.
Dostali jste podivnou zprávu nebo odkaz?
Zkontrolovat
Text zůstává ve vašem počítači.
Stav ochrany
Antivirus systému
Zapnuto
Vypnuto
Vyžaduje pozornost
Virová databáze ClamAV
Aktuální
Chybí
Kontrola Microsoft Defender
Falešné weby (CERT Polska)
Zapnout
Zkontrolované soubory: {count}
Microsoft Defender kontroluje stejné soubory…
Vyberte, co zkontrolovat.
Zkontrolovat znovu
Nalezen virus
Podezřelý
{engine} v tomto souboru rozpoznal hrozbu: {name}. Neotevírejte ho.
Je to neškodný soubor EICAR pro testování antivirů.
Přesunout do karantény
Zobrazit ve složce
Soubor znám, ponechat
Bez nálezu: {count}
Žádný modul v nich nic nenašel.
Kontrolovaly se jen názvy a struktura, bez virové databáze.
Nepodařilo se zkontrolovat: {count}
S heslem, příliš velké, používané jiným programem nebo uložené jen v cloudu.
Všechny soubory a podrobnosti
Zobrazeno prvních {count}. Ostatní jsou v seznamu.
Vydává se za dokument nebo obrázek, ale je to program.
Název souboru skrývá jeho skutečný typ.
Obsahuje příkazy typické pro škodlivé skripty.
Je na importovaném seznamu podezřelých souborů.
Modul ClamAV doporučuje opatrnost.
Soubory v karanténě se nemohou spustit.
Karanténa je prázdná.
Obnovit
Smazat navždy
Obnovit soubor na původní místo? Může být nebezpečný.
Smazat soubor navždy? Nelze to vrátit.
Soubor se po kontrole změnil. Zkontrolujte ho znovu.
Soubor se používá. Zavřete program, který ho otevřel.
K souboru nemáte oprávnění.
Je to systémový soubor. Bez něj by počítač nemusel fungovat, proto zůstává na místě.
Soubor s tímto názvem už tam je. Vyberte jiné místo.
Soubor nebo složka už neexistuje.
Operaci se nepodařilo dokončit.
Zatím žádná kontrola.
Soubory: {count} · Nalezeno: {detected} · Podezřelé: {review}
Vymazat historii
Je to podvod?
Vložte zprávu, webovou adresu nebo příkaz
Výsledek se zobrazí zde.
Vypadá to jako podvod
Buďte opatrní
Žádný známý podvod nerozpoznán
Není to záruka. Pokud někdo chce peníze nebo kód, zavolejte mu na číslo, které už znáte.
Co nás znepokojilo
Co dělat
Je to past: příkaz spouští virus
Někdo chce, abyste vložili příkaz do Windows. Skutečná CAPTCHA to nikdy nedělá.
Nevkládejte ho a stránku zavřete. Pokud už byl spuštěn, zkontrolujte počítač a hesla změňte na jiném zařízení.
Tento příkaz něco stahuje z internetu.
Spusťte ho jen tehdy, když jeho zdroji věříte.
Volá někdo kvůli penězům nebo instalaci programu?
Odpovězte na několik krátkých otázek o hovoru.
Zkontrolovat hovor
Varovat před nebezpečnými příkazy ve schránce
Funguje, když je aplikace otevřená. Schránka se neukládá ani neodesílá.
Po spuštění
Podívejte se, co se spouští s počítačem.
Otevřít
Nic neobvyklého
Stojí za kontrolu
Spouští skrytý příkaz
Běží z dočasné složky
Běží ze složky stažených souborů
Spouští skript
Žádné programy po spuštění.
Vzhled a jazyk
Kontrolovat také pomocí Microsoft Defenderu
„Zkontrolovat“ v nabídce pravého tlačítka
Zkontrolovat v Zabezpečení AI
Pokročilé
Moduly, pravidla a databáze
Soubory označené jako známé: {count}
Vymazat
Zpět
Beta verze. Nechte svůj antivirus zapnutý.
Rodičovská kontrola
Omezení času, her a webů na účtu dítěte.
Děti""",
"sk": """Domov
Podvody
Karanténa
História
Nástroje
Rýchla kontrola
Pripravené na kontrolu
Rýchla kontrola preverí Stiahnuté súbory a Plochu.
Chýba vírusová databáza
Bez nej sa kontrolujú len názvy a štruktúra súborov.
Stiahnuť databázu
Pripravuje sa vírusová databáza
Môže to trvať niekoľko minút. Aplikáciu môžete ďalej používať.
Vírusová databáza je zastaraná
Aktualizovať
Nenašli sa žiadne hrozby
Posledná kontrola: {when}, súbory: {count}
Súbory na rozhodnutie: {count}
Zobraziť
Skontrolovať USB kľúč
Nenašiel sa žiadny USB kľúč.
Dostali ste čudnú správu alebo odkaz?
Skontrolovať
Text zostáva vo vašom počítači.
Stav ochrany
Antivírus systému
Zapnuté
Vypnuté
Vyžaduje pozornosť
Vírusová databáza ClamAV
Aktuálna
Chýba
Kontrola Microsoft Defender
Falošné weby (CERT Polska)
Zapnúť
Skontrolované súbory: {count}
Microsoft Defender kontroluje tie isté súbory…
Vyberte, čo skontrolovať.
Skontrolovať znova
Našiel sa vírus
Podozrivý
{engine} v tomto súbore rozpoznal hrozbu: {name}. Neotvárajte ho.
Je to neškodný súbor EICAR na testovanie antivírusov.
Presunúť do karantény
Zobraziť v priečinku
Súbor poznám, ponechať
Bez nálezu: {count}
Žiadny modul v nich nič nenašiel.
Skontrolovali sa len názvy a štruktúra, bez vírusovej databázy.
Nepodarilo sa skontrolovať: {count}
S heslom, príliš veľké, používané iným programom alebo uložené len v cloude.
Všetky súbory a podrobnosti
Zobrazených prvých {count}. Ostatné sú v zozname.
Vydáva sa za dokument alebo obrázok, ale je to program.
Názov súboru skrýva jeho skutočný typ.
Obsahuje príkazy typické pre škodlivé skripty.
Je na importovanom zozname podozrivých súborov.
Modul ClamAV odporúča opatrnosť.
Súbory v karanténe sa nemôžu spustiť.
Karanténa je prázdna.
Obnoviť
Odstrániť navždy
Obnoviť súbor na pôvodné miesto? Môže byť nebezpečný.
Odstrániť súbor navždy? Nedá sa to vrátiť.
Súbor sa po kontrole zmenil. Skontrolujte ho znova.
Súbor sa používa. Zatvorte program, ktorý ho otvoril.
K súboru nemáte oprávnenie.
Je to systémový súbor. Bez neho by počítač nemusel fungovať, preto zostáva na mieste.
Súbor s týmto názvom tam už je. Vyberte iné miesto.
Súbor alebo priečinok už neexistuje.
Operáciu sa nepodarilo dokončiť.
Zatiaľ žiadna kontrola.
Súbory: {count} · Nájdené: {detected} · Podozrivé: {review}
Vymazať históriu
Je to podvod?
Vložte správu, webovú adresu alebo príkaz
Výsledok sa zobrazí tu.
Vyzerá to ako podvod
Buďte opatrní
Nerozpoznal sa žiadny známy podvod
Nie je to záruka. Ak niekto chce peniaze alebo kód, zavolajte mu na číslo, ktoré už poznáte.
Čo nás znepokojilo
Čo robiť
Je to pasca: príkaz spúšťa vírus
Niekto chce, aby ste vložili príkaz do Windows. Skutočná CAPTCHA to nikdy nerobí.
Nevkladajte ho a stránku zatvorte. Ak už bol spustený, skontrolujte počítač a heslá zmeňte na inom zariadení.
Tento príkaz niečo sťahuje z internetu.
Spustite ho len vtedy, ak dôverujete jeho zdroju.
Volá niekto kvôli peniazom alebo inštalácii programu?
Odpovedzte na niekoľko krátkych otázok o hovore.
Skontrolovať hovor
Varovať pred nebezpečnými príkazmi v schránke
Funguje, keď je aplikácia otvorená. Schránka sa neukladá ani neodosiela.
Po spustení
Pozrite sa, čo sa spúšťa s počítačom.
Otvoriť
Nič nezvyčajné
Oplatí sa skontrolovať
Spúšťa skrytý príkaz
Beží z dočasného priečinka
Beží z priečinka stiahnutých súborov
Spúšťa skript
Žiadne programy po spustení.
Vzhľad a jazyk
Kontrolovať aj pomocou Microsoft Defenderu
„Skontrolovať“ v ponuke pravého tlačidla
Skontrolovať v Ochrane AI
Pokročilé
Moduly, pravidlá a databázy
Súbory označené ako známe: {count}
Vymazať
Späť
Beta verzia. Nechajte svoj antivírus zapnutý.
Rodičovská kontrola
Obmedzenia času, hier a webov na účte dieťaťa.
Deti""",
"uk": """Головна
Шахрайство
Карантин
Історія
Інструменти
Швидка перевірка
Готово до сканування
Швидка перевірка охоплює Завантаження та Робочий стіл.
Немає бази вірусів
Без неї перевіряються лише назви й будова файлів.
Завантажити базу
Готуємо базу вірусів
Це може тривати кілька хвилин. Програмою можна користуватися далі.
База вірусів застаріла
Оновити
Загроз не знайдено
Остання перевірка: {when}, файлів: {count}
Файлів для рішення: {count}
Показати
Перевірити флешку
Підключеної флешки не знайдено.
Отримали дивне повідомлення чи посилання?
Перевірити
Текст залишається на вашому комп’ютері.
Стан захисту
Антивірус системи
Увімкнено
Вимкнено
Потребує уваги
База вірусів ClamAV
Актуальна
Немає
Перевірка Microsoft Defender
Фальшиві сайти (CERT Polska)
Увімкнути
Перевірено файлів: {count}
Microsoft Defender перевіряє ті самі файли…
Виберіть, що перевірити.
Перевірити ще раз
Знайдено вірус
Підозрілий
{engine} розпізнає в цьому файлі загрозу: {name}. Не відкривайте його.
Це безпечний файл EICAR для перевірки антивірусів.
Перемістити в карантин
Показати в папці
Я знаю цей файл, залишити
Без зауважень: {count}
Жоден модуль нічого в них не знайшов.
Перевірено лише назви й будову, без бази вірусів.
Не вдалося перевірити: {count}
Із паролем, завеликі, зайняті іншою програмою або збережені лише в хмарі.
Усі файли та подробиці
Показано перші {count}. Решта є у списку файлів.
Видає себе за документ або зображення, але це програма.
Назва файлу приховує його справжній тип.
Містить команди, типові для шкідливих скриптів.
Є в імпортованому списку підозрілих файлів.
Модуль ClamAV радить бути обережним.
Файли в карантині не можуть запуститися.
Карантин порожній.
Відновити
Видалити назавжди
Відновити файл на попереднє місце? Він може бути небезпечним.
Видалити файл назавжди? Це не можна скасувати.
Файл змінився після перевірки. Перевірте його ще раз.
Файл використовується. Закрийте програму, яка його відкрила.
Немає доступу до цього файлу.
Це системний файл. Без нього комп’ютер може перестати працювати, тому він лишається на місці.
Там уже є файл із такою назвою. Виберіть інше місце.
Цього файлу або папки вже немає.
Не вдалося виконати операцію.
Перевірок ще не було.
Файлів: {count} · Знайдено: {detected} · Підозрілих: {review}
Очистити історію
Це шахрайство?
Вставте повідомлення, адресу сайту або команду
Результат з’явиться тут.
Це схоже на шахрайство
Будьте обережні
Відомого шахрайства не розпізнано
Це не гарантія. Якщо хтось просить гроші або код, зателефонуйте йому на відомий вам номер.
Що нас насторожило
Що робити
Це пастка: команда запускає вірус
Хтось просить вставити команду у Windows. Справжня CAPTCHA ніколи цього не робить.
Не вставляйте її та закрийте сторінку. Якщо команду вже запущено, перевірте комп’ютер, а паролі змініть на іншому пристрої.
Ця команда щось завантажує з інтернету.
Запускайте її, лише якщо довіряєте джерелу.
Хтось телефонує й просить гроші або встановити програму?
Дайте відповідь на кілька коротких запитань про розмову.
Перевірити розмову
Попереджати про небезпечні команди в буфері обміну
Працює, коли програма відкрита. Буфер не зберігається й не надсилається.
Автозапуск
Подивіться, що запускається разом із комп’ютером.
Відкрити
Нічого незвичного
Варто перевірити
Запускає приховану команду
Працює з тимчасової папки
Працює з папки завантажень
Запускає скрипт
В автозапуску немає програм.
Вигляд і мова
Також перевіряти Microsoft Defender
«Сканувати» в меню правої кнопки
Сканувати в Захисті ШІ
Додатково
Модулі, правила й бази даних
Файли, позначені як відомі: {count}
Очистити
Назад
Бета-версія. Залиште свій антивірус увімкненим.
Батьківський контроль
Обмеження часу, ігор і сайтів для облікового запису дитини.
Діти""",
"ru": """Главная
Мошенники
Карантин
История
Инструменты
Быстрая проверка
Готово к проверке
Быстрая проверка охватывает Загрузки и Рабочий стол.
Нет базы вирусов
Без неё проверяются только имена и структура файлов.
Скачать базу
Готовим базу вирусов
Это может занять несколько минут. Программой можно пользоваться дальше.
База вирусов устарела
Обновить
Угроз не найдено
Последняя проверка: {when}, файлов: {count}
Файлов для решения: {count}
Показать
Проверить флешку
Подключённая флешка не найдена.
Получили странное сообщение или ссылку?
Проверить
Текст остаётся на вашем компьютере.
Состояние защиты
Антивирус системы
Включён
Выключено
Требует внимания
База вирусов ClamAV
Актуальна
Нет
Проверка Microsoft Defender
Поддельные сайты (CERT Polska)
Включить
Проверено файлов: {count}
Microsoft Defender проверяет те же файлы…
Выберите, что проверить.
Проверить снова
Найден вирус
Подозрительный
{engine} распознаёт в этом файле угрозу: {name}. Не открывайте его.
Это безвредный файл EICAR для проверки антивирусов.
Переместить в карантин
Показать в папке
Я знаю этот файл, оставить
Без замечаний: {count}
Ни один модуль ничего в них не нашёл.
Проверены только имена и структура, без базы вирусов.
Не удалось проверить: {count}
С паролем, слишком большие, занятые другой программой или хранящиеся только в облаке.
Все файлы и подробности
Показаны первые {count}. Остальные в списке файлов.
Выдаёт себя за документ или картинку, но это программа.
Имя файла скрывает его настоящий тип.
Содержит команды, типичные для вредоносных скриптов.
Есть в импортированном списке подозрительных файлов.
Модуль ClamAV советует быть осторожнее.
Файлы в карантине не могут запуститься.
Карантин пуст.
Восстановить
Удалить навсегда
Восстановить файл на прежнее место? Он может быть опасен.
Удалить файл навсегда? Это нельзя отменить.
Файл изменился после проверки. Проверьте его снова.
Файл используется. Закройте программу, которая его открыла.
Нет доступа к этому файлу.
Это системный файл. Без него компьютер может перестать работать, поэтому он остаётся на месте.
Там уже есть файл с таким именем. Выберите другое место.
Этого файла или папки больше нет.
Не удалось выполнить операцию.
Проверок ещё не было.
Файлов: {count} · Найдено: {detected} · Подозрительных: {review}
Очистить историю
Это мошенничество?
Вставьте сообщение, адрес сайта или команду
Результат появится здесь.
Похоже на мошенничество
Будьте осторожны
Известное мошенничество не распознано
Это не гарантия. Если кто-то просит деньги или код, позвоните ему по известному вам номеру.
Что нас насторожило
Что делать
Это ловушка: команда запускает вирус
Вас просят вставить команду в Windows. Настоящая CAPTCHA никогда так не делает.
Не вставляйте её и закройте страницу. Если команда уже выполнена, проверьте компьютер, а пароли смените на другом устройстве.
Эта команда что-то скачивает из интернета.
Запускайте её, только если доверяете источнику.
Кто-то звонит и просит деньги или установить программу?
Ответьте на несколько коротких вопросов о разговоре.
Проверить разговор
Предупреждать об опасных командах в буфере обмена
Работает, пока программа открыта. Буфер не сохраняется и не отправляется.
Автозапуск
Посмотрите, что запускается вместе с компьютером.
Открыть
Ничего необычного
Стоит проверить
Запускает скрытую команду
Работает из временной папки
Работает из папки загрузок
Запускает скрипт
В автозапуске нет программ.
Вид и язык
Также проверять Microsoft Defender
«Сканировать» в меню правой кнопки
Сканировать в Защите ИИ
Дополнительно
Модули, правила и базы данных
Файлы, отмеченные как известные: {count}
Очистить
Назад
Бета-версия. Оставьте свой антивирус включённым.
Родительский контроль
Ограничения времени, игр и сайтов для учётной записи ребёнка.
Дети""",
"tr": """Ana sayfa
Dolandırıcılık
Karantina
Geçmiş
Araçlar
Hızlı tarama
Taramaya hazır
Hızlı tarama İndirilenler ve Masaüstü klasörlerini denetler.
Virüs veritabanı eksik
O olmadan yalnızca dosya adları ve yapısı denetlenir.
Veritabanını al
Virüs veritabanı hazırlanıyor
Birkaç dakika sürebilir. Uygulamayı kullanmaya devam edebilirsiniz.
Virüs veritabanı güncel değil
Güncelle
Tehdit bulunamadı
Son tarama: {when}, dosya: {count}
Karar bekleyen dosya: {count}
Göster
USB belleği tara
Takılı USB bellek bulunamadı.
Tuhaf bir mesaj veya bağlantı mı aldınız?
Denetle
Metin bilgisayarınızda kalır.
Koruma durumu
Sistem antivirüsü
Açık
Kapalı
Dikkat gerekiyor
ClamAV virüs veritabanı
Güncel
Yok
Microsoft Defender taraması
Sahte siteler (CERT Polska)
Aç
Denetlenen dosya: {count}
Microsoft Defender aynı dosyaları denetliyor…
Neyin taranacağını seçin.
Yeniden tara
Virüs bulundu
Şüpheli
{engine} bu dosyada bir tehdit tanıyor: {name}. Dosyayı açmayın.
Bu, antivirüsleri denemek için kullanılan zararsız EICAR dosyasıdır.
Karantinaya taşı
Klasörde göster
Bu dosyayı tanıyorum, kalsın
Sorun yok: {count}
Hiçbir motor bunlarda bir şey bulmadı.
Virüs veritabanı olmadan yalnızca ad ve yapı denetlendi.
Denetlenemedi: {count}
Parolalı, çok büyük, başka bir programın kullandığı veya yalnızca bulutta duran dosyalar.
Tüm dosyalar ve ayrıntılar
İlk {count} gösteriliyor. Kalanlar dosya listesinde.
Belge veya resim gibi görünüyor ama bir program.
Dosya adı gerçek türünü gizliyor.
Zararlı betiklere özgü komutlar içeriyor.
İçe aktarılan şüpheli dosya listesinde yer alıyor.
ClamAV motoru dikkatli olmayı öneriyor.
Karantinadaki dosyalar çalışamaz.
Karantina boş.
Geri yükle
Kalıcı olarak sil
Dosya eski yerine geri yüklensin mi? Tehlikeli olabilir.
Dosya kalıcı olarak silinsin mi? Bu geri alınamaz.
Dosya taramadan sonra değişti. Yeniden tarayın.
Dosya kullanılıyor. Onu açan programı kapatın.
Bu dosyaya erişim izni yok.
Bu bir işletim sistemi dosyası. Onsuz bilgisayar çalışmayabilir, bu yüzden yerinde kalıyor.
Orada bu adda bir dosya zaten var. Başka bir yer seçin.
Bu dosya veya klasör artık yok.
İşlem tamamlanamadı.
Henüz tarama yok.
Dosya: {count} · Bulunan: {detected} · Şüpheli: {review}
Geçmişi temizle
Bu bir dolandırıcılık mı?
Bir mesaj, web adresi veya komut yapıştırın
Sonuç burada görünecek.
Bu dolandırıcılığa benziyor
Dikkatli olun
Bilinen bir dolandırıcılık tanınmadı
Bu bir garanti değildir. Biri para veya kod isterse, onu zaten bildiğiniz bir numaradan arayın.
Bizi ne endişelendirdi
Ne yapmalı
Bu bir tuzak: komut virüs çalıştırıyor
Biri Windows’a komut yapıştırmanızı istiyor. Gerçek bir CAPTCHA bunu asla yapmaz.
Yapıştırmayın ve sayfayı kapatın. Komut çalıştırıldıysa bilgisayarı tarayın ve parolalarınızı başka bir cihazda değiştirin.
Bu komut internetten bir şey indiriyor.
Yalnızca kaynağına güveniyorsanız çalıştırın.
Biri arayıp para mı istiyor ya da program mı kurdurmak istiyor?
Görüşme hakkında birkaç kısa soruyu yanıtlayın.
Görüşmeyi denetle
Panodaki tehlikeli komutlar için uyar
Uygulama açıkken çalışır. Pano hiçbir zaman kaydedilmez veya gönderilmez.
Başlangıç
Bilgisayarla birlikte neyin başladığını görün.
Aç
Olağan dışı bir şey yok
Denetlemeye değer
Gizli bir komut çalıştırıyor
Geçici bir klasörden çalışıyor
İndirme klasöründen çalışıyor
Bir betik çalıştırıyor
Başlangıçta program yok.
Görünüm ve dil
Microsoft Defender ile de denetle
Sağ tık menüsünde “Tara”
YZ Güvenliği ile tara
Gelişmiş
Motorlar, kurallar ve veritabanları
Bilinen olarak işaretlenen dosya: {count}
Temizle
Geri
Beta sürümü. Antivirüsünüzü açık tutun.
Ebeveyn denetimi
Çocuğun hesabı için süre, oyun ve site sınırları.
Çocuklar""",
"zh": """首页
防诈骗
隔离区
历史记录
工具
快速扫描
可以开始扫描
快速扫描会检查“下载”和“桌面”。
缺少病毒库
没有病毒库时，只能检查文件名和文件结构。
获取病毒库
正在准备病毒库
可能需要几分钟，您可以继续使用本程序。
病毒库已过期
更新
未发现威胁
上次扫描：{when}，文件数：{count}
待处理文件：{count}
查看
扫描 U 盘
未找到已连接的 U 盘。
收到了可疑的消息或链接？
检查
内容只保留在您的电脑上。
防护状态
系统杀毒软件
已开启
已关闭
需要注意
ClamAV 病毒库
最新
缺失
Microsoft Defender 扫描
虚假网站（CERT Polska）
开启
已检查文件：{count}
Microsoft Defender 正在检查相同的文件…
请选择要扫描的内容。
重新扫描
发现病毒
可疑
{engine} 在此文件中识别出威胁：{name}。请勿打开。
这是用于测试杀毒软件的无害 EICAR 文件。
移入隔离区
在文件夹中显示
我认识此文件，保留
未发现问题：{count}
没有任何引擎在其中发现问题。
没有病毒库，仅检查了文件名和文件结构。
无法检查：{count}
有密码、过大、被其他程序占用或仅保存在云端的文件。
所有文件和详细信息
显示前 {count} 个，其余在文件列表中。
伪装成文档或图片，实际上是程序。
文件名隐藏了真实类型。
包含恶意脚本常见的命令。
它在导入的可疑文件列表中。
ClamAV 引擎建议谨慎处理。
隔离区中的文件无法运行。
隔离区为空。
恢复
永久删除
将此文件恢复到原位置？它可能有危险。
永久删除此文件？此操作无法撤销。
文件在扫描后已更改，请重新扫描。
文件正在使用中，请关闭打开它的程序。
没有访问此文件的权限。
这是操作系统文件。缺少它电脑可能无法工作，因此保留在原处。
该位置已有同名文件，请选择其他位置。
此文件或文件夹已不存在。
无法完成此操作。
还没有扫描记录。
文件：{count} · 发现：{detected} · 可疑：{review}
清除历史记录
这是诈骗吗？
粘贴消息、网址或命令
结果会显示在这里。
这看起来像诈骗
请小心
未识别出已知诈骗
这并不是保证。如果有人索要钱款或验证码，请拨打您已知的号码核实。
引起我们注意的地方
该怎么做
这是陷阱：该命令会运行病毒
有人让您把命令粘贴到 Windows 中。真正的验证码绝不会这样做。
不要粘贴，并关闭该网页。如果命令已经运行，请扫描电脑，并在另一台设备上更改密码。
此命令会从互联网下载内容。
仅在信任其来源时才运行。
有人来电要钱或要求安装程序？
请回答几个关于通话的简短问题。
检查来电
剪贴板中有危险命令时提醒我
仅在程序打开时有效。剪贴板内容不会被保存或发送。
开机启动项
查看哪些程序随电脑启动。
打开
没有异常
值得检查
运行隐藏命令
从临时文件夹运行
从下载文件夹运行
运行脚本
没有开机启动项。
外观和语言
同时使用 Microsoft Defender 检查
在文件右键菜单中显示“扫描”
用 AI 安全防护扫描
高级
引擎、规则和数据库
标记为已知的文件：{count}
清除
返回
测试版。请保持您的杀毒软件开启。
家长控制
限制孩子账户的使用时间、游戏和网站。
儿童""",
}
# Added in 0.23.
_MORE_KEYS = ("r_cut", "r_cut_text", "s_wait", "vault_start_failed")
_MORE = {
    "pl": ("Skan przerwany", "Skan przerwano, zanim sprawdził je antywirus.", "Ostatnia próba aktualizacji była niedawno. Spróbuj ponownie o {when}.", "Nie udało się otworzyć sejfu haseł. Spróbuj ponownie."),
    "en": ("Scan stopped", "The scan was stopped before an antivirus engine checked them.", "The last update attempt was a short while ago. Try again at {when}.", "The password vault could not be opened. Please try again."),
    "de": ("Scan abgebrochen", "Der Scan wurde abgebrochen, bevor ein Virenscanner sie prüfen konnte.", "Der letzte Aktualisierungsversuch ist noch nicht lange her. Versuchen Sie es um {when} erneut.", "Der Passwort-Tresor konnte nicht geöffnet werden. Versuchen Sie es erneut."),
    "fr": ("Analyse interrompue", "L’analyse a été interrompue avant leur vérification par un antivirus.", "La dernière tentative de mise à jour est récente. Réessayez à {when}.", "Impossible d’ouvrir le coffre de mots de passe. Réessayez."),
    "es": ("Análisis interrumpido", "El análisis se interrumpió antes de que un antivirus los revisara.", "El último intento de actualización fue hace poco. Vuelve a intentarlo a las {when}.", "No se pudo abrir la caja fuerte de contraseñas. Vuelve a intentarlo."),
    "it": ("Scansione interrotta", "La scansione è stata interrotta prima del controllo antivirus.", "L’ultimo tentativo di aggiornamento è recente. Riprova alle {when}.", "Impossibile aprire la cassaforte delle password. Riprova."),
    "pt": ("Verificação interrompida", "A verificação foi interrompida antes que um antivírus os analisasse.", "A última tentativa de atualização foi há pouco. Tente novamente às {when}.", "Não foi possível abrir o cofre de senhas. Tente novamente."),
    "nl": ("Scan gestopt", "De scan is gestopt voordat een virusscanner ze kon controleren.", "De laatste updatepoging was kort geleden. Probeer het opnieuw om {when}.", "De wachtwoordkluis kon niet worden geopend. Probeer het opnieuw."),
    "cs": ("Kontrola přerušena", "Kontrola byla přerušena dřív, než je prověřil antivirus.", "Poslední pokus o aktualizaci proběhl nedávno. Zkuste to znovu v {when}.", "Trezor hesel se nepodařilo otevřít. Zkuste to znovu."),
    "sk": ("Kontrola prerušená", "Kontrola bola prerušená skôr, než ich preveril antivírus.", "Posledný pokus o aktualizáciu bol nedávno. Skúste to znova o {when}.", "Trezor hesiel sa nepodarilo otvoriť. Skúste to znova."),
    "uk": ("Перевірку перервано", "Перевірку перервано, перш ніж файли перевірив антивірус.", "Остання спроба оновлення була нещодавно. Спробуйте ще раз о {when}.", "Не вдалося відкрити сховище паролів. Спробуйте ще раз."),
    "ru": ("Проверка прервана", "Проверка прервана до того, как файлы проверил антивирус.", "Последняя попытка обновления была недавно. Повторите в {when}.", "Не удалось открыть хранилище паролей. Попробуйте ещё раз."),
    "tr": ("Tarama durduruldu", "Tarama, dosyalar bir antivirüsle denetlenmeden durduruldu.", "Son güncelleme denemesi kısa süre önceydi. Yeniden deneme saati: {when}.", "Parola kasası açılamadı. Lütfen yeniden deneyin."),
    "zh": ("扫描已停止", "扫描在杀毒引擎检查这些文件之前已停止。", "刚刚尝试过更新。请在 {when} 重试。", "无法打开密码保险库。请重试。"),
}
# Added in 0.24: scam site blocking.
_GUARD_KEYS = ("d_title", "d_sub", "d_ask", "d_limit", "d_fail", "d_net", "d_down", "d_other", "d_browser")
_GUARD = {
    "pl": (
        "Blokada stron oszustów",
        "Znane strony oszustów i wirusów nie otworzą się na tym komputerze. Działa też po zamknięciu programu.",
        "Windows będzie szukać adresów stron przez filtr DNS4EU, a gdy nie odpowie, przez Quad9. Te usługi widzą Twój adres IP i nazwy odwiedzanych stron, ale nie ich treść. Windows poprosi o zgodę administratora. Blokadę wyłączysz w każdej chwili. Włączyć?",
        "Całkiem nowa strona oszusta może jeszcze nie być na liście. Gdy w hotelu lub pociągu nie otwiera się strona logowania do Wi-Fi, wyłącz blokadę na chwilę.",
        "Nie udało się zmienić ustawienia. Potrzebna jest zgoda administratora.",
        "Ta sieć nie przepuszcza filtra, więc blokada nie została włączona. Spróbuj w innej sieci.",
        "Filtr nie odpowiada w tej sieci. Jeśli strony się nie otwierają, wyłącz blokadę.",
        "Adresami stron na tym komputerze zarządza już firma albo VPN, więc blokady nie można włączyć.",
        "{name} używa własnego szyfrowanego DNS i omija blokadę. Wyłącz go w ustawieniach prywatności tej przeglądarki.",
    ),
    "en": (
        "Scam site blocking",
        "Known scam and malware sites will not open on this computer. It keeps working after you close the app.",
        "Windows will look up site addresses through the DNS4EU filter, or Quad9 when it does not answer. These services see your IP address and the names of the sites you visit, but not their content. Windows will ask for administrator approval. You can turn blocking off at any time. Turn it on?",
        "A brand-new scam site may not be on the list yet. If a hotel or train Wi-Fi sign-in page does not open, turn blocking off for a moment.",
        "The setting could not be changed. Administrator approval is needed.",
        "This network does not let the filter through, so blocking was not turned on. Try another network.",
        "The filter is not answering on this network. If sites do not open, turn blocking off.",
        "A company or a VPN already manages site addresses on this computer, so blocking cannot be turned on.",
        "{name} uses its own encrypted DNS and bypasses blocking. Turn it off in that browser’s privacy settings.",
    ),
    "de": (
        "Sperre für Betrugsseiten",
        "Bekannte Betrugs- und Schadseiten öffnen sich auf diesem Computer nicht. Das gilt auch, wenn das Programm geschlossen ist.",
        "Windows fragt Website-Adressen über den Filter DNS4EU ab und über Quad9, wenn dieser nicht antwortet. Diese Dienste sehen Ihre IP-Adresse und die Namen der besuchten Websites, aber nicht deren Inhalt. Windows bittet um die Zustimmung des Administrators. Sie können die Sperre jederzeit ausschalten. Einschalten?",
        "Eine ganz neue Betrugsseite steht vielleicht noch nicht auf der Liste. Öffnet sich im Hotel oder Zug die WLAN-Anmeldeseite nicht, schalten Sie die Sperre kurz aus.",
        "Die Einstellung konnte nicht geändert werden. Die Zustimmung des Administrators ist nötig.",
        "Dieses Netzwerk lässt den Filter nicht durch, daher wurde die Sperre nicht eingeschaltet. Versuchen Sie es in einem anderen Netzwerk.",
        "Der Filter antwortet in diesem Netzwerk nicht. Wenn sich Websites nicht öffnen, schalten Sie die Sperre aus.",
        "Website-Adressen verwaltet auf diesem Computer bereits eine Firma oder ein VPN. Die Sperre kann nicht eingeschaltet werden.",
        "{name} nutzt eigenes verschlüsseltes DNS und umgeht die Sperre. Schalten Sie es in den Datenschutzeinstellungen dieses Browsers aus.",
    ),
    "fr": (
        "Blocage des sites frauduleux",
        "Les sites frauduleux et malveillants connus ne s’ouvriront pas sur cet ordinateur, même quand le programme est fermé.",
        "Windows cherchera les adresses des sites via le filtre DNS4EU, ou via Quad9 s’il ne répond pas. Ces services voient votre adresse IP et le nom des sites visités, mais pas leur contenu. Windows demandera l’accord de l’administrateur. Vous pouvez désactiver le blocage à tout moment. L’activer ?",
        "Un site frauduleux tout récent peut ne pas encore figurer dans la liste. Si la page de connexion Wi-Fi d’un hôtel ou d’un train ne s’ouvre pas, désactivez le blocage un instant.",
        "Le réglage n’a pas pu être modifié. L’accord de l’administrateur est nécessaire.",
        "Ce réseau ne laisse pas passer le filtre, le blocage n’a donc pas été activé. Essayez un autre réseau.",
        "Le filtre ne répond pas sur ce réseau. Si les sites ne s’ouvrent pas, désactivez le blocage.",
        "Une entreprise ou un VPN gère déjà les adresses des sites sur cet ordinateur. Le blocage ne peut pas être activé.",
        "{name} utilise son propre DNS chiffré et contourne le blocage. Désactivez-le dans les réglages de confidentialité de ce navigateur.",
    ),
    "es": (
        "Bloqueo de webs fraudulentas",
        "Las webs fraudulentas y maliciosas conocidas no se abrirán en este ordenador, ni siquiera con el programa cerrado.",
        "Windows buscará las direcciones de las webs con el filtro DNS4EU, o con Quad9 si no responde. Estos servicios ven tu dirección IP y los nombres de las webs que visitas, pero no su contenido. Windows pedirá permiso de administrador. Puedes desactivar el bloqueo cuando quieras. ¿Activarlo?",
        "Una web fraudulenta muy reciente puede no estar aún en la lista. Si en un hotel o tren no se abre la página de acceso al wifi, desactiva el bloqueo un momento.",
        "No se pudo cambiar el ajuste. Hace falta permiso de administrador.",
        "Esta red no deja pasar el filtro, así que el bloqueo no se activó. Prueba con otra red.",
        "El filtro no responde en esta red. Si las webs no se abren, desactiva el bloqueo.",
        "Una empresa o una VPN ya gestiona las direcciones web en este ordenador, así que no se puede activar el bloqueo.",
        "{name} usa su propio DNS cifrado y evita el bloqueo. Desactívalo en los ajustes de privacidad de ese navegador.",
    ),
    "it": (
        "Blocco dei siti truffa",
        "I siti truffa e dannosi noti non si apriranno su questo computer, anche a programma chiuso.",
        "Windows cercherà gli indirizzi dei siti con il filtro DNS4EU, o con Quad9 se non risponde. Questi servizi vedono il tuo indirizzo IP e i nomi dei siti visitati, ma non il loro contenuto. Windows chiederà il consenso dell’amministratore. Puoi disattivare il blocco in qualsiasi momento. Attivarlo?",
        "Un sito truffa appena nato può non essere ancora nell’elenco. Se in hotel o in treno la pagina di accesso al Wi-Fi non si apre, disattiva il blocco per un momento.",
        "Impossibile cambiare l’impostazione. Serve il consenso dell’amministratore.",
        "Questa rete non lascia passare il filtro, quindi il blocco non è stato attivato. Prova con un’altra rete.",
        "Il filtro non risponde in questa rete. Se i siti non si aprono, disattiva il blocco.",
        "Gli indirizzi dei siti su questo computer sono già gestiti da un’azienda o da una VPN, quindi il blocco non si può attivare.",
        "{name} usa un proprio DNS cifrato e aggira il blocco. Disattivalo nelle impostazioni sulla privacy di quel browser.",
    ),
    "pt": (
        "Bloqueio de sites de golpe",
        "Sites de golpe e de vírus conhecidos não abrirão neste computador, mesmo com o programa fechado.",
        "O Windows vai procurar os endereços dos sites pelo filtro DNS4EU ou pelo Quad9, se ele não responder. Esses serviços veem seu endereço IP e os nomes dos sites visitados, mas não o conteúdo. O Windows vai pedir a autorização do administrador. Você pode desativar o bloqueio quando quiser. Ativar?",
        "Um site de golpe muito novo pode ainda não estar na lista. Se a página de login do Wi-Fi de um hotel ou trem não abrir, desative o bloqueio por um momento.",
        "Não foi possível mudar a configuração. É necessária a autorização do administrador.",
        "Esta rede não deixa o filtro passar, por isso o bloqueio não foi ativado. Tente em outra rede.",
        "O filtro não responde nesta rede. Se os sites não abrirem, desative o bloqueio.",
        "Uma empresa ou VPN já controla os endereços de sites neste computador, por isso o bloqueio não pode ser ativado.",
        "{name} usa um DNS criptografado próprio e contorna o bloqueio. Desative-o nas configurações de privacidade desse navegador.",
    ),
    "nl": (
        "Blokkering van oplichterssites",
        "Bekende oplichters- en malwaresites openen niet op deze computer, ook als het programma gesloten is.",
        "Windows zoekt websiteadressen op via het filter DNS4EU, of via Quad9 als dat niet antwoordt. Deze diensten zien uw IP-adres en de namen van de sites die u bezoekt, maar niet de inhoud. Windows vraagt om toestemming van de beheerder. U kunt de blokkering altijd uitschakelen. Inschakelen?",
        "Een gloednieuwe oplichterssite staat misschien nog niet op de lijst. Opent de wifi-inlogpagina in een hotel of trein niet, zet de blokkering dan even uit.",
        "De instelling kon niet worden gewijzigd. Toestemming van de beheerder is nodig.",
        "Dit netwerk laat het filter niet door, dus de blokkering is niet ingeschakeld. Probeer een ander netwerk.",
        "Het filter antwoordt niet op dit netwerk. Openen sites niet, schakel de blokkering dan uit.",
        "Een bedrijf of VPN beheert de websiteadressen op deze computer al, dus de blokkering kan niet aan.",
        "{name} gebruikt eigen versleutelde DNS en omzeilt de blokkering. Schakel dat uit in de privacy-instellingen van die browser.",
    ),
    "cs": (
        "Blokování podvodných stránek",
        "Známé podvodné a škodlivé stránky se na tomto počítači neotevřou, ani když je program zavřený.",
        "Windows bude hledat adresy stránek přes filtr DNS4EU, a pokud neodpoví, přes Quad9. Tyto služby vidí vaši IP adresu a názvy navštívených stránek, ale ne jejich obsah. Windows požádá o souhlas správce. Blokování můžete kdykoli vypnout. Zapnout?",
        "Úplně nová podvodná stránka ještě nemusí být na seznamu. Pokud se v hotelu nebo ve vlaku neotevře přihlášení k Wi-Fi, blokování na chvíli vypněte.",
        "Nastavení se nepodařilo změnit. Je potřeba souhlas správce.",
        "Tato síť filtr nepropouští, proto se blokování nezapnulo. Zkuste jinou síť.",
        "Filtr v této síti neodpovídá. Pokud se stránky neotevírají, blokování vypněte.",
        "Adresy stránek na tomto počítači už spravuje firma nebo VPN, blokování proto nelze zapnout.",
        "{name} používá vlastní šifrované DNS a blokování obchází. Vypněte ho v nastavení soukromí tohoto prohlížeče.",
    ),
    "sk": (
        "Blokovanie podvodných stránok",
        "Známe podvodné a škodlivé stránky sa na tomto počítači neotvoria, ani keď je program zatvorený.",
        "Windows bude hľadať adresy stránok cez filter DNS4EU, a ak neodpovie, cez Quad9. Tieto služby vidia vašu IP adresu a názvy navštívených stránok, ale nie ich obsah. Windows požiada o súhlas správcu. Blokovanie môžete kedykoľvek vypnúť. Zapnúť?",
        "Úplne nová podvodná stránka ešte nemusí byť na zozname. Ak sa v hoteli alebo vo vlaku neotvorí prihlásenie k Wi-Fi, blokovanie na chvíľu vypnite.",
        "Nastavenie sa nepodarilo zmeniť. Je potrebný súhlas správcu.",
        "Táto sieť filter neprepúšťa, preto sa blokovanie nezaplo. Skúste inú sieť.",
        "Filter v tejto sieti neodpovedá. Ak sa stránky neotvárajú, blokovanie vypnite.",
        "Adresy stránok na tomto počítači už spravuje firma alebo VPN, blokovanie preto nemožno zapnúť.",
        "{name} používa vlastné šifrované DNS a blokovanie obchádza. Vypnite ho v nastaveniach súkromia tohto prehliadača.",
    ),
    "uk": (
        "Блокування шахрайських сайтів",
        "Відомі шахрайські та шкідливі сайти не відкриються на цьому комп’ютері, навіть коли програму закрито.",
        "Windows шукатиме адреси сайтів через фільтр DNS4EU, а якщо він не відповість, через Quad9. Ці служби бачать вашу IP-адресу та назви відвіданих сайтів, але не їхній вміст. Windows попросить дозвіл адміністратора. Блокування можна вимкнути будь-коли. Увімкнути?",
        "Зовсім нового шахрайського сайту ще може не бути у списку. Якщо в готелі чи поїзді не відкривається сторінка входу до Wi-Fi, ненадовго вимкніть блокування.",
        "Не вдалося змінити налаштування. Потрібен дозвіл адміністратора.",
        "Ця мережа не пропускає фільтр, тому блокування не ввімкнено. Спробуйте іншу мережу.",
        "Фільтр не відповідає в цій мережі. Якщо сайти не відкриваються, вимкніть блокування.",
        "Адресами сайтів на цьому комп’ютері вже керує компанія або VPN, тому блокування не можна ввімкнути.",
        "{name} використовує власний зашифрований DNS і обходить блокування. Вимкніть його в налаштуваннях приватності цього браузера.",
    ),
    "ru": (
        "Блокировка мошеннических сайтов",
        "Известные мошеннические и вредоносные сайты не откроются на этом компьютере, даже когда программа закрыта.",
        "Windows будет искать адреса сайтов через фильтр DNS4EU, а если он не ответит, через Quad9. Эти службы видят ваш IP-адрес и названия посещаемых сайтов, но не их содержимое. Windows запросит разрешение администратора. Блокировку можно выключить в любой момент. Включить?",
        "Совсем нового мошеннического сайта ещё может не быть в списке. Если в гостинице или поезде не открывается страница входа в Wi-Fi, ненадолго выключите блокировку.",
        "Не удалось изменить настройку. Нужно разрешение администратора.",
        "Эта сеть не пропускает фильтр, поэтому блокировка не включена. Попробуйте другую сеть.",
        "Фильтр не отвечает в этой сети. Если сайты не открываются, выключите блокировку.",
        "Адресами сайтов на этом компьютере уже управляет компания или VPN, поэтому блокировку нельзя включить.",
        "{name} использует собственный зашифрованный DNS и обходит блокировку. Выключите его в настройках конфиденциальности этого браузера.",
    ),
    "tr": (
        "Dolandırıcı site engelleme",
        "Bilinen dolandırıcı ve zararlı siteler, program kapalıyken bile bu bilgisayarda açılmaz.",
        "Windows site adreslerini DNS4EU filtresiyle, o yanıt vermezse Quad9 ile arar. Bu hizmetler IP adresinizi ve ziyaret ettiğiniz sitelerin adlarını görür, içeriklerini görmez. Windows yönetici onayı isteyecek. Engellemeyi istediğiniz zaman kapatabilirsiniz. Açılsın mı?",
        "Yepyeni bir dolandırıcı site henüz listede olmayabilir. Otelde veya trende Wi-Fi giriş sayfası açılmazsa engellemeyi kısa süre kapatın.",
        "Ayar değiştirilemedi. Yönetici onayı gerekiyor.",
        "Bu ağ filtreye izin vermiyor, bu yüzden engelleme açılmadı. Başka bir ağda deneyin.",
        "Filtre bu ağda yanıt vermiyor. Siteler açılmıyorsa engellemeyi kapatın.",
        "Bu bilgisayarda site adreslerini zaten bir şirket veya VPN yönetiyor, bu yüzden engelleme açılamaz.",
        "{name} kendi şifreli DNS’ini kullanıyor ve engellemeyi aşıyor. Bunu o tarayıcının gizlilik ayarlarından kapatın.",
    ),
    "zh": (
        "拦截诈骗网站",
        "已知的诈骗和恶意网站将无法在此电脑上打开，关闭程序后仍然有效。",
        "Windows 将通过 DNS4EU 过滤服务查询网站地址，若其无响应则使用 Quad9。这些服务能看到您的 IP 地址和所访问网站的名称，但看不到内容。Windows 会请求管理员许可。您可以随时关闭拦截。要开启吗？",
        "刚出现的诈骗网站可能尚未列入名单。如果在酒店或火车上打不开 Wi-Fi 登录页面，请暂时关闭拦截。",
        "无法更改设置。需要管理员许可。",
        "此网络不允许使用过滤服务，因此未开启拦截。请换一个网络重试。",
        "过滤服务在此网络中没有响应。如果网站打不开，请关闭拦截。",
        "此电脑的网站地址已由公司或 VPN 管理，因此无法开启拦截。",
        "{name} 使用自己的加密 DNS，会绕过拦截。请在该浏览器的隐私设置中将其关闭。",
    ),
}
KEYS += [*_MORE_KEYS, *_GUARD_KEYS]
PAGES = {}
for _lang, _text in _TEXT.items():
    _values = [*_text.split("\n"), *_MORE[_lang], *_GUARD[_lang]]
    if len(_values) != len(KEYS):
        raise ValueError(f"{_lang}: {len(_values)} of {len(KEYS)} texts")
    PAGES[_lang] = dict(zip(KEYS, _values))
