"""Translations of the advanced tools for the 12 languages beyond Polish and English.

Password manager, folder monitor, process review, encrypted copies, YARA rules,
signed databases and ClamAV messages. Same layout as i18n_family: one line per key.
GPL-3.0-only.
"""
KEYS = """scam_check
scam_strong_signals
scam_review
scam_no_pattern
module_url
apk_notice
apk_error
vault_preview
vault_warning
vault_open
vault_new
vault_save
vault_lock
vault_add
vault_apply
vault_delete
vault_title
vault_user
vault_site
vault_secret
vault_reveal
vault_generate
vault_master
vault_confirm
vault_mismatch
vault_dirty
vault_remove_confirm
vault_draft
vault_entry_invalid
vault_error
vault_exists
vault_missing
vault_saved
vault_locked
vault_idle
vault_count
vault_discard_draft
vault_filter
monitor_title
monitor_notice
monitor_no_folder
monitor_hash_only
monitor_choose
monitor_start
monitor_stop
monitor_confirm
monitor_initial
monitor_active
monitor_off
monitor_stopping
monitor_progress
monitor_counts
monitor_not_current
monitor_history
monitor_error_root
monitor_error_volume
monitor_error_directory
monitor_error_root_changed
monitor_error_entry_limit
monitor_error_unexpected
isolation_title
isolation_create
isolation_recover
isolation_verify
isolation_verified
isolation_confirm
isolation_filter
isolation_recovered_filter
isolation_password
isolation_repeat
isolation_mismatch
isolation_password_open
isolation_recover_confirm
isolation_saved
isolation_recovered
isolation_error_invalid_result
isolation_error_size_limit
isolation_error_source_changed
isolation_error_read_failed
isolation_error_unsupported
isolation_error_invalid_extension
isolation_error_destination_exists
isolation_error_write_failed
isolation_error_destination_changed
isolation_error_crypto_unavailable
isolation_error_invalid_password
isolation_error_invalid_container
isolation_error_authentication_failed
isolation_error_unexpected
yara_load
yara_off
yara_active
yara_inactive
yara_confirm
yara_loaded
yara_previous
yara_generic_error
yara_error_unavailable
yara_error_version_mismatch
yara_error_compile_error
yara_error_rule_format
yara_error_rule_size
yara_error_rule_read
yara_error_worker_timeout
evidence_yara_match_bounded
evidence_yara_no_match
evidence_yara_size_limit
evidence_yara_unavailable
evidence_yara_version_mismatch
evidence_yara_compile_error
evidence_yara_worker_timeout
evidence_yara_scan_timeout
evidence_yara_worker_error
evidence_yara_worker_reply
evidence_yara_scan_error
evidence_yara_worker_limit_failed
evidence_yara_invalid_input
feed_title
feed_import
feed_unconfigured
feed_invalid
feed_active
feed_inactive
feed_pin_warning
feed_choose_key
feed_pin
feed_floor
feed_choose_manifest
feed_choose_signature
feed_choose_payload
feed_confirm
feed_error_generic
feed_error_rollback_or_bad_sequence
feed_error_untrusted_key
feed_error_expired_or_invalid_lifetime
feed_error_invalid_signature
feed_error_feed_payload_invalid
evidence_signed_feed_match
evidence_signed_feed_no_match
evidence_signed_feed_invalid
evidence_signed_feed_inactive
feed_update
feed_cancel
feed_update_requires_pin
feed_update_url
feed_update_bad_url
feed_update_confirm
feed_update_updated
feed_update_unchanged
feed_update_failed
cert_consent
cert_refresh_failed
clam_db_ambiguous
clam_db_future
clam_db_implicit
clam_db_unverified
clam_db_changed
clam_db_explanation
evidence_visit_limit
evidence_directory_changed
evidence_offline_placeholder
evidence_layer_error
evidence_layer_invalid_reply
evidence_depth_limit
clam_choose_managed
clam_update_consent
clam_auto_consent
clam_update_updated
clam_update_failed
clam_update_incomplete
clam_update_limited
clam_update_timeout
clam_update_output_limit
clam_update_cooldown
clam_update_cache_invalid
clam_update_worker_failed
clam_update_connection_failed
clam_update_validation_failed
clam_update_config_failed
clam_update_code
clam_update_diagnostic
clam_update_cancelled
clam_update_unsupported
process_title
process_notice
process_start
process_stop
process_off
process_loading
process_stopping
process_active
process_consent
process_col_pid
process_col_name
process_col_state
process_col_observation
process_no_selection
process_review
process_limited
process_no_signal
process_observed
process_new
process_path_unavailable
process_limited_detail
process_caveat
process_signal_remote_support
process_signal_temporary_location
process_signal_downloads_location
process_signal_system_name_location
process_counts
process_truncated
process_budget
process_error_snapshot
process_error_unsupported
process_scan_image
process_scan_consent
process_scan_busy
process_search
process_filter_all
process_filter_review
process_filter_new
process_filter_limited
process_current_tab
process_history_tab
process_col_age
process_col_signals
process_age
process_visible_count
process_stale
process_signal_document_like_executable
process_signal_startup_location
process_event_remote_support
process_event_temporary_location
process_event_downloads_location
process_event_system_name_location
process_event_document_like_executable
process_event_startup_location
evidence_process_identity_changed
yara_starter
yara_starter_failed
yara_starter_enable
clam_connect_warning
clam_select_scanner
clam_select_database
clam_connect_error""".split()
TEXTS = {
"de": """Verdächtige Nachricht prüfen
Deutliche Anzeichen für Betrug: erst innehalten
Prüfen Sie diese Nachricht
Keine bekannte Regel trifft zu; das ist keine Garantie
KI-Schutz vor falschen Links
Nur Metadaten des Archivs. Signatur nicht geprüft. Es wurde nichts entpackt oder gestartet. Auch ohne Hinweise bleibt offen, ob die Datei sicher ist.
Die APK-Struktur ist ungültig, wird nicht unterstützt oder ließ sich nicht prüfen.
Passwortmanager (Testversion)
Experimentell und nicht unabhängig geprüft. Verwenden Sie nur erfundene Daten. Dateien werden lokal verschlüsselt, alte Kopien nie überschrieben. Nach 5 Minuten ohne Eingabe wird die Arbeitskopie gelöscht; ist gerade ein Systemdialog offen, wird sein Ergebnis verworfen und das Fenster danach geschlossen. Nicht gespeicherte Änderungen gehen verloren.
Verschlüsselten Tresor öffnen
Neuer Tresor
Neue verschlüsselte Kopie speichern
Sperren und schließen
Neuer Eintrag
Eintrag übernehmen
Eintrag entfernen
Name des Eintrags
Benutzername
Website (nur Text)
Passwort
15 Sekunden anzeigen
Passwort erzeugen
Hauptpasswort (16–1024 Zeichen). Verwenden Sie ein eigenes Testpasswort.
Hauptpasswort wiederholen
Die Passwörter stimmen nicht überein.
Nicht gespeicherte Änderungen gehen verloren. Fortfahren?
Gewählten Eintrag aus dieser Arbeitskopie entfernen? Vorhandene verschlüsselte Dateien bleiben unverändert.
Übernehmen oder leeren Sie den aktuellen Eintrag vor dem Speichern.
Ungültiger Eintrag oder Größenlimit überschritten. Name und Passwort sind Pflicht.
Tresorvorgang fehlgeschlagen. Prüfen Sie Passwort, Dateityp und Speicherort. Keine vorhandene Datei wurde überschrieben.
Eine Datei mit diesem Namen gibt es schon. Wählen Sie einen neuen Namen; alte Kopien bleiben erhalten.
Die optionale Verschlüsselungsbibliothek fehlt. Siehe requirements-vault.txt. Ohne Verschlüsselung wird nichts gespeichert.
Neue verschlüsselte Kopie gespeichert. Bewahren Sie eine Testsicherung auf; das Passwort lässt sich nicht wiederherstellen.
Tresor wegen Inaktivität geschlossen. Nicht gespeicherte Änderungen wurden verworfen.
Automatische Sperre in {seconds} s
Einträge: {count} / 200
Aktuellen, noch nicht übernommenen Eintrag verwerfen?
Verschlüsselte Tresore
Ordnerüberwachung
Experimenteller Zusatzschutz. Prüft Dateien direkt in einem von Ihnen gewählten Ordner, solange dieses Fenster offen ist. Blockiert keine Programme, verschiebt nichts in Quarantäne und löscht nichts. Lassen Sie Ihren Virenschutz eingeschaltet.
Kein Ordner gewählt.
Ohne ClamAV: Prüfsummen und Dateimerkmale
Ordner wählen
Überwachung starten
Überwachung beenden
Vorhandene, neue und geänderte Dateien direkt in diesem Ordner überwachen und lesen? Unterordner, Verknüpfungen und Offline-Objekte werden ausgelassen. Grenze: 1000 Einträge, 64 MiB je Datei. Kein Hochladen, kein automatisches Löschen. Sie können jederzeit beenden.
Startet; Abdeckung noch nicht bestätigt
Überwachung aktiv: regelmäßige Prüfung, kein Schutz vor dem Start
Überwachung beendet
Wird beendet; laufender Vorgang wird abgewartet
Letzte Beobachtung: {files} Dateien · {pending} in der Warteschlange · {waiting} noch nicht stabil · {omitted} ausgelassen · {retrying} später erneut
Scanergebnisse: {total} · Warnungen/Test: {alerts} · Unbekannt/unvollständig/übersprungen: {incomplete}
Überwachung nicht aktiv; frühere Ergebnisse sind veraltet.
Letzte 250 Ergebnisse dieser Sitzung; frühere Zähler bleiben bis zum Neustart. Ein Ergebnis gilt für eine frühere Beobachtung, nicht für die aktuelle Sicherheit der Datei.
Überwachung beendet: Wählen Sie einen Ordner, nicht das ganze Laufwerk.
Überwachung beendet: Nur feste lokale Windows-Laufwerke werden unterstützt.
Überwachung beendet: Ordner fehlt, ist nicht zugänglich oder wird nicht unterstützt.
Überwachung beendet: Der Ordner ist verschwunden oder wurde ausgetauscht.
Überwachung beendet: mehr als 1000 Einträge. Wählen Sie einen kleineren Ordner.
Überwachung beendet: unerwarteter Fehler. Abdeckung nicht bestätigt.
Verschlüsselte Vorfallkopie
Verschlüsselte Kopie speichern
Kopie wiederherstellen
Kopie prüfen
Echtheit des Containers und SHA-256 des Inhalts bestätigt. Keine unverschlüsselte Datei geschrieben. Das ist kein Urteil über die Sicherheit.
Verschlüsselte Kopie des gewählten Ergebnisses nach erneuter SHA-256-Prüfung anlegen? Experimentell, nur für harmlose Testdateien. Das Original bleibt an seinem Platz und kann weiter gefährlich sein. Es wird weder in Quarantäne verschoben noch blockiert. Höchstens 16 MiB. Kein Hochladen, kein automatisches Löschen.
Verschlüsselte Vorfallkopie
Wiederhergestellte Daten (besondere Endung)
Geben Sie für diese Kopie ein eigenes Passwort mit mindestens 16 Zeichen ein. Bewahren Sie es sicher auf; es lässt sich nicht wiederherstellen.
Passwort wiederholen.
Die Passwörter stimmen nicht überein. Es wurde keine Kopie erstellt.
Geben Sie das Passwort dieser Kopie ein.
WARNUNG: Beim Wiederherstellen entsteht eine unverschlüsselte Datei, die auch mit besonderer Endung gefährlich sein kann. Stellen Sie nur harmlose Testdaten an einem isolierten Ort wieder her. Starten Sie die Datei nicht, geben Sie ihr keine ausführbare Endung und öffnen Sie sie nicht in anderen Programmen. Original und verschlüsselte Kopie werden nicht gelöscht.
Verschlüsselte Kopie gespeichert. Das Original wurde NICHT verschoben oder unschädlich gemacht. Lassen Sie Ihren Virenschutz eingeschaltet.
Inhalt in eine neue .paker-recovered-Datei geschrieben. Die Datei NICHT starten oder öffnen. Die verschlüsselte Kopie bleibt unverändert.
Wählen Sie einen Fund, ein verdächtiges oder ein Testergebnis mit bekannter SHA-256 und höchstens 16 MiB.
Datei oder Container ist zu groß.
Inhalt oder Metadaten der Datei haben sich seit dem Scan geändert. Scannen Sie vor dem Speichern erneut.
Die Datei lässt sich nicht sicher lesen. Keine Kopie erstellt.
Pfad oder Dateityp wird nicht unterstützt.
Wählen Sie die angegebene Dateiendung.
Die Zieldatei gibt es schon. Wählen Sie einen anderen Namen. Nichts wurde überschrieben.
Die Datei konnte nicht ohne Überschreiben angelegt werden. Prüfen Sie Speicherplatz und Dateisystem. Nach einem Abbruch kann eine temporäre Datei zurückbleiben.
Zielordner oder temporäre Datei hat sich geändert. Vorgang abgebrochen.
Verschlüsselungsbibliothek fehlt. Installieren Sie die geprüften optionalen Pakete. Ohne Verschlüsselung wird nichts gespeichert.
Das Passwort muss 16 bis 1024 Zeichen haben. Ohne Verschlüsselung wird nichts gespeichert.
Verschlüsselter Container ungültig oder nicht unterstützt.
Falsches Passwort oder beschädigter bzw. veränderter Container. Nichts wiederhergestellt.
Unerwarteter Fehler. Es ist nicht sicher, ob der Vorgang abgeschlossen wurde.
YARA-Regeln laden
YARA trennen
YARA eingerichtet: {digest}…
YARA nicht eingerichtet
Diese von Ihnen als vertrauenswürdig gewählte Regeldatei lokal kompilieren? Experimentell. ASCII-Regeln bis 128 KiB, ohne include und import. Geprüft werden Dateien bis 16 MiB; ein Treffer muss geprüft werden und bestätigt keine Schadsoftware.
Regeln kompiliert. Sie gelten für weitere manuelle Scans und die Ordnerüberwachung. Die Prüfsumme bezeichnet den genauen Inhalt, nicht die Echtheit der Regeln.
Zuvor eingerichtete Regeln (falls vorhanden) bleiben unverändert.
Regeln konnten nicht kompiliert werden. Keine neue Engine eingerichtet.
YARA-Engine fehlt. Installieren Sie das optionale Paket in der angegebenen Version in der Python-Umgebung des Programms.
Die YARA-Version weicht vom unterstützten optionalen Paket ab.
Beim Kompilieren der Regeldatei gab es einen Fehler oder eine Warnung.
Regeldatei nicht unterstützt: nur ASCII-Text .yar/.yara, ohne import/include.
Die Regeldatei ist leer oder größer als 128 KiB.
Die Regeldatei ist nicht zugänglich, verknüpft, nicht unterstützt oder wurde geändert.
Zeitlimit beim Kompilieren der Regeln überschritten.
Treffer lokaler Regeln; Ausgabe auf 12 begrenzt
Keine gewählte Regel trifft zu; kein Urteil über die Sicherheit
YARA-Größenlimit überschritten (16 MiB)
Engine nicht verfügbar
Engine-Version nicht unterstützt
Kompilieren der Regeln fehlgeschlagen
Zeitlimit des Scanprozesses überschritten
Zeitlimit des YARA-Scans überschritten
Scanprozess fehlgeschlagen
Ungültige Antwort des Scanprozesses
YARA-Scan fehlgeschlagen
Ressourcenlimit konnte nicht gesetzt werden
Ungültige Scandaten
Signierte Bedrohungsdatenbank
Signierte Datenbank importieren
Signierte Datenbank nicht eingerichtet
Signierte Datenbank ungültig oder nicht zugänglich; Scans unvollständig
Signierte Datenbank: v{sequence} · {count} Prüfsummen · gültig bis {expiry} · Schlüssel {pin}…
Signierte Datenbank v{sequence} derzeit nicht gültig ({expiry}); Scans unvollständig
Der erste Import legt das lokale Vertrauen fest. Verwenden Sie nur einen öffentlichen Schlüssel, dessen SHA-256-Fingerabdruck Sie unabhängig bei einem vertrauenswürdigen Herausgeber geprüft haben. Vertrauen Sie keinem Fingerabdruck, der nur mit der Datenbank geliefert wurde. Ein offizieller Paker-Herausgeber ist nicht eingerichtet. Fortfahren?
Öffentlichen Ed25519-Schlüssel wählen (32 Byte, Rohformat)
Geben Sie den unabhängig geprüften SHA-256-Fingerabdruck des öffentlichen Schlüssels ein (64 Hexadezimalziffern).
Geben Sie die unabhängig geprüfte niedrigste zulässige Versionsnummer ein.
Signiertes Manifest wählen (JSON)
Separate 64-Byte-Signatur wählen
Signierte SHA-256-Daten wählen (TSV)
Diese signierte Datenbank prüfen und lokal speichern? Spätere Updates brauchen denselben hinterlegten Schlüssel und eine höhere Versionsnummer. Keine Netzwerkverbindung, kein automatisches Löschen von Dateien.
Die Datenbank wurde nicht importiert. Prüfen Sie Dateien, hinterlegten Schlüssel, lokalen Zustand und Rechte. Löschen Sie den Speicher nicht, um den Schutz vor alten Versionen zu umgehen.
Abgelehnt: Die Versionsnummer ist nicht höher oder außerhalb des zulässigen Bereichs.
Abgelehnt: Der Schlüssel passt nicht zum unabhängig geprüften Fingerabdruck.
Abgelehnt: Die Datenbank ist abgelaufen, noch nicht gültig oder hat einen falschen Gültigkeitszeitraum.
Abgelehnt: ungültige Signatur.
Abgelehnt: Die Indikatordaten sind fehlerhaft, leer, doppelt oder zu groß.
Signierte Prüfsumme trifft zu; bitte prüfen, keine bestätigte Schadsoftware
Keine passende signierte Prüfsumme; kein Urteil über die Sicherheit
Signierte Datenbank ungültig oder nicht zugänglich
Signierte Datenbank abgelaufen oder noch nicht gültig
Signierte Datenbank aktualisieren
Download abbrechen
Importieren Sie zuerst eine lokal geprüfte Datenbank und hinterlegen Sie den Schlüssel des Herausgebers.
Geben Sie die öffentliche HTTPS-Basisadresse Ihres vertrauenswürdigen Herausgebers ein, mit / am Ende. Ohne Zugangsdaten, Parameter, Weiterleitungen oder besonderen Port. Kein Anbieter ist voreingestellt.
Diese HTTPS-Adresse wird nicht unterstützt.
Nur manifest.json, manifest.sig und bei Bedarf indicators.tsv von dieser Quelle herunterladen? Es werden keine Prüfsummen oder privaten Daten gesendet. Hinterlegter Schlüssel, Version und Signatur werden geprüft.
Neue signierte Datenbank geprüft und gespeichert.
Das signierte Manifest entspricht der lokalen Version; nichts wurde ersetzt.
Update fehlgeschlagen oder abgebrochen. Es wurden keine ungeprüften Daten aktiviert. Der Stand der lokalen Datenbank steht unten.
Download der öffentlichen Warnliste von CERT Polska für diese Sitzung einschalten? Der HTTPS-Abruf der ganzen Liste erfolgt jetzt und alle fünf Minuten, solange das Programm offen ist. Die Quelle sieht Ihre IP-Adresse und Angaben zur Anfrage; geprüfte Links, Nachrichten, Prüfsummen und Dateien werden nicht gesendet. Die Daten bleiben im Arbeitsspeicher. Keine Verbindung zu CERT Polska und keine Empfehlung von dort.
Aktualisierung fehlgeschlagen
CVD- und CLD-Dateien widersprechen sich
Datum der Datenbank liegt in der Zukunft
Kein Signaturordner angegeben
Kopfdaten der Datenbank fehlen oder sind ungültig
Datenbank während des Scans geändert
Paker liest nur lokale Kopfdaten. Ihre Echtheit wird dabei nicht kryptografisch geprüft. Halten Sie vertrauenswürdige Datenbanken mit dem offiziellen FreshClam aktuell. Kein Treffer bei alten, fehlenden, ungültigen oder geänderten Daten heißt: unvollständig, nicht sicher.
Durchsuchungsgrenze erreicht; übrige Einträge (auch leere Ordner) nicht geprüft
Ordner während der Suche geändert; Scan unvollständig
Nur online verfügbares Cloud-Objekt übersprungen
Zusätzliche Analyse fehlgeschlagen
Ungültige Antwort der zusätzlichen Analyse
Grenze der Ordnertiefe erreicht
Eigenen Signaturordner von Paker verwenden? Ja: lokalen Paker-Speicher anlegen oder öffnen (noch ohne Netzwerk). Nein: vorhandene vertrauenswürdige Datenbank wählen. Abbrechen: nichts ändern.
Offizielles FreshClam aus der gewählten ClamAV-Installation starten? Es lädt öffentliche Signaturen in einen eigenen Paker-Ordner für diesen Benutzer und testet sie. Der Anbieter erhält IP-Adresse und Verbindungsdaten, aber nicht Ihre Dateien oder Nachrichten. Nach Erfolg und Prüfung des Datums wählt Paker diesen Ordner. Ihre vorhandene Datenbank wird nicht verändert. Lassen Sie Ihren Virenschutz eingeschaltet.
Nur für diese Sitzung: Prüfung, solange Paker offen und untätig ist, höchstens alle sechs Stunden. Nach einem Fehler oder Abbruch der Verbindung pausieren weitere Versuche 24 Stunden, auch nach einem Neustart. Die nächste Sitzung braucht eine neue Zustimmung.
FreshClam erfolgreich; Paker-Datenbank gewählt
Update fehlgeschlagen; nicht umgeschaltet. Neuer Versuch nach 24 Std.
Update nicht bestätigt; nicht umgeschaltet. Neuer Versuch nach 24 Std.
Einschränkung des Anbieters; 24 Std. kein neuer Versuch.
Zeitlimit des Updates erreicht; nicht umgeschaltet.
Protokoll des Updates zu lang; nicht umgeschaltet.
Wartezeit zwischen Updates läuft; nicht umgeschaltet.
Lokaler Speicher ungültig oder unterbrochen; nicht geändert oder umgeschaltet.
Lokaler Updateprozess fehlgeschlagen; nicht umgeschaltet.
FreshClam-Verbindung fehlgeschlagen; nicht umgeschaltet.
FreshClam konnte die Datenbank nicht bestätigen; nicht umgeschaltet.
FreshClam hat die Konfiguration abgelehnt; nicht umgeschaltet.
Exitcode: {code}
Lokale Diagnose: {detail}
Abgebrochen; nicht umgeschaltet.
Updates gibt es nur unter Windows.
Prozesse prüfen
Experimentelle Prüfung der Windows-Prozesse. Etwa alle fünf Sekunden werden Prozessnamen und zugängliche Programmpfade gelesen. Speicher, Befehlszeilen und Dateiinhalte werden nicht gelesen. Programme werden weder blockiert noch beendet. Lassen Sie Ihren Virenschutz eingeschaltet.
Prüfung starten
Beenden und leeren
Prüfung aus
Erste Liste wird erstellt…
Wird beendet…
Letzte Liste · Beobachtung aktiv (kein Zugriffsschutz)
Lokale Prozessprüfung für diese Sitzung starten? Prozessnamen, Kennungen und zugängliche Programmpfade erscheinen in diesem Fenster. Die Daten und bis zu 50 kurze Hinweise bleiben im Arbeitsspeicher, werden nicht gesendet oder gespeichert und beim Beenden gelöscht. Manche Prozesse sind nicht zugänglich oder laufen zu kurz.
PID
Programmname
Hinweise
Beobachtung
Wählen Sie einen Prozess, um Pfad und Hinweise zu sehen.
Bitte prüfen
Daten begrenzt
Kein Hinweis
Beobachtet
Neu beobachtet
Programmpfad nicht verfügbar
Die Daten sind unvollständig.
Ein Hinweis ist kein Fund. Fehlende Hinweise bedeuten nicht, dass alles sicher ist.
Der Name passt zu einem bekannten Fernwartungsprogramm. Solche Programme können erwünscht sein; erlauben Sie unerwarteten Anrufern keinen Fernzugriff.
Das Programm liegt in einem Ordner für temporäre Dateien.
Das Programm liegt im Standardordner für Downloads.
Der Name wirkt wie ein Systemprozess, das Programm liegt aber außerhalb der üblichen Windows-Ordner; prüfen Sie es unabhängig.
Beobachtet: {observed} · Hinweise: {flagged} · Daten begrenzt: {limited}
Grenze der Listeneinträge erreicht
Zeitlimit beim Lesen der Metadaten erreicht
Prozessliste konnte nicht gelesen werden. Prüfung beendet; keine Abdeckung.
Prozesse lassen sich nur unter Windows prüfen.
Gewählte Datei scannen
Nur die angezeigte Programmdatei auf dem Datenträger mit den gewählten lokalen Engines scannen? Das ersetzt die bisherigen Scanergebnisse. Paker prüft Prozess und Pfad vor und nach dem Lesen; der Arbeitsspeicher wird nicht gescannt.
Scan nicht möglich: Ein anderer Vorgang läuft, oder die Beobachtung ist nicht mehr aktuell.
Name oder PID
Alle Beobachtungen
Nur mit Hinweisen
Neue Beobachtungen
Daten begrenzt
Aktuelle Liste
Letzte Hinweise (Sitzung)
Alter
Hinweise
vor {seconds} s
Sichtbar: {count}
Liste nicht mehr aktuell; warten Sie auf die nächste Beobachtung.
Der Programmname enthält vor .exe eine Dokument-, Bild- oder Archivendung. Prüfen Sie den tatsächlichen Dateityp.
Das Programm liegt im Autostart-Ordner von Windows. Das ist ein Hinweis auf den Ort, kein Beweis für einen dauerhaften Start.
Fernwartung
Temporärer Ordner
Downloads
Name wie Systemprozess
.exe wie Dokument
Autostart-Ordner
Prozess oder Pfad nicht mehr aktuell; Ergebnis unvollständig.
Mitgelieferte YARA-Regeln · Hinweise zur Prüfung
Mitgelieferte YARA-Regeln fehlen; prüfen Sie die Installation.
Mitgelieferte YARA-Regeln einschalten
Wählen Sie nur ein offiziell installiertes ClamAV. Die Engine und das optionale FreshClam laufen mit Ihren Rechten.
Vertrauenswürdiges clamscan wählen
Ordner mit ClamAV-Signaturen wählen
Engine kann nicht verbunden werden:""",
"fr": """Vérifier un message suspect
Signes nets d’arnaque : arrêtez-vous
Vérifiez ce message
Aucune règle connue ne correspond ; ce n’est pas une garantie
Protection IA contre les faux liens
Métadonnées de l’archive uniquement. Signature non vérifiée. Rien n’a été extrait ni lancé. Même sans signalement, la sécurité reste inconnue.
La structure APK est incorrecte, non prise en charge ou n’a pas pu être examinée.
Gestionnaire de mots de passe (version de test)
Fonction expérimentale, sans audit indépendant. N’utilisez que des données fictives. Les fichiers sont chiffrés localement ; les anciennes copies ne sont jamais écrasées. La copie de travail est effacée après 5 minutes d’inactivité ; si une boîte de dialogue système est ouverte, son résultat est ignoré et la fenêtre se ferme ensuite. Les modifications non enregistrées sont perdues.
Ouvrir un coffre chiffré
Nouveau coffre
Enregistrer une nouvelle copie chiffrée
Verrouiller et fermer
Nouvelle entrée
Valider l’entrée
Supprimer l’entrée
Nom de l’entrée
Nom d’utilisateur
Site web (texte seul)
Mot de passe
Afficher 15 secondes
Générer un mot de passe
Mot de passe principal (16 à 1024 caractères). Utilisez une phrase de test unique.
Répéter le mot de passe principal
Les mots de passe ne correspondent pas.
Les modifications non enregistrées seront perdues. Continuer ?
Supprimer l’entrée choisie de cette copie de travail ? Les fichiers chiffrés existants ne changent pas.
Validez ou videz l’entrée en cours avant d’enregistrer.
Entrée incorrecte ou limite de taille dépassée. Le nom et le mot de passe sont obligatoires.
L’opération sur le coffre a échoué. Vérifiez le mot de passe, le type de fichier et l’emplacement. Aucun fichier existant n’a été écrasé.
Ce nom de fichier existe déjà. Choisissez-en un autre ; les anciennes copies sont conservées.
Le module de chiffrement facultatif est absent. Voir requirements-vault.txt. Rien n’est enregistré sans chiffrement.
Nouvelle copie chiffrée enregistrée. Gardez une sauvegarde de test ; le mot de passe ne peut pas être récupéré.
Coffre fermé après inactivité. Les modifications non enregistrées ont été perdues.
Verrouillage automatique dans {seconds} s
Entrées : {count} / 200
Abandonner l’entrée en cours, non validée ?
Coffres chiffrés
Surveillance d’un dossier
Protection supplémentaire expérimentale. Vérifie les fichiers placés directement dans un dossier choisi par vous, tant que cette fenêtre est ouverte. Ne bloque aucun programme, ne met rien en quarantaine et ne supprime rien. Laissez votre antivirus activé.
Aucun dossier choisi.
Sans ClamAV : empreintes et signes dans les fichiers
Choisir un dossier
Démarrer la surveillance
Arrêter la surveillance
Surveiller et lire les fichiers existants, nouveaux et modifiés placés directement dans ce dossier ? Les sous-dossiers, liens et objets hors ligne sont ignorés. Limite : 1000 éléments, 64 Mio par fichier. Aucun envoi ni suppression automatique. Vous pouvez arrêter à tout moment.
Démarrage ; couverture pas encore confirmée
Surveillance active : contrôles périodiques, sans blocage avant lancement
Surveillance arrêtée
Arrêt en cours ; attente de la fin de l’opération
Dernière observation : {files} fichiers · {pending} en attente · {waiting} encore instables · {omitted} ignorés · {retrying} à réessayer
Résultats : {total} · Alertes/test : {alerts} · Inconnus/incomplets/ignorés : {incomplete}
La surveillance est inactive ; les résultats précédents ne sont plus à jour.
250 derniers résultats de cette session ; les compteurs précédents sont gardés jusqu’au redémarrage. Un résultat concerne une observation passée, pas la sécurité actuelle du fichier.
Surveillance arrêtée : choisissez un dossier, pas le disque entier.
Surveillance arrêtée : seuls les disques Windows locaux fixes sont pris en charge.
Surveillance arrêtée : dossier absent, inaccessible ou non pris en charge.
Surveillance arrêtée : le dossier a disparu ou a été remplacé.
Surveillance arrêtée : plus de 1000 éléments. Choisissez un dossier plus petit.
Surveillance arrêtée : erreur inattendue. Couverture non confirmée.
Copie chiffrée d’incident
Enregistrer une copie chiffrée
Récupérer la copie
Vérifier la copie
Authenticité du conteneur et SHA-256 du contenu vérifiés. Aucun fichier en clair n’a été écrit. Ce n’est pas un verdict de sécurité.
Créer une copie chiffrée du résultat choisi après un nouveau contrôle SHA-256 ? Fonction expérimentale, pour des fichiers de test inoffensifs uniquement. L’original reste en place et peut toujours être dangereux. Il n’est ni mis en quarantaine ni bloqué. 16 Mio au plus. Aucun envoi ni suppression automatique.
Copie chiffrée d’incident
Données récupérées (extension particulière)
Saisissez pour cette copie un mot de passe unique d’au moins 16 caractères. Gardez-le en lieu sûr ; il ne peut pas être récupéré.
Répétez le mot de passe.
Les mots de passe ne correspondent pas. Aucune copie créée.
Saisissez le mot de passe de cette copie.
ATTENTION : la récupération crée un fichier en clair, parfois dangereux même avec une extension particulière. Ne récupérez que des données de test inoffensives, dans un endroit isolé. Ne le lancez pas, ne lui donnez pas une extension exécutable et ne l’ouvrez pas dans une autre application. L’original et la copie chiffrée ne seront pas supprimés.
Copie chiffrée enregistrée. L’original n’a PAS été déplacé ni rendu inoffensif. Laissez votre antivirus activé.
Contenu récupéré dans un nouveau fichier .paker-recovered. Ne lancez PAS et n’ouvrez PAS ce fichier. La copie chiffrée ne change pas.
Choisissez une détection, un résultat suspect ou de test avec un SHA-256 connu et 16 Mio au plus.
Le fichier ou le conteneur est trop volumineux.
Le contenu ou les métadonnées ont changé depuis l’analyse. Relancez l’analyse avant d’enregistrer.
Impossible de lire ce fichier en sécurité. Aucune copie créée.
Chemin ou type de fichier non pris en charge.
Choisissez l’extension de fichier indiquée.
Le fichier de destination existe. Choisissez un autre nom. Rien n’a été écrasé.
Impossible de créer le fichier sans écrasement. Vérifiez l’espace libre et le système de fichiers. Une écriture interrompue peut laisser un fichier temporaire.
Le dossier de destination ou le fichier temporaire a changé. Opération arrêtée.
Module de chiffrement absent. Installez les paquets facultatifs testés. Rien n’est enregistré sans chiffrement.
Le mot de passe doit compter de 16 à 1024 caractères. Rien n’est enregistré sans chiffrement.
Conteneur chiffré incorrect ou non pris en charge.
Mot de passe incorrect, ou conteneur endommagé ou modifié. Rien n’a été récupéré.
Erreur inattendue. Il n’est pas certain que l’opération soit terminée.
Charger des règles YARA
Déconnecter YARA
YARA configuré : {digest}…
YARA non configuré
Compiler localement ce fichier de règles que vous jugez fiable ? Fonction expérimentale. Règles ASCII jusqu’à 128 Kio, sans include ni import. Les fichiers jusqu’à 16 Mio sont vérifiés ; une correspondance est à examiner et ne confirme pas un logiciel malveillant.
Règles compilées. Elles s’appliquent aux prochaines analyses manuelles et à la surveillance de dossier. L’empreinte identifie le contenu exact des règles, pas leur authenticité.
Les règles déjà configurées, s’il y en a, ne changent pas.
Impossible de compiler les règles. Aucun nouveau moteur configuré.
Moteur YARA absent. Installez le paquet facultatif, dans la version indiquée, dans l’environnement Python du programme.
La version de YARA diffère du paquet facultatif pris en charge.
La compilation des règles a produit une erreur ou un avertissement.
Fichier de règles non pris en charge : texte ASCII .yar/.yara, sans import/include.
Le fichier de règles est vide ou dépasse 128 Kio.
Le fichier de règles est inaccessible, lié, non pris en charge ou modifié.
La compilation des règles a dépassé le délai.
Correspondances de règles locales, limitées à 12
Aucune règle choisie ne correspond ; ce n’est pas un verdict de sécurité
Limite de taille YARA dépassée (16 Mio)
Moteur indisponible
Version du moteur non prise en charge
Échec de la compilation des règles
Le processus d’analyse a dépassé le délai
L’analyse YARA a dépassé le délai
Échec du processus d’analyse
Réponse incorrecte du processus d’analyse
Échec de l’analyse YARA
Impossible de fixer les limites de ressources
Données d’analyse incorrectes
Base de menaces signée
Importer une base signée
Base signée non configurée
Base signée incorrecte ou inaccessible ; analyses incomplètes
Base signée : v{sequence} · {count} empreintes · valable jusqu’au {expiry} · clé {pin}…
Base signée v{sequence} actuellement non valable ({expiry}) ; analyses incomplètes
Le premier import établit la confiance locale. N’utilisez qu’une clé publique dont vous avez vérifié l’empreinte SHA-256 par ailleurs, auprès d’un éditeur de confiance. Ne vous fiez pas à une empreinte fournie seulement avec la base. Aucun éditeur Paker officiel n’est configuré. Continuer ?
Choisir la clé publique Ed25519 brute (32 octets)
Saisissez l’empreinte SHA-256 de la clé publique, vérifiée par ailleurs (64 chiffres hexadécimaux).
Saisissez le numéro de version minimal accepté, vérifié par ailleurs.
Choisir le manifeste signé (JSON)
Choisir la signature séparée de 64 octets
Choisir les données SHA-256 signées (TSV)
Vérifier et enregistrer localement cette base signée ? Les mises à jour suivantes exigent la même clé enregistrée et un numéro de version supérieur. Aucune connexion réseau ni suppression automatique de fichiers.
La base n’a pas été importée. Vérifiez les fichiers, la clé enregistrée, l’état local et les droits. Ne supprimez pas le stockage pour contourner la protection contre les anciennes versions.
Refusé : le numéro de version n’est pas supérieur ou sort de la plage admise.
Refusé : la clé ne correspond pas à l’empreinte vérifiée par ailleurs.
Refusé : la base a expiré, n’est pas encore valable ou a une période de validité incorrecte.
Refusé : signature incorrecte.
Refusé : données d’indicateurs mal formées, vides, en double ou trop volumineuses.
Empreinte signée trouvée ; à vérifier, logiciel malveillant non confirmé
Aucune empreinte signée correspondante ; ce n’est pas un verdict de sécurité
Base signée incorrecte ou inaccessible
Base signée expirée ou pas encore valable
Mettre à jour la base signée
Annuler le téléchargement
Importez d’abord une base vérifiée localement et enregistrez la clé de son éditeur, vérifiée par ailleurs.
Saisissez l’adresse HTTPS publique de votre éditeur de confiance, terminée par /. Sans identifiants, paramètres, redirections ni port particulier. Aucun fournisseur n’est défini d’avance.
Adresse HTTPS non prise en charge.
Télécharger seulement manifest.json, manifest.sig et, si besoin, indicators.tsv depuis cette source ? Aucune empreinte de fichier ni donnée privée n’est envoyée. La clé enregistrée, la version et la signature seront vérifiées.
Nouvelle base signée vérifiée et enregistrée.
Le manifeste signé correspond à la version locale ; rien n’a été remplacé.
Mise à jour échouée ou annulée. Aucune donnée non vérifiée n’a été activée. L’état de la base locale est indiqué ci-dessous.
Activer pour cette session le téléchargement de la liste d’alerte publique de CERT Polska ? La liste entière est téléchargée en HTTPS maintenant, puis toutes les cinq minutes tant que le programme est ouvert. La source voit votre adresse IP et les données de la requête ; les liens vérifiés, messages, empreintes et fichiers ne sont pas envoyés. Les données restent en mémoire. Aucun lien avec CERT Polska ni recommandation de sa part.
Échec de l’actualisation
Fichiers CVD et CLD en conflit
La date de la base est dans le futur
Dossier de signatures non indiqué
En-tête de la base absent ou incorrect
La base a changé pendant l’analyse
Paker lit seulement les en-têtes locaux. Ce contrôle ne prouve pas leur authenticité. Tenez vos bases de confiance à jour avec FreshClam officiel. Une absence de détection avec des données anciennes, manquantes, incorrectes ou modifiées signifie une analyse incomplète, pas un fichier sûr.
Limite de parcours atteinte ; éléments restants non examinés (dossiers vides compris)
Le dossier a changé pendant le parcours ; analyse incomplète
Élément hors ligne ou dans le cloud ignoré
Échec d’une analyse facultative
Réponse incorrecte d’une analyse facultative
Limite de profondeur des dossiers atteinte
Utiliser le dossier de signatures propre à Paker ? Oui : créer ou ouvrir le stockage local de Paker (sans réseau pour l’instant). Non : choisir votre base de confiance existante. Annuler : ne rien changer.
Lancer FreshClam officiel depuis l’installation ClamAV choisie ? Il téléchargera et testera les signatures publiques dans un dossier Paker séparé, propre à cet utilisateur. Le fournisseur reçoit l’adresse IP et les données de connexion, pas vos fichiers ni vos messages. En cas de succès et après contrôle de la date, Paker choisira ce dossier. Votre base existante n’est pas modifiée. Laissez votre antivirus activé.
Pour cette session seulement : vérification quand Paker est ouvert et inactif, au plus toutes les six heures. Après un échec ou une interruption du réseau, les essais sont suspendus 24 heures, même après un redémarrage. La prochaine session demandera un nouvel accord.
FreshClam terminé ; base Paker choisie
Échec de la mise à jour ; base non changée. Réessai après 24 h.
Mise à jour non confirmée ; base non changée. Réessai après 24 h.
Restriction du fournisseur ; aucun essai pendant 24 h.
Délai de mise à jour dépassé ; base non changée.
Journal de mise à jour trop long ; base non changée.
Pause entre deux mises à jour en cours ; base non changée.
Stockage local incorrect ou interrompu ; ni modifié ni choisi.
Échec du processus local de mise à jour ; base non changée.
Échec de connexion de FreshClam ; base non changée.
FreshClam n’a pas validé la base ; base non changée.
FreshClam a refusé la configuration ; base non changée.
Code de sortie : {code}
Diagnostic local : {detail}
Annulé ; base non changée.
Mise à jour disponible uniquement sous Windows.
Examen des processus
Examen expérimental des processus Windows. Toutes les cinq secondes environ, le programme lit les noms des processus et les chemins accessibles. Il ne lit ni la mémoire, ni les lignes de commande, ni le contenu des fichiers. Il ne bloque et n’arrête aucune application. Laissez votre antivirus activé.
Démarrer l’examen
Arrêter et effacer
Examen désactivé
Lecture de la première liste…
Arrêt en cours…
Dernière liste · observation active (sans protection à l’accès)
Démarrer l’examen local des processus pour cette session ? Les noms, identifiants et chemins accessibles s’affichent dans cette fenêtre. Les données et 50 signalements brefs au plus restent en mémoire, ne sont ni envoyés ni enregistrés, et sont effacés à l’arrêt. Certains processus peuvent être inaccessibles ou trop brefs.
PID
Nom du programme
Signes à vérifier
Observation
Choisissez un processus pour voir son chemin et les signes relevés.
À vérifier
Données limitées
Aucun signe
Observé
Nouvellement observé
Chemin du programme indisponible
Les données sont incomplètes.
Un signe n’est pas une détection. L’absence de signe n’est pas une preuve de sécurité.
Le nom correspond à un outil d’assistance à distance connu. Il peut être légitime ; n’accordez pas d’accès à distance à un appelant inattendu.
Le programme se trouve dans un dossier temporaire.
Le programme se trouve dans le dossier Téléchargements par défaut.
Nom semblable à celui d’un processus système, mais hors des dossiers Windows habituels ; vérifiez de votre côté.
Observés : {observed} · À vérifier : {flagged} · Données limitées : {limited}
Limite d’éléments de la liste atteinte
Délai de lecture des métadonnées atteint
Impossible de lire la liste des processus. Examen arrêté ; aucune couverture.
L’examen des processus n’existe que sous Windows.
Analyser le fichier choisi
Analyser uniquement le programme indiqué sur le disque avec les moteurs locaux choisis ? Les résultats précédents seront remplacés. Paker contrôle le processus et son chemin avant et après la lecture ; la mémoire n’est pas analysée.
Analyse impossible : une autre opération est en cours ou l’observation n’est plus à jour.
Nom ou PID
Toutes les observations
À vérifier seulement
Nouvelles observations
Données limitées
Liste actuelle
Derniers signes (session)
Âge
Signes à vérifier
il y a {seconds} s
Visibles : {count}
Liste périmée ; attendez la prochaine observation.
Le nom du programme contient une extension de document, d’image ou d’archive avant .exe. Vérifiez le vrai type du fichier.
Le programme se trouve dans le dossier Démarrage de Windows. C’est un indice d’emplacement, pas la preuve d’un lancement permanent.
Assistance à distance
Dossier temporaire
Téléchargements
Nom de type système
.exe semblable à un document
Dossier Démarrage
Processus ou chemin plus à jour ; résultat incomplet.
Règles YARA fournies · signes à vérifier
Règles YARA fournies absentes ; vérifiez l’installation.
Activer les règles YARA fournies
Choisissez uniquement un ClamAV installé officiellement. Le moteur et FreshClam, facultatif, s’exécutent avec vos droits.
Choisir un clamscan de confiance
Choisir le dossier des signatures ClamAV
Impossible de connecter le moteur :""",
"es": """Comprobar un mensaje sospechoso
Señales claras de estafa: detente
Comprueba este mensaje
No coincide ninguna regla conocida; no es una garantía
Protección IA contra enlaces falsos
Solo metadatos del archivo. Firma sin verificar. No se ha extraído ni ejecutado nada. Aunque no haya avisos, no se sabe si es seguro.
La estructura del APK no es válida, no es compatible o no se pudo examinar.
Gestor de contraseñas (versión de prueba)
Función experimental, sin auditoría independiente. Usa solo datos ficticios. Los archivos se cifran en el equipo; las copias antiguas nunca se sobrescriben. La copia de trabajo se borra tras 5 minutos de inactividad; si hay un cuadro del sistema abierto, su resultado se descarta y la ventana se cierra después. Los cambios sin guardar se pierden.
Abrir almacén cifrado
Almacén nuevo
Guardar nueva copia cifrada
Bloquear y cerrar
Entrada nueva
Aplicar entrada
Quitar entrada
Nombre de la entrada
Nombre de usuario
Sitio web (solo texto)
Contraseña
Mostrar 15 segundos
Generar contraseña
Contraseña maestra (16–1024 caracteres). Usa una frase de prueba única.
Repite la contraseña maestra
Las contraseñas no coinciden.
Los cambios sin guardar se perderán. ¿Continuar?
¿Quitar la entrada elegida de esta copia de trabajo? Los archivos cifrados existentes no cambian.
Aplica o vacía la entrada actual antes de guardar.
Entrada no válida o límite de tamaño superado. El nombre y la contraseña son obligatorios.
La operación del almacén falló. Comprueba la contraseña, el tipo de archivo y la ubicación. No se sobrescribió ningún archivo.
Ya existe un archivo con ese nombre. Elige otro; las copias antiguas se conservan.
Falta el módulo de cifrado opcional. Consulta requirements-vault.txt. Sin cifrado no se guarda nada.
Nueva copia cifrada guardada. Conserva una copia de prueba; la contraseña no se puede recuperar.
Almacén cerrado por inactividad. Se descartaron los cambios sin guardar.
Bloqueo automático en {seconds} s
Entradas: {count} / 200
¿Descartar la entrada actual sin aplicar?
Almacenes cifrados
Vigilancia de carpeta
Protección adicional experimental. Comprueba los archivos situados directamente en una carpeta que tú eliges, mientras esta ventana está abierta. No bloquea programas, no pone nada en cuarentena ni borra nada. Mantén tu antivirus activado.
No hay carpeta elegida.
Sin ClamAV: resúmenes y señales de los archivos
Elegir carpeta
Iniciar vigilancia
Detener vigilancia
¿Vigilar y leer los archivos existentes, nuevos y modificados situados directamente en esta carpeta? Se omiten subcarpetas, enlaces y objetos sin conexión. Límite: 1000 elementos, 64 MiB por archivo. Sin envíos ni borrado automático. Puedes detenerlo cuando quieras.
Iniciando; cobertura aún sin confirmar
Vigilancia activa: comprobaciones periódicas, sin bloqueo previo
Vigilancia detenida
Deteniendo; esperando a que acabe la operación
Última observación: {files} archivos · {pending} en cola · {waiting} aún inestables · {omitted} omitidos · {retrying} para reintentar
Resultados: {total} · Avisos/prueba: {alerts} · Desconocidos/incompletos/omitidos: {incomplete}
La vigilancia no está activa; los resultados anteriores ya no son actuales.
Últimos 250 resultados de esta sesión; los contadores anteriores se conservan hasta reiniciar. Un resultado se refiere a una observación pasada, no a la seguridad actual del archivo.
Vigilancia detenida: elige una carpeta, no el disco entero.
Vigilancia detenida: solo se admiten discos locales fijos de Windows.
Vigilancia detenida: la carpeta no existe, no es accesible o no es compatible.
Vigilancia detenida: la carpeta desapareció o fue sustituida.
Vigilancia detenida: más de 1000 elementos. Elige una carpeta más pequeña.
Vigilancia detenida: error inesperado. Cobertura sin confirmar.
Copia cifrada del incidente
Guardar copia cifrada
Recuperar copia
Comprobar copia
Autenticidad del contenedor y SHA-256 del contenido verificados. No se escribió ningún archivo sin cifrar. No es un veredicto de seguridad.
¿Crear una copia cifrada del resultado elegido tras comprobar de nuevo su SHA-256? Función experimental, solo para archivos de prueba inofensivos. El original sigue en su sitio y puede seguir siendo peligroso. No se pone en cuarentena ni se bloquea. Máximo 16 MiB. Sin envíos ni borrado automático.
Copia cifrada del incidente
Datos recuperados (extensión especial)
Escribe para esta copia una contraseña única de al menos 16 caracteres. Guárdala bien; no se puede recuperar.
Repite la contraseña.
Las contraseñas no coinciden. No se creó ninguna copia.
Escribe la contraseña de esta copia.
ATENCIÓN: al recuperar el contenido se crea un archivo sin cifrar, que puede ser peligroso aunque tenga una extensión especial. Recupera solo datos de prueba inofensivos en un lugar aislado. No lo ejecutes, no le pongas una extensión ejecutable ni lo abras en otra aplicación. El original y la copia cifrada no se borran.
Copia cifrada guardada. El original NO se ha movido ni neutralizado. Mantén tu antivirus activado.
Contenido recuperado en un archivo .paker-recovered nuevo. NO ejecutes ni abras ese archivo. La copia cifrada no cambia.
Elige una detección, un resultado sospechoso o de prueba con SHA-256 conocido y 16 MiB como máximo.
El archivo o el contenedor es demasiado grande.
El contenido o los metadatos cambiaron desde el análisis. Analiza de nuevo antes de guardar.
No se puede leer este archivo de forma segura. No se creó ninguna copia.
Ruta o tipo de archivo no compatible.
Elige la extensión de archivo indicada.
El archivo de destino ya existe. Elige otro nombre. No se sobrescribió nada.
No se pudo crear el archivo sin sobrescribir. Comprueba el espacio libre y el sistema de archivos. Una escritura interrumpida puede dejar un archivo temporal.
La carpeta de destino o el archivo temporal cambió. Operación detenida.
Falta el módulo de cifrado. Instala los paquetes opcionales probados. Sin cifrado no se guarda nada.
La contraseña debe tener entre 16 y 1024 caracteres. Sin cifrado no se guarda nada.
Contenedor cifrado no válido o no compatible.
Contraseña incorrecta, o contenedor dañado o modificado. No se recuperó nada.
Error inesperado. No es seguro que la operación haya terminado.
Cargar reglas YARA
Desconectar YARA
YARA configurado: {digest}…
YARA sin configurar
¿Compilar en el equipo este archivo de reglas en el que confías? Función experimental. Reglas ASCII de hasta 128 KiB, sin include ni import. Se comprueban archivos de hasta 16 MiB; una coincidencia hay que revisarla y no confirma que haya malware.
Reglas compiladas. Se aplican a los próximos análisis manuales y a la vigilancia de carpeta. El resumen identifica el contenido exacto de las reglas, no su autenticidad.
Las reglas configuradas antes, si las había, no cambian.
No se pudieron compilar las reglas. No se configuró ningún motor nuevo.
Falta el motor YARA. Instala el paquete opcional, en la versión indicada, en el entorno Python del programa.
La versión de YARA no es la del paquete opcional compatible.
La compilación de las reglas dio un error o un aviso.
Archivo de reglas no compatible: solo texto ASCII .yar/.yara, sin import/include.
El archivo de reglas está vacío o supera 128 KiB.
El archivo de reglas no es accesible, es un enlace, no es compatible o ha cambiado.
La compilación de las reglas superó el tiempo límite.
Coincidencias de reglas locales, limitadas a 12
No coincide ninguna regla elegida; no es un veredicto de seguridad
Límite de tamaño de YARA superado (16 MiB)
Motor no disponible
Versión del motor no compatible
Falló la compilación de las reglas
El proceso de análisis superó el tiempo límite
El análisis YARA superó el tiempo límite
Falló el proceso de análisis
Respuesta no válida del proceso de análisis
Falló el análisis YARA
No se pudieron fijar los límites de recursos
Datos de análisis no válidos
Base de amenazas firmada
Importar base firmada
Base firmada sin configurar
Base firmada no válida o inaccesible; análisis incompletos
Base firmada: v{sequence} · {count} resúmenes · válida hasta {expiry} · clave {pin}…
Base firmada v{sequence} no válida ahora ({expiry}); análisis incompletos
La primera importación establece la confianza local. Usa solo una clave pública cuya huella SHA-256 hayas comprobado por separado con un emisor de confianza. No te fíes de una huella que solo venga con la base. No hay ningún emisor oficial de Paker configurado. ¿Continuar?
Elegir clave pública Ed25519 sin formato (32 bytes)
Escribe la huella SHA-256 de la clave pública, comprobada por separado (64 dígitos hexadecimales).
Escribe el número de versión mínimo aceptado, comprobado por separado.
Elegir manifiesto firmado (JSON)
Elegir firma separada de 64 bytes
Elegir datos SHA-256 firmados (TSV)
¿Verificar y guardar en el equipo esta base firmada? Las próximas actualizaciones exigen la misma clave fijada y un número de versión mayor. Sin conexión de red ni borrado automático de archivos.
La base no se importó. Comprueba los archivos, la clave fijada, el estado local y los permisos. No borres el almacén para saltarte la protección contra versiones antiguas.
Rechazado: el número de versión no es mayor o está fuera del rango admitido.
Rechazado: la clave no coincide con la huella comprobada por separado.
Rechazado: la base ha caducado, aún no es válida o tiene un periodo de validez incorrecto.
Rechazado: firma no válida.
Rechazado: los datos de indicadores están mal formados, vacíos, duplicados o son demasiado grandes.
Coincide un resumen firmado; hay que revisarlo, no confirma malware
No coincide ningún resumen firmado; no es un veredicto de seguridad
Base firmada no válida o inaccesible
Base firmada caducada o aún no válida
Actualizar base firmada
Cancelar descarga
Importa primero una base verificada en el equipo y fija la clave de su emisor, comprobada por separado.
Escribe la dirección HTTPS pública de tu emisor de confianza, terminada en /. Sin credenciales, parámetros, redirecciones ni puerto especial. No hay ningún proveedor predefinido.
Dirección HTTPS no compatible.
¿Descargar de esta fuente solo manifest.json, manifest.sig y, si hace falta, indicators.tsv? No se envían resúmenes de archivos ni datos privados. Se comprobarán la clave fijada, la versión y la firma.
Nueva base firmada verificada y guardada.
El manifiesto firmado coincide con la versión local; no se cambió nada.
La actualización falló o se canceló. No se activaron datos sin verificar. Abajo se muestra el estado de la base local.
¿Activar en esta sesión la descarga de la lista pública de avisos de CERT Polska? La lista completa se descarga por HTTPS ahora y cada cinco minutos mientras el programa esté abierto. La fuente ve tu IP y los datos de la petición; no se envían enlaces comprobados, mensajes, resúmenes ni archivos. Los datos quedan en la memoria. Sin relación con CERT Polska ni recomendación suya.
No se pudo actualizar
Archivos CVD y CLD en conflicto
La fecha de la base está en el futuro
Carpeta de firmas sin indicar
Falta la cabecera de la base o no es válida
La base cambió durante el análisis
Paker solo lee cabeceras locales. Esta comprobación no demuestra su autenticidad. Mantén al día las bases de confianza con el FreshClam oficial. Si no hay detección con datos antiguos, ausentes, no válidos o modificados, el análisis es incompleto; no significa que sea seguro.
Límite de recorrido alcanzado; los demás elementos (también carpetas vacías) no se examinaron
La carpeta cambió durante el recorrido; análisis incompleto
Se omitió un elemento sin conexión o en la nube
Falló un análisis opcional
Respuesta no válida de un análisis opcional
Límite de profundidad de carpetas alcanzado
¿Usar la carpeta de firmas propia de Paker? Sí: crear o abrir el almacén local de Paker (aún sin red). No: elegir tu base de confianza existente. Cancelar: no cambiar nada.
¿Ejecutar el FreshClam oficial de la instalación de ClamAV elegida? Descargará y probará las firmas públicas en una carpeta de Paker aparte para este usuario. El proveedor recibe tu IP y los datos de conexión, no tus archivos ni mensajes. Si sale bien y la fecha es reciente, Paker elegirá esa carpeta. Tu base existente no se modifica. Mantén tu antivirus activado.
Solo en esta sesión: comprobación mientras Paker está abierto e inactivo, como mucho cada seis horas. Tras un fallo o corte de red, los intentos se suspenden 24 horas, también tras reiniciar. La próxima sesión pedirá permiso de nuevo.
FreshClam terminó bien; base de Paker elegida
Falló la actualización; sin cambio de base. Reintento tras 24 h.
Actualización sin confirmar; sin cambio de base. Reintento tras 24 h.
Restricción del proveedor; sin intentos durante 24 h.
Tiempo de actualización agotado; sin cambio de base.
Registro de actualización demasiado largo; sin cambio de base.
Pausa entre actualizaciones en curso; sin cambio de base.
Almacén local no válido o interrumpido; no se modificó ni se eligió.
Falló el proceso local de actualización; sin cambio de base.
Falló la conexión de FreshClam; sin cambio de base.
FreshClam no validó la base; sin cambio de base.
FreshClam rechazó la configuración; sin cambio de base.
Código de salida: {code}
Diagnóstico local: {detail}
Cancelado; sin cambio de base.
Actualización disponible solo en Windows.
Revisión de procesos
Revisión experimental de procesos de Windows. Cada cinco segundos aproximadamente lee los nombres de los procesos y las rutas accesibles. No lee la memoria, las líneas de comandos ni el contenido de los archivos. No bloquea ni detiene aplicaciones. Mantén tu antivirus activado.
Iniciar revisión
Detener y borrar
Revisión desactivada
Obteniendo la primera lista…
Deteniendo…
Última lista · observación activa (sin protección al acceder)
¿Iniciar la revisión local de procesos en esta sesión? Los nombres, identificadores y rutas accesibles se verán en esta ventana. Los datos y hasta 50 avisos breves quedan en la memoria, no se envían ni se guardan y se borran al detener. Algunos procesos pueden ser inaccesibles o durar demasiado poco.
PID
Nombre del programa
Señales a revisar
Observación
Elige un proceso para ver su ruta y sus señales.
Conviene revisar
Datos limitados
Sin señales
Observado
Observado ahora
Ruta del programa no disponible
Los datos están incompletos.
Una señal no es una detección. Que no haya señales no significa que sea seguro.
El nombre coincide con una herramienta de asistencia remota conocida. Puede ser legítima; no des acceso remoto a quien te llame sin esperarlo.
El programa está en una carpeta de archivos temporales.
El programa está en la carpeta Descargas predeterminada.
El nombre parece de un proceso del sistema, pero está fuera de las carpetas habituales de Windows; compruébalo por separado.
Observados: {observed} · Por revisar: {flagged} · Datos limitados: {limited}
Límite de elementos de la lista alcanzado
Tiempo de lectura de metadatos agotado
No se pudo leer la lista de procesos. Revisión detenida; sin cobertura.
La revisión de procesos solo existe en Windows.
Analizar el archivo elegido
¿Analizar solo el programa indicado en el disco con los motores locales elegidos? Se sustituirán los resultados anteriores. Paker comprueba el proceso y su ruta antes y después de leer; no se analiza la memoria.
Análisis no disponible: hay otra operación en curso o la observación ya no es actual.
Nombre o PID
Todas las observaciones
Solo por revisar
Observaciones nuevas
Datos limitados
Lista actual
Últimas señales (sesión)
Antigüedad
Señales a revisar
hace {seconds} s
Visibles: {count}
La lista ya no es actual; espera una nueva observación.
El nombre del programa lleva una extensión de documento, imagen o archivo comprimido antes de .exe. Comprueba el tipo real.
El programa está en la carpeta Inicio de Windows. Es una pista sobre su ubicación, no una prueba de que arranque siempre.
Asistencia remota
Carpeta temporal
Descargas
Nombre de sistema
.exe con aspecto de documento
Carpeta Inicio
El proceso o la ruta ya no son actuales; resultado incompleto.
Reglas YARA incluidas · señales a revisar
Faltan las reglas YARA incluidas; comprueba la instalación.
Activar las reglas YARA incluidas
Elige solo un ClamAV instalado de forma oficial. El motor y FreshClam, opcional, se ejecutan con tus permisos.
Elegir un clamscan de confianza
Elegir la carpeta de firmas de ClamAV
No se puede conectar el motor:""",
"it": """Controlla un messaggio sospetto
Segnali chiari di truffa: fermati
Verifica questo messaggio
Nessuna regola nota corrisponde; non è una garanzia
Protezione IA dai link falsi
Solo metadati dell’archivio. Firma non verificata. Nulla è stato estratto o avviato. Anche senza segnalazioni non è detto che sia sicuro.
La struttura dell’APK non è valida, non è supportata o non è stato possibile esaminarla.
Gestore di password (versione di prova)
Funzione sperimentale, senza verifica indipendente. Usa solo dati inventati. I file sono cifrati sul computer; le vecchie copie non vengono mai sovrascritte. La copia di lavoro si cancella dopo 5 minuti di inattività; se è aperta una finestra di sistema, il suo risultato viene scartato e poi la finestra si chiude. Le modifiche non salvate vanno perse.
Apri archivio cifrato
Nuovo archivio
Salva nuova copia cifrata
Blocca e chiudi
Nuova voce
Applica voce
Rimuovi voce
Nome della voce
Nome utente
Sito web (solo testo)
Password
Mostra per 15 secondi
Genera password
Password principale (16–1024 caratteri). Usa una frase di prova unica.
Ripeti la password principale
Le password non coincidono.
Le modifiche non salvate andranno perse. Continuare?
Rimuovere la voce scelta da questa copia di lavoro? I file cifrati esistenti non cambiano.
Applica o svuota la voce attuale prima di salvare.
Voce non valida o limite di dimensione superato. Nome e password sono obbligatori.
Operazione sull’archivio non riuscita. Controlla password, tipo di file e posizione. Nessun file esistente è stato sovrascritto.
Esiste già un file con questo nome. Scegline un altro; le vecchie copie restano.
Manca il modulo di cifratura facoltativo. Vedi requirements-vault.txt. Senza cifratura non si salva nulla.
Nuova copia cifrata salvata. Conserva una copia di prova; la password non si può recuperare.
Archivio chiuso per inattività. Le modifiche non salvate sono state scartate.
Blocco automatico tra {seconds} s
Voci: {count} / 200
Scartare la voce attuale non applicata?
Archivi cifrati
Controllo cartella
Protezione aggiuntiva sperimentale. Controlla i file che si trovano direttamente in una cartella scelta da te, finché questa finestra è aperta. Non blocca programmi, non mette nulla in quarantena e non elimina nulla. Tieni attivo il tuo antivirus.
Nessuna cartella scelta.
Senza ClamAV: impronte e segnali dei file
Scegli cartella
Avvia controllo
Ferma controllo
Controllare e leggere i file esistenti, nuovi e modificati che si trovano direttamente in questa cartella? Sottocartelle, collegamenti e oggetti offline sono esclusi. Limite: 1000 elementi, 64 MiB per file. Nessun invio né eliminazione automatica. Puoi fermarlo quando vuoi.
Avvio; copertura non ancora confermata
Controllo attivo: verifiche periodiche, senza blocco prima dell’avvio
Controllo fermato
Arresto; attendo la fine dell’operazione
Ultima osservazione: {files} file · {pending} in coda · {waiting} non ancora stabili · {omitted} esclusi · {retrying} da riprovare
Risultati: {total} · Avvisi/prova: {alerts} · Sconosciuti/incompleti/saltati: {incomplete}
Il controllo non è attivo; i risultati precedenti non sono più attuali.
Ultimi 250 risultati di questa sessione; i conteggi precedenti restano fino al riavvio. Un risultato riguarda un’osservazione passata, non la sicurezza attuale del file.
Controllo fermato: scegli una cartella, non l’intero disco.
Controllo fermato: sono supportati solo dischi Windows locali fissi.
Controllo fermato: cartella mancante, inaccessibile o non supportata.
Controllo fermato: la cartella è sparita o è stata sostituita.
Controllo fermato: più di 1000 elementi. Scegli una cartella più piccola.
Controllo fermato: errore imprevisto. Copertura non confermata.
Copia cifrata dell’incidente
Salva copia cifrata
Recupera copia
Verifica copia
Autenticità del contenitore e SHA-256 del contenuto verificati. Nessun file in chiaro scritto. Non è un giudizio di sicurezza.
Creare una copia cifrata del risultato scelto dopo un nuovo controllo SHA-256? Funzione sperimentale, solo per file di prova innocui. L’originale resta al suo posto e può essere ancora pericoloso. Non viene messo in quarantena né bloccato. Massimo 16 MiB. Nessun invio né eliminazione automatica.
Copia cifrata dell’incidente
Dati recuperati (estensione speciale)
Inserisci per questa copia una password unica di almeno 16 caratteri. Conservala con cura; non si può recuperare.
Ripeti la password.
Le password non coincidono. Nessuna copia creata.
Inserisci la password di questa copia.
ATTENZIONE: il recupero crea un file in chiaro, che può essere pericoloso anche con un’estensione speciale. Recupera solo dati di prova innocui in un luogo isolato. Non avviarlo, non dargli un’estensione eseguibile e non aprirlo in altre applicazioni. L’originale e la copia cifrata non vengono eliminati.
Copia cifrata salvata. L’originale NON è stato spostato né reso innocuo. Tieni attivo il tuo antivirus.
Contenuto recuperato in un nuovo file .paker-recovered. NON avviare né aprire quel file. La copia cifrata non cambia.
Scegli un rilevamento, un risultato sospetto o di prova con SHA-256 noto e al massimo 16 MiB.
Il file o il contenitore è troppo grande.
Contenuto o metadati del file sono cambiati dopo la scansione. Ripeti la scansione prima di salvare.
Impossibile leggere questo file in sicurezza. Nessuna copia creata.
Percorso o tipo di file non supportato.
Scegli l’estensione di file indicata.
Il file di destinazione esiste già. Scegli un altro nome. Nulla è stato sovrascritto.
Impossibile creare il file senza sovrascrivere. Controlla lo spazio libero e il file system. Una scrittura interrotta può lasciare un file temporaneo.
La cartella di destinazione o il file temporaneo è cambiato. Operazione interrotta.
Manca il modulo di cifratura. Installa i pacchetti facoltativi collaudati. Senza cifratura non si salva nulla.
La password deve avere da 16 a 1024 caratteri. Senza cifratura non si salva nulla.
Contenitore cifrato non valido o non supportato.
Password errata, oppure contenitore danneggiato o modificato. Nulla è stato recuperato.
Errore imprevisto. Non è certo che l’operazione sia terminata.
Carica regole YARA
Scollega YARA
YARA configurato: {digest}…
YARA non configurato
Compilare sul computer questo file di regole che ritieni affidabile? Funzione sperimentale. Regole ASCII fino a 128 KiB, senza include e import. Si controllano file fino a 16 MiB; una corrispondenza va verificata e non conferma un malware.
Regole compilate. Valgono per le prossime scansioni manuali e per il controllo cartella. L’impronta identifica il contenuto esatto delle regole, non la loro autenticità.
Le regole già configurate, se presenti, non cambiano.
Impossibile compilare le regole. Nessun nuovo motore configurato.
Manca il motore YARA. Installa il pacchetto facoltativo, nella versione indicata, nell’ambiente Python del programma.
La versione di YARA è diversa dal pacchetto facoltativo supportato.
La compilazione delle regole ha dato un errore o un avviso.
File di regole non supportato: solo testo ASCII .yar/.yara, senza import/include.
Il file di regole è vuoto o supera 128 KiB.
Il file di regole è inaccessibile, collegato, non supportato o modificato.
La compilazione delle regole ha superato il tempo limite.
Corrispondenze di regole locali, limitate a 12
Nessuna regola scelta corrisponde; non è un giudizio di sicurezza
Limite di dimensione YARA superato (16 MiB)
Motore non disponibile
Versione del motore non supportata
Compilazione delle regole non riuscita
Il processo di scansione ha superato il tempo limite
La scansione YARA ha superato il tempo limite
Processo di scansione non riuscito
Risposta non valida del processo di scansione
Scansione YARA non riuscita
Impossibile impostare i limiti delle risorse
Dati di scansione non validi
Database minacce firmato
Importa database firmato
Database firmato non configurato
Database firmato non valido o inaccessibile; scansioni incomplete
Database firmato: v{sequence} · {count} impronte · valido fino al {expiry} · chiave {pin}…
Database firmato v{sequence} ora non valido ({expiry}); scansioni incomplete
La prima importazione stabilisce la fiducia locale. Usa solo una chiave pubblica di cui hai verificato l’impronta SHA-256 per altra via presso un editore affidabile. Non fidarti di un’impronta fornita solo insieme al database. Nessun editore ufficiale Paker è configurato. Continuare?
Scegli la chiave pubblica Ed25519 grezza (32 byte)
Inserisci l’impronta SHA-256 della chiave pubblica, verificata per altra via (64 cifre esadecimali).
Inserisci il numero di versione minimo accettato, verificato per altra via.
Scegli il manifesto firmato (JSON)
Scegli la firma separata da 64 byte
Scegli i dati SHA-256 firmati (TSV)
Verificare e salvare sul computer questo database firmato? I prossimi aggiornamenti richiedono la stessa chiave memorizzata e un numero di versione maggiore. Nessuna connessione di rete né eliminazione automatica di file.
Il database non è stato importato. Controlla file, chiave memorizzata, stato locale e permessi. Non eliminare l’archivio per aggirare la protezione dalle vecchie versioni.
Rifiutato: il numero di versione non è maggiore o è fuori dall’intervallo ammesso.
Rifiutato: la chiave non corrisponde all’impronta verificata per altra via.
Rifiutato: il database è scaduto, non ancora valido o ha un periodo di validità errato.
Rifiutato: firma non valida.
Rifiutato: i dati degli indicatori sono malformati, vuoti, duplicati o troppo grandi.
Impronta firmata corrispondente; da verificare, malware non confermato
Nessuna impronta firmata corrispondente; non è un giudizio di sicurezza
Database firmato non valido o inaccessibile
Database firmato scaduto o non ancora valido
Aggiorna database firmato
Annulla download
Importa prima un database verificato sul computer e memorizza la chiave del suo editore, verificata per altra via.
Inserisci l’indirizzo HTTPS pubblico del tuo editore affidabile, che termini con /. Senza credenziali, parametri, reindirizzamenti o porte particolari. Nessun fornitore è preimpostato.
Indirizzo HTTPS non supportato.
Scaricare da questa fonte solo manifest.json, manifest.sig e, se serve, indicators.tsv? Non vengono inviate impronte di file né dati privati. Saranno verificate chiave memorizzata, versione e firma.
Nuovo database firmato verificato e salvato.
Il manifesto firmato corrisponde alla versione locale; nulla è stato sostituito.
Aggiornamento non riuscito o annullato. Nessun dato non verificato è stato attivato. Sotto trovi lo stato del database locale.
Attivare per questa sessione il download della lista pubblica di avvisi di CERT Polska? L’intera lista viene scaricata in HTTPS ora e ogni cinque minuti finché il programma è aperto. La fonte vede il tuo IP e i dati della richiesta; link controllati, messaggi, impronte e file non vengono inviati. I dati restano in memoria. Nessun legame con CERT Polska né sua raccomandazione.
Aggiornamento non riuscito
File CVD e CLD in conflitto
La data del database è nel futuro
Cartella delle firme non indicata
Intestazione del database mancante o non valida
Database cambiato durante la scansione
Paker legge solo le intestazioni locali. Questo controllo non ne prova l’autenticità. Tieni aggiornati i database affidabili con FreshClam ufficiale. Nessun rilevamento con dati vecchi, mancanti, non validi o modificati indica una scansione incompleta, non un file sicuro.
Limite di esplorazione raggiunto; gli altri elementi (anche cartelle vuote) non sono stati esaminati
Cartella cambiata durante l’esplorazione; scansione incompleta
Elemento offline o nel cloud saltato
Analisi facoltativa non riuscita
Risposta non valida di un’analisi facoltativa
Limite di profondità delle cartelle raggiunto
Usare la cartella delle firme propria di Paker? Sì: crea o apri l’archivio locale di Paker (ancora senza rete). No: scegli il tuo database affidabile esistente. Annulla: non cambiare nulla.
Avviare FreshClam ufficiale dall’installazione ClamAV scelta? Scaricherà e proverà le firme pubbliche in una cartella Paker separata per questo utente. Il fornitore riceve IP e dati di connessione, non i tuoi file o messaggi. Se riesce e la data è recente, Paker sceglierà quella cartella. Il tuo database esistente non viene modificato. Tieni attivo il tuo antivirus.
Solo per questa sessione: controllo quando Paker è aperto e inattivo, al massimo ogni sei ore. Dopo un errore o un’interruzione di rete i tentativi si fermano per 24 ore, anche dopo il riavvio. La prossima sessione chiederà di nuovo il consenso.
FreshClam riuscito; scelto il database Paker
Aggiornamento non riuscito; database non cambiato. Riprova dopo 24 h.
Aggiornamento non confermato; database non cambiato. Riprova dopo 24 h.
Limitazione del fornitore; nessun tentativo per 24 h.
Tempo di aggiornamento scaduto; database non cambiato.
Registro di aggiornamento troppo lungo; database non cambiato.
Pausa tra gli aggiornamenti in corso; database non cambiato.
Archivio locale non valido o interrotto; non modificato né scelto.
Processo locale di aggiornamento non riuscito; database non cambiato.
Connessione FreshClam non riuscita; database non cambiato.
FreshClam non ha convalidato il database; database non cambiato.
FreshClam ha rifiutato la configurazione; database non cambiato.
Codice di uscita: {code}
Diagnostica locale: {detail}
Annullato; database non cambiato.
Aggiornamento disponibile solo su Windows.
Controllo processi
Controllo sperimentale dei processi Windows. Ogni cinque secondi circa legge i nomi dei processi e i percorsi accessibili. Non legge memoria, righe di comando o contenuto dei file. Non blocca e non chiude applicazioni. Tieni attivo il tuo antivirus.
Avvia controllo
Ferma e svuota
Controllo disattivato
Lettura del primo elenco…
Arresto…
Ultimo elenco · osservazione attiva (senza protezione all’accesso)
Avviare il controllo locale dei processi per questa sessione? Nomi, identificatori e percorsi accessibili appariranno in questa finestra. I dati e fino a 50 brevi segnalazioni restano in memoria, non vengono inviati né salvati e si cancellano all’arresto. Alcuni processi possono essere inaccessibili o durare troppo poco.
PID
Nome del programma
Segnali da verificare
Osservazione
Scegli un processo per vedere percorso e segnali.
Da verificare
Dati limitati
Nessun segnale
Osservato
Appena osservato
Percorso del programma non disponibile
I dati sono incompleti.
Un segnale non è un rilevamento. L’assenza di segnali non significa che sia sicuro.
Il nome corrisponde a un noto strumento di assistenza remota. Può essere legittimo; non concedere accesso remoto a chi chiama all’improvviso.
Il programma si trova in una cartella di file temporanei.
Il programma si trova nella cartella Download predefinita.
Il nome sembra di sistema, ma il programma è fuori dalle normali cartelle Windows; verifica per altra via.
Osservati: {observed} · Da verificare: {flagged} · Dati limitati: {limited}
Limite di elementi dell’elenco raggiunto
Tempo di lettura dei metadati scaduto
Impossibile leggere l’elenco dei processi. Controllo fermato; nessuna copertura.
Il controllo dei processi esiste solo su Windows.
Scansiona il file scelto
Scansionare solo il programma indicato sul disco con i motori locali scelti? I risultati precedenti saranno sostituiti. Paker controlla processo e percorso prima e dopo la lettura; la memoria non viene scansionata.
Scansione non disponibile: è in corso un’altra operazione o l’osservazione non è più attuale.
Nome o PID
Tutte le osservazioni
Solo da verificare
Nuove osservazioni
Dati limitati
Elenco attuale
Ultimi segnali (sessione)
Età
Segnali da verificare
{seconds} s fa
Visibili: {count}
L’elenco non è più attuale; attendi una nuova osservazione.
Il nome del programma contiene un’estensione di documento, immagine o archivio prima di .exe. Controlla il vero tipo di file.
Il programma si trova nella cartella Esecuzione automatica di Windows. È un indizio sulla posizione, non la prova di un avvio permanente.
Assistenza remota
Cartella temporanea
Download
Nome di sistema
.exe simile a un documento
Esecuzione automatica
Processo o percorso non più attuale; risultato incompleto.
Regole YARA incluse · segnali da verificare
Regole YARA incluse mancanti; controlla l’installazione.
Attiva le regole YARA incluse
Scegli solo un ClamAV installato in modo ufficiale. Il motore e FreshClam, facoltativo, funzionano con i tuoi permessi.
Scegli un clamscan affidabile
Scegli la cartella delle firme ClamAV
Impossibile collegare il motore:""",
"pt": """Verificar mensagem suspeita
Sinais claros de golpe: pare
Verifique esta mensagem
Nenhuma regra conhecida corresponde; não é garantia
Proteção IA contra links falsos
Só metadados do arquivo. Assinatura não verificada. Nada foi extraído nem executado. Mesmo sem alertas, não se sabe se é seguro.
A estrutura do APK é inválida, não é compatível ou não pôde ser examinada.
Gerenciador de senhas (versão de teste)
Recurso experimental, sem auditoria independente. Use só dados fictícios. Os arquivos são criptografados no computador; cópias antigas nunca são substituídas. A cópia de trabalho é apagada após 5 minutos sem uso; se houver uma janela do sistema aberta, o resultado dela é descartado e o cofre fecha em seguida. Alterações não salvas são perdidas.
Abrir cofre criptografado
Novo cofre
Salvar nova cópia criptografada
Bloquear e fechar
Nova entrada
Aplicar entrada
Remover entrada
Nome da entrada
Nome de usuário
Site (só texto)
Senha
Mostrar por 15 segundos
Gerar senha
Senha mestra (16–1024 caracteres). Use uma frase de teste única.
Repita a senha mestra
As senhas não coincidem.
Alterações não salvas serão perdidas. Continuar?
Remover a entrada escolhida desta cópia de trabalho? Os arquivos criptografados existentes não mudam.
Aplique ou limpe a entrada atual antes de salvar.
Entrada inválida ou limite de tamanho excedido. Nome e senha são obrigatórios.
A operação do cofre falhou. Verifique a senha, o tipo de arquivo e o local. Nenhum arquivo existente foi substituído.
Já existe um arquivo com esse nome. Escolha outro; as cópias antigas são mantidas.
Falta o módulo opcional de criptografia. Veja requirements-vault.txt. Sem criptografia nada é salvo.
Nova cópia criptografada salva. Guarde um backup de teste; não há como recuperar a senha.
Cofre fechado por inatividade. Alterações não salvas foram descartadas.
Bloqueio automático em {seconds} s
Entradas: {count} / 200
Descartar a entrada atual não aplicada?
Cofres criptografados
Monitoramento de pasta
Proteção extra experimental. Verifica arquivos diretamente em uma pasta escolhida por você, enquanto esta janela estiver aberta. Não bloqueia programas, não põe nada em quarentena e não apaga nada. Mantenha seu antivírus ativado.
Nenhuma pasta escolhida.
Sem ClamAV: resumos e sinais dos arquivos
Escolher pasta
Iniciar monitoramento
Parar monitoramento
Monitorar e ler os arquivos existentes, novos e alterados diretamente nesta pasta? Subpastas, links e itens offline são ignorados. Limite: 1000 itens, 64 MiB por arquivo. Sem envio nem remoção automática. Você pode parar quando quiser.
Iniciando; cobertura ainda não confirmada
Monitoramento ativo: verificações periódicas, sem bloqueio antes da execução
Monitoramento parado
Parando; aguardando a operação terminar
Última observação: {files} arquivos · {pending} na fila · {waiting} ainda instáveis · {omitted} ignorados · {retrying} para tentar depois
Resultados: {total} · Alertas/teste: {alerts} · Desconhecidos/incompletos/ignorados: {incomplete}
O monitoramento não está ativo; os resultados anteriores não são mais atuais.
Últimos 250 resultados desta sessão; contagens anteriores ficam até reiniciar. Um resultado se refere a uma observação passada, não à segurança atual do arquivo.
Monitoramento parado: escolha uma pasta, não o disco inteiro.
Monitoramento parado: só discos locais fixos do Windows são aceitos.
Monitoramento parado: pasta ausente, inacessível ou não compatível.
Monitoramento parado: a pasta sumiu ou foi trocada.
Monitoramento parado: mais de 1000 itens. Escolha uma pasta menor.
Monitoramento parado: erro inesperado. Cobertura não confirmada.
Cópia criptografada do incidente
Salvar cópia criptografada
Recuperar cópia
Verificar cópia
Autenticidade do contêiner e SHA-256 do conteúdo verificados. Nenhum arquivo sem criptografia foi gravado. Isso não é um veredito de segurança.
Criar uma cópia criptografada do resultado escolhido após conferir de novo o SHA-256? Recurso experimental, só para arquivos de teste inofensivos. O original fica no lugar e ainda pode ser perigoso. Ele não vai para a quarentena nem é bloqueado. Máximo de 16 MiB. Sem envio nem remoção automática.
Cópia criptografada do incidente
Dados recuperados (extensão especial)
Digite para esta cópia uma senha única de pelo menos 16 caracteres. Guarde-a bem; não há como recuperá-la.
Repita a senha.
As senhas não coincidem. Nenhuma cópia foi criada.
Digite a senha desta cópia.
ATENÇÃO: a recuperação cria um arquivo sem criptografia, que pode ser perigoso mesmo com extensão especial. Recupere só dados de teste inofensivos, em um local isolado. Não execute o arquivo, não use extensão executável e não o abra em outro aplicativo. O original e a cópia criptografada não serão apagados.
Cópia criptografada salva. O original NÃO foi movido nem ficou seguro. Mantenha seu antivírus ativado.
Conteúdo recuperado em um novo arquivo .paker-recovered. NÃO execute nem abra esse arquivo. A cópia criptografada não muda.
Escolha uma detecção, um resultado suspeito ou de teste com SHA-256 conhecido e até 16 MiB.
O arquivo ou contêiner é grande demais.
O conteúdo ou os metadados mudaram desde a verificação. Verifique de novo antes de salvar.
Não é possível ler este arquivo com segurança. Nenhuma cópia foi criada.
Caminho ou tipo de arquivo não compatível.
Escolha a extensão de arquivo indicada.
O arquivo de destino já existe. Escolha outro nome. Nada foi substituído.
Não foi possível criar o arquivo sem substituir outro. Verifique o espaço livre e o sistema de arquivos. Uma gravação interrompida pode deixar um arquivo temporário.
A pasta de destino ou o arquivo temporário mudou. Operação interrompida.
Falta o módulo de criptografia. Instale os pacotes opcionais testados. Sem criptografia nada é salvo.
A senha deve ter de 16 a 1024 caracteres. Sem criptografia nada é salvo.
Contêiner criptografado inválido ou não compatível.
Senha errada, ou contêiner danificado ou alterado. Nada foi recuperado.
Erro inesperado. Não há garantia de que a operação terminou.
Carregar regras YARA
Desconectar YARA
YARA configurado: {digest}…
YARA não configurado
Compilar no computador este arquivo de regras em que você confia? Recurso experimental. Regras ASCII de até 128 KiB, sem include e import. São verificados arquivos de até 16 MiB; uma correspondência precisa ser analisada e não confirma malware.
Regras compiladas. Valem para as próximas verificações manuais e para o monitoramento de pasta. O resumo identifica o conteúdo exato das regras, não a autenticidade.
As regras já configuradas, se houver, não mudam.
Não foi possível compilar as regras. Nenhum mecanismo novo configurado.
Falta o mecanismo YARA. Instale o pacote opcional, na versão indicada, no ambiente Python do programa.
A versão do YARA é diferente do pacote opcional compatível.
A compilação das regras gerou erro ou aviso.
Arquivo de regras não compatível: só texto ASCII .yar/.yara, sem import/include.
O arquivo de regras está vazio ou passa de 128 KiB.
O arquivo de regras está inacessível, é um link, não é compatível ou mudou.
A compilação das regras passou do tempo limite.
Correspondências de regras locais, limitadas a 12
Nenhuma regra escolhida corresponde; não é um veredito de segurança
Limite de tamanho do YARA excedido (16 MiB)
Mecanismo indisponível
Versão do mecanismo não compatível
Falha ao compilar as regras
O processo de verificação passou do tempo limite
A verificação YARA passou do tempo limite
Falha no processo de verificação
Resposta inválida do processo de verificação
Falha na verificação YARA
Não foi possível definir os limites de recursos
Dados de verificação inválidos
Base de ameaças assinada
Importar base assinada
Base assinada não configurada
Base assinada inválida ou inacessível; verificações incompletas
Base assinada: v{sequence} · {count} resumos · válida até {expiry} · chave {pin}…
Base assinada v{sequence} não válida agora ({expiry}); verificações incompletas
A primeira importação define a confiança local. Use só uma chave pública cuja impressão SHA-256 você conferiu por outro meio com um emissor confiável. Não confie em uma impressão que veio apenas com a base. Nenhum emissor oficial Paker está configurado. Continuar?
Escolher chave pública Ed25519 bruta (32 bytes)
Digite a impressão SHA-256 da chave pública, conferida por outro meio (64 dígitos hexadecimais).
Digite o menor número de versão aceito, conferido por outro meio.
Escolher manifesto assinado (JSON)
Escolher assinatura separada de 64 bytes
Escolher dados SHA-256 assinados (TSV)
Verificar e salvar no computador esta base assinada? As próximas atualizações exigem a mesma chave fixada e um número de versão maior. Sem conexão de rede nem remoção automática de arquivos.
A base não foi importada. Verifique os arquivos, a chave fixada, o estado local e as permissões. Não apague o armazenamento para contornar a proteção contra versões antigas.
Recusado: o número de versão não é maior ou está fora da faixa aceita.
Recusado: a chave não corresponde à impressão conferida por outro meio.
Recusado: a base expirou, ainda não é válida ou tem período de validade incorreto.
Recusado: assinatura inválida.
Recusado: dados de indicadores malformados, vazios, repetidos ou grandes demais.
Resumo assinado corresponde; precisa de análise, malware não confirmado
Nenhum resumo assinado corresponde; não é um veredito de segurança
Base assinada inválida ou inacessível
Base assinada expirada ou ainda não válida
Atualizar base assinada
Cancelar download
Primeiro importe uma base verificada no computador e fixe a chave do emissor, conferida por outro meio.
Digite o endereço HTTPS público do seu emissor confiável, terminado em /. Sem credenciais, parâmetros, redirecionamentos ou porta especial. Nenhum fornecedor vem definido.
Endereço HTTPS não compatível.
Baixar desta fonte só manifest.json, manifest.sig e, se preciso, indicators.tsv? Nenhum resumo de arquivo nem dado privado é enviado. A chave fixada, a versão e a assinatura serão verificadas.
Nova base assinada verificada e salva.
O manifesto assinado corresponde à versão local; nada foi substituído.
A atualização falhou ou foi cancelada. Nenhum dado não verificado foi ativado. O estado da base local aparece abaixo.
Ativar nesta sessão o download da lista pública de alertas do CERT Polska? A lista completa é baixada por HTTPS agora e a cada cinco minutos enquanto o programa estiver aberto. A fonte vê seu IP e os dados da solicitação; links verificados, mensagens, resumos e arquivos não são enviados. Os dados ficam na memória. Sem vínculo com o CERT Polska nem recomendação dele.
Falha ao atualizar
Arquivos CVD e CLD em conflito
A data da base está no futuro
Pasta de assinaturas não indicada
Cabeçalho da base ausente ou inválido
A base mudou durante a verificação
O Paker lê só os cabeçalhos locais. Esta verificação não prova a autenticidade deles. Mantenha as bases confiáveis atualizadas com o FreshClam oficial. Nenhuma detecção com dados antigos, ausentes, inválidos ou alterados indica verificação incompleta, não segurança.
Limite de busca atingido; os demais itens (inclusive pastas vazias) não foram examinados
A pasta mudou durante a busca; verificação incompleta
Item offline ou na nuvem ignorado
Falha em uma análise opcional
Resposta inválida de uma análise opcional
Limite de profundidade de pastas atingido
Usar a pasta de assinaturas própria do Paker? Sim: criar ou abrir o armazenamento local do Paker (ainda sem rede). Não: escolher sua base confiável existente. Cancelar: não mudar nada.
Executar o FreshClam oficial da instalação do ClamAV escolhida? Ele vai baixar e testar as assinaturas públicas em uma pasta separada do Paker para este usuário. O fornecedor recebe o IP e os dados da conexão, não seus arquivos nem mensagens. Se der certo e a data for recente, o Paker escolherá essa pasta. Sua base existente não é alterada. Mantenha seu antivírus ativado.
Só nesta sessão: verificação com o Paker aberto e ocioso, no máximo a cada seis horas. Após falha ou interrupção de rede, as tentativas param por 24 horas, mesmo após reiniciar. A próxima sessão pedirá nova autorização.
FreshClam concluído; base do Paker escolhida
Falha na atualização; base não trocada. Nova tentativa após 24 h.
Atualização não confirmada; base não trocada. Nova tentativa após 24 h.
Restrição do fornecedor; sem tentativas por 24 h.
Tempo de atualização esgotado; base não trocada.
Registro da atualização longo demais; base não trocada.
Pausa entre atualizações em andamento; base não trocada.
Armazenamento local inválido ou interrompido; não alterado nem escolhido.
Falha no processo local de atualização; base não trocada.
Falha na conexão do FreshClam; base não trocada.
O FreshClam não validou a base; base não trocada.
O FreshClam recusou a configuração; base não trocada.
Código de saída: {code}
Diagnóstico local: {detail}
Cancelado; base não trocada.
Atualização disponível só no Windows.
Análise de processos
Análise experimental dos processos do Windows. A cada cinco segundos, mais ou menos, lê os nomes dos processos e os caminhos acessíveis. Não lê memória, linhas de comando nem conteúdo de arquivos. Não bloqueia nem encerra aplicativos. Mantenha seu antivírus ativado.
Iniciar análise
Parar e limpar
Análise desativada
Obtendo a primeira lista…
Parando…
Última lista · observação ativa (sem proteção de acesso)
Iniciar a análise local de processos nesta sessão? Nomes, identificadores e caminhos acessíveis aparecerão nesta janela. Os dados e até 50 alertas curtos ficam na memória, não são enviados nem salvos e são apagados ao parar. Alguns processos podem ser inacessíveis ou durar pouco demais.
PID
Nome do programa
Sinais a verificar
Observação
Escolha um processo para ver o caminho e os sinais.
Vale verificar
Dados limitados
Sem sinais
Observado
Observado agora
Caminho do programa indisponível
Os dados estão incompletos.
Um sinal não é uma detecção. A falta de sinais não significa que seja seguro.
O nome corresponde a uma ferramenta de suporte remoto conhecida. Pode ser legítima; não dê acesso remoto a quem ligar sem você esperar.
O programa está em uma pasta de arquivos temporários.
O programa está na pasta Downloads padrão.
O nome parece de processo do sistema, mas está fora das pastas usuais do Windows; confira por outro meio.
Observados: {observed} · A verificar: {flagged} · Dados limitados: {limited}
Limite de itens da lista atingido
Tempo de leitura dos metadados esgotado
Não foi possível ler a lista de processos. Análise parada; sem cobertura.
A análise de processos só existe no Windows.
Verificar o arquivo escolhido
Verificar só o programa indicado no disco com os mecanismos locais escolhidos? Os resultados anteriores serão substituídos. O Paker confere o processo e o caminho antes e depois da leitura; a memória não é verificada.
Verificação indisponível: há outra operação em andamento ou a observação não é mais atual.
Nome ou PID
Todas as observações
Só a verificar
Novas observações
Dados limitados
Lista atual
Últimos sinais (sessão)
Idade
Sinais a verificar
há {seconds} s
Visíveis: {count}
A lista não é mais atual; aguarde uma nova observação.
O nome do programa tem extensão de documento, imagem ou arquivo compactado antes de .exe. Verifique o tipo real.
O programa está na pasta Inicializar do Windows. É uma pista sobre o local, não prova de que ele sempre inicia.
Suporte remoto
Pasta temporária
Downloads
Nome de sistema
.exe parecido com documento
Pasta Inicializar
Processo ou caminho não é mais atual; resultado incompleto.
Regras YARA incluídas · sinais a verificar
Faltam as regras YARA incluídas; verifique a instalação.
Ativar regras YARA incluídas
Escolha só um ClamAV instalado oficialmente. O mecanismo e o FreshClam, opcional, rodam com as suas permissões.
Escolher um clamscan confiável
Escolher a pasta de assinaturas do ClamAV
Não é possível conectar o mecanismo:""",
"nl": """Verdacht bericht controleren
Duidelijke tekenen van oplichting: stop even
Controleer dit bericht
Geen bekende regel komt overeen; dit is geen garantie
AI-bescherming tegen valse links
Alleen metagegevens van het archief. Handtekening niet gecontroleerd. Er is niets uitgepakt of gestart. Ook zonder signalen is niet bekend of het veilig is.
De APK-structuur is ongeldig, wordt niet ondersteund of kon niet worden bekeken.
Wachtwoordbeheer (testversie)
Experimenteel, niet onafhankelijk gecontroleerd. Gebruik alleen verzonnen gegevens. Bestanden worden lokaal versleuteld; oude kopieën worden nooit overschreven. De werkkopie wordt na 5 minuten zonder activiteit gewist; staat er een systeemvenster open, dan vervalt het resultaat en sluit de kluis daarna. Niet-opgeslagen wijzigingen gaan verloren.
Versleutelde kluis openen
Nieuwe kluis
Nieuwe versleutelde kopie opslaan
Vergrendelen en sluiten
Nieuw item
Item toepassen
Item verwijderen
Naam van het item
Gebruikersnaam
Website (alleen tekst)
Wachtwoord
15 seconden tonen
Wachtwoord maken
Hoofdwachtwoord (16–1024 tekens). Gebruik een unieke testzin.
Hoofdwachtwoord herhalen
De wachtwoorden zijn niet gelijk.
Niet-opgeslagen wijzigingen gaan verloren. Doorgaan?
Het gekozen item uit deze werkkopie verwijderen? Bestaande versleutelde bestanden veranderen niet.
Pas het huidige item toe of maak het leeg voordat je opslaat.
Ongeldig item of te groot. Naam en wachtwoord zijn verplicht.
De kluisbewerking is mislukt. Controleer wachtwoord, bestandstype en locatie. Er is geen bestaand bestand overschreven.
Er bestaat al een bestand met deze naam. Kies een andere naam; oude kopieën blijven bewaard.
De optionele versleutelingsmodule ontbreekt. Zie requirements-vault.txt. Zonder versleuteling wordt niets opgeslagen.
Nieuwe versleutelde kopie opgeslagen. Bewaar een testback-up; het wachtwoord is niet te herstellen.
Kluis gesloten wegens inactiviteit. Niet-opgeslagen wijzigingen zijn vervallen.
Automatisch vergrendelen over {seconds} s
Items: {count} / 200
Het huidige, niet toegepaste item weggooien?
Versleutelde kluizen
Mapbewaking
Experimentele extra bescherming. Controleert bestanden direct in één door jou gekozen map, zolang dit venster open is. Blokkeert geen programma’s, zet niets in quarantaine en verwijdert niets. Laat je virusscanner aan.
Geen map gekozen.
Zonder ClamAV: hashes en bestandskenmerken
Map kiezen
Bewaking starten
Bewaking stoppen
Bestaande, nieuwe en gewijzigde bestanden direct in deze map bewaken en lezen? Submappen, koppelingen en offline objecten worden overgeslagen. Limiet: 1000 items, 64 MiB per bestand. Geen uploads en geen automatische verwijdering. Je kunt altijd stoppen.
Bezig met starten; dekking nog niet bevestigd
Bewaking actief: periodieke controle, geen blokkering vooraf
Bewaking gestopt
Bezig met stoppen; wacht op de lopende bewerking
Laatste waarneming: {files} bestanden · {pending} in de wachtrij · {waiting} nog niet stabiel · {omitted} overgeslagen · {retrying} later opnieuw
Scanresultaten: {total} · Waarschuwingen/test: {alerts} · Onbekend/onvolledig/overgeslagen: {incomplete}
De bewaking is niet actief; eerdere resultaten zijn niet meer actueel.
Laatste 250 resultaten van deze sessie; eerdere tellers blijven tot een herstart. Een resultaat gaat over een eerdere waarneming, niet over de huidige veiligheid van het bestand.
Bewaking gestopt: kies een map, niet de hele schijf.
Bewaking gestopt: alleen vaste lokale Windows-schijven worden ondersteund.
Bewaking gestopt: map ontbreekt, is niet toegankelijk of wordt niet ondersteund.
Bewaking gestopt: de map is verdwenen of vervangen.
Bewaking gestopt: meer dan 1000 items. Kies een kleinere map.
Bewaking gestopt: onverwachte fout. Dekking niet bevestigd.
Versleutelde incidentkopie
Versleutelde kopie opslaan
Kopie herstellen
Kopie controleren
Echtheid van de container en SHA-256 van de inhoud kloppen. Er is geen onversleuteld bestand geschreven. Dit zegt niets over de veiligheid.
Een versleutelde kopie van het gekozen resultaat maken na een nieuwe SHA-256-controle? Experimenteel, alleen voor onschuldige testbestanden. Het origineel blijft staan en kan nog steeds gevaarlijk zijn. Het gaat niet in quarantaine en wordt niet geblokkeerd. Maximaal 16 MiB. Geen uploads en geen automatische verwijdering.
Versleutelde incidentkopie
Herstelde gegevens (aparte extensie)
Voer voor deze kopie een uniek wachtwoord van minstens 16 tekens in. Bewaar het goed; het is niet te herstellen.
Herhaal het wachtwoord.
De wachtwoorden zijn niet gelijk. Er is geen kopie gemaakt.
Voer het wachtwoord van deze kopie in.
LET OP: bij herstellen ontstaat een onversleuteld bestand, dat ook met een aparte extensie gevaarlijk kan zijn. Herstel alleen onschuldige testgegevens op een geïsoleerde plek. Start het bestand niet, geef het geen uitvoerbare extensie en open het niet in een ander programma. Het origineel en de versleutelde kopie worden niet verwijderd.
Versleutelde kopie opgeslagen. Het origineel is NIET verplaatst of onschadelijk gemaakt. Laat je virusscanner aan.
Inhoud hersteld in een nieuw .paker-recovered-bestand. Start of open dat bestand NIET. De versleutelde kopie verandert niet.
Kies een detectie, een verdacht resultaat of een testresultaat met bekende SHA-256 en hoogstens 16 MiB.
Het bestand of de container is te groot.
Inhoud of metagegevens zijn sinds de scan gewijzigd. Scan opnieuw voordat je opslaat.
Dit bestand kan niet veilig worden gelezen. Er is geen kopie gemaakt.
Pad of bestandstype wordt niet ondersteund.
Kies de aangegeven bestandsextensie.
Het doelbestand bestaat al. Kies een andere naam. Er is niets overschreven.
Het bestand kon niet worden gemaakt zonder te overschrijven. Controleer vrije ruimte en bestandssysteem. Een onderbroken schrijfactie kan een tijdelijk bestand achterlaten.
De doelmap of het tijdelijke bestand is gewijzigd. Bewerking gestopt.
De versleutelingsmodule ontbreekt. Installeer de geteste optionele pakketten. Zonder versleuteling wordt niets opgeslagen.
Het wachtwoord moet 16 tot 1024 tekens hebben. Zonder versleuteling wordt niets opgeslagen.
Versleutelde container ongeldig of niet ondersteund.
Verkeerd wachtwoord, of een beschadigde of gewijzigde container. Er is niets hersteld.
Onverwachte fout. Het is niet zeker dat de bewerking is voltooid.
YARA-regels laden
YARA ontkoppelen
YARA ingesteld: {digest}…
YARA niet ingesteld
Dit regelbestand, dat je zelf vertrouwt, lokaal compileren? Experimenteel. ASCII-regels tot 128 KiB, zonder include en import. Bestanden tot 16 MiB worden gecontroleerd; een treffer moet je nakijken en bevestigt geen malware.
Regels gecompileerd. Ze gelden voor volgende handmatige scans en de mapbewaking. De hash hoort bij de exacte inhoud, niet bij de echtheid van de regels.
Eerder ingestelde regels, als die er waren, veranderen niet.
De regels konden niet worden gecompileerd. Er is geen nieuwe engine ingesteld.
De YARA-engine ontbreekt. Installeer het optionele pakket in de aangegeven versie in de Python-omgeving van het programma.
De YARA-versie wijkt af van het ondersteunde optionele pakket.
Het compileren van de regels gaf een fout of waarschuwing.
Regelbestand niet ondersteund: alleen ASCII-tekst .yar/.yara, zonder import/include.
Het regelbestand is leeg of groter dan 128 KiB.
Het regelbestand is ontoegankelijk, gekoppeld, niet ondersteund of gewijzigd.
Het compileren van de regels duurde te lang.
Treffers van lokale regels, beperkt tot 12
Geen gekozen regel komt overeen; dit zegt niets over de veiligheid
YARA-limiet voor grootte overschreden (16 MiB)
Engine niet beschikbaar
Engineversie niet ondersteund
Compileren van de regels mislukt
Het scanproces duurde te lang
De YARA-scan duurde te lang
Het scanproces is mislukt
Ongeldig antwoord van het scanproces
YARA-scan mislukt
Limieten voor systeembronnen niet ingesteld
Ongeldige scangegevens
Ondertekende dreigingendatabase
Ondertekende database importeren
Ondertekende database niet ingesteld
Ondertekende database ongeldig of ontoegankelijk; scans onvolledig
Ondertekende database: v{sequence} · {count} hashes · geldig tot {expiry} · sleutel {pin}…
Ondertekende database v{sequence} nu niet geldig ({expiry}); scans onvolledig
De eerste import legt het lokale vertrouwen vast. Gebruik alleen een openbare sleutel waarvan je de SHA-256-vingerafdruk apart hebt gecontroleerd bij een betrouwbare uitgever. Vertrouw geen vingerafdruk die alleen bij de database zat. Er is geen officiële Paker-uitgever ingesteld. Doorgaan?
Openbare Ed25519-sleutel kiezen (32 bytes, ruw)
Voer de apart gecontroleerde SHA-256-vingerafdruk van de openbare sleutel in (64 hexadecimale cijfers).
Voer het apart gecontroleerde laagste toegestane versienummer in.
Ondertekend manifest kiezen (JSON)
Losse handtekening van 64 bytes kiezen
Ondertekende SHA-256-gegevens kiezen (TSV)
Deze ondertekende database controleren en lokaal opslaan? Latere updates vereisen dezelfde vastgelegde sleutel en een hoger versienummer. Geen netwerkverbinding en geen automatische verwijdering van bestanden.
De database is niet geïmporteerd. Controleer bestanden, vastgelegde sleutel, lokale toestand en rechten. Verwijder de opslag niet om de bescherming tegen oude versies te omzeilen.
Geweigerd: het versienummer is niet hoger of valt buiten het toegestane bereik.
Geweigerd: de sleutel past niet bij de apart gecontroleerde vingerafdruk.
Geweigerd: de database is verlopen, nog niet geldig of heeft een onjuiste geldigheidsduur.
Geweigerd: ongeldige handtekening.
Geweigerd: indicatorgegevens zijn misvormd, leeg, dubbel of te groot.
Ondertekende hash komt overeen; nakijken, malware niet bevestigd
Geen overeenkomende ondertekende hash; dit zegt niets over de veiligheid
Ondertekende database ongeldig of ontoegankelijk
Ondertekende database verlopen of nog niet geldig
Ondertekende database bijwerken
Download annuleren
Importeer eerst een lokaal gecontroleerde database en leg de apart gecontroleerde sleutel van de uitgever vast.
Voer het openbare HTTPS-basisadres van je betrouwbare uitgever in, eindigend op /. Zonder inloggegevens, parameters, omleidingen of afwijkende poort. Er is geen aanbieder vooraf ingesteld.
Dit HTTPS-adres wordt niet ondersteund.
Alleen manifest.json, manifest.sig en zo nodig indicators.tsv van deze bron downloaden? Er worden geen bestandshashes of privégegevens verstuurd. Vastgelegde sleutel, versie en handtekening worden gecontroleerd.
Nieuwe ondertekende database gecontroleerd en opgeslagen.
Het ondertekende manifest is gelijk aan de lokale versie; er is niets vervangen.
De update is mislukt of geannuleerd. Er zijn geen ongecontroleerde gegevens geactiveerd. Hieronder staat de toestand van de lokale database.
Het downloaden van de openbare waarschuwingslijst van CERT Polska voor deze sessie inschakelen? De hele lijst wordt nu en daarna elke vijf minuten via HTTPS opgehaald, zolang het programma open is. De bron ziet je IP-adres en gegevens over het verzoek; gecontroleerde links, berichten, hashes en bestanden worden niet verstuurd. De gegevens blijven in het geheugen. Geen band met CERT Polska en geen aanbeveling van hen.
Vernieuwen mislukt
CVD- en CLD-bestanden spreken elkaar tegen
De datum van de database ligt in de toekomst
Geen map met handtekeningen opgegeven
Kop van de database ontbreekt of is ongeldig
Database gewijzigd tijdens de scan
Paker leest alleen lokale kopgegevens. Deze controle bewijst hun echtheid niet. Houd betrouwbare databases actueel met de officiële FreshClam. Geen treffer bij oude, ontbrekende, ongeldige of gewijzigde gegevens betekent een onvolledige scan, niet dat iets veilig is.
Zoeklimiet bereikt; overige items (ook lege mappen) niet bekeken
Map gewijzigd tijdens het doorzoeken; scan onvolledig
Offline of cloudbestand overgeslagen
Aanvullende analyse mislukt
Ongeldig antwoord van aanvullende analyse
Limiet voor mapdiepte bereikt
De eigen handtekeningenmap van Paker gebruiken? Ja: lokale Paker-opslag maken of openen (nog geen netwerk). Nee: je bestaande betrouwbare database kiezen. Annuleren: niets wijzigen.
De officiële FreshClam uit de gekozen ClamAV-installatie starten? Die downloadt en test openbare handtekeningen in een aparte Paker-map voor deze gebruiker. De aanbieder krijgt je IP-adres en verbindingsgegevens, niet je bestanden of berichten. Lukt het en is de datum recent, dan kiest Paker die map. Je bestaande database wordt niet gewijzigd. Laat je virusscanner aan.
Alleen voor deze sessie: controle zolang Paker open en inactief is, hoogstens elke zes uur. Na een netwerkfout of onderbreking stoppen de pogingen 24 uur, ook na een herstart. De volgende sessie vraagt opnieuw toestemming.
FreshClam geslaagd; Paker-database gekozen
Update mislukt; niet omgeschakeld. Opnieuw na 24 uur.
Update niet bevestigd; niet omgeschakeld. Opnieuw na 24 uur.
Beperking van de aanbieder; 24 uur geen nieuwe poging.
Tijdslimiet van de update bereikt; niet omgeschakeld.
Updatelogboek te lang; niet omgeschakeld.
Wachttijd tussen updates loopt nog; niet omgeschakeld.
Lokale opslag ongeldig of onderbroken; niet gewijzigd of gekozen.
Lokaal updateproces mislukt; niet omgeschakeld.
Verbinding van FreshClam mislukt; niet omgeschakeld.
FreshClam keurde de database niet goed; niet omgeschakeld.
FreshClam weigerde de configuratie; niet omgeschakeld.
Afsluitcode: {code}
Lokale diagnose: {detail}
Geannuleerd; niet omgeschakeld.
Bijwerken kan alleen in Windows.
Processen bekijken
Experimentele controle van Windows-processen. Ongeveer elke vijf seconden worden procesnamen en toegankelijke programmapaden gelezen. Geheugen, opdrachtregels en bestandsinhoud worden niet gelezen. Programma’s worden niet geblokkeerd of gestopt. Laat je virusscanner aan.
Controle starten
Stoppen en wissen
Controle uit
Eerste lijst wordt opgehaald…
Bezig met stoppen…
Laatste lijst · waarneming actief (geen toegangsbeveiliging)
Lokale procescontrole voor deze sessie starten? Namen, nummers en toegankelijke programmapaden verschijnen in dit venster. De gegevens en hoogstens 50 korte signalen blijven in het geheugen, worden niet verstuurd of opgeslagen en worden bij stoppen gewist. Sommige processen zijn ontoegankelijk of te kort actief.
PID
Programmanaam
Signalen
Waarneming
Kies een proces om het pad en de signalen te zien.
Even nakijken
Beperkte gegevens
Geen signaal
Waargenomen
Nieuw waargenomen
Programmapad niet beschikbaar
De gegevens zijn onvolledig.
Een signaal is geen detectie. Geen signalen betekent niet dat iets veilig is.
De naam past bij een bekend programma voor hulp op afstand. Dat kan legitiem zijn; geef onverwachte bellers geen toegang op afstand.
Het programma staat in een map voor tijdelijke bestanden.
Het programma staat in de standaardmap Downloads.
De naam lijkt op een systeemproces, maar het programma staat buiten de gewone Windows-mappen; controleer dit apart.
Waargenomen: {observed} · Na te kijken: {flagged} · Beperkte gegevens: {limited}
Limiet van de lijst bereikt
Tijdslimiet voor metagegevens bereikt
De proceslijst kon niet worden gelezen. Controle gestopt; geen dekking.
Processen bekijken kan alleen in Windows.
Gekozen bestand scannen
Alleen het aangegeven programmabestand op de schijf scannen met de gekozen lokale engines? Dit vervangt de vorige resultaten. Paker controleert proces en pad voor en na het lezen; het geheugen wordt niet gescand.
Scannen kan niet: er loopt een andere bewerking of de waarneming is niet meer actueel.
Naam of PID
Alle waarnemingen
Alleen met signalen
Nieuwe waarnemingen
Beperkte gegevens
Huidige lijst
Laatste signalen (sessie)
Leeftijd
Signalen
{seconds} s geleden
Zichtbaar: {count}
De lijst is niet meer actueel; wacht op een nieuwe waarneming.
De programmanaam heeft vóór .exe een document-, afbeeldings- of archiefextensie. Controleer het echte bestandstype.
Het programma staat in de map Opstarten van Windows. Dat is een aanwijzing over de plek, geen bewijs dat het altijd start.
Hulp op afstand
Tijdelijke map
Downloads
Naam als systeemproces
.exe als document
Map Opstarten
Proces of pad niet meer actueel; resultaat onvolledig.
Meegeleverde YARA-regels · signalen om na te kijken
Meegeleverde YARA-regels ontbreken; controleer de installatie.
Meegeleverde YARA-regels inschakelen
Kies alleen een officieel geïnstalleerde ClamAV. De engine en de optionele FreshClam werken met jouw rechten.
Vertrouwde clamscan kiezen
Map met ClamAV-handtekeningen kiezen
De engine kan niet worden gekoppeld:""",
"cs": """Zkontrolovat podezřelou zprávu
Zřetelné známky podvodu: zastavte se
Ověřte tuto zprávu
Neodpovídá žádné známé pravidlo; není to záruka
Ochrana AI před falešnými odkazy
Pouze metadata archivu. Podpis neověřen. Nic nebylo rozbaleno ani spuštěno. Ani bez upozornění není jisté, že je soubor bezpečný.
Struktura APK je neplatná, nepodporovaná nebo ji nešlo prověřit.
Správce hesel (testovací verze)
Experimentální funkce bez nezávislého auditu. Používejte jen smyšlené údaje. Soubory se šifrují místně, staré kopie se nikdy nepřepisují. Pracovní kopie se po 5 minutách nečinnosti vymaže; je-li otevřené systémové okno, jeho výsledek se zahodí a trezor se pak zavře. Neuložené změny se ztratí.
Otevřít šifrovaný trezor
Nový trezor
Uložit novou šifrovanou kopii
Zamknout a zavřít
Nová položka
Potvrdit položku
Odebrat položku
Název položky
Uživatelské jméno
Web (jen text)
Heslo
Zobrazit na 15 sekund
Vytvořit heslo
Hlavní heslo (16–1024 znaků). Použijte jedinečné testovací heslo.
Zopakujte hlavní heslo
Hesla se neshodují.
Neuložené změny se ztratí. Pokračovat?
Odebrat vybranou položku z této pracovní kopie? Existující šifrované soubory se nezmění.
Před uložením aktuální položku potvrďte nebo vymažte.
Neplatná položka nebo překročený limit velikosti. Název a heslo jsou povinné.
Operace s trezorem selhala. Zkontrolujte heslo, typ souboru a umístění. Žádný existující soubor nebyl přepsán.
Soubor s tímto názvem už existuje. Zvolte jiný název; staré kopie zůstanou.
Chybí volitelná šifrovací knihovna. Viz requirements-vault.txt. Bez šifrování se nic neuloží.
Nová šifrovaná kopie uložena. Uschovejte si testovací zálohu; heslo nelze obnovit.
Trezor byl pro nečinnost zavřen. Neuložené změny byly zahozeny.
Automatické zamčení za {seconds} s
Položky: {count} / 200
Zahodit aktuální nepotvrzenou položku?
Šifrované trezory
Sledování složky
Experimentální doplňková ochrana. Kontroluje soubory přímo v jedné vámi zvolené složce, dokud je toto okno otevřené. Neblokuje spouštění, nic nedává do karantény ani nemaže. Nechte svůj antivirus zapnutý.
Není vybrána žádná složka.
Bez ClamAV: otisky a znaky souborů
Vybrat složku
Spustit sledování
Zastavit sledování
Sledovat a číst existující, nové a změněné soubory přímo v této složce? Podsložky, odkazy a offline objekty se vynechávají. Limit: 1000 položek, 64 MiB na soubor. Nic se neodesílá ani automaticky nemaže. Kdykoli můžete skončit.
Spouštění; pokrytí zatím nepotvrzeno
Sledování běží: pravidelné kontroly, ne blokování před spuštěním
Sledování zastaveno
Zastavování; čeká se na probíhající operaci
Poslední pozorování: {files} souborů · {pending} ve frontě · {waiting} se ještě mění · {omitted} vynecháno · {retrying} zkusit později
Výsledky: {total} · Varování/test: {alerts} · Neznámé/neúplné/vynechané: {incomplete}
Sledování neběží; dřívější výsledky už nejsou aktuální.
Posledních 250 výsledků této relace; starší počty zůstanou do restartu. Výsledek se týká dřívějšího pozorování, ne současné bezpečnosti souboru.
Sledování zastaveno: vyberte složku, ne celý disk.
Sledování zastaveno: podporovány jsou jen pevné místní disky Windows.
Sledování zastaveno: složka chybí, je nepřístupná nebo nepodporovaná.
Sledování zastaveno: složka zmizela nebo byla vyměněna.
Sledování zastaveno: více než 1000 položek. Vyberte menší složku.
Sledování zastaveno: neočekávaná chyba. Pokrytí nepotvrzeno.
Šifrovaná kopie incidentu
Uložit šifrovanou kopii
Obnovit kopii
Ověřit kopii
Pravost kontejneru a SHA-256 obsahu souhlasí. Nebyl zapsán žádný nešifrovaný soubor. Není to verdikt o bezpečnosti.
Vytvořit šifrovanou kopii vybraného výsledku po nové kontrole SHA-256? Experimentální funkce, jen pro neškodné testovací soubory. Originál zůstane na místě a může být stále nebezpečný. Nejde o karanténu ani blokování. Nejvýše 16 MiB. Nic se neodesílá ani automaticky nemaže.
Šifrovaná kopie incidentu
Obnovená data (zvláštní přípona)
Zadejte pro tuto kopii jedinečné heslo, nejméně 16 znaků. Dobře ho uschovejte; nelze ho obnovit.
Zopakujte heslo.
Hesla se neshodují. Kopie nebyla vytvořena.
Zadejte heslo této kopie.
POZOR: obnovením vznikne nešifrovaný soubor, který může být nebezpečný i se zvláštní příponou. Obnovujte jen neškodná testovací data na izolovaném místě. Nespouštějte ho, nedávejte mu spustitelnou příponu a neotevírejte ho v jiné aplikaci. Originál ani šifrovaná kopie se nesmažou.
Šifrovaná kopie uložena. Originál NEBYL přesunut ani zneškodněn. Nechte svůj antivirus zapnutý.
Obsah byl obnoven do nového souboru .paker-recovered. Tento soubor NESPOUŠTĚJTE ani neotevírejte. Šifrovaná kopie se nezměnila.
Vyberte nález, podezřelý nebo testovací výsledek se známým SHA-256 a velikostí do 16 MiB.
Soubor nebo kontejner je příliš velký.
Obsah nebo metadata souboru se od kontroly změnily. Před uložením ho zkontrolujte znovu.
Soubor nelze bezpečně přečíst. Kopie nebyla vytvořena.
Nepodporovaná cesta nebo typ souboru.
Zvolte uvedenou příponu souboru.
Cílový soubor už existuje. Zvolte jiný název. Nic nebylo přepsáno.
Soubor nelze vytvořit bez přepsání. Zkontrolujte volné místo a souborový systém. Po přerušeném zápisu může zůstat dočasný soubor.
Cílová složka nebo dočasný soubor se změnily. Operace zastavena.
Chybí šifrovací knihovna. Nainstalujte ověřené volitelné balíčky. Bez šifrování se nic neuloží.
Heslo musí mít 16 až 1024 znaků. Bez šifrování se nic neuloží.
Neplatný nebo nepodporovaný šifrovaný kontejner.
Špatné heslo, nebo poškozený či změněný kontejner. Nic nebylo obnoveno.
Neočekávaná chyba. Není jisté, že se operace dokončila.
Načíst pravidla YARA
Odpojit YARA
YARA nastavena: {digest}…
YARA není nastavena
Místně zkompilovat tento soubor pravidel, kterému důvěřujete? Experimentální funkce. Pravidla ASCII do 128 KiB, bez include a import. Kontrolují se soubory do 16 MiB; shodu je třeba prověřit, malware nepotvrzuje.
Pravidla zkompilována. Platí pro další ruční kontroly a sledování složky. Otisk určuje přesný obsah pravidel, ne jejich pravost.
Dříve nastavená pravidla, pokud nějaká byla, se nemění.
Pravidla nelze zkompilovat. Nový modul nebyl nastaven.
Chybí modul YARA. Nainstalujte volitelný balíček v uvedené verzi do prostředí Python programu.
Verze YARA se liší od podporovaného volitelného balíčku.
Kompilace pravidel skončila chybou nebo varováním.
Nepodporovaný soubor pravidel: jen text ASCII .yar/.yara, bez import/include.
Soubor pravidel je prázdný nebo větší než 128 KiB.
Soubor pravidel je nepřístupný, je to odkaz, není podporován nebo se změnil.
Kompilace pravidel překročila časový limit.
Shody místních pravidel, omezeno na 12
Neodpovídá žádné zvolené pravidlo; není to verdikt o bezpečnosti
Překročen limit velikosti YARA (16 MiB)
Modul není dostupný
Nepodporovaná verze modulu
Kompilace pravidel selhala
Proces kontroly překročil časový limit
Kontrola YARA překročila časový limit
Proces kontroly selhal
Neplatná odpověď procesu kontroly
Kontrola YARA selhala
Nepodařilo se nastavit limity prostředků
Neplatná data kontroly
Podepsaná databáze hrozeb
Importovat podepsanou databázi
Podepsaná databáze není nastavena
Podepsaná databáze je neplatná nebo nepřístupná; kontroly neúplné
Podepsaná databáze: v{sequence} · {count} otisků · platí do {expiry} · klíč {pin}…
Podepsaná databáze v{sequence} teď neplatí ({expiry}); kontroly neúplné
První import zakládá místní důvěru. Použijte jen veřejný klíč, jehož otisk SHA-256 jste nezávisle ověřili u důvěryhodného vydavatele. Nevěřte otisku dodanému jen spolu s databází. Žádný oficiální vydavatel Paker není nastaven. Pokračovat?
Vybrat surový veřejný klíč Ed25519 (32 bajtů)
Zadejte nezávisle ověřený otisk SHA-256 veřejného klíče (64 šestnáctkových číslic).
Zadejte nezávisle ověřené nejnižší přijatelné číslo verze.
Vybrat podepsaný manifest (JSON)
Vybrat samostatný podpis (64 bajtů)
Vybrat podepsaná data SHA-256 (TSV)
Ověřit a místně uložit tuto podepsanou databázi? Další aktualizace vyžadují stejný uložený klíč a vyšší číslo verze. Bez připojení k síti a bez automatického mazání souborů.
Databáze nebyla importována. Zkontrolujte soubory, uložený klíč, místní stav a oprávnění. Nemažte úložiště kvůli obejití ochrany před staršími verzemi.
Odmítnuto: číslo verze není vyšší nebo je mimo povolený rozsah.
Odmítnuto: klíč neodpovídá nezávisle ověřenému otisku.
Odmítnuto: databáze vypršela, ještě neplatí nebo má chybnou dobu platnosti.
Odmítnuto: neplatný podpis.
Odmítnuto: data indikátorů jsou chybná, prázdná, zdvojená nebo příliš velká.
Shoda s podepsaným otiskem; prověřte, malware není potvrzen
Žádná shoda s podepsaným otiskem; není to verdikt o bezpečnosti
Podepsaná databáze je neplatná nebo nepřístupná
Podepsaná databáze vypršela nebo ještě neplatí
Aktualizovat podepsanou databázi
Zrušit stahování
Nejprve importujte místně ověřenou databázi a uložte nezávisle ověřený klíč jejího vydavatele.
Zadejte veřejnou adresu HTTPS důvěryhodného vydavatele zakončenou /. Bez přihlašovacích údajů, parametrů, přesměrování a zvláštního portu. Žádný poskytovatel není přednastaven.
Nepodporovaná adresa HTTPS.
Stáhnout z tohoto zdroje jen manifest.json, manifest.sig a případně indicators.tsv? Neodesílají se otisky souborů ani soukromá data. Ověří se uložený klíč, verze a podpis.
Nová podepsaná databáze ověřena a uložena.
Podepsaný manifest odpovídá místní verzi; nic se nenahradilo.
Aktualizace selhala nebo byla zrušena. Neověřená data nebyla použita. Stav místní databáze je níže.
Zapnout pro tuto relaci stahování veřejného seznamu varování CERT Polska? Celý seznam se stáhne přes HTTPS teď a pak každých pět minut, dokud je program otevřený. Zdroj vidí vaši IP adresu a údaje o požadavku; kontrolované odkazy, zprávy, otisky ani soubory se neodesílají. Data zůstávají v paměti. Program není s CERT Polska nijak spojen ani jím doporučen.
Obnovení selhalo
Soubory CVD a CLD si odporují
Datum databáze je v budoucnosti
Složka signatur není určena
Záhlaví databáze chybí nebo je neplatné
Databáze se během kontroly změnila
Paker čte jen místní záhlaví. Tato kontrola nedokazuje jejich pravost. Důvěryhodné databáze aktualizujte oficiálním programem FreshClam. Žádný nález při starých, chybějících, neplatných nebo změněných datech znamená neúplnou kontrolu, ne bezpečí.
Dosažen limit procházení; zbylé položky (i prázdné složky) nebyly prověřeny
Složka se během procházení změnila; kontrola je neúplná
Vynechán objekt offline nebo v cloudu
Doplňková analýza selhala
Neplatná odpověď doplňkové analýzy
Dosažen limit hloubky složek
Použít vlastní složku signatur programu Paker? Ano: vytvořit nebo otevřít místní úložiště Paker (zatím bez sítě). Ne: vybrat vaši důvěryhodnou databázi. Zrušit: nic neměnit.
Spustit oficiální FreshClam z vybrané instalace ClamAV? Stáhne a otestuje veřejné signatury v samostatné složce Paker pro tohoto uživatele. Poskytovatel získá IP adresu a údaje o spojení, ne vaše soubory ani zprávy. Po úspěchu a kontrole data Paker tuto složku použije. Vaše stávající databáze se nezmění. Nechte svůj antivirus zapnutý.
Jen pro tuto relaci: kontrola, když je Paker otevřený a nečinný, nejvýše jednou za šest hodin. Po chybě nebo přerušení sítě se pokusy na 24 hodin zastaví, i po restartu. Příští relace si znovu vyžádá souhlas.
FreshClam uspěl; vybrána databáze Paker
Aktualizace selhala; databáze nepřepnuta. Znovu po 24 h.
Aktualizace nepotvrzena; databáze nepřepnuta. Znovu po 24 h.
Omezení poskytovatele; 24 h bez dalších pokusů.
Vypršel čas aktualizace; databáze nepřepnuta.
Příliš dlouhý záznam aktualizace; databáze nepřepnuta.
Běží přestávka mezi aktualizacemi; databáze nepřepnuta.
Místní úložiště je neplatné nebo přerušené; nezměněno ani nevybráno.
Místní proces aktualizace selhal; databáze nepřepnuta.
Připojení FreshClam selhalo; databáze nepřepnuta.
FreshClam databázi neověřil; databáze nepřepnuta.
FreshClam odmítl nastavení; databáze nepřepnuta.
Kód ukončení: {code}
Místní diagnostika: {detail}
Zrušeno; databáze nepřepnuta.
Aktualizace je dostupná jen ve Windows.
Kontrola procesů
Experimentální kontrola procesů Windows. Zhruba každých pět sekund čte názvy procesů a dostupné cesty programů. Nečte paměť, příkazové řádky ani obsah souborů. Aplikace neblokuje ani neukončuje. Nechte svůj antivirus zapnutý.
Spustit kontrolu
Zastavit a vymazat
Kontrola vypnuta
Načítá se první seznam…
Zastavování…
Poslední seznam · pozorování běží (bez ochrany při přístupu)
Spustit místní kontrolu procesů pro tuto relaci? V tomto okně se zobrazí názvy, identifikátory a dostupné cesty. Data a nejvýše 50 stručných upozornění zůstanou v paměti, neodesílají se ani neukládají a při zastavení se vymažou. Některé procesy mohou být nepřístupné nebo běžet příliš krátce.
PID
Název programu
Upozornění
Pozorování
Vyberte proces a uvidíte jeho cestu a upozornění.
Stojí za kontrolu
Omezené údaje
Bez upozornění
Pozorován
Nově pozorován
Cesta programu není dostupná
Údaje jsou neúplné.
Upozornění není nález. Chybějící upozornění neznamená, že je vše bezpečné.
Název odpovídá známému nástroji vzdálené pomoci. Může být v pořádku; nečekanému volajícímu vzdálený přístup nepovolujte.
Program je ve složce dočasných souborů.
Program je ve výchozí složce Stažené soubory.
Název připomíná systémový proces, ale program je mimo obvyklé složky Windows; ověřte ho nezávisle.
Pozorováno: {observed} · Ke kontrole: {flagged} · Omezené údaje: {limited}
Dosažen limit položek seznamu
Vypršel čas na čtení metadat
Seznam procesů nelze přečíst. Kontrola zastavena; bez pokrytí.
Kontrola procesů je dostupná jen ve Windows.
Zkontrolovat vybraný soubor
Zkontrolovat zvolenými místními moduly jen uvedený program na disku? Dřívější výsledky se nahradí. Paker ověří proces a cestu před čtením i po něm; paměť se nekontroluje.
Kontrola není možná: běží jiná operace nebo pozorování už není aktuální.
Název nebo PID
Všechna pozorování
Jen s upozorněním
Nová pozorování
Omezené údaje
Aktuální seznam
Poslední upozornění (relace)
Stáří
Upozornění
před {seconds} s
Zobrazeno: {count}
Seznam už není aktuální; vyčkejte na nové pozorování.
Název programu má před .exe příponu dokumentu, obrázku nebo archivu. Zkontrolujte skutečný typ souboru.
Program je ve složce Po spuštění systému Windows. Je to údaj o umístění, ne důkaz trvalého spouštění.
Vzdálená pomoc
Dočasná složka
Stažené soubory
Název jako systémový
.exe jako dokument
Složka Po spuštění
Proces nebo cesta už nejsou aktuální; výsledek je neúplný.
Přibalená pravidla YARA · upozornění ke kontrole
Přibalená pravidla YARA chybí; zkontrolujte instalaci.
Zapnout přibalená pravidla YARA
Vyberte jen oficiálně nainstalovaný ClamAV. Modul i volitelný FreshClam běží s vašimi oprávněními.
Vybrat důvěryhodný clamscan
Vybrat složku signatur ClamAV
Modul nelze připojit:""",
"sk": """Skontrolovať podozrivú správu
Zreteľné znaky podvodu: zastavte sa
Overte túto správu
Nezodpovedá žiadne známe pravidlo; nie je to záruka
Ochrana AI pred falošnými odkazmi
Iba metadáta archívu. Podpis neoverený. Nič sa nerozbalilo ani nespustilo. Ani bez upozornení nie je isté, že je súbor bezpečný.
Štruktúra APK je neplatná, nepodporovaná alebo sa nedala preveriť.
Správca hesiel (testovacia verzia)
Experimentálna funkcia bez nezávislého auditu. Používajte len vymyslené údaje. Súbory sa šifrujú miestne, staré kópie sa nikdy neprepisujú. Pracovná kópia sa po 5 minútach nečinnosti vymaže; ak je otvorené systémové okno, jeho výsledok sa zahodí a trezor sa potom zavrie. Neuložené zmeny sa stratia.
Otvoriť šifrovaný trezor
Nový trezor
Uložiť novú šifrovanú kópiu
Zamknúť a zavrieť
Nová položka
Potvrdiť položku
Odobrať položku
Názov položky
Používateľské meno
Web (len text)
Heslo
Zobraziť na 15 sekúnd
Vytvoriť heslo
Hlavné heslo (16–1024 znakov). Použite jedinečné testovacie heslo.
Zopakujte hlavné heslo
Heslá sa nezhodujú.
Neuložené zmeny sa stratia. Pokračovať?
Odobrať vybranú položku z tejto pracovnej kópie? Existujúce šifrované súbory sa nezmenia.
Pred uložením aktuálnu položku potvrďte alebo vymažte.
Neplatná položka alebo prekročený limit veľkosti. Názov a heslo sú povinné.
Operácia s trezorom zlyhala. Skontrolujte heslo, typ súboru a umiestnenie. Žiadny existujúci súbor nebol prepísaný.
Súbor s týmto názvom už existuje. Zvoľte iný názov; staré kópie zostanú.
Chýba voliteľná šifrovacia knižnica. Pozri requirements-vault.txt. Bez šifrovania sa nič neuloží.
Nová šifrovaná kópia uložená. Uschovajte si testovaciu zálohu; heslo sa nedá obnoviť.
Trezor bol pre nečinnosť zatvorený. Neuložené zmeny boli zahodené.
Automatické zamknutie o {seconds} s
Položky: {count} / 200
Zahodiť aktuálnu nepotvrdenú položku?
Šifrované trezory
Sledovanie priečinka
Experimentálna doplnková ochrana. Kontroluje súbory priamo v jednom vami zvolenom priečinku, kým je toto okno otvorené. Neblokuje spúšťanie, nič nedáva do karantény ani nemaže. Nechajte svoj antivírus zapnutý.
Nie je vybraný žiadny priečinok.
Bez ClamAV: odtlačky a znaky súborov
Vybrať priečinok
Spustiť sledovanie
Zastaviť sledovanie
Sledovať a čítať existujúce, nové a zmenené súbory priamo v tomto priečinku? Podpriečinky, odkazy a offline objekty sa vynechávajú. Limit: 1000 položiek, 64 MiB na súbor. Nič sa neodosiela ani automaticky nemaže. Kedykoľvek môžete skončiť.
Spúšťanie; pokrytie zatiaľ nepotvrdené
Sledovanie beží: pravidelné kontroly, nie blokovanie pred spustením
Sledovanie zastavené
Zastavovanie; čaká sa na prebiehajúcu operáciu
Posledné pozorovanie: {files} súborov · {pending} v poradí · {waiting} sa ešte mení · {omitted} vynechaných · {retrying} skúsiť neskôr
Výsledky: {total} · Varovania/test: {alerts} · Neznáme/neúplné/vynechané: {incomplete}
Sledovanie nebeží; predchádzajúce výsledky už nie sú aktuálne.
Posledných 250 výsledkov tejto relácie; staršie počty zostanú do reštartu. Výsledok sa týka predchádzajúceho pozorovania, nie súčasnej bezpečnosti súboru.
Sledovanie zastavené: vyberte priečinok, nie celý disk.
Sledovanie zastavené: podporované sú len pevné miestne disky Windows.
Sledovanie zastavené: priečinok chýba, je neprístupný alebo nepodporovaný.
Sledovanie zastavené: priečinok zmizol alebo bol vymenený.
Sledovanie zastavené: viac ako 1000 položiek. Vyberte menší priečinok.
Sledovanie zastavené: neočakávaná chyba. Pokrytie nepotvrdené.
Šifrovaná kópia incidentu
Uložiť šifrovanú kópiu
Obnoviť kópiu
Overiť kópiu
Pravosť kontajnera a SHA-256 obsahu súhlasia. Nezapísal sa žiadny nešifrovaný súbor. Nie je to verdikt o bezpečnosti.
Vytvoriť šifrovanú kópiu vybraného výsledku po novej kontrole SHA-256? Experimentálna funkcia, len pre neškodné testovacie súbory. Originál zostane na mieste a môže byť stále nebezpečný. Nejde o karanténu ani blokovanie. Najviac 16 MiB. Nič sa neodosiela ani automaticky nemaže.
Šifrovaná kópia incidentu
Obnovené údaje (zvláštna prípona)
Zadajte pre túto kópiu jedinečné heslo, najmenej 16 znakov. Dobre ho uschovajte; nedá sa obnoviť.
Zopakujte heslo.
Heslá sa nezhodujú. Kópia nebola vytvorená.
Zadajte heslo tejto kópie.
POZOR: obnovením vznikne nešifrovaný súbor, ktorý môže byť nebezpečný aj so zvláštnou príponou. Obnovujte len neškodné testovacie údaje na izolovanom mieste. Nespúšťajte ho, nedávajte mu spustiteľnú príponu a neotvárajte ho v inej aplikácii. Originál ani šifrovaná kópia sa nevymažú.
Šifrovaná kópia uložená. Originál NEBOL presunutý ani zneškodnený. Nechajte svoj antivírus zapnutý.
Obsah bol obnovený do nového súboru .paker-recovered. Tento súbor NESPÚŠŤAJTE ani neotvárajte. Šifrovaná kópia sa nezmenila.
Vyberte nález, podozrivý alebo testovací výsledok so známym SHA-256 a veľkosťou do 16 MiB.
Súbor alebo kontajner je príliš veľký.
Obsah alebo metadáta súboru sa od kontroly zmenili. Pred uložením ho skontrolujte znova.
Súbor sa nedá bezpečne prečítať. Kópia nebola vytvorená.
Nepodporovaná cesta alebo typ súboru.
Zvoľte uvedenú príponu súboru.
Cieľový súbor už existuje. Zvoľte iný názov. Nič nebolo prepísané.
Súbor sa nedá vytvoriť bez prepísania. Skontrolujte voľné miesto a súborový systém. Po prerušenom zápise môže zostať dočasný súbor.
Cieľový priečinok alebo dočasný súbor sa zmenil. Operácia zastavená.
Chýba šifrovacia knižnica. Nainštalujte overené voliteľné balíky. Bez šifrovania sa nič neuloží.
Heslo musí mať 16 až 1024 znakov. Bez šifrovania sa nič neuloží.
Neplatný alebo nepodporovaný šifrovaný kontajner.
Zlé heslo, alebo poškodený či zmenený kontajner. Nič sa neobnovilo.
Neočakávaná chyba. Nie je isté, že sa operácia dokončila.
Načítať pravidlá YARA
Odpojiť YARA
YARA nastavená: {digest}…
YARA nie je nastavená
Miestne skompilovať tento súbor pravidiel, ktorému dôverujete? Experimentálna funkcia. Pravidlá ASCII do 128 KiB, bez include a import. Kontrolujú sa súbory do 16 MiB; zhodu treba preveriť, malvér nepotvrdzuje.
Pravidlá skompilované. Platia pre ďalšie ručné kontroly a sledovanie priečinka. Odtlačok určuje presný obsah pravidiel, nie ich pravosť.
Predtým nastavené pravidlá, ak nejaké boli, sa nemenia.
Pravidlá sa nedajú skompilovať. Nový modul nebol nastavený.
Chýba modul YARA. Nainštalujte voliteľný balík v uvedenej verzii do prostredia Python programu.
Verzia YARA sa líši od podporovaného voliteľného balíka.
Kompilácia pravidiel skončila chybou alebo varovaním.
Nepodporovaný súbor pravidiel: len text ASCII .yar/.yara, bez import/include.
Súbor pravidiel je prázdny alebo väčší ako 128 KiB.
Súbor pravidiel je neprístupný, je to odkaz, nie je podporovaný alebo sa zmenil.
Kompilácia pravidiel prekročila časový limit.
Zhody miestnych pravidiel, obmedzené na 12
Nezodpovedá žiadne zvolené pravidlo; nie je to verdikt o bezpečnosti
Prekročený limit veľkosti YARA (16 MiB)
Modul nie je dostupný
Nepodporovaná verzia modulu
Kompilácia pravidiel zlyhala
Proces kontroly prekročil časový limit
Kontrola YARA prekročila časový limit
Proces kontroly zlyhal
Neplatná odpoveď procesu kontroly
Kontrola YARA zlyhala
Nepodarilo sa nastaviť limity prostriedkov
Neplatné údaje kontroly
Podpísaná databáza hrozieb
Importovať podpísanú databázu
Podpísaná databáza nie je nastavená
Podpísaná databáza je neplatná alebo neprístupná; kontroly neúplné
Podpísaná databáza: v{sequence} · {count} odtlačkov · platí do {expiry} · kľúč {pin}…
Podpísaná databáza v{sequence} teraz neplatí ({expiry}); kontroly neúplné
Prvý import zakladá miestnu dôveru. Použite len verejný kľúč, ktorého odtlačok SHA-256 ste nezávisle overili u dôveryhodného vydavateľa. Neverte odtlačku dodanému len spolu s databázou. Žiadny oficiálny vydavateľ Paker nie je nastavený. Pokračovať?
Vybrať surový verejný kľúč Ed25519 (32 bajtov)
Zadajte nezávisle overený odtlačok SHA-256 verejného kľúča (64 šestnástkových číslic).
Zadajte nezávisle overené najnižšie prijateľné číslo verzie.
Vybrať podpísaný manifest (JSON)
Vybrať samostatný podpis (64 bajtov)
Vybrať podpísané údaje SHA-256 (TSV)
Overiť a miestne uložiť túto podpísanú databázu? Ďalšie aktualizácie vyžadujú rovnaký uložený kľúč a vyššie číslo verzie. Bez pripojenia k sieti a bez automatického mazania súborov.
Databáza nebola importovaná. Skontrolujte súbory, uložený kľúč, miestny stav a oprávnenia. Nemažte úložisko, aby ste obišli ochranu pred staršími verziami.
Odmietnuté: číslo verzie nie je vyššie alebo je mimo povoleného rozsahu.
Odmietnuté: kľúč nezodpovedá nezávisle overenému odtlačku.
Odmietnuté: databáza vypršala, ešte neplatí alebo má chybný čas platnosti.
Odmietnuté: neplatný podpis.
Odmietnuté: údaje indikátorov sú chybné, prázdne, zdvojené alebo príliš veľké.
Zhoda s podpísaným odtlačkom; preverte, malvér nie je potvrdený
Žiadna zhoda s podpísaným odtlačkom; nie je to verdikt o bezpečnosti
Podpísaná databáza je neplatná alebo neprístupná
Podpísaná databáza vypršala alebo ešte neplatí
Aktualizovať podpísanú databázu
Zrušiť sťahovanie
Najprv importujte miestne overenú databázu a uložte nezávisle overený kľúč jej vydavateľa.
Zadajte verejnú adresu HTTPS dôveryhodného vydavateľa zakončenú /. Bez prihlasovacích údajov, parametrov, presmerovaní a zvláštneho portu. Žiadny poskytovateľ nie je prednastavený.
Nepodporovaná adresa HTTPS.
Stiahnuť z tohto zdroja len manifest.json, manifest.sig a prípadne indicators.tsv? Neodosielajú sa odtlačky súborov ani súkromné údaje. Overí sa uložený kľúč, verzia a podpis.
Nová podpísaná databáza overená a uložená.
Podpísaný manifest zodpovedá miestnej verzii; nič sa nenahradilo.
Aktualizácia zlyhala alebo bola zrušená. Neoverené údaje sa nepoužili. Stav miestnej databázy je nižšie.
Zapnúť pre túto reláciu sťahovanie verejného zoznamu varovaní CERT Polska? Celý zoznam sa stiahne cez HTTPS teraz a potom každých päť minút, kým je program otvorený. Zdroj vidí vašu IP adresu a údaje o požiadavke; kontrolované odkazy, správy, odtlačky ani súbory sa neodosielajú. Údaje zostávajú v pamäti. Program nie je s CERT Polska nijako spojený ani ním odporúčaný.
Obnovenie zlyhalo
Súbory CVD a CLD si odporujú
Dátum databázy je v budúcnosti
Priečinok signatúr nie je určený
Hlavička databázy chýba alebo je neplatná
Databáza sa počas kontroly zmenila
Paker číta len miestne hlavičky. Táto kontrola nedokazuje ich pravosť. Dôveryhodné databázy aktualizujte oficiálnym programom FreshClam. Žiadny nález pri starých, chýbajúcich, neplatných alebo zmenených údajoch znamená neúplnú kontrolu, nie bezpečie.
Dosiahnutý limit prechádzania; zvyšné položky (aj prázdne priečinky) neboli preverené
Priečinok sa počas prechádzania zmenil; kontrola je neúplná
Vynechaný objekt offline alebo v cloude
Doplnková analýza zlyhala
Neplatná odpoveď doplnkovej analýzy
Dosiahnutý limit hĺbky priečinkov
Použiť vlastný priečinok signatúr programu Paker? Áno: vytvoriť alebo otvoriť miestne úložisko Paker (zatiaľ bez siete). Nie: vybrať vašu dôveryhodnú databázu. Zrušiť: nič nemeniť.
Spustiť oficiálny FreshClam z vybranej inštalácie ClamAV? Stiahne a otestuje verejné signatúry v samostatnom priečinku Paker pre tohto používateľa. Poskytovateľ získa IP adresu a údaje o spojení, nie vaše súbory ani správy. Po úspechu a kontrole dátumu Paker tento priečinok použije. Vaša existujúca databáza sa nezmení. Nechajte svoj antivírus zapnutý.
Len pre túto reláciu: kontrola, keď je Paker otvorený a nečinný, najviac raz za šesť hodín. Po chybe alebo prerušení siete sa pokusy na 24 hodín zastavia, aj po reštarte. Ďalšia relácia si znova vyžiada súhlas.
FreshClam uspel; vybraná databáza Paker
Aktualizácia zlyhala; databáza neprepnutá. Znova po 24 h.
Aktualizácia nepotvrdená; databáza neprepnutá. Znova po 24 h.
Obmedzenie poskytovateľa; 24 h bez ďalších pokusov.
Vypršal čas aktualizácie; databáza neprepnutá.
Príliš dlhý záznam aktualizácie; databáza neprepnutá.
Beží prestávka medzi aktualizáciami; databáza neprepnutá.
Miestne úložisko je neplatné alebo prerušené; nezmenené ani nevybrané.
Miestny proces aktualizácie zlyhal; databáza neprepnutá.
Pripojenie FreshClam zlyhalo; databáza neprepnutá.
FreshClam databázu neoveril; databáza neprepnutá.
FreshClam odmietol nastavenie; databáza neprepnutá.
Kód ukončenia: {code}
Miestna diagnostika: {detail}
Zrušené; databáza neprepnutá.
Aktualizácia je dostupná len vo Windows.
Kontrola procesov
Experimentálna kontrola procesov Windows. Približne každých päť sekúnd číta názvy procesov a dostupné cesty programov. Nečíta pamäť, príkazové riadky ani obsah súborov. Aplikácie neblokuje ani neukončuje. Nechajte svoj antivírus zapnutý.
Spustiť kontrolu
Zastaviť a vymazať
Kontrola vypnutá
Načítava sa prvý zoznam…
Zastavovanie…
Posledný zoznam · pozorovanie beží (bez ochrany pri prístupe)
Spustiť miestnu kontrolu procesov pre túto reláciu? V tomto okne sa zobrazia názvy, identifikátory a dostupné cesty. Údaje a najviac 50 stručných upozornení zostanú v pamäti, neodosielajú sa ani neukladajú a pri zastavení sa vymažú. Niektoré procesy môžu byť neprístupné alebo bežať príliš krátko.
PID
Názov programu
Upozornenia
Pozorovanie
Vyberte proces a uvidíte jeho cestu a upozornenia.
Oplatí sa skontrolovať
Obmedzené údaje
Bez upozornenia
Pozorovaný
Novo pozorovaný
Cesta programu nie je dostupná
Údaje sú neúplné.
Upozornenie nie je nález. Chýbajúce upozornenie neznamená, že je všetko bezpečné.
Názov zodpovedá známemu nástroju vzdialenej pomoci. Môže byť v poriadku; nečakanému volajúcemu vzdialený prístup nepovoľujte.
Program je v priečinku dočasných súborov.
Program je v predvolenom priečinku Stiahnuté súbory.
Názov pripomína systémový proces, ale program je mimo obvyklých priečinkov Windows; overte ho nezávisle.
Pozorované: {observed} · Na kontrolu: {flagged} · Obmedzené údaje: {limited}
Dosiahnutý limit položiek zoznamu
Vypršal čas na čítanie metadát
Zoznam procesov sa nedá prečítať. Kontrola zastavená; bez pokrytia.
Kontrola procesov je dostupná len vo Windows.
Skontrolovať vybraný súbor
Skontrolovať zvolenými miestnymi modulmi len uvedený program na disku? Predchádzajúce výsledky sa nahradia. Paker overí proces a cestu pred čítaním aj po ňom; pamäť sa nekontroluje.
Kontrola nie je možná: beží iná operácia alebo pozorovanie už nie je aktuálne.
Názov alebo PID
Všetky pozorovania
Len s upozornením
Nové pozorovania
Obmedzené údaje
Aktuálny zoznam
Posledné upozornenia (relácia)
Vek
Upozornenia
pred {seconds} s
Zobrazené: {count}
Zoznam už nie je aktuálny; počkajte na nové pozorovanie.
Názov programu má pred .exe príponu dokumentu, obrázka alebo archívu. Skontrolujte skutočný typ súboru.
Program je v priečinku Pri spustení systému Windows. Je to údaj o umiestnení, nie dôkaz trvalého spúšťania.
Vzdialená pomoc
Dočasný priečinok
Stiahnuté súbory
Názov ako systémový
.exe ako dokument
Priečinok Pri spustení
Proces alebo cesta už nie sú aktuálne; výsledok je neúplný.
Pribalené pravidlá YARA · upozornenia na kontrolu
Pribalené pravidlá YARA chýbajú; skontrolujte inštaláciu.
Zapnúť pribalené pravidlá YARA
Vyberte len oficiálne nainštalovaný ClamAV. Modul aj voliteľný FreshClam bežia s vašimi oprávneniami.
Vybrať dôveryhodný clamscan
Vybrať priečinok signatúr ClamAV
Modul sa nedá pripojiť:""",
"uk": """Перевірити підозріле повідомлення
Явні ознаки шахрайства: зупиніться
Перевірте це повідомлення
Жодне відоме правило не збіглося; це не гарантія
ШІ-захист від фальшивих посилань
Лише метадані архіву. Підпис не перевірено. Нічого не розпаковано й не запущено. Навіть без попереджень невідомо, чи файл безпечний.
Структура APK неправильна, не підтримується або її не вдалося перевірити.
Менеджер паролів (тестова версія)
Експериментальна функція без незалежного аудиту. Використовуйте лише вигадані дані. Файли шифруються на комп’ютері, старі копії ніколи не перезаписуються. Робоча копія стирається після 5 хвилин бездіяльності; якщо відкрито системне вікно, його результат буде відкинуто, а сховище потім закриється. Незбережені зміни буде втрачено.
Відкрити зашифроване сховище
Нове сховище
Зберегти нову зашифровану копію
Заблокувати й закрити
Новий запис
Застосувати запис
Видалити запис
Назва запису
Ім’я користувача
Вебсайт (лише текст)
Пароль
Показати на 15 секунд
Створити пароль
Головний пароль (16–1024 символи). Використайте унікальний тестовий пароль.
Повторіть головний пароль
Паролі не збігаються.
Незбережені зміни буде втрачено. Продовжити?
Видалити вибраний запис із цієї робочої копії? Наявні зашифровані файли не зміняться.
Перед збереженням застосуйте або очистьте поточний запис.
Неправильний запис або перевищено розмір. Назва й пароль обов’язкові.
Операція зі сховищем не вдалася. Перевірте пароль, тип файлу й розташування. Жоден наявний файл не перезаписано.
Файл із такою назвою вже є. Виберіть іншу назву; старі копії залишаться.
Немає додаткової бібліотеки шифрування. Див. requirements-vault.txt. Без шифрування нічого не зберігається.
Нову зашифровану копію збережено. Зберігайте тестову резервну копію; пароль відновити неможливо.
Сховище закрито через бездіяльність. Незбережені зміни відкинуто.
Автоблокування через {seconds} с
Записи: {count} / 200
Відкинути поточний незастосований запис?
Зашифровані сховища
Стеження за папкою
Експериментальний додатковий захист. Перевіряє файли безпосередньо в одній вибраній вами папці, поки це вікно відкрите. Не блокує запуск, нічого не переносить до карантину й не видаляє. Залиште свій антивірус увімкненим.
Папку не вибрано.
Без ClamAV: хеші та ознаки файлів
Вибрати папку
Почати стеження
Зупинити стеження
Стежити за наявними, новими та зміненими файлами безпосередньо в цій папці й читати їх? Вкладені папки, посилання та офлайн-об’єкти пропускаються. Обмеження: 1000 елементів, 64 МіБ на файл. Без надсилання й автоматичного видалення. Можна зупинити будь-коли.
Запуск; покриття ще не підтверджено
Стеження активне: періодичні перевірки, без блокування перед запуском
Стеження зупинено
Зупинка; очікуємо завершення операції
Останнє спостереження: {files} файлів · {pending} у черзі · {waiting} ще змінюються · {omitted} пропущено · {retrying} повторити пізніше
Результати: {total} · Попередження/тест: {alerts} · Невідомі/неповні/пропущені: {incomplete}
Стеження не активне; попередні результати вже неактуальні.
Останні 250 результатів цього сеансу; попередні лічильники зберігаються до перезапуску. Результат стосується минулого спостереження, а не поточної безпеки файлу.
Стеження зупинено: виберіть папку, а не весь диск.
Стеження зупинено: підтримуються лише постійні локальні диски Windows.
Стеження зупинено: папки немає, вона недоступна або не підтримується.
Стеження зупинено: папка зникла або її підмінено.
Стеження зупинено: понад 1000 елементів. Виберіть меншу папку.
Стеження зупинено: неочікувана помилка. Покриття не підтверджено.
Зашифрована копія інциденту
Зберегти зашифровану копію
Відновити копію
Перевірити копію
Справжність контейнера та SHA-256 вмісту підтверджено. Незашифрований файл не записано. Це не висновок про безпеку.
Створити зашифровану копію вибраного результату після повторної перевірки SHA-256? Експериментальна функція, лише для нешкідливих тестових файлів. Оригінал залишається на місці й може бути небезпечним. Його не переміщують до карантину й не блокують. До 16 МіБ. Без надсилання й автоматичного видалення.
Зашифрована копія інциденту
Відновлені дані (особливе розширення)
Введіть для цієї копії унікальний пароль щонайменше з 16 символів. Надійно зберігайте його; відновити його неможливо.
Повторіть пароль.
Паролі не збігаються. Копію не створено.
Введіть пароль цієї копії.
УВАГА: під час відновлення створюється незашифрований файл, який може бути небезпечним навіть з особливим розширенням. Відновлюйте лише нешкідливі тестові дані в ізольованому місці. Не запускайте його, не давайте виконуваного розширення й не відкривайте в іншій програмі. Оригінал і зашифрована копія не видаляються.
Зашифровану копію збережено. Оригінал НЕ переміщено й не знешкоджено. Залиште свій антивірус увімкненим.
Вміст відновлено в новий файл .paker-recovered. НЕ запускайте й не відкривайте цей файл. Зашифрована копія не змінилася.
Виберіть знахідку, підозрілий або тестовий результат із відомим SHA-256 і розміром до 16 МіБ.
Файл або контейнер завеликий.
Вміст або метадані файлу змінилися після перевірки. Перевірте його ще раз перед збереженням.
Файл не вдається безпечно прочитати. Копію не створено.
Шлях або тип файлу не підтримується.
Виберіть указане розширення файлу.
Цільовий файл уже є. Виберіть іншу назву. Нічого не перезаписано.
Не вдалося створити файл без перезапису. Перевірте вільне місце та файлову систему. Після перерваного запису може залишитися тимчасовий файл.
Цільова папка або тимчасовий файл змінилися. Операцію зупинено.
Немає бібліотеки шифрування. Установіть перевірені додаткові пакети. Без шифрування нічого не зберігається.
Пароль має містити від 16 до 1024 символів. Без шифрування нічого не зберігається.
Зашифрований контейнер неправильний або не підтримується.
Хибний пароль або пошкоджений чи змінений контейнер. Нічого не відновлено.
Неочікувана помилка. Немає певності, що операцію завершено.
Завантажити правила YARA
Від’єднати YARA
YARA налаштовано: {digest}…
YARA не налаштовано
Скомпілювати на комп’ютері цей файл правил, якому ви довіряєте? Експериментальна функція. Правила ASCII до 128 КіБ, без include та import. Перевіряються файли до 16 МіБ; збіг треба перевірити, він не підтверджує шкідливу програму.
Правила скомпільовано. Вони діють для наступних ручних перевірок і стеження за папкою. Хеш визначає точний вміст правил, а не їхню справжність.
Раніше налаштовані правила, якщо вони були, не змінилися.
Не вдалося скомпілювати правила. Новий модуль не налаштовано.
Немає модуля YARA. Установіть додатковий пакет указаної версії в середовище Python програми.
Версія YARA відрізняється від підтримуваного додаткового пакета.
Компіляція правил завершилася помилкою або попередженням.
Файл правил не підтримується: лише текст ASCII .yar/.yara, без import/include.
Файл правил порожній або більший за 128 КіБ.
Файл правил недоступний, є посиланням, не підтримується або змінився.
Час компіляції правил вичерпано.
Збіги локальних правил, не більше 12
Жодне вибране правило не збіглося; це не висновок про безпеку
Перевищено обмеження розміру YARA (16 МіБ)
Модуль недоступний
Версія модуля не підтримується
Помилка компіляції правил
Час процесу перевірки вичерпано
Час перевірки YARA вичерпано
Помилка процесу перевірки
Неправильна відповідь процесу перевірки
Помилка перевірки YARA
Не вдалося встановити обмеження ресурсів
Неправильні дані перевірки
Підписана база загроз
Імпортувати підписану базу
Підписану базу не налаштовано
Підписана база пошкоджена або недоступна; перевірки неповні
Підписана база: v{sequence} · {count} хешів · дійсна до {expiry} · ключ {pin}…
Підписана база v{sequence} зараз недійсна ({expiry}); перевірки неповні
Перший імпорт установлює локальну довіру. Використовуйте лише відкритий ключ, відбиток SHA-256 якого ви окремо перевірили в надійного видавця. Не довіряйте відбитку, який надійшов лише разом із базою. Офіційного видавця Paker не налаштовано. Продовжити?
Вибрати відкритий ключ Ed25519 (32 байти, без формату)
Введіть окремо перевірений відбиток SHA-256 відкритого ключа (64 шістнадцяткові цифри).
Введіть окремо перевірений найменший прийнятний номер версії.
Вибрати підписаний маніфест (JSON)
Вибрати окремий підпис (64 байти)
Вибрати підписані дані SHA-256 (TSV)
Перевірити й зберегти на комп’ютері цю підписану базу? Наступні оновлення потребують того самого закріпленого ключа й більшого номера версії. Без з’єднання з мережею та автоматичного видалення файлів.
Базу не імпортовано. Перевірте файли, закріплений ключ, локальний стан і права. Не видаляйте сховище, щоб обійти захист від старих версій.
Відхилено: номер версії не більший або поза дозволеними межами.
Відхилено: ключ не відповідає окремо перевіреному відбитку.
Відхилено: термін бази минув, ще не настав або вказаний неправильно.
Відхилено: неправильний підпис.
Відхилено: дані індикаторів пошкоджені, порожні, повторюються або завеликі.
Збіг із підписаним хешем; перевірте, шкідливість не підтверджено
Немає збігу з підписаним хешем; це не висновок про безпеку
Підписана база пошкоджена або недоступна
Термін підписаної бази минув або ще не настав
Оновити підписану базу
Скасувати завантаження
Спершу імпортуйте локально перевірену базу й закріпіть окремо перевірений ключ її видавця.
Введіть загальнодоступну адресу HTTPS надійного видавця, що закінчується на /. Без облікових даних, параметрів, переспрямувань і нестандартного порту. Жодного постачальника не задано.
Ця адреса HTTPS не підтримується.
Завантажити з цього джерела лише manifest.json, manifest.sig і за потреби indicators.tsv? Хеші файлів і приватні дані не надсилаються. Буде перевірено закріплений ключ, версію та підпис.
Нову підписану базу перевірено й збережено.
Підписаний маніфест відповідає локальній версії; нічого не замінено.
Оновлення не вдалося або його скасовано. Неперевірені дані не застосовано. Стан локальної бази показано нижче.
Увімкнути на цей сеанс завантаження загальнодоступного списку попереджень CERT Polska? Увесь список завантажується через HTTPS зараз і кожні п’ять хвилин, поки програма відкрита. Джерело бачить вашу IP-адресу та дані запиту; перевірені посилання, повідомлення, хеші й файли не надсилаються. Дані залишаються в пам’яті. Програма не пов’язана з CERT Polska й не рекомендована ним.
Не вдалося оновити
Файли CVD і CLD суперечать один одному
Дата бази в майбутньому
Папку сигнатур не вказано
Заголовка бази немає або він неправильний
База змінилася під час перевірки
Paker читає лише локальні заголовки. Ця перевірка не доводить їхньої справжності. Оновлюйте надійні бази офіційним FreshClam. Відсутність збігу за старих, відсутніх, неправильних або змінених даних означає неповну перевірку, а не безпеку.
Досягнуто межі обходу; решту елементів (і порожні папки) не перевірено
Папка змінилася під час обходу; перевірка неповна
Пропущено офлайн-об’єкт або об’єкт у хмарі
Помилка додаткового аналізу
Неправильна відповідь додаткового аналізу
Досягнуто межі вкладеності папок
Використати власну папку сигнатур Paker? Так: створити або відкрити локальне сховище Paker (поки без мережі). Ні: вибрати вашу надійну базу. Скасувати: нічого не змінювати.
Запустити офіційний FreshClam із вибраної інсталяції ClamAV? Він завантажить і перевірить загальнодоступні сигнатури в окремій папці Paker для цього користувача. Постачальник отримує IP-адресу й дані з’єднання, а не ваші файли чи повідомлення. Після успіху й перевірки дати Paker вибере цю папку. Ваша наявна база не змінюється. Залиште свій антивірус увімкненим.
Лише на цей сеанс: перевірка, коли Paker відкритий і не зайнятий, не частіше ніж раз на шість годин. Після помилки або обриву мережі спроби припиняються на 24 години, навіть після перезапуску. Наступний сеанс знову потребуватиме згоди.
FreshClam завершив успішно; вибрано базу Paker
Помилка оновлення; базу не перемкнуто. Повтор через 24 год.
Оновлення не підтверджено; базу не перемкнуто. Повтор через 24 год.
Обмеження постачальника; без спроб 24 год.
Час оновлення вичерпано; базу не перемкнуто.
Журнал оновлення задовгий; базу не перемкнуто.
Триває пауза між оновленнями; базу не перемкнуто.
Локальне сховище пошкоджене або перерване; не змінено й не вибрано.
Помилка локального процесу оновлення; базу не перемкнуто.
Помилка з’єднання FreshClam; базу не перемкнуто.
FreshClam не підтвердив базу; базу не перемкнуто.
FreshClam відхилив налаштування; базу не перемкнуто.
Код завершення: {code}
Локальна діагностика: {detail}
Скасовано; базу не перемкнуто.
Оновлення доступне лише у Windows.
Перевірка процесів
Експериментальна перевірка процесів Windows. Приблизно кожні п’ять секунд читає назви процесів і доступні шляхи програм. Не читає пам’ять, командні рядки чи вміст файлів. Не блокує й не зупиняє програми. Залиште свій антивірус увімкненим.
Почати перевірку
Зупинити й очистити
Перевірку вимкнено
Отримуємо перший список…
Зупинка…
Останній список · спостереження активне (без захисту доступу)
Почати локальну перевірку процесів на цей сеанс? Назви, ідентифікатори й доступні шляхи буде видно в цьому вікні. Дані й до 50 коротких сигналів залишаються в пам’яті, не надсилаються й не зберігаються, а після зупинки стираються. Деякі процеси можуть бути недоступні або працювати надто коротко.
PID
Назва програми
Сигнали
Спостереження
Виберіть процес, щоб побачити його шлях і сигнали.
Варто перевірити
Обмежені дані
Немає сигналів
Помічено
Щойно помічено
Шлях програми недоступний
Дані неповні.
Сигнал не є виявленням загрози. Відсутність сигналів не означає безпеки.
Назва збігається з відомою програмою віддаленої допомоги. Вона може бути законною; не надавайте віддалений доступ неочікуваному співрозмовнику.
Програма розташована в папці тимчасових файлів.
Програма розташована у стандартній папці завантажень.
Назва схожа на системний процес, але програма поза звичними папками Windows; перевірте її окремо.
Помічено: {observed} · Варто перевірити: {flagged} · Обмежені дані: {limited}
Досягнуто межі списку
Час читання метаданих вичерпано
Не вдалося прочитати список процесів. Перевірку зупинено; покриття немає.
Перевірка процесів доступна лише у Windows.
Перевірити вибраний файл
Перевірити вибраними локальними модулями лише вказану програму на диску? Попередні результати буде замінено. Paker звіряє процес і шлях до та після читання; пам’ять не перевіряється.
Перевірка недоступна: триває інша операція або спостереження вже неактуальне.
Назва або PID
Усі спостереження
Лише із сигналами
Нові спостереження
Обмежені дані
Поточний список
Останні сигнали (сеанс)
Вік
Сигнали
{seconds} с тому
Видно: {count}
Список уже неактуальний; дочекайтеся нового спостереження.
Назва програми має перед .exe розширення документа, зображення або архіву. Перевірте справжній тип файлу.
Програма розташована в папці автозапуску Windows. Це підказка про місце, а не доказ постійного запуску.
Віддалена допомога
Тимчасова папка
Завантаження
Назва як у системного
.exe під виглядом документа
Папка автозапуску
Процес або шлях уже неактуальний; результат неповний.
Вбудовані правила YARA · сигнали для перевірки
Вбудовані правила YARA недоступні; перевірте встановлення.
Увімкнути вбудовані правила YARA
Вибирайте лише офіційно встановлений ClamAV. Модуль і додатковий FreshClam працюють із вашими правами.
Вибрати надійний clamscan
Вибрати папку сигнатур ClamAV
Не вдалося під’єднати модуль:""",
"ru": """Проверить подозрительное сообщение
Явные признаки мошенничества: остановитесь
Проверьте это сообщение
Ни одно известное правило не совпало; это не гарантия
ИИ-защита от поддельных ссылок
Только метаданные архива. Подпись не проверена. Ничего не распаковано и не запущено. Даже без предупреждений неизвестно, безопасен ли файл.
Структура APK неверна, не поддерживается или её не удалось проверить.
Менеджер паролей (тестовая версия)
Экспериментальная функция без независимого аудита. Используйте только вымышленные данные. Файлы шифруются на компьютере, старые копии никогда не перезаписываются. Рабочая копия стирается после 5 минут бездействия; если открыто системное окно, его результат будет отброшен, а хранилище затем закроется. Несохранённые изменения будут потеряны.
Открыть зашифрованное хранилище
Новое хранилище
Сохранить новую зашифрованную копию
Заблокировать и закрыть
Новая запись
Применить запись
Удалить запись
Название записи
Имя пользователя
Веб-сайт (только текст)
Пароль
Показать на 15 секунд
Создать пароль
Главный пароль (16–1024 символа). Используйте уникальный тестовый пароль.
Повторите главный пароль
Пароли не совпадают.
Несохранённые изменения будут потеряны. Продолжить?
Удалить выбранную запись из этой рабочей копии? Имеющиеся зашифрованные файлы не изменятся.
Перед сохранением примените или очистите текущую запись.
Неверная запись или превышен размер. Название и пароль обязательны.
Операция с хранилищем не удалась. Проверьте пароль, тип файла и расположение. Ни один имеющийся файл не перезаписан.
Файл с таким именем уже есть. Выберите другое имя; старые копии останутся.
Нет дополнительной библиотеки шифрования. См. requirements-vault.txt. Без шифрования ничего не сохраняется.
Новая зашифрованная копия сохранена. Храните тестовую резервную копию; восстановить пароль нельзя.
Хранилище закрыто из-за бездействия. Несохранённые изменения отброшены.
Автоблокировка через {seconds} с
Записи: {count} / 200
Отбросить текущую непримененную запись?
Зашифрованные хранилища
Слежение за папкой
Экспериментальная дополнительная защита. Проверяет файлы непосредственно в одной выбранной вами папке, пока открыто это окно. Не блокирует запуск, ничего не помещает в карантин и не удаляет. Оставьте свой антивирус включённым.
Папка не выбрана.
Без ClamAV: хеши и признаки файлов
Выбрать папку
Начать слежение
Остановить слежение
Следить за имеющимися, новыми и изменёнными файлами непосредственно в этой папке и читать их? Вложенные папки, ссылки и офлайн-объекты пропускаются. Ограничение: 1000 элементов, 64 МиБ на файл. Без отправки и автоматического удаления. Остановить можно в любой момент.
Запуск; покрытие ещё не подтверждено
Слежение активно: периодические проверки, без блокировки перед запуском
Слежение остановлено
Остановка; ждём завершения операции
Последнее наблюдение: {files} файлов · {pending} в очереди · {waiting} ещё меняются · {omitted} пропущено · {retrying} повторить позже
Результаты: {total} · Предупреждения/тест: {alerts} · Неизвестные/неполные/пропущенные: {incomplete}
Слежение не активно; прежние результаты уже неактуальны.
Последние 250 результатов этого сеанса; прежние счётчики хранятся до перезапуска. Результат относится к прошлому наблюдению, а не к текущей безопасности файла.
Слежение остановлено: выберите папку, а не весь диск.
Слежение остановлено: поддерживаются только постоянные локальные диски Windows.
Слежение остановлено: папки нет, она недоступна или не поддерживается.
Слежение остановлено: папка исчезла или была подменена.
Слежение остановлено: больше 1000 элементов. Выберите папку поменьше.
Слежение остановлено: непредвиденная ошибка. Покрытие не подтверждено.
Зашифрованная копия инцидента
Сохранить зашифрованную копию
Восстановить копию
Проверить копию
Подлинность контейнера и SHA-256 содержимого подтверждены. Незашифрованный файл не записан. Это не вывод о безопасности.
Создать зашифрованную копию выбранного результата после повторной проверки SHA-256? Экспериментальная функция, только для безвредных тестовых файлов. Оригинал остаётся на месте и может быть опасен. Он не помещается в карантин и не блокируется. До 16 МиБ. Без отправки и автоматического удаления.
Зашифрованная копия инцидента
Восстановленные данные (особое расширение)
Введите для этой копии уникальный пароль не короче 16 символов. Надёжно храните его; восстановить его нельзя.
Повторите пароль.
Пароли не совпадают. Копия не создана.
Введите пароль этой копии.
ВНИМАНИЕ: при восстановлении создаётся незашифрованный файл, который может быть опасен даже с особым расширением. Восстанавливайте только безвредные тестовые данные в изолированном месте. Не запускайте его, не давайте исполняемого расширения и не открывайте в другой программе. Оригинал и зашифрованная копия не удаляются.
Зашифрованная копия сохранена. Оригинал НЕ перемещён и не обезврежен. Оставьте свой антивирус включённым.
Содержимое восстановлено в новый файл .paker-recovered. НЕ запускайте и не открывайте этот файл. Зашифрованная копия не изменилась.
Выберите находку, подозрительный или тестовый результат с известным SHA-256 и размером до 16 МиБ.
Файл или контейнер слишком велик.
Содержимое или метаданные файла изменились после проверки. Проверьте его ещё раз перед сохранением.
Файл не удаётся безопасно прочитать. Копия не создана.
Путь или тип файла не поддерживается.
Выберите указанное расширение файла.
Конечный файл уже есть. Выберите другое имя. Ничего не перезаписано.
Не удалось создать файл без перезаписи. Проверьте свободное место и файловую систему. После прерванной записи может остаться временный файл.
Конечная папка или временный файл изменились. Операция остановлена.
Нет библиотеки шифрования. Установите проверенные дополнительные пакеты. Без шифрования ничего не сохраняется.
Пароль должен содержать от 16 до 1024 символов. Без шифрования ничего не сохраняется.
Зашифрованный контейнер неверен или не поддерживается.
Неверный пароль либо повреждённый или изменённый контейнер. Ничего не восстановлено.
Непредвиденная ошибка. Нет уверенности, что операция завершена.
Загрузить правила YARA
Отключить YARA
YARA настроена: {digest}…
YARA не настроена
Скомпилировать на компьютере этот файл правил, которому вы доверяете? Экспериментальная функция. Правила ASCII до 128 КиБ, без include и import. Проверяются файлы до 16 МиБ; совпадение нужно проверить, оно не подтверждает вредоносность.
Правила скомпилированы. Они действуют для следующих ручных проверок и слежения за папкой. Хеш определяет точное содержимое правил, а не их подлинность.
Ранее настроенные правила, если они были, не изменились.
Не удалось скомпилировать правила. Новый модуль не настроен.
Нет модуля YARA. Установите дополнительный пакет указанной версии в среду Python программы.
Версия YARA отличается от поддерживаемого дополнительного пакета.
Компиляция правил завершилась ошибкой или предупреждением.
Файл правил не поддерживается: только текст ASCII .yar/.yara, без import/include.
Файл правил пуст или больше 128 КиБ.
Файл правил недоступен, является ссылкой, не поддерживается или изменился.
Время компиляции правил истекло.
Совпадения локальных правил, не более 12
Ни одно выбранное правило не совпало; это не вывод о безопасности
Превышено ограничение размера YARA (16 МиБ)
Модуль недоступен
Версия модуля не поддерживается
Ошибка компиляции правил
Время процесса проверки истекло
Время проверки YARA истекло
Ошибка процесса проверки
Неверный ответ процесса проверки
Ошибка проверки YARA
Не удалось задать ограничения ресурсов
Неверные данные проверки
Подписанная база угроз
Импортировать подписанную базу
Подписанная база не настроена
Подписанная база повреждена или недоступна; проверки неполные
Подписанная база: v{sequence} · {count} хешей · действует до {expiry} · ключ {pin}…
Подписанная база v{sequence} сейчас недействительна ({expiry}); проверки неполные
Первый импорт устанавливает локальное доверие. Используйте только открытый ключ, отпечаток SHA-256 которого вы отдельно проверили у надёжного издателя. Не доверяйте отпечатку, полученному только вместе с базой. Официальный издатель Paker не настроен. Продолжить?
Выбрать открытый ключ Ed25519 (32 байта, без формата)
Введите отдельно проверенный отпечаток SHA-256 открытого ключа (64 шестнадцатеричные цифры).
Введите отдельно проверенный наименьший допустимый номер версии.
Выбрать подписанный манифест (JSON)
Выбрать отдельную подпись (64 байта)
Выбрать подписанные данные SHA-256 (TSV)
Проверить и сохранить на компьютере эту подписанную базу? Для следующих обновлений нужны тот же закреплённый ключ и больший номер версии. Без подключения к сети и автоматического удаления файлов.
База не импортирована. Проверьте файлы, закреплённый ключ, локальное состояние и права. Не удаляйте хранилище, чтобы обойти защиту от старых версий.
Отклонено: номер версии не больше или вне допустимых пределов.
Отклонено: ключ не соответствует отдельно проверенному отпечатку.
Отклонено: срок базы истёк, ещё не наступил или указан неверно.
Отклонено: неверная подпись.
Отклонено: данные индикаторов повреждены, пусты, повторяются или слишком велики.
Совпадение с подписанным хешем; проверьте, вредоносность не подтверждена
Нет совпадения с подписанным хешем; это не вывод о безопасности
Подписанная база повреждена или недоступна
Срок подписанной базы истёк или ещё не наступил
Обновить подписанную базу
Отменить загрузку
Сначала импортируйте локально проверенную базу и закрепите отдельно проверенный ключ её издателя.
Введите общедоступный адрес HTTPS надёжного издателя, оканчивающийся на /. Без учётных данных, параметров, перенаправлений и нестандартного порта. Ни один поставщик не задан.
Этот адрес HTTPS не поддерживается.
Загрузить из этого источника только manifest.json, manifest.sig и при необходимости indicators.tsv? Хеши файлов и личные данные не отправляются. Будут проверены закреплённый ключ, версия и подпись.
Новая подписанная база проверена и сохранена.
Подписанный манифест соответствует локальной версии; ничего не заменено.
Обновление не удалось или отменено. Непроверенные данные не применены. Состояние локальной базы показано ниже.
Включить на этот сеанс загрузку общедоступного списка предупреждений CERT Polska? Весь список загружается по HTTPS сейчас и каждые пять минут, пока программа открыта. Источник видит ваш IP-адрес и данные запроса; проверенные ссылки, сообщения, хеши и файлы не отправляются. Данные остаются в памяти. Программа не связана с CERT Polska и не рекомендована им.
Не удалось обновить
Файлы CVD и CLD противоречат друг другу
Дата базы в будущем
Папка сигнатур не указана
Заголовок базы отсутствует или неверен
База изменилась во время проверки
Paker читает только локальные заголовки. Эта проверка не доказывает их подлинность. Обновляйте надёжные базы официальным FreshClam. Отсутствие совпадений при старых, отсутствующих, неверных или изменённых данных означает неполную проверку, а не безопасность.
Достигнут предел обхода; остальные элементы (и пустые папки) не проверены
Папка изменилась во время обхода; проверка неполная
Пропущен офлайн-объект или объект в облаке
Ошибка дополнительного анализа
Неверный ответ дополнительного анализа
Достигнут предел вложенности папок
Использовать собственную папку сигнатур Paker? Да: создать или открыть локальное хранилище Paker (пока без сети). Нет: выбрать вашу надёжную базу. Отмена: ничего не менять.
Запустить официальный FreshClam из выбранной установки ClamAV? Он загрузит и проверит общедоступные сигнатуры в отдельной папке Paker для этого пользователя. Поставщик получает IP-адрес и данные соединения, а не ваши файлы или сообщения. После успеха и проверки даты Paker выберет эту папку. Ваша имеющаяся база не изменяется. Оставьте свой антивирус включённым.
Только на этот сеанс: проверка, когда Paker открыт и не занят, не чаще раза в шесть часов. После ошибки или обрыва сети попытки прекращаются на 24 часа, даже после перезапуска. Следующий сеанс снова запросит согласие.
FreshClam завершён успешно; выбрана база Paker
Ошибка обновления; база не переключена. Повтор через 24 ч.
Обновление не подтверждено; база не переключена. Повтор через 24 ч.
Ограничение поставщика; без попыток 24 ч.
Время обновления истекло; база не переключена.
Журнал обновления слишком длинный; база не переключена.
Идёт пауза между обновлениями; база не переключена.
Локальное хранилище повреждено или прервано; не изменено и не выбрано.
Ошибка локального процесса обновления; база не переключена.
Ошибка соединения FreshClam; база не переключена.
FreshClam не подтвердил базу; база не переключена.
FreshClam отклонил настройки; база не переключена.
Код завершения: {code}
Локальная диагностика: {detail}
Отменено; база не переключена.
Обновление доступно только в Windows.
Проверка процессов
Экспериментальная проверка процессов Windows. Примерно каждые пять секунд читает имена процессов и доступные пути программ. Не читает память, командные строки и содержимое файлов. Не блокирует и не останавливает программы. Оставьте свой антивирус включённым.
Начать проверку
Остановить и очистить
Проверка выключена
Получаем первый список…
Остановка…
Последний список · наблюдение активно (без защиты доступа)
Начать локальную проверку процессов на этот сеанс? Имена, идентификаторы и доступные пути будут видны в этом окне. Данные и до 50 кратких сигналов остаются в памяти, не отправляются и не сохраняются, а после остановки стираются. Некоторые процессы могут быть недоступны или работать слишком недолго.
PID
Имя программы
Сигналы
Наблюдение
Выберите процесс, чтобы увидеть его путь и сигналы.
Стоит проверить
Ограниченные данные
Нет сигналов
Замечен
Замечен впервые
Путь программы недоступен
Данные неполные.
Сигнал не означает обнаружение угрозы. Отсутствие сигналов не означает безопасность.
Имя совпадает с известной программой удалённой помощи. Она может быть законной; не давайте удалённый доступ неожиданному собеседнику.
Программа находится в папке временных файлов.
Программа находится в стандартной папке загрузок.
Имя похоже на системный процесс, но программа вне обычных папок Windows; проверьте её отдельно.
Замечено: {observed} · Стоит проверить: {flagged} · Ограниченные данные: {limited}
Достигнут предел списка
Время чтения метаданных истекло
Не удалось прочитать список процессов. Проверка остановлена; покрытия нет.
Проверка процессов доступна только в Windows.
Проверить выбранный файл
Проверить выбранными локальными модулями только указанную программу на диске? Прежние результаты будут заменены. Paker сверяет процесс и путь до и после чтения; память не проверяется.
Проверка недоступна: идёт другая операция или наблюдение уже неактуально.
Имя или PID
Все наблюдения
Только с сигналами
Новые наблюдения
Ограниченные данные
Текущий список
Последние сигналы (сеанс)
Возраст
Сигналы
{seconds} с назад
Видно: {count}
Список уже неактуален; дождитесь нового наблюдения.
В имени программы перед .exe стоит расширение документа, изображения или архива. Проверьте настоящий тип файла.
Программа находится в папке автозагрузки Windows. Это подсказка о месте, а не доказательство постоянного запуска.
Удалённая помощь
Временная папка
Загрузки
Имя как у системного
.exe под видом документа
Папка автозагрузки
Процесс или путь уже неактуален; результат неполный.
Встроенные правила YARA · сигналы для проверки
Встроенные правила YARA недоступны; проверьте установку.
Включить встроенные правила YARA
Выбирайте только официально установленный ClamAV. Модуль и дополнительный FreshClam работают с вашими правами.
Выбрать надёжный clamscan
Выбрать папку сигнатур ClamAV
Не удалось подключить модуль:""",
"tr": """Şüpheli iletiyi denetle
Açık dolandırıcılık işaretleri: durun
Bu iletiyi doğrulayın
Bilinen hiçbir kurala uymuyor; bu bir güvence değildir
Sahte bağlantılara karşı yapay zekâ koruması
Yalnızca arşiv üst verileri. İmza doğrulanmadı. Hiçbir şey çıkarılmadı veya çalıştırılmadı. Uyarı olmasa da dosyanın güvenli olup olmadığı bilinmez.
APK yapısı geçersiz, desteklenmiyor veya incelenemedi.
Parola yöneticisi (test sürümü)
Deneyseldir, bağımsız denetimden geçmedi. Yalnızca uydurma veriler kullanın. Dosyalar bilgisayarda şifrelenir; eski kopyaların üzerine asla yazılmaz. Çalışma kopyası 5 dakika işlem yapılmazsa silinir; bir sistem penceresi açıksa sonucu yok sayılır ve ardından kasa kapanır. Kaydedilmemiş değişiklikler kaybolur.
Şifreli kasayı aç
Yeni kasa
Yeni şifreli kopya kaydet
Kilitle ve kapat
Yeni kayıt
Kaydı uygula
Kaydı kaldır
Kayıt adı
Kullanıcı adı
Web sitesi (yalnızca metin)
Parola
15 saniye göster
Parola oluştur
Ana parola (16–1024 karakter). Benzersiz bir test parolası kullanın.
Ana parolayı yineleyin
Parolalar aynı değil.
Kaydedilmemiş değişiklikler kaybolacak. Devam edilsin mi?
Seçilen kayıt bu çalışma kopyasından kaldırılsın mı? Var olan şifreli dosyalar değişmez.
Kaydetmeden önce geçerli kaydı uygulayın veya temizleyin.
Geçersiz kayıt veya boyut sınırı aşıldı. Ad ve parola zorunludur.
Kasa işlemi başarısız. Parolayı, dosya türünü ve konumu denetleyin. Var olan hiçbir dosyanın üzerine yazılmadı.
Bu adda bir dosya zaten var. Yeni bir ad seçin; eski kopyalar korunur.
İsteğe bağlı şifreleme kitaplığı yok. requirements-vault.txt dosyasına bakın. Şifreleme olmadan hiçbir şey kaydedilmez.
Yeni şifreli kopya kaydedildi. Bir test yedeği saklayın; parola kurtarılamaz.
Kasa işlem yapılmadığı için kapandı. Kaydedilmemiş değişiklikler atıldı.
Otomatik kilit: {seconds} sn
Kayıtlar: {count} / 200
Uygulanmamış geçerli kayıt atılsın mı?
Şifreli kasalar
Klasör izleme
Deneysel ek koruma. Bu pencere açıkken, yalnızca seçtiğiniz tek klasörün doğrudan içindeki dosyaları denetler. Programları engellemez, hiçbir şeyi karantinaya almaz veya silmez. Antivirüsünüzü açık bırakın.
Klasör seçilmedi.
ClamAV yok: özetler ve dosya işaretleri
Klasör seç
İzlemeyi başlat
İzlemeyi durdur
Bu klasörün doğrudan içindeki var olan, yeni ve değişen dosyalar izlenip okunsun mu? Alt klasörler, bağlantılar ve çevrimdışı öğeler atlanır. Sınır: 1000 öğe, dosya başına 64 MiB. Gönderme ve otomatik silme yoktur. İstediğiniz zaman durdurabilirsiniz.
Başlatılıyor; kapsam henüz doğrulanmadı
İzleme etkin: düzenli denetim, çalıştırmadan önce engelleme yok
İzleme durduruldu
Durduruluyor; süren işlem bekleniyor
Son gözlem: {files} dosya · {pending} sırada · {waiting} hâlâ değişiyor · {omitted} atlandı · {retrying} sonra yeniden
Sonuçlar: {total} · Uyarı/test: {alerts} · Bilinmeyen/eksik/atlanan: {incomplete}
İzleme etkin değil; önceki sonuçlar artık güncel değil.
Bu oturumun son 250 sonucu; önceki sayaçlar yeniden başlatmaya kadar korunur. Sonuç geçmiş bir gözleme aittir, dosyanın şu anki güvenliğini göstermez.
İzleme durdu: tüm sürücüyü değil, bir klasör seçin.
İzleme durdu: yalnızca sabit yerel Windows sürücüleri desteklenir.
İzleme durdu: klasör yok, erişilemiyor veya desteklenmiyor.
İzleme durdu: klasör kayboldu veya değiştirildi.
İzleme durdu: 1000’den fazla öğe var. Daha küçük bir klasör seçin.
İzleme durdu: beklenmeyen hata. Kapsam doğrulanmadı.
Şifreli olay kopyası
Şifreli kopya kaydet
Kopyayı kurtar
Kopyayı doğrula
Kapsayıcının gerçekliği ve içeriğin SHA-256 özeti doğrulandı. Şifresiz dosya yazılmadı. Bu bir güvenlik kararı değildir.
SHA-256 yeniden denetlendikten sonra seçilen sonucun şifreli kopyası oluşturulsun mu? Deneyseldir, yalnızca zararsız test dosyaları içindir. Özgün dosya yerinde kalır ve hâlâ tehlikeli olabilir. Karantinaya alınmaz ve engellenmez. En çok 16 MiB. Gönderme ve otomatik silme yoktur.
Şifreli olay kopyası
Kurtarılan veriler (özel uzantı)
Bu kopya için en az 16 karakterlik benzersiz bir parola girin. Güvenle saklayın; parola kurtarılamaz.
Parolayı yineleyin.
Parolalar aynı değil. Kopya oluşturulmadı.
Bu kopyanın parolasını girin.
UYARI: kurtarma, özel uzantıyla bile tehlikeli olabilecek şifresiz bir dosya oluşturur. Yalnızca zararsız test verilerini yalıtılmış bir yerde kurtarın. Dosyayı çalıştırmayın, çalıştırılabilir uzantı vermeyin ve başka uygulamada açmayın. Özgün dosya ve şifreli kopya silinmez.
Şifreli kopya kaydedildi. Özgün dosya TAŞINMADI ve zararsız hâle getirilmedi. Antivirüsünüzü açık bırakın.
İçerik yeni bir .paker-recovered dosyasına kurtarıldı. Bu dosyayı ÇALIŞTIRMAYIN ve açmayın. Şifreli kopya değişmedi.
SHA-256 özeti bilinen, en çok 16 MiB boyutunda bir tespit, şüpheli sonuç veya test sonucu seçin.
Dosya veya kapsayıcı çok büyük.
Dosyanın içeriği veya üst verileri taramadan sonra değişti. Kaydetmeden önce yeniden tarayın.
Bu dosya güvenle okunamıyor. Kopya oluşturulmadı.
Yol veya dosya türü desteklenmiyor.
Belirtilen dosya uzantısını seçin.
Hedef dosya zaten var. Başka bir ad seçin. Hiçbir şeyin üzerine yazılmadı.
Dosya, üzerine yazmadan oluşturulamadı. Boş alanı ve dosya sistemini denetleyin. Yarıda kalan yazma geçici bir dosya bırakabilir.
Hedef klasör veya geçici dosya değişti. İşlem durduruldu.
Şifreleme kitaplığı yok. Sınanmış isteğe bağlı paketleri kurun. Şifreleme olmadan hiçbir şey kaydedilmez.
Parola 16 ile 1024 karakter arasında olmalıdır. Şifreleme olmadan hiçbir şey kaydedilmez.
Şifreli kapsayıcı geçersiz veya desteklenmiyor.
Parola yanlış ya da kapsayıcı bozuk veya değiştirilmiş. Hiçbir şey kurtarılmadı.
Beklenmeyen hata. İşlemin tamamlandığı kesin değil.
YARA kurallarını yükle
YARA bağlantısını kes
YARA ayarlandı: {digest}…
YARA ayarlanmadı
Güvendiğiniz bu kural dosyası bilgisayarda derlensin mi? Deneyseldir. En çok 128 KiB ASCII kurallar, include ve import yok. 16 MiB’a kadar dosyalar denetlenir; eşleşme incelenmelidir, zararlı yazılımı kesinleştirmez.
Kurallar derlendi. Sonraki elle taramalarda ve klasör izlemede geçerlidir. Özet, kuralların gerçekliğini değil, tam içeriğini belirtir.
Daha önce ayarlanan kurallar (varsa) değişmedi.
Kurallar derlenemedi. Yeni motor ayarlanmadı.
YARA motoru yok. Belirtilen sürümdeki isteğe bağlı paketi programın Python ortamına kurun.
YARA sürümü, desteklenen isteğe bağlı paketten farklı.
Kuralların derlenmesi hata veya uyarı verdi.
Kural dosyası desteklenmiyor: yalnızca ASCII metin .yar/.yara, import/include yok.
Kural dosyası boş veya 128 KiB’tan büyük.
Kural dosyasına erişilemiyor, dosya bir bağlantı, desteklenmiyor veya değişmiş.
Kuralların derlenmesi süre sınırını aştı.
Yerel kural eşleşmeleri; en çok 12 gösterilir
Seçilen kurallardan hiçbiri uymuyor; bu bir güvenlik kararı değildir
YARA boyut sınırı aşıldı (16 MiB)
Motor kullanılamıyor
Motor sürümü desteklenmiyor
Kurallar derlenemedi
Tarama işlemi süre sınırını aştı
YARA taraması süre sınırını aştı
Tarama işlemi başarısız
Tarama işleminden geçersiz yanıt
YARA taraması başarısız
Kaynak sınırları ayarlanamadı
Geçersiz tarama verisi
İmzalı tehdit veritabanı
İmzalı veritabanını içe aktar
İmzalı veritabanı ayarlanmadı
İmzalı veritabanı geçersiz veya erişilemiyor; taramalar eksik
İmzalı veritabanı: v{sequence} · {count} özet · geçerlilik sonu {expiry} · anahtar {pin}…
İmzalı veritabanı v{sequence} şu anda geçerli değil ({expiry}); taramalar eksik
İlk içe aktarma yerel güveni oluşturur. Yalnızca SHA-256 parmak izini güvenilir bir yayıncıdan ayrıca doğruladığınız açık anahtarı kullanın. Yalnızca veritabanıyla birlikte gelen parmak izine güvenmeyin. Resmî bir Paker yayıncısı ayarlanmadı. Devam edilsin mi?
Ham Ed25519 açık anahtarını seç (32 bayt)
Açık anahtarın ayrıca doğrulanmış SHA-256 parmak izini girin (64 onaltılık basamak).
Ayrıca doğrulanmış en düşük kabul edilebilir sürüm numarasını girin.
İmzalı bildirimi seç (JSON)
64 baytlık ayrı imzayı seç
İmzalı SHA-256 verilerini seç (TSV)
Bu imzalı veritabanı doğrulanıp bilgisayara kaydedilsin mi? Sonraki güncellemeler aynı sabitlenmiş anahtarı ve daha yüksek bir sürüm numarası ister. Ağ bağlantısı ve otomatik dosya silme yoktur.
Veritabanı içe aktarılmadı. Dosyaları, sabitlenmiş anahtarı, yerel durumu ve izinleri denetleyin. Eski sürüm korumasını aşmak için depoyu silmeyin.
Reddedildi: sürüm numarası daha yüksek değil veya izin verilen aralığın dışında.
Reddedildi: anahtar, ayrıca doğrulanmış parmak iziyle uyuşmuyor.
Reddedildi: veritabanının süresi dolmuş, henüz başlamamış veya geçerlilik aralığı yanlış.
Reddedildi: geçersiz imza.
Reddedildi: gösterge verileri bozuk, boş, yinelenmiş veya çok büyük.
İmzalı özet eşleşti; inceleyin, zararlı yazılım kesinleşmedi
Eşleşen imzalı özet yok; bu bir güvenlik kararı değildir
İmzalı veritabanı geçersiz veya erişilemiyor
İmzalı veritabanının süresi dolmuş veya henüz başlamamış
İmzalı veritabanını güncelle
İndirmeyi iptal et
Önce bilgisayarda doğrulanmış bir veritabanını içe aktarın ve yayıncısının ayrıca doğrulanmış anahtarını sabitleyin.
Güvenilir yayıncınızın / ile biten herkese açık HTTPS adresini girin. Kimlik bilgisi, parametre, yönlendirme ve özel bağlantı noktası olmasın. Önceden tanımlı sağlayıcı yoktur.
Bu HTTPS adresi desteklenmiyor.
Bu kaynaktan yalnızca manifest.json, manifest.sig ve gerekirse indicators.tsv indirilsin mi? Dosya özetleri ve özel veriler gönderilmez. Sabitlenmiş anahtar, sürüm ve imza denetlenir.
Yeni imzalı veritabanı doğrulandı ve kaydedildi.
İmzalı bildirim yerel sürümle aynı; hiçbir şey değiştirilmedi.
Güncelleme başarısız oldu veya iptal edildi. Doğrulanmamış veriler etkinleştirilmedi. Yerel veritabanının durumu aşağıdadır.
Bu oturum için CERT Polska’nın herkese açık uyarı listesi indirilsin mi? Tüm liste HTTPS ile şimdi ve program açık kaldıkça her beş dakikada bir indirilir. Kaynak IP adresinizi ve istek bilgilerini görür; denetlenen bağlantılar, iletiler, özetler ve dosyalar gönderilmez. Veriler bellekte kalır. Programın CERT Polska ile bağı yoktur ve onun tarafından önerilmemiştir.
Yenileme başarısız
CVD ve CLD dosyaları çelişiyor
Veritabanının tarihi gelecekte
İmza klasörü belirtilmedi
Veritabanı üst bilgisi yok veya geçersiz
Veritabanı tarama sırasında değişti
Paker yalnızca yerel üst bilgileri okur. Bu denetim onların gerçekliğini kanıtlamaz. Güvenilir veritabanlarını resmî FreshClam ile güncel tutun. Eski, eksik, geçersiz veya değişmiş verilerle eşleşme çıkmaması güvenli olduğu değil, taramanın eksik olduğu anlamına gelir.
Gezinme sınırına ulaşıldı; kalan öğeler (boş klasörler dâhil) incelenmedi
Klasör gezinme sırasında değişti; tarama eksik
Çevrimdışı veya buluttaki öğe atlandı
İsteğe bağlı çözümleme başarısız
İsteğe bağlı çözümlemeden geçersiz yanıt
Klasör derinliği sınırına ulaşıldı
Paker’ın kendi imza klasörü kullanılsın mı? Evet: yerel Paker deposunu oluştur veya aç (henüz ağ yok). Hayır: var olan güvenilir veritabanınızı seçin. İptal: hiçbir şeyi değiştirme.
Seçilen ClamAV kurulumundaki resmî FreshClam çalıştırılsın mı? Herkese açık imzaları bu kullanıcıya ait ayrı bir Paker klasörüne indirip sınar. Sağlayıcı IP adresinizi ve bağlantı bilgilerini alır; dosyalarınızı veya iletilerinizi almaz. Başarılı olursa ve tarih güncelse Paker bu klasörü seçer. Var olan veritabanınız değişmez. Antivirüsünüzü açık bırakın.
Yalnızca bu oturumda: Paker açık ve boştayken, en çok altı saatte bir denetim. Ağ hatası veya kesintiden sonra denemeler, yeniden başlatılsa bile 24 saat durur. Sonraki oturum yeniden izin ister.
FreshClam başarılı; Paker veritabanı seçildi
Güncelleme başarısız; veritabanı değişmedi. 24 saat sonra yeniden.
Güncelleme doğrulanmadı; veritabanı değişmedi. 24 saat sonra yeniden.
Sağlayıcı kısıtlaması; 24 saat yeni deneme yok.
Güncelleme süresi doldu; veritabanı değişmedi.
Güncelleme günlüğü çok uzun; veritabanı değişmedi.
Güncellemeler arası bekleme sürüyor; veritabanı değişmedi.
Yerel depo geçersiz veya yarıda kalmış; değiştirilmedi ve seçilmedi.
Yerel güncelleme işlemi başarısız; veritabanı değişmedi.
FreshClam bağlantısı başarısız; veritabanı değişmedi.
FreshClam veritabanını doğrulamadı; veritabanı değişmedi.
FreshClam ayarları reddetti; veritabanı değişmedi.
Çıkış kodu: {code}
Yerel tanılama: {detail}
İptal edildi; veritabanı değişmedi.
Güncelleme yalnızca Windows’ta var.
İşlem denetimi
Windows işlemlerinin deneysel denetimi. Yaklaşık beş saniyede bir işlem adlarını ve erişilebilen program yollarını okur. Belleği, komut satırlarını veya dosya içeriğini okumaz. Uygulamaları engellemez veya durdurmaz. Antivirüsünüzü açık bırakın.
Denetimi başlat
Durdur ve temizle
Denetim kapalı
İlk liste alınıyor…
Durduruluyor…
Son liste · gözlem etkin (erişim koruması yok)
Bu oturum için yerel işlem denetimi başlatılsın mı? Adlar, kimlikler ve erişilebilen yollar bu pencerede görünür. Veriler ve en çok 50 kısa işaret bellekte kalır, gönderilmez veya kaydedilmez, durdurunca silinir. Bazı işlemlere erişilemeyebilir veya çok kısa sürebilirler.
PID
Program adı
İşaretler
Gözlem
Yolunu ve işaretlerini görmek için bir işlem seçin.
İncelemeye değer
Sınırlı veri
İşaret yok
Gözlendi
Yeni gözlendi
Program yolu yok
Veriler eksik.
İşaret bir tespit değildir. İşaret olmaması güvenli olduğu anlamına gelmez.
Ad, bilinen bir uzaktan destek aracıyla uyuşuyor. Meşru olabilir; beklenmedik arayanlara uzaktan erişim vermeyin.
Program geçici dosyalar klasöründe.
Program varsayılan İndirilenler klasöründe.
Ad sistem işlemine benziyor, ancak program olağan Windows klasörlerinin dışında; ayrıca doğrulayın.
Gözlenen: {observed} · İncelenecek: {flagged} · Sınırlı veri: {limited}
Liste sınırına ulaşıldı
Üst veri okuma süresi doldu
İşlem listesi okunamadı. Denetim durdu; kapsam yok.
İşlem denetimi yalnızca Windows’ta var.
Seçilen dosyayı tara
Diskteki belirtilen program, seçilen yerel motorlarla tek başına taransın mı? Önceki sonuçların yerini alır. Paker okumadan önce ve sonra işlemi ve yolu denetler; bellek taranmaz.
Tarama yapılamıyor: başka bir işlem sürüyor veya gözlem artık güncel değil.
Ad veya PID
Tüm gözlemler
Yalnızca işaretliler
Yeni gözlemler
Sınırlı veri
Güncel liste
Son işaretler (oturum)
Yaş
İşaretler
{seconds} sn önce
Görünen: {count}
Liste artık güncel değil; yeni gözlemi bekleyin.
Program adında .exe’den önce belge, resim veya arşiv uzantısı var. Gerçek dosya türünü denetleyin.
Program Windows Başlangıç klasöründe. Bu bir konum ipucudur, sürekli başlatıldığının kanıtı değildir.
Uzaktan destek
Geçici klasör
İndirilenler
Sisteme benzer ad
Belgeye benzer .exe
Başlangıç klasörü
İşlem veya yol artık güncel değil; sonuç eksik.
Hazır YARA kuralları · incelenecek işaretler
Hazır YARA kuralları yok; kurulumu denetleyin.
Hazır YARA kurallarını aç
Yalnızca resmî olarak kurulmuş ClamAV’ı seçin. Motor ve isteğe bağlı FreshClam sizin izinlerinizle çalışır.
Güvenilir clamscan seç
ClamAV imza klasörünü seç
Motor bağlanamıyor:""",
"zh": """检查可疑消息
有明显的诈骗迹象：请先停下
请核实这条消息
没有符合已知规则；这并不保证安全
AI 虚假链接防护
仅检查压缩包元数据。未验证签名。没有解压或运行任何内容。即使没有提示，也无法确定文件是否安全。
APK 结构无效、不受支持或无法检查。
密码管理器（测试版）
实验性功能，未经独立审计。请只使用虚构数据。文件在本机加密，绝不覆盖旧副本。闲置 5 分钟后会清除工作副本；如果当时有系统对话框打开，其结果会作废，随后密码库关闭。未保存的更改会丢失。
打开加密密码库
新建密码库
保存新的加密副本
锁定并关闭
新建条目
应用条目
移除条目
条目名称
用户名
网站（仅文本）
密码
显示 15 秒
生成密码
主密码（16–1024 个字符）。请使用独特的测试密码。
再次输入主密码
两次输入的密码不一致。
未保存的更改将丢失。要继续吗？
要从此工作副本中移除所选条目吗？已有的加密文件不会改变。
保存前请先应用或清空当前条目。
条目无效或超出大小限制。名称和密码为必填项。
密码库操作失败。请检查密码、文件类型和位置。没有覆盖任何已有文件。
已有同名文件。请换一个名称；旧副本会保留。
缺少可选的加密库。请参阅 requirements-vault.txt。没有加密就不会保存任何内容。
已保存新的加密副本。请保留测试备份；密码无法找回。
密码库因闲置已关闭。未保存的更改已丢弃。
{seconds} 秒后自动锁定
条目：{count} / 200
要丢弃当前未应用的条目吗？
加密密码库
文件夹监控
实验性附加防护。此窗口打开期间，检查您所选的一个文件夹中直接存放的文件。不会阻止程序运行，不会隔离或删除任何内容。请保持杀毒软件开启。
未选择文件夹。
没有 ClamAV：仅哈希值和文件特征
选择文件夹
开始监控
停止监控
要监控并读取此文件夹中直接存放的已有、新增和更改的文件吗？子文件夹、链接和离线项目会跳过。上限：1000 个项目，每个文件 64 MiB。不会上传，也不会自动删除。您可以随时停止。
正在启动；尚未确认监控范围
监控中：定期检查，不会在运行前拦截
监控已停止
正在停止；等待当前操作完成
上次观察：{files} 个文件 · {pending} 个排队 · {waiting} 个仍在变化 · {omitted} 个已跳过 · {retrying} 个稍后重试
扫描结果：{total} · 警告/测试：{alerts} · 未知/不完整/跳过：{incomplete}
监控未运行；之前的结果已过时。
本次运行的最近 250 条结果；更早的计数保留到重新启动。结果针对过去的观察，并不代表文件现在是否安全。
监控已停止：请选择文件夹，而不是整个磁盘。
监控已停止：仅支持 Windows 本地固定磁盘。
监控已停止：文件夹不存在、无法访问或不受支持。
监控已停止：文件夹已消失或被替换。
监控已停止：超过 1000 个项目。请选择较小的文件夹。
监控已停止：发生意外错误。未确认监控范围。
加密事件副本
保存加密副本
恢复副本
验证副本
已验证容器的真实性和内容的 SHA-256。没有写入未加密文件。这不是安全结论。
要在重新核对 SHA-256 后为所选结果创建加密副本吗？实验性功能，仅用于无害的测试文件。原文件留在原处，仍可能有危险。这不会隔离或阻止原文件。最大 16 MiB。不会上传，也不会自动删除。
加密事件副本
已恢复的数据（特殊扩展名）
请为此副本输入至少 16 个字符的独特密码。请妥善保管；密码无法找回。
再次输入密码。
两次输入的密码不一致。未创建副本。
请输入此副本的密码。
警告：恢复内容会生成未加密文件，即使扩展名特殊也可能有危险。请只在隔离的位置恢复无害的测试数据。不要运行它，不要改成可执行扩展名，也不要用其他程序打开。原文件和加密副本不会被删除。
已保存加密副本。原文件没有被移动，也没有变得安全。请保持杀毒软件开启。
内容已恢复到新的 .paker-recovered 文件。请勿运行或打开该文件。加密副本没有改变。
请选择已知 SHA-256 且不超过 16 MiB 的检测、可疑或测试结果。
文件或容器过大。
扫描后文件的内容或元数据已更改。请在保存前重新扫描。
无法安全读取此文件。未创建副本。
不支持该路径或文件类型。
请选择指定的文件扩展名。
目标文件已存在。请换一个名称。没有覆盖任何内容。
无法在不覆盖的情况下创建文件。请检查可用空间和文件系统。写入中断可能会留下临时文件。
目标文件夹或临时文件已更改。操作已停止。
缺少加密库。请安装经过测试的可选软件包。没有加密就不会保存任何内容。
密码必须为 16 到 1024 个字符。没有加密就不会保存任何内容。
加密容器无效或不受支持。
密码错误，或容器已损坏或被更改。没有恢复任何内容。
发生意外错误。无法保证操作已完成。
加载 YARA 规则
断开 YARA
YARA 已配置：{digest}…
YARA 未配置
要在本机编译这个您信任的规则文件吗？实验性功能。ASCII 规则，最大 128 KiB，不允许 include 和 import。检查不超过 16 MiB 的文件；命中需要核查，并不确认是恶意软件。
规则已编译。将用于之后的手动扫描和文件夹监控。哈希值标识规则的确切内容，不代表其真实性。
之前配置的规则（如有）保持不变。
无法编译规则。未配置新引擎。
缺少 YARA 引擎。请在程序的 Python 环境中安装指定版本的可选软件包。
YARA 版本与受支持的可选软件包不同。
编译规则文件时出现错误或警告。
不支持该规则文件：仅限 ASCII 文本 .yar/.yara，不含 import/include。
规则文件为空或超过 128 KiB。
规则文件无法访问、是链接、不受支持或已更改。
编译规则超时。
符合本地规则；最多显示 12 条
没有符合所选规则；这不是安全结论
超出 YARA 大小限制（16 MiB）
引擎不可用
不支持该引擎版本
规则编译失败
扫描进程超时
YARA 扫描超时
扫描进程失败
扫描进程的响应无效
YARA 扫描失败
无法设置资源限制
扫描数据无效
已签名的威胁数据库
导入已签名的数据库
未配置已签名的数据库
已签名的数据库无效或无法访问；扫描不完整
已签名的数据库：v{sequence} · {count} 个哈希值 · 有效期至 {expiry} · 密钥 {pin}…
已签名的数据库 v{sequence} 当前无效（{expiry}）；扫描不完整
首次导入会建立本地信任。请只使用您已通过其他途径向可信发布者核实过 SHA-256 指纹的公钥。不要相信仅随数据库一起提供的指纹。尚未配置 Paker 官方发布者。要继续吗？
选择原始 Ed25519 公钥（32 字节）
请输入已另行核实的公钥 SHA-256 指纹（64 位十六进制数字）。
请输入已另行核实的最低可接受版本号。
选择已签名的清单（JSON）
选择单独的 64 字节签名
选择已签名的 SHA-256 数据（TSV）
要验证此已签名的数据库并保存到本机吗？以后的更新需要相同的固定密钥和更高的版本号。不会连接网络，也不会自动删除文件。
数据库未导入。请检查文件、固定密钥、本地状态和权限。不要为了绕过旧版本保护而删除存储。
已拒绝：版本号没有更高，或超出允许范围。
已拒绝：密钥与另行核实的指纹不符。
已拒绝：数据库已过期、尚未生效或有效期不正确。
已拒绝：签名无效。
已拒绝：指标数据格式错误、为空、重复或过大。
与已签名的哈希值相符；需要核查，未确认是恶意软件
没有相符的已签名哈希值；这不是安全结论
已签名的数据库无效或无法访问
已签名的数据库已过期或尚未生效
更新已签名的数据库
取消下载
请先导入在本机验证过的数据库，并固定另行核实的发布者密钥。
请输入可信发布者的公开 HTTPS 基础地址，以 / 结尾。不能含凭据、参数、重定向或非标准端口。没有预设提供方。
不支持此 HTTPS 地址。
要从此来源仅下载 manifest.json、manifest.sig，并在需要时下载 indicators.tsv 吗？不会上传文件哈希值或私人数据。将检查固定密钥、版本和签名。
新的已签名数据库已验证并保存。
已签名的清单与本地版本一致；没有替换任何内容。
更新失败或已取消。没有启用未经验证的数据。本地数据库状态见下方。
要在本次运行中启用 CERT Polska 公开警告名单的下载吗？现在会通过 HTTPS 下载整个名单，程序打开期间每五分钟下载一次。来源能看到您的 IP 地址和请求信息；不会发送检查过的链接、消息、哈希值或文件。数据只保留在内存中。本程序与 CERT Polska 无关联，也未获其推荐。
刷新失败
CVD 和 CLD 文件冲突
数据库日期在未来
未指定特征库文件夹
数据库文件头缺失或无效
扫描期间数据库已更改
Paker 只读取本地文件头。此检查不能证明其真实性。请用官方 FreshClam 保持可信数据库为最新。数据过旧、缺失、无效或已更改时没有命中，表示扫描不完整，而不是安全。
已达到遍历上限；其余项目（包括空文件夹）未检查
遍历期间文件夹已更改；扫描不完整
已跳过离线或云端项目
可选分析失败
可选分析的响应无效
已达到文件夹深度上限
要使用 Paker 自己的特征库文件夹吗？是：创建或打开 Paker 本地存储（暂不联网）。否：选择您已有的可信数据库。取消：不作更改。
要运行所选 ClamAV 安装中的官方 FreshClam 吗？它会把公开特征库下载到此用户单独的 Paker 文件夹并进行测试。提供方会收到 IP 地址和连接信息，不会收到您的文件或消息。成功并核对日期后，Paker 会选用该文件夹。您已有的数据库不会被修改。请保持杀毒软件开启。
仅限本次运行：在 Paker 打开且空闲时检查，最多每六小时一次。网络出错或中断后，24 小时内不再尝试，重新启动后也一样。下次运行需要重新同意。
FreshClam 成功；已选用 Paker 数据库
更新失败；未切换。24 小时后重试。
更新未确认；未切换。24 小时后重试。
提供方限制；24 小时内不重试。
更新超时；未切换。
更新日志过长；未切换。
仍在两次更新的等待期内；未切换。
本地存储无效或中断；未修改也未切换。
本地更新进程失败；未切换。
FreshClam 连接失败；未切换。
FreshClam 未通过数据库验证；未切换。
FreshClam 拒绝了配置；未切换。
退出代码：{code}
本地诊断：{detail}
已取消；未切换。
更新功能仅适用于 Windows。
进程检查
实验性的 Windows 进程检查。大约每五秒读取一次进程名称和可访问的程序路径。不读取内存、命令行或文件内容。不会阻止或停止程序。请保持杀毒软件开启。
开始检查
停止并清除
检查已关闭
正在获取第一份列表…
正在停止…
最近的列表 · 观察中（不提供访问防护）
要在本次运行中启动本地进程检查吗？此窗口会显示进程名称、标识符和可访问的程序路径。数据和最多 50 条简短提示只保留在内存中，不会上传或保存，停止时清除。有些进程可能无法访问或运行时间太短。
PID
程序名称
提示
观察
选择一个进程以查看其路径和提示。
建议检查
信息有限
没有提示
已观察到
新观察到
程序路径不可用
信息不完整。
提示不等于检测到威胁。没有提示也不代表安全。
名称与已知的远程协助工具相符。这类工具可能是正当的；不要让意外来电者远程访问。
程序位于临时文件夹中。
程序位于默认的下载文件夹中。
名称像系统进程，但程序不在常见的 Windows 文件夹中；请另行核实。
已观察：{observed} · 建议检查：{flagged} · 信息有限：{limited}
已达到列表上限
读取元数据超时
无法读取进程列表。检查已停止；没有覆盖范围。
进程检查仅适用于 Windows。
扫描所选文件
要用所选本地引擎仅扫描磁盘上指定的程序文件吗？这会替换之前的扫描结果。Paker 在读取前后核对进程和路径；不会扫描内存。
无法扫描：另一操作正在进行，或该观察已过时。
名称或 PID
全部观察
仅有提示的
新的观察
信息有限
当前列表
最近的提示（本次运行）
时间
提示
{seconds} 秒前
显示：{count}
列表已过时；请等待新的观察。
程序名称在 .exe 之前带有文档、图片或压缩包扩展名。请检查实际文件类型。
程序位于 Windows 启动文件夹中。这只是位置提示，不能证明它会持续启动。
远程协助
临时文件夹
下载
类似系统的名称
类似文档的 .exe
启动文件夹
进程或路径已过时；结果不完整。
内置 YARA 规则 · 供检查的提示
内置 YARA 规则不可用；请检查安装。
启用内置 YARA 规则
请只选择官方安装的 ClamAV。引擎和可选的 FreshClam 以您的权限运行。
选择可信的 clamscan
选择 ClamAV 特征库文件夹
无法连接引擎：""",
}
assert all(len(text.split("\n")) == len(KEYS) for text in TEXTS.values())
