"""Translations of the main screens for the 12 languages beyond Polish and English.

Keys missing here fall back to English. Placeholders are checked by the tests.
GPL-3.0-only.
"""
from .i18n_tools import KEYS as _TOOL_KEYS, TEXTS as _TOOL_TEXTS

KEYS = """auto_title
auto_enable
auto_disable
auto_retry
auto_consent
clam_update_engine_setup
clam_update_engine_setup_failed
ui_closing
warning
engine_off
scam_invalid
scam_blik_request
scam_blik_pressure
scam_remote_access_request
scam_remote_access_pressure
scam_family_emergency
scam_family_emergency_context
scam_bank_impersonation
scam_new_number_payment
scam_new_number_context
scam_coercive_payment
scam_credential_request
scam_credential_pressure
scam_account_warning
scam_delivery_payment_link
scam_delivery_link
scam_investment_pressure
scam_investment_promise
scam_account_link
scam_marketplace_payment
scam_safe_account_transfer
scam_tax_refund
scam_utility_cutoff
scam_fine_demand
scam_subscription_lure
scam_employment_fee
scam_prize_fee
scam_advance_loan
scam_recovery_fee
scam_gift_card
scam_invoice_redirect
scam_boss_pressure
scam_mfa_approval
scam_sim_takeover
scam_qr_payment
scam_romance_money
scam_medical_payment
scam_customs_fee
scam_fake_security_app
scam_guidance
scam_action_delivery
scam_action_investment
scam_action_account
scam_action_family
scam_action_remote
scam_action_credential
scam_action_coercion
scam_action_marketplace_payment
scam_action_safe_account_transfer
scam_action_tax_refund
scam_action_utility_cutoff
scam_action_fine_demand
scam_action_subscription_lure
scam_action_employment_fee
scam_action_prize_fee
scam_action_advance_loan
scam_action_recovery_fee
scam_action_gift_card
scam_action_invoice_redirect
scam_action_boss_pressure
scam_action_mfa_approval
scam_action_sim_takeover
scam_action_qr_payment
scam_action_romance_money
scam_action_medical_payment
scam_action_customs_fee
scam_action_fake_security_app
family_title
family_intro
family_call_intro
family_question_payment
family_question_credentials
family_question_remote
family_question_identity
family_question_pressure
family_question_link
family_back
family_question_number
family_advice
family_help
family_help_text
family_help_manual
family_message_ready
family_incomplete
family_tab_message
family_tab_call
family_tab_help
family_reset
family_yes
family_no
family_unknown
family_check
family_pause
family_uncertain
family_no_selected_signals
password_length
password_notice
password_clear
module_password
module_apk
cert_toggle
cert_disable
cert_state_off
cert_state_loading
cert_state_unavailable
cert_state_stale
cert_state_active
cert_result_off
cert_result_unavailable
cert_result_stale
cert_result_active
cert_result_match
cert_result_no_match
cert_result_not_applicable
scan_summary
scan_file_limit_notice
scan_unknown_notice
dash_hashes
dash_feed
dash_local_url
dash_isolation
all_files
evidence_bidi_filename
evidence_double_extension
evidence_executable_disguised
evidence_invisible_filename
evidence_padded_extension
evidence_trailing_extension
evidence_lookalike_extension
evidence_shortcut_disguised
evidence_script_disguised
evidence_archive_disguised
evidence_yara_match
evidence_file_limit
evidence_changed
evidence_empty_selection
clam_db_recent_header
clam_db_stale
clam_db_missing
clam_update
clam_update_cancel
clam_update_off
clam_update_running
clam_update_current
clam_auto
clam_recheck
clam_disconnect""".split()
TEXTS = {
"de": """Automatische Einrichtung des Schutzes
Automatische Einrichtung einschalten
Automatische Downloads ausschalten
ClamAV-Einrichtung wiederholen
Offizielle ClamAV-Engine, ihre Signaturen und die Warnliste von CERT Polska automatisch herunterladen? Der erste Download kann einige Minuten dauern und mehrere Hundert MB umfassen. Das Programm sucht auch bei späteren Starts nach Updates, solange es geöffnet ist. Die Anbieter sehen Ihre IP-Adresse und Angaben zur Anfrage, aber nicht Ihre Dateien, Prüfsummen, Nachrichten oder geprüften Adressen. Downloads lassen sich unter „Module und Datenbanken“ ausschalten. Es startet keine Überwachung im Hintergrund; lassen Sie Ihren Virenschutz eingeschaltet.
ClamAV und Signaturen werden vorbereitet…
ClamAV konnte nicht eingerichtet werden. Prüfen Sie die Internetverbindung oder wählen Sie eine vertrauenswürdige Engine selbst aus.
Programm wird beendet, bitte warten…
Beta-Testversion · vorhandenen Virenschutz eingeschaltet lassen. Lokale Analyse; optionale Daten-Downloads, kein Datei-Upload.
ClamAV nicht verbunden
Die Nachricht ist leer oder wird nicht unterstützt.
Bitte um einen BLIK-Code
Bitte um einen BLIK-Code mit Druck oder verdächtigem Zusammenhang
Aufforderung, Fernzugriff zu installieren
Fernzugriff verlangt, mit Druck oder Bezug zur Bank
Notfall in der Familie und Bitte um Geld
Angeblicher Notfall in der Familie
Bank oder Behörde, Kontowarnung und Zahlungsaufforderung
Neue Nummer und Bitte um Geld
Neue Nummer und Zahlungen
Druck, Geheimhaltung oder versprochene Rückzahlung bei einer Bitte um Geld
Frage nach Passwort oder Bestätigungscode
Frage nach Passwort oder Code mit Druck oder falscher Identität
Warnung zum Konto
Lieferproblem mit Link und Aufforderung zur Zahlung oder Dateneingabe
Lieferproblem, bitte unabhängig prüfen
Geldanlage mit versprochenem Gewinn und Aufforderung zum Handeln
Geldanlage mit garantiertem Gewinn
Kontowarnung mit Link und Aufforderung zum Handeln
Verkaufsportal und angeblicher Zahlungseingang
Aufforderung, Geld auf ein angeblich sicheres Konto zu überweisen
Angebliche Steuererstattung und Abfrage von Daten
Drohung, Strom, Gas oder Wasser abzustellen
Aufforderung, ein angebliches Bußgeld zu zahlen
Angeblich abgelaufenes Abo oder fehlgeschlagene Zahlung
Jobangebot mit Vorabgebühr
Gewinn, für den eine Gebühr verlangt wird
Kredit mit verlangter Vorauszahlung
Versprechen, Geld gegen Gebühr zurückzuholen
Aufforderung, einen Gutscheincode zu schicken
Geänderte Bankverbindung für eine Rechnung
Angebliche Zahlungsanweisung vom Vorgesetzten
Aufforderung, eine unerwartete Anmeldung zu bestätigen
SIM-Aktivierung und Frage nach einem Code
QR-Code zusammen mit einer Zahlungsaufforderung
Gefühlvolle Worte zusammen mit einer Bitte um Geld
Angebliche Gebühr für medizinische Leistungen
Angebliche Zollgebühr für eine Sendung
Aufforderung, eine App aus ungeprüfter Quelle zu installieren
Experimentelle Regeln, kein Urteil einer KI. Senden Sie auf Bitte Fremder keine Codes und kein Geld und installieren Sie keinen Fernzugriff. Prüfen Sie es selbst über eine bekannte Nummer.
Prüfen Sie die Sendung direkt in der offiziellen App des Paketdienstes, nicht über den Link.
Zahlen Sie kein Geld ein, nur weil eine Nachricht dazu auffordert. Prüfen Sie den Anbieter unabhängig.
Öffnen Sie die offizielle App Ihrer Bank selbst oder rufen Sie die offizielle Nummer an. Folgen Sie dem Link nicht.
Rufen Sie die Person unter ihrer bisherigen Nummer an, bevor Sie Geld senden.
Installieren Sie keine Fernsteuerung, teilen Sie weder Bildschirm noch Zugangscodes mit unerwarteten Anrufern. Falls der Zugriff schon besteht, beenden Sie ihn selbst und fragen Sie über einen offiziellen Kontakt nach.
Geben Sie weder Passwort noch Anmeldecode weiter. Prüfen Sie Ihr Konto beim offiziellen Dienst.
Unterbrechen Sie den Kontakt und prüfen Sie die Bitte unabhängig. Zeitdruck ist kein Grund, sofort zu zahlen.
Prüfen Sie Zahlung und Bestellung in der App des Portals; geben Sie dem Käufer keine Kartendaten.
Überweisen Sie nichts auf das genannte Konto. Beenden Sie den Kontakt und rufen Sie Ihre Bank selbst an.
Prüfen Sie die Erstattung direkt beim offiziellen Finanzportal, nicht über ein zugesandtes Formular.
Prüfen Sie Ihren Kontostand direkt beim Versorger über die bekannte Website oder App.
Prüfen Sie den Bescheid unabhängig beim offiziellen Dienst der Behörde.
Öffnen Sie Ihr Konto beim Dienst selbst und prüfen Sie das Abo, ohne Daten aus der Nachricht einzugeben.
Prüfen Sie den Arbeitgeber unabhängig; zahlen Sie keine Gebühr im Voraus.
Zahlen Sie nicht für einen ungeprüften Gewinn. Prüfen Sie den Veranstalter unabhängig.
Prüfen Sie Kreditgeber und Vertrag unabhängig, bevor Sie Geld senden.
Bezahlen Sie keinen ungeprüften Vermittler; wenden Sie sich selbst an Ihre Bank oder die zuständige Behörde.
Senden Sie keine Gutscheincodes. Prüfen Sie unabhängig, wer darum bittet.
Lassen Sie sich die neue Bankverbindung vor der Zahlung über bekannte Kontaktdaten vom Lieferanten bestätigen.
Fragen Sie Ihren Vorgesetzten über einen bekannten Weg und halten Sie die Freigaberegeln der Firma ein.
Bestätigen Sie keine Anmeldung, die Sie nicht begonnen haben. Prüfen Sie das Konto beim offiziellen Dienst.
Geben Sie keinen Aktivierungscode weiter. Wenden Sie sich bei unerwarteten Anfragen selbst an Ihren Mobilfunkanbieter.
Prüfen Sie Empfänger, Betrag und Ziel unabhängig; scannen Sie zum Bezahlen keinen unbekannten Code.
Entscheiden Sie nicht unter Gefühlsdruck. Prüfen Sie die Identität und sprechen Sie mit einer Vertrauensperson.
Fragen Sie bei der medizinischen Einrichtung unter der bekannten offiziellen Nummer nach.
Prüfen Sie Sendung und Gebühren über den offiziellen Kontakt des Paketdienstes.
Installieren Sie keinen Anhang und ändern Sie keine Sicherheitseinstellungen auf Bitte eines Anrufers. Prüfen Sie die offizielle Quelle.
Schutz für die Familie: Seniorenmodus
Erst anhalten, dann handeln. Prüfen Sie eine Nachricht oder beantworten Sie einige Fragen zu einem Gespräch. Das Programm hört keine Anrufe mit und liest Nachrichten nicht automatisch.
Beantworten Sie jede Frage selbst. Wenn Sie unsicher sind, wählen Sie „Nicht sicher“. Das ist eine Checkliste, keine Aufzeichnung und kein Urteil einer KI.
Bittet jemand um einen BLIK-Code, eine Überweisung oder eine Zahlung?
Fragt jemand nach Ihrem Passwort, Bankdaten oder einem Bestätigungscode?
Sollen Sie eine App für Fernzugriff installieren oder Ihren Bildschirm teilen?
Gibt sich jemand ohne unabhängige Bestätigung als Angehöriger, Bankmitarbeiter oder Beamter aus?
Werden Sie gedrängt, erschreckt oder aufgefordert, niemanden zu kontaktieren?
Sollen Sie einen Link öffnen, einen QR-Code scannen oder über eine unbekannte Seite zahlen?
Vorherige Frage
Frage {current} von {total}
Senden Sie weder Geld noch Codes und installieren Sie keinen Fernzugriff, bis Sie die Bitte unabhängig geprüft haben. Beenden Sie das Gespräch, wenn Sie sich gedrängt fühlen. Rufen Sie die Person oder Einrichtung unter einer Ihnen bekannten Nummer an.
Bitten Sie eine Vertrauensperson um Hilfe
Ich habe eine verdächtige Anfrage bekommen. Bitte melde dich, damit wir sie gemeinsam prüfen.
Wenden Sie sich selbst an eine Vertrauensperson. Den allgemeinen Text unten können Sie kopieren; er enthält weder Ihre Nachrichten noch Codes oder Ergebnisse.
Fügen Sie die Nachricht ein und wählen Sie „Prüfen“. Es gibt keine automatische Überwachung.
Die Nachricht konnte nicht geprüft werden. Verlassen Sie sich nicht auf diese Prüfung.
Nachricht
Gespräch
Hilfe
Neu beginnen
Ja
Nein
Nicht sicher
Prüfen
STOPP: erst prüfen, dann handeln
Nicht sicher: Pause machen und prüfen
Keines der Anzeichen ausgewählt; das ist keine Garantie
Passwortlänge (16–128)
Das Passwort entsteht nur auf diesem Computer und wird nicht gespeichert. Diese Funktion ist experimentell; nutzen Sie sie nicht für wichtige Konten. Kopieren Sie nur bei Bedarf, denn Zwischenablage und Bildschirm können beobachtet werden.
Löschen
Passwortgenerator
APK-Prüfung
Warnliste einschalten
Warnliste ausschalten
Warnliste aus
Warnliste wird geladen…
Warnliste nicht verfügbar, Prüfung unvollständig
Warnliste veraltet, Prüfung unvollständig
Warnliste von CERT Polska: {count} Domains (nur diese Sitzung)
Warnliste ausgeschaltet; geprüft wurden nur Text und Regeln.
Warnliste nicht verfügbar: Ruf der Adresse nicht geprüft.
Warnliste veraltet: Prüfung des Rufs unvollständig.
Lokale Prüfung mit der Warnliste aktiv.
Warnung: Diese Domain oder die übergeordnete Domain steht auf der Liste von CERT Polska. Geben Sie keine Daten ein und zahlen Sie nichts, bis Sie es unabhängig geprüft haben.
Die Domain steht nicht auf der geladenen Liste. Das beweist nicht, dass sie sicher ist.
Der Ruf dieser Adresse wurde nicht geprüft (IP-Adresse oder nicht unterstütztes Format).
Geprüfte Dateien (SHA-256): {hashed} · Funde: {detected} · Verdächtig: {review} · Eingeschränkt: {limited} · Unklar: {unknown}
Grenze für einen Scan erreicht ({limit} Ergebnisse). Die übrigen Einträge wurden nicht geprüft. Wählen Sie kleinere Ordner.
Unklar = kein eindeutiges Ergebnis. Das heißt nicht, dass die Datei sicher ist.
Prüfsummen und YARA
Signierte Indikatoren
Öffentliche Warnliste
Verschlüsselte Kopien
Alle Dateien
Der Dateiname enthält Zeichen, die die Schreibrichtung ändern
Auf eine Dokument- oder Medienendung folgt eine ausführbare Endung
Die Datei heißt wie ein Dokument, ist aber ein Programm
Der Dateiname enthält ein unsichtbares Zeichen
Leerzeichen verstecken die ausführbare Endung hinter einer Dokumentendung
Ausführbare Endung, gefolgt von Leerzeichen oder Punkten
Ein Sonderzeichen täuscht den Punkt vor der Endung vor
Die Datei heißt wie ein Dokument, ist aber eine Verknüpfung
Die Datei heißt wie ein Dokument, ist aber ein Skript
Die Datei ist ein ZIP-Archiv, obwohl der Name etwas anderes sagt
Eine lokale Regel passt; prüfen Sie die Datei vor dem Öffnen
Grenze für Dateien oder Ergebnisse erreicht
Die Datei wurde geändert oder gelöscht; frühere Ergebnisse verworfen
An den gewählten Orten wurden keine Dateien gefunden
Tagesdatenbank höchstens 7 Tage alt (Echtheit nicht geprüft)
Tagesdatenbank älter als 7 Tage
Haupt- oder Tagesdatenbank fehlt
ClamAV aktualisieren
Update abbrechen
Keine Aktualisierung aktiv
Signaturen werden geladen und getestet…
Die Datenbank ist aktuell.
Automatisch aktualisieren (diese Sitzung)
Datenbank prüfen
ClamAV trennen""",
"fr": """Configuration automatique de la protection
Activer la configuration automatique
Désactiver les téléchargements automatiques
Relancer la préparation de ClamAV
Télécharger automatiquement le moteur officiel ClamAV, ses signatures et la liste d’alerte de CERT Polska ? Le premier téléchargement peut durer plusieurs minutes et atteindre plusieurs centaines de Mo. Le programme cherchera aussi des mises à jour aux prochains lancements, tant qu’il est ouvert. Les fournisseurs voient votre adresse IP et les données de la requête, mais pas vos fichiers, empreintes, messages ni adresses vérifiées. Vous pouvez couper les téléchargements dans « Moteurs et bases ». Aucune surveillance en arrière-plan n’est lancée ; laissez votre antivirus activé.
Préparation de ClamAV et des signatures…
ClamAV n’a pas pu être préparé. Vérifiez la connexion ou choisissez vous-même un moteur de confiance.
Fermeture du programme, veuillez patienter…
Version bêta de test · laissez votre antivirus activé. Analyse locale ; téléchargements de données facultatifs, aucun envoi de fichiers.
ClamAV non connecté
Le message est vide ou non pris en charge.
Demande de code BLIK
Demande de code BLIK avec pression ou contexte suspect
Demande d’installer un accès à distance
Accès à distance demandé avec pression ou au nom d’une banque
Urgence familiale et demande d’argent
Prétendue urgence familiale
Banque ou administration, alerte de compte et demande de paiement
Nouveau numéro et demande d’argent
Nouveau numéro et paiements
Pression, secret ou promesse de remboursement avec demande d’argent
Demande de mot de passe ou de code de vérification
Demande de mot de passe ou de code avec pression ou usurpation d’identité
Alerte concernant un compte
Problème de livraison avec un lien et demande de paiement ou de données
Problème de livraison, à vérifier de votre côté
Placement avec gains promis et incitation à agir
Placement avec gains garantis
Alerte de compte avec un lien et incitation à agir
Site de petites annonces et prétendu paiement à encaisser
Demande de virement vers un compte prétendument sûr
Prétendu remboursement d’impôt et demande de données
Menace de couper l’électricité, le gaz ou l’eau
Demande de payer une prétendue amende
Prétendue fin d’abonnement ou échec de paiement
Offre d’emploi avec des frais à payer d’avance
Gain pour lequel on demande des frais
Prêt avec des frais demandés d’avance
Promesse de récupérer des fonds contre paiement
Demande d’envoyer un code de carte cadeau
Changement de coordonnées bancaires pour une facture
Prétendu ordre de paiement d’un supérieur
Demande d’approuver une connexion inattendue
Activation de carte SIM et demande de code
Code QR accompagné d’une demande de paiement
Langage affectif et demande d’argent
Prétendus frais médicaux
Prétendus frais de douane pour un colis
Demande d’installer une application de source non vérifiée
Règles expérimentales, pas un verdict d’IA. N’envoyez ni code ni argent et n’installez pas d’accès à distance à la demande d’un inconnu. Vérifiez en appelant un numéro que vous connaissez.
Vérifiez le colis directement dans l’application officielle du transporteur, sans utiliser le lien.
Ne versez pas d’argent sur la foi d’un message. Vérifiez vous-même la société.
Ouvrez vous-même l’application officielle de votre banque ou appelez le numéro officiel. N’ouvrez pas le lien.
Appelez la personne à son numéro habituel avant d’envoyer de l’argent.
N’installez pas de logiciel de contrôle à distance et ne partagez ni écran ni codes avec un appelant inattendu. Si l’accès est déjà ouvert, coupez-le vous-même et vérifiez par un contact officiel.
Ne communiquez ni mot de passe ni code de connexion. Vérifiez votre compte sur le service officiel.
Interrompez l’échange et vérifiez la demande de votre côté. L’urgence n’est pas une raison de payer tout de suite.
Vérifiez le paiement et la commande dans l’application du site ; ne donnez pas les données de votre carte à l’acheteur.
Ne virez rien sur le compte indiqué. Mettez fin à l’échange et appelez vous-même votre banque.
Vérifiez le remboursement directement sur le site officiel des impôts, pas via un formulaire reçu.
Vérifiez votre solde auprès du fournisseur sur son site ou son application habituels.
Vérifiez l’avis sur le service officiel de l’administration concernée.
Ouvrez vous-même votre compte et vérifiez l’abonnement sans saisir de données depuis le message.
Vérifiez l’employeur de votre côté ; ne payez pas de frais d’avance.
Ne payez pas pour un gain non vérifié. Vérifiez l’organisateur.
Vérifiez le prêteur et le contrat avant d’envoyer de l’argent.
Ne payez pas un intermédiaire non vérifié ; contactez vous-même votre banque ou l’autorité compétente.
N’envoyez pas de codes de cartes cadeaux. Vérifiez l’identité du demandeur.
Avant de payer, faites confirmer le nouveau compte par le fournisseur via des coordonnées déjà connues.
Demandez confirmation à votre responsable par un moyen connu et suivez la procédure de l’entreprise.
N’approuvez pas une connexion que vous n’avez pas lancée. Vérifiez le compte sur le service officiel.
Ne donnez pas le code d’activation. Contactez vous-même votre opérateur si la demande est inattendue.
Vérifiez le bénéficiaire, le montant et la destination ; ne scannez pas un code inconnu pour payer.
Ne décidez pas sous le coup de l’émotion. Vérifiez l’identité et parlez-en à une personne de confiance.
Appelez l’établissement médical à son numéro officiel pour vérifier la demande.
Vérifiez le colis et les frais auprès du contact officiel du transporteur.
N’installez pas de pièce jointe et ne modifiez pas la sécurité du téléphone à la demande d’un appelant. Vérifiez la source officielle.
Protection de la famille : mode senior
Arrêtez-vous avant d’agir. Vérifiez un message ou répondez à quelques questions sur une conversation. Le programme n’écoute pas les appels et ne lit pas les messages automatiquement.
Répondez vous-même à chaque question. En cas de doute, choisissez « Pas sûr ». C’est une liste de contrôle, pas un enregistrement ni un verdict d’IA.
Vous demande-t-on un code BLIK, un virement ou un paiement ?
Vous demande-t-on votre mot de passe, vos données bancaires ou un code de vérification ?
Vous demande-t-on d’installer un accès à distance ou de partager votre écran ?
La personne se dit-elle proche, employée de banque ou fonctionnaire sans preuve indépendante ?
Vous presse-t-on, vous fait-on peur ou vous dit-on de n’en parler à personne ?
Vous demande-t-on d’ouvrir un lien, de scanner un code QR ou de payer sur un site inconnu ?
Question précédente
Question {current} sur {total}
N’envoyez ni argent ni code et n’installez pas d’accès à distance avant d’avoir vérifié la demande. Raccrochez si vous vous sentez sous pression. Appelez la personne ou l’organisme à un numéro que vous connaissez déjà.
Demandez de l’aide à une personne de confiance
J’ai reçu une demande suspecte. Contacte-moi pour que nous la vérifiions ensemble.
Contactez vous-même une personne de confiance. Vous pouvez copier le texte général ci-dessous ; il ne contient ni vos messages, ni vos codes, ni les résultats.
Collez le message et choisissez « Vérifier ». Aucune surveillance automatique.
Le message n’a pas pu être analysé. Ne vous fiez pas à cette vérification.
Message
Appel
Aide
Recommencer
Oui
Non
Pas sûr
Vérifier
STOP : vérifiez avant d’agir
Pas sûr : faites une pause et vérifiez
Aucun signe sélectionné ; ce n’est pas une garantie
Longueur du mot de passe (16–128)
Le mot de passe est créé sur cet ordinateur et n’est pas enregistré. Fonction expérimentale : ne l’utilisez pas pour des comptes importants. Copiez-le seulement si nécessaire, car le presse-papiers et l’écran peuvent être observés.
Effacer
Générateur de mots de passe
Analyse d’APK
Activer la liste d’alerte
Désactiver la liste d’alerte
Liste d’alerte désactivée
Téléchargement de la liste d’alerte…
Liste d’alerte indisponible, analyse partielle
Liste d’alerte périmée, analyse partielle
Liste d’alerte de CERT Polska : {count} domaines (cette session)
Liste d’alerte désactivée ; seuls le texte et les règles ont été analysés.
Liste d’alerte indisponible : réputation non vérifiée.
Liste d’alerte périmée : vérification incomplète.
Vérification locale avec la liste d’alerte active.
Attention : ce domaine ou son domaine parent figure sur la liste de CERT Polska. Ne saisissez aucune donnée et ne payez pas avant une vérification indépendante.
Le domaine ne figure pas dans la liste téléchargée. Cela ne prouve pas qu’il est sûr.
Réputation non vérifiée pour cette adresse (IP ou format non pris en charge).
Fichiers vérifiés (SHA-256) : {hashed} · Menaces : {detected} · Suspects : {review} · Limités : {limited} · Indéterminés : {unknown}
Limite d’une analyse atteinte ({limit} résultats). Le reste n’a pas été analysé. Choisissez des dossiers plus petits.
Indéterminé = pas de résultat concluant. Cela ne veut pas dire que le fichier est sûr.
Empreintes et YARA
Indicateurs signés
Liste d’alerte publique
Copies chiffrées
Tous les fichiers
Le nom du fichier contient des caractères qui changent le sens d’écriture
Une extension de document ou de média est suivie d’une extension exécutable
Le fichier a un nom de document, mais c’est un programme
Le nom du fichier contient un caractère invisible
Des espaces cachent l’extension exécutable après une extension de document
Extension exécutable suivie d’espaces ou de points
Un caractère spécial imite le point de l’extension
Le fichier a un nom de document, mais c’est un raccourci
Le fichier a un nom de document, mais c’est un script
Le fichier est une archive ZIP malgré son nom
Une règle locale correspond ; vérifiez le fichier avant de l’ouvrir
Limite de fichiers ou de résultats atteinte
Le fichier a changé ou disparu ; résultats précédents ignorés
Aucun fichier trouvé aux emplacements choisis
Base quotidienne de 7 jours au plus (authenticité non vérifiée)
Base quotidienne de plus de 7 jours
Base principale ou quotidienne absente
Mettre à jour ClamAV
Annuler la mise à jour
Aucune mise à jour en cours
Téléchargement et test des signatures…
La base est à jour.
Mise à jour automatique (cette session)
Vérifier la base
Déconnecter ClamAV""",
"es": """Configuración automática de la protección
Activar la configuración automática
Desactivar las descargas automáticas
Reintentar la preparación de ClamAV
¿Descargar automáticamente el motor oficial ClamAV, sus firmas y la lista de avisos de CERT Polska? La primera descarga puede tardar varios minutos y ocupar cientos de MB. El programa también buscará actualizaciones en los próximos inicios, mientras esté abierto. Los proveedores ven tu dirección IP y los datos de la petición, pero no tus archivos, resúmenes, mensajes ni direcciones comprobadas. Puedes desactivar las descargas en «Motores y bases». No se inicia ninguna vigilancia en segundo plano; mantén tu antivirus activado.
Preparando ClamAV y las firmas…
No se pudo preparar ClamAV. Comprueba la conexión o elige tú mismo un motor de confianza.
Cerrando el programa, espera…
Versión beta de prueba · mantén tu antivirus activado. Análisis local; descargas de datos opcionales, sin subir archivos.
ClamAV no conectado
El mensaje está vacío o no es compatible.
Petición de un código BLIK
Petición de un código BLIK con presión o contexto sospechoso
Petición de instalar acceso remoto
Acceso remoto con presión o en nombre de un banco
Emergencia familiar y petición de dinero
Supuesta emergencia familiar
Banco u organismo, aviso sobre la cuenta y petición de pago
Número nuevo y petición de dinero
Número nuevo y pagos
Presión, secreto o promesa de devolución con petición de dinero
Petición de contraseña o código de verificación
Petición de contraseña o código con presión o suplantación
Aviso sobre una cuenta
Problema de entrega con un enlace y petición de pago o datos
Problema de entrega; compruébalo por tu cuenta
Inversión con ganancias prometidas e invitación a actuar
Inversión con ganancias garantizadas
Aviso de cuenta con un enlace e invitación a actuar
Portal de compraventa y supuesto cobro
Petición de transferir dinero a una supuesta cuenta segura
Supuesta devolución de impuestos y petición de datos
Amenaza de cortar la luz, el gas o el agua
Exigencia de pagar una supuesta multa
Supuesto fin de suscripción o pago fallido
Oferta de trabajo con un pago por adelantado
Premio por el que piden un pago
Préstamo con un pago por adelantado
Promesa de recuperar dinero a cambio de un pago
Petición de enviar un código de tarjeta regalo
Cambio de cuenta bancaria para una factura
Supuesta orden de pago de un superior
Petición de aprobar un inicio de sesión inesperado
Activación de SIM y petición de un código
Código QR junto a una petición de pago
Lenguaje afectivo junto a una petición de dinero
Supuesto cobro por servicios médicos
Supuesta tasa de aduana de un envío
Petición de instalar una aplicación de origen no verificado
Reglas experimentales, no un veredicto de IA. No envíes códigos ni dinero ni instales acceso remoto a petición de desconocidos. Compruébalo llamando a un número que ya conozcas.
Comprueba el paquete en la aplicación oficial del transportista, sin usar el enlace.
No ingreses dinero por un mensaje. Comprueba la empresa por tu cuenta.
Abre tú mismo la aplicación oficial de tu banco o llama al número oficial. No sigas el enlace.
Llama a la persona a su número de siempre antes de enviar dinero.
No instales programas de control remoto ni compartas pantalla o códigos con quien llama sin esperarlo. Si ya diste acceso, córtalo tú mismo y compruébalo por un contacto oficial.
No compartas la contraseña ni el código de acceso. Comprueba tu cuenta en el servicio oficial.
Corta el contacto y comprueba la petición por tu cuenta. La prisa no es motivo para pagar enseguida.
Comprueba el pago y el pedido en la aplicación del portal; no des los datos de tu tarjeta al comprador.
No transfieras dinero a la cuenta indicada. Termina el contacto y llama tú mismo a tu banco.
Comprueba la devolución en el servicio oficial de impuestos, no en un formulario recibido.
Comprueba tu saldo con el proveedor en su web o aplicación conocida.
Comprueba el aviso en el servicio oficial del organismo correspondiente.
Abre tú mismo tu cuenta y revisa la suscripción sin introducir datos del mensaje.
Comprueba la empresa por tu cuenta; no pagues nada por adelantado.
No pagues por un premio sin verificar. Comprueba quién lo organiza.
Comprueba el prestamista y el contrato antes de enviar dinero.
No pagues a un intermediario sin verificar; contacta tú mismo con tu banco o la autoridad competente.
No envíes códigos de tarjetas regalo. Comprueba quién los pide.
Antes de pagar, confirma la cuenta nueva con el proveedor usando datos de contacto ya conocidos.
Confírmalo con tu responsable por un medio conocido y sigue el procedimiento de la empresa.
No apruebes un inicio de sesión que no hayas hecho tú. Comprueba la cuenta en el servicio oficial.
No compartas el código de activación. Contacta tú mismo con tu operador si no esperabas la petición.
Comprueba destinatario, importe y destino; no escanees un código desconocido para pagar.
No decidas bajo presión emocional. Comprueba la identidad y habla con alguien de confianza.
Llama al centro médico a su número oficial para comprobar el cobro.
Comprueba el envío y las tasas en el contacto oficial del transportista.
No instales adjuntos ni cambies la seguridad del teléfono a petición de quien llama. Comprueba la fuente oficial.
Protección familiar: modo sénior
Para antes de actuar. Comprueba un mensaje o responde a unas preguntas sobre una conversación. El programa no escucha llamadas ni lee mensajes automáticamente.
Responde tú mismo a cada pregunta. Si dudas, elige «No estoy seguro». Es una lista de comprobación, no una grabación ni un veredicto de IA.
¿Te piden un código BLIK, una transferencia o un pago?
¿Te piden tu contraseña, datos bancarios o un código de verificación?
¿Te piden instalar una aplicación de acceso remoto o compartir la pantalla?
¿Dice ser familiar, empleado del banco o funcionario sin confirmación independiente?
¿Te meten prisa, te asustan o te dicen que no hables con nadie?
¿Te piden abrir un enlace, escanear un código QR o pagar en una web desconocida?
Pregunta anterior
Pregunta {current} de {total}
No envíes dinero ni códigos ni instales acceso remoto hasta comprobar la petición por tu cuenta. Cuelga si te sientes presionado. Llama a la persona o entidad a un número que ya conozcas.
Pide ayuda a alguien de confianza
He recibido una petición sospechosa. Contacta conmigo para comprobarla juntos.
Contacta tú mismo con alguien de confianza. Puedes copiar el texto general de abajo; no contiene tus mensajes, códigos ni resultados.
Pega el mensaje y elige «Comprobar». No hay vigilancia automática.
No se pudo analizar el mensaje. No te fíes de esta comprobación.
Mensaje
Llamada
Ayuda
Empezar de nuevo
Sí
No
No estoy seguro
Comprobar
ALTO: comprueba antes de actuar
No estás seguro: haz una pausa y comprueba
Ninguna señal marcada; no es una garantía
Longitud de la contraseña (16–128)
La contraseña se crea en este ordenador y no se guarda. Función experimental: no la uses en cuentas importantes. Cópiala solo si hace falta, porque el portapapeles y la pantalla pueden ser observados.
Borrar
Generador de contraseñas
Inspector de APK
Activar la lista de avisos
Desactivar la lista de avisos
Lista de avisos desactivada
Descargando la lista de avisos…
Lista de avisos no disponible, análisis parcial
Lista de avisos caducada, análisis parcial
Lista de avisos de CERT Polska: {count} dominios (solo esta sesión)
Lista de avisos desactivada; solo se analizaron el texto y las reglas.
Lista de avisos no disponible: reputación sin comprobar.
Lista de avisos caducada: comprobación incompleta.
Comprobación local con la lista de avisos activa.
Atención: este dominio o su dominio principal está en la lista de CERT Polska. No introduzcas datos ni pagues hasta comprobarlo por tu cuenta.
El dominio no está en la lista descargada. Eso no demuestra que sea seguro.
Reputación sin comprobar para esta dirección (IP o formato no compatible).
Archivos comprobados (SHA-256): {hashed} · Detectados: {detected} · Sospechosos: {review} · Limitados: {limited} · Sin determinar: {unknown}
Límite de un análisis alcanzado ({limit} resultados). El resto no se analizó. Elige carpetas más pequeñas.
Sin determinar = sin resultado concluyente. No significa que el archivo sea seguro.
Resúmenes y YARA
Indicadores firmados
Lista pública de avisos
Copias cifradas
Todos los archivos
El nombre contiene caracteres que cambian la dirección del texto
Tras una extensión de documento o multimedia hay una extensión ejecutable
El archivo tiene nombre de documento, pero es un programa
El nombre contiene un carácter invisible
Unos espacios ocultan la extensión ejecutable tras una de documento
Extensión ejecutable seguida de espacios o puntos
Un carácter especial imita el punto de la extensión
El archivo tiene nombre de documento, pero es un acceso directo
El archivo tiene nombre de documento, pero es un script
El archivo es un ZIP aunque su nombre diga otra cosa
Coincide una regla local; comprueba el archivo antes de abrirlo
Límite de archivos o resultados alcanzado
El archivo cambió o desapareció; resultados anteriores descartados
No se encontraron archivos en los lugares elegidos
Base diaria de 7 días como máximo (autenticidad sin comprobar)
Base diaria de más de 7 días
Falta la base principal o la diaria
Actualizar ClamAV
Cancelar la actualización
Sin actualización en curso
Descargando y probando firmas…
La base está al día.
Actualización automática (esta sesión)
Comprobar la base
Desconectar ClamAV""",
"it": """Configurazione automatica della protezione
Attiva la configurazione automatica
Disattiva i download automatici
Riprova a preparare ClamAV
Scaricare automaticamente il motore ufficiale ClamAV, le sue firme e la lista di avvisi di CERT Polska? Il primo download può durare alcuni minuti e occupare centinaia di MB. Il programma cercherà aggiornamenti anche ai prossimi avvii, finché è aperto. I fornitori vedono il tuo indirizzo IP e i dati della richiesta, ma non i tuoi file, le impronte, i messaggi o gli indirizzi controllati. Puoi disattivare i download in «Motori e database». Non parte alcun controllo in background; tieni attivo il tuo antivirus.
Preparazione di ClamAV e delle firme…
Impossibile preparare ClamAV. Controlla la connessione o scegli tu un motore affidabile.
Chiusura del programma, attendi…
Versione beta di prova · tieni attivo il tuo antivirus. Analisi locale; download di dati facoltativi, nessun invio di file.
ClamAV non collegato
Il messaggio è vuoto o non supportato.
Richiesta di un codice BLIK
Richiesta di un codice BLIK con pressione o contesto sospetto
Richiesta di installare l’accesso remoto
Accesso remoto con pressione o a nome della banca
Emergenza in famiglia e richiesta di denaro
Presunta emergenza in famiglia
Banca o ente, avviso sul conto e richiesta di pagamento
Numero nuovo e richiesta di denaro
Numero nuovo e pagamenti
Pressione, segretezza o promessa di rimborso con richiesta di denaro
Richiesta di password o codice di verifica
Richiesta di password o codice con pressione o falsa identità
Avviso su un account
Problema di consegna con link e richiesta di pagamento o dati
Problema di consegna: verifica per conto tuo
Investimento con guadagni promessi e invito ad agire
Investimento con guadagni garantiti
Avviso sull’account con link e invito ad agire
Sito di annunci e presunto incasso
Richiesta di trasferire denaro su un presunto conto sicuro
Presunto rimborso fiscale e richiesta di dati
Minaccia di staccare luce, gas o acqua
Richiesta di pagare una presunta multa
Presunta scadenza dell’abbonamento o pagamento fallito
Offerta di lavoro con una spesa anticipata
Premio per cui si chiede un pagamento
Prestito con un pagamento anticipato
Promessa di recuperare denaro a pagamento
Richiesta di inviare il codice di una carta regalo
Coordinate bancarie cambiate per una fattura
Presunto ordine di pagamento di un superiore
Richiesta di approvare un accesso inatteso
Attivazione della SIM e richiesta di un codice
Codice QR insieme a una richiesta di pagamento
Linguaggio affettivo insieme a una richiesta di denaro
Presunta spesa medica
Presunta tassa doganale per una spedizione
Richiesta di installare un’app da fonte non verificata
Regole sperimentali, non un verdetto dell’IA. Non inviare codici o denaro e non installare l’accesso remoto su richiesta di sconosciuti. Verifica chiamando un numero che conosci.
Controlla il pacco nell’app ufficiale del corriere, senza usare il link.
Non versare denaro per un messaggio. Verifica la società per conto tuo.
Apri tu l’app ufficiale della banca o chiama il numero ufficiale. Non seguire il link.
Chiama la persona al suo numero abituale prima di inviare denaro.
Non installare programmi di controllo remoto e non condividere schermo o codici con chi chiama inaspettatamente. Se hai già dato accesso, interrompilo tu e verifica tramite un contatto ufficiale.
Non condividere password o codici di accesso. Controlla l’account nel servizio ufficiale.
Interrompi il contatto e verifica la richiesta per conto tuo. La fretta non è un motivo per pagare subito.
Controlla pagamento e ordine nell’app del sito; non dare i dati della carta all’acquirente.
Non trasferire denaro sul conto indicato. Chiudi il contatto e chiama tu la banca.
Controlla il rimborso sul sito ufficiale del fisco, non in un modulo ricevuto.
Controlla il saldo dal fornitore, sul sito o nell’app che conosci.
Verifica l’avviso sul servizio ufficiale dell’ente competente.
Apri tu il tuo account e controlla l’abbonamento senza inserire dati dal messaggio.
Verifica il datore di lavoro per conto tuo; non pagare nulla in anticipo.
Non pagare per un premio non verificato. Controlla chi lo organizza.
Verifica chi concede il prestito e il contratto prima di inviare denaro.
Non pagare un intermediario non verificato; contatta tu la banca o l’autorità competente.
Non inviare codici di carte regalo. Verifica chi li chiede.
Prima di pagare, conferma il nuovo conto con il fornitore usando contatti già noti.
Chiedi conferma al responsabile con un mezzo noto e segui la procedura aziendale.
Non approvare un accesso che non hai avviato tu. Controlla l’account nel servizio ufficiale.
Non condividere il codice di attivazione. Se la richiesta è inattesa, contatta tu l’operatore.
Verifica destinatario, importo e destinazione; non scansionare un codice sconosciuto per pagare.
Non decidere sotto pressione emotiva. Verifica l’identità e parlane con una persona fidata.
Chiama la struttura medica al numero ufficiale per verificare la richiesta.
Controlla spedizione e spese tramite il contatto ufficiale del corriere.
Non installare allegati e non cambiare la sicurezza del telefono su richiesta di chi chiama. Controlla la fonte ufficiale.
Protezione della famiglia: modalità senior
Fermati prima di agire. Controlla un messaggio o rispondi ad alcune domande su una conversazione. Il programma non ascolta le chiamate e non legge i messaggi da solo.
Rispondi tu a ogni domanda. Se hai dubbi, scegli «Non so». È una lista di controllo, non una registrazione né un verdetto dell’IA.
Ti chiedono un codice BLIK, un bonifico o un pagamento?
Ti chiedono la password, dati bancari o un codice di verifica?
Ti chiedono di installare un’app di accesso remoto o di condividere lo schermo?
Dice di essere un parente, un impiegato di banca o un funzionario senza conferma indipendente?
Ti mettono fretta, ti spaventano o ti dicono di non parlarne con nessuno?
Ti chiedono di aprire un link, scansionare un codice QR o pagare su un sito sconosciuto?
Domanda precedente
Domanda {current} di {total}
Non inviare denaro o codici e non installare l’accesso remoto finché non hai verificato la richiesta per conto tuo. Riaggancia se ti senti sotto pressione. Chiama la persona o l’ente a un numero che già conosci.
Chiedi aiuto a una persona fidata
Ho ricevuto una richiesta sospetta. Contattami, così la controlliamo insieme.
Contatta tu una persona fidata. Puoi copiare il testo generico qui sotto; non contiene i tuoi messaggi, codici o risultati.
Incolla il messaggio e scegli «Controlla». Nessun controllo automatico.
Impossibile analizzare il messaggio. Non fidarti di questo controllo.
Messaggio
Chiamata
Aiuto
Ricomincia
Sì
No
Non so
Controlla
STOP: verifica prima di agire
Non sei sicuro: fai una pausa e verifica
Nessun segnale selezionato; non è una garanzia
Lunghezza della password (16–128)
La password viene creata su questo computer e non viene salvata. Funzione sperimentale: non usarla per account importanti. Copiala solo se serve, perché appunti e schermo possono essere osservati.
Cancella
Generatore di password
Controllo APK
Attiva la lista di avvisi
Disattiva la lista di avvisi
Lista di avvisi disattivata
Download della lista di avvisi…
Lista di avvisi non disponibile, analisi parziale
Lista di avvisi scaduta, analisi parziale
Lista di avvisi di CERT Polska: {count} domini (solo questa sessione)
Lista di avvisi disattivata; analizzati solo testo e regole.
Lista di avvisi non disponibile: reputazione non verificata.
Lista di avvisi scaduta: verifica incompleta.
Controllo locale con la lista di avvisi attivo.
Attenzione: questo dominio o quello superiore è nella lista di CERT Polska. Non inserire dati e non pagare finché non hai verificato per conto tuo.
Il dominio non è nella lista scaricata. Questo non dimostra che sia sicuro.
Reputazione non verificata per questo indirizzo (IP o formato non supportato).
File controllati (SHA-256): {hashed} · Rilevati: {detected} · Sospetti: {review} · Limitati: {limited} · Indeterminati: {unknown}
Limite di una scansione raggiunto ({limit} risultati). Il resto non è stato controllato. Scegli cartelle più piccole.
Indeterminato = nessun risultato certo. Non significa che il file sia sicuro.
Impronte e YARA
Indicatori firmati
Lista pubblica di avvisi
Copie cifrate
Tutti i file
Il nome contiene caratteri che cambiano la direzione del testo
Dopo un’estensione di documento o multimediale c’è un’estensione eseguibile
Il file ha il nome di un documento, ma è un programma
Il nome contiene un carattere invisibile
Degli spazi nascondono l’estensione eseguibile dopo quella di un documento
Estensione eseguibile seguita da spazi o punti
Un carattere speciale imita il punto dell’estensione
Il file ha il nome di un documento, ma è un collegamento
Il file ha il nome di un documento, ma è uno script
Il file è un archivio ZIP nonostante il nome
Corrisponde a una regola locale; controlla il file prima di aprirlo
Limite di file o risultati raggiunto
Il file è cambiato o sparito; risultati precedenti scartati
Nessun file trovato nelle posizioni scelte
Database giornaliero di al massimo 7 giorni (autenticità non verificata)
Database giornaliero più vecchio di 7 giorni
Manca il database principale o giornaliero
Aggiorna ClamAV
Annulla aggiornamento
Nessun aggiornamento in corso
Download e verifica delle firme…
Il database è aggiornato.
Aggiornamento automatico (questa sessione)
Controlla il database
Scollega ClamAV""",
"pt": """Configuração automática da proteção
Ativar a configuração automática
Desativar os downloads automáticos
Tentar preparar o ClamAV de novo
Baixar automaticamente o mecanismo oficial ClamAV, suas assinaturas e a lista de alertas do CERT Polska? O primeiro download pode levar alguns minutos e ocupar centenas de MB. O programa também procurará atualizações nas próximas vezes, enquanto estiver aberto. Os fornecedores veem seu endereço IP e os dados da solicitação, mas não seus arquivos, resumos, mensagens ou endereços verificados. Você pode desativar os downloads em “Mecanismos e bases”. Nenhum monitoramento em segundo plano é iniciado; mantenha seu antivírus ativado.
Preparando o ClamAV e as assinaturas…
Não foi possível preparar o ClamAV. Verifique a conexão ou escolha você mesmo um mecanismo confiável.
Fechando o programa, aguarde…
Versão beta de teste · mantenha seu antivírus ativado. Análise local; downloads de dados opcionais, sem envio de arquivos.
ClamAV não conectado
A mensagem está vazia ou não é compatível.
Pedido de um código BLIK
Pedido de um código BLIK com pressão ou contexto suspeito
Pedido para instalar acesso remoto
Acesso remoto com pressão ou em nome do banco
Emergência na família e pedido de dinheiro
Suposta emergência na família
Banco ou órgão público, aviso sobre a conta e pedido de pagamento
Número novo e pedido de dinheiro
Número novo e pagamentos
Pressão, segredo ou promessa de devolução com pedido de dinheiro
Pedido de senha ou código de verificação
Pedido de senha ou código com pressão ou identidade falsa
Aviso sobre uma conta
Problema na entrega com link e pedido de pagamento ou dados
Problema na entrega: verifique por conta própria
Investimento com ganhos prometidos e convite para agir
Investimento com ganhos garantidos
Aviso de conta com link e convite para agir
Site de vendas e suposto recebimento
Pedido para transferir dinheiro a uma suposta conta segura
Suposta restituição de imposto e pedido de dados
Ameaça de cortar luz, gás ou água
Cobrança de uma suposta multa
Suposto fim da assinatura ou pagamento recusado
Oferta de emprego com taxa adiantada
Prêmio com cobrança de taxa
Empréstimo com pagamento adiantado
Promessa de recuperar dinheiro mediante taxa
Pedido para enviar o código de um cartão-presente
Dados bancários alterados em uma fatura
Suposta ordem de pagamento de um superior
Pedido para aprovar um login inesperado
Ativação do chip e pedido de um código
Código QR junto com pedido de pagamento
Linguagem afetiva junto com pedido de dinheiro
Suposta cobrança por serviços médicos
Suposta taxa de alfândega de uma encomenda
Pedido para instalar um app de fonte não verificada
Regras experimentais, não um veredito de IA. Não envie códigos nem dinheiro e não instale acesso remoto a pedido de estranhos. Verifique ligando para um número que você já conhece.
Verifique a encomenda no app oficial da transportadora, sem usar o link.
Não deposite dinheiro por causa de uma mensagem. Verifique a empresa por conta própria.
Abra você mesmo o app oficial do banco ou ligue para o número oficial. Não siga o link.
Ligue para a pessoa no número de sempre antes de enviar dinheiro.
Não instale programas de controle remoto nem compartilhe tela ou códigos com quem liga sem você esperar. Se já deu acesso, encerre-o e verifique por um contato oficial.
Não compartilhe a senha nem o código de acesso. Verifique sua conta no serviço oficial.
Interrompa o contato e verifique o pedido por conta própria. Pressa não é motivo para pagar na hora.
Verifique o pagamento e o pedido no app do site; não informe os dados do cartão ao comprador.
Não transfira nada para a conta indicada. Encerre o contato e ligue você mesmo para o banco.
Verifique a restituição direto no serviço oficial da receita, não em um formulário recebido.
Verifique seu saldo com o fornecedor no site ou app que você conhece.
Verifique o aviso no serviço oficial do órgão responsável.
Abra você mesmo sua conta e confira a assinatura sem inserir dados a partir da mensagem.
Verifique o empregador por conta própria; não pague nada adiantado.
Não pague por um prêmio não verificado. Verifique quem organiza.
Verifique quem empresta e o contrato antes de enviar dinheiro.
Não pague um intermediário não verificado; fale você mesmo com o banco ou o órgão responsável.
Não envie códigos de cartões-presente. Verifique quem está pedindo.
Antes de pagar, confirme a nova conta com o fornecedor por contatos já conhecidos.
Confirme com seu gestor por um meio conhecido e siga o procedimento da empresa.
Não aprove um login que você não iniciou. Verifique a conta no serviço oficial.
Não compartilhe o código de ativação. Se o pedido for inesperado, fale você mesmo com a operadora.
Verifique destinatário, valor e destino; não leia um código desconhecido para pagar.
Não decida sob pressão emocional. Verifique a identidade e fale com alguém de confiança.
Ligue para a clínica no número oficial para verificar a cobrança.
Verifique a encomenda e as taxas pelo contato oficial da transportadora.
Não instale anexos nem mude a segurança do telefone a pedido de quem liga. Verifique a fonte oficial.
Proteção da família: modo sênior
Pare antes de agir. Verifique uma mensagem ou responda a algumas perguntas sobre uma conversa. O programa não ouve ligações nem lê mensagens sozinho.
Responda você mesmo a cada pergunta. Na dúvida, escolha “Não sei”. É uma lista de verificação, não uma gravação nem um veredito de IA.
Alguém pede um código BLIK, uma transferência ou um pagamento?
Pedem sua senha, dados bancários ou um código de verificação?
Pedem para instalar um app de acesso remoto ou compartilhar a tela?
A pessoa diz ser parente, funcionária do banco ou autoridade sem confirmação independente?
Apressam você, assustam ou dizem para não falar com ninguém?
Pedem para abrir um link, ler um código QR ou pagar em um site desconhecido?
Pergunta anterior
Pergunta {current} de {total}
Não envie dinheiro nem códigos e não instale acesso remoto até verificar o pedido por conta própria. Desligue se sentir pressão. Ligue para a pessoa ou instituição em um número que você já conhece.
Peça ajuda a alguém de confiança
Recebi um pedido suspeito. Fale comigo para verificarmos juntos.
Fale você mesmo com alguém de confiança. Você pode copiar o texto geral abaixo; ele não contém suas mensagens, códigos ou resultados.
Cole a mensagem e escolha “Verificar”. Não há monitoramento automático.
Não foi possível analisar a mensagem. Não confie nesta verificação.
Mensagem
Ligação
Ajuda
Recomeçar
Sim
Não
Não sei
Verificar
PARE: verifique antes de agir
Na dúvida: faça uma pausa e verifique
Nenhum sinal marcado; isso não é garantia
Tamanho da senha (16–128)
A senha é criada neste computador e não é salva. Função experimental: não use em contas importantes. Copie só se precisar, pois a área de transferência e a tela podem ser observadas.
Limpar
Gerador de senhas
Inspetor de APK
Ativar a lista de alertas
Desativar a lista de alertas
Lista de alertas desativada
Baixando a lista de alertas…
Lista de alertas indisponível, análise parcial
Lista de alertas vencida, análise parcial
Lista de alertas do CERT Polska: {count} domínios (só nesta sessão)
Lista de alertas desativada; só o texto e as regras foram analisados.
Lista de alertas indisponível: reputação não verificada.
Lista de alertas vencida: verificação incompleta.
Verificação local com a lista de alertas ativa.
Atenção: este domínio ou o domínio principal está na lista do CERT Polska. Não informe dados nem pague até verificar por conta própria.
O domínio não está na lista baixada. Isso não prova que ele é seguro.
Reputação não verificada para este endereço (IP ou formato não compatível).
Arquivos verificados (SHA-256): {hashed} · Detectados: {detected} · Suspeitos: {review} · Limitados: {limited} · Indefinidos: {unknown}
Limite de uma verificação atingido ({limit} resultados). O restante não foi verificado. Escolha pastas menores.
Indefinido = sem resultado conclusivo. Não significa que o arquivo é seguro.
Resumos e YARA
Indicadores assinados
Lista pública de alertas
Cópias criptografadas
Todos os arquivos
O nome tem caracteres que mudam a direção do texto
Depois de uma extensão de documento ou mídia há uma extensão executável
O arquivo tem nome de documento, mas é um programa
O nome tem um caractere invisível
Espaços escondem a extensão executável depois da de documento
Extensão executável seguida de espaços ou pontos
Um caractere especial imita o ponto da extensão
O arquivo tem nome de documento, mas é um atalho
O arquivo tem nome de documento, mas é um script
O arquivo é um ZIP, apesar do nome
Corresponde a uma regra local; verifique o arquivo antes de abrir
Limite de arquivos ou resultados atingido
O arquivo mudou ou sumiu; resultados anteriores descartados
Nenhum arquivo encontrado nos locais escolhidos
Base diária de no máximo 7 dias (autenticidade não verificada)
Base diária com mais de 7 dias
Falta a base principal ou a diária
Atualizar o ClamAV
Cancelar a atualização
Nenhuma atualização em andamento
Baixando e testando assinaturas…
A base está atualizada.
Atualização automática (nesta sessão)
Verificar a base
Desconectar o ClamAV""",
"nl": """Bescherming automatisch instellen
Automatisch instellen inschakelen
Automatische downloads uitschakelen
ClamAV opnieuw voorbereiden
De officiële ClamAV-engine, de handtekeningen en de waarschuwingslijst van CERT Polska automatisch downloaden? De eerste download kan enkele minuten duren en honderden MB groot zijn. Het programma zoekt ook bij volgende starts naar updates, zolang het open is. De aanbieders zien je IP-adres en gegevens over het verzoek, maar niet je bestanden, hashes, berichten of gecontroleerde adressen. Je kunt downloads uitschakelen bij ‘Engines en databases’. Er start geen bewaking op de achtergrond; laat je virusscanner aan.
ClamAV en handtekeningen worden voorbereid…
ClamAV kon niet worden voorbereid. Controleer de verbinding of kies zelf een vertrouwde engine.
Programma wordt gesloten, even geduld…
Bètatestversie · laat je virusscanner aan. Lokale analyse; downloads van gegevens zijn optioneel, bestanden worden niet geüpload.
ClamAV niet verbonden
Het bericht is leeg of wordt niet ondersteund.
Verzoek om een BLIK-code
Verzoek om een BLIK-code met druk of verdachte context
Verzoek om toegang op afstand te installeren
Toegang op afstand gevraagd met druk of namens een bank
Noodgeval in de familie en verzoek om geld
Zogenaamd noodgeval in de familie
Bank of overheid, waarschuwing over rekening en betaalverzoek
Nieuw nummer en verzoek om geld
Nieuw nummer en betalingen
Druk, geheimhouding of beloofde terugbetaling bij een geldverzoek
Verzoek om wachtwoord of verificatiecode
Verzoek om wachtwoord of code met druk of valse identiteit
Waarschuwing over een account
Bezorgprobleem met link en verzoek om betaling of gegevens
Bezorgprobleem, controleer dit zelf
Belegging met beloofde winst en oproep tot actie
Belegging met gegarandeerde winst
Accountwaarschuwing met link en oproep tot actie
Verkoopsite en zogenaamde betaling
Verzoek om geld over te maken naar een zogenaamd veilige rekening
Zogenaamde belastingteruggave en vraag om gegevens
Dreiging om stroom, gas of water af te sluiten
Eis om een zogenaamde boete te betalen
Zogenaamd verlopen abonnement of mislukte betaling
Baan aangeboden met kosten vooraf
Prijs waarvoor kosten worden gevraagd
Lening met kosten vooraf
Belofte om geld terug te halen tegen betaling
Verzoek om een cadeaukaartcode te sturen
Gewijzigd rekeningnummer voor een factuur
Zogenaamde betaalopdracht van een leidinggevende
Verzoek om een onverwachte aanmelding goed te keuren
Simactivering en vraag om een code
QR-code samen met een betaalverzoek
Emotionele taal samen met een verzoek om geld
Zogenaamde kosten voor medische zorg
Zogenaamde douanekosten voor een pakket
Verzoek om een app uit onbekende bron te installeren
Experimentele regels, geen oordeel van AI. Stuur geen codes of geld en installeer geen toegang op afstand op verzoek van een vreemde. Controleer het via een nummer dat je al kent.
Controleer je pakket in de officiële app van de bezorger, zonder de link te gebruiken.
Stort geen geld vanwege een bericht. Controleer het bedrijf zelf.
Open zelf de officiële app van je bank of bel het officiële nummer. Volg de link niet.
Bel de persoon op het bekende nummer voordat je geld stuurt.
Installeer geen software voor besturing op afstand en deel geen scherm of codes met een onverwachte beller. Heb je al toegang gegeven, verbreek die dan zelf en controleer het via een officieel contact.
Deel geen wachtwoord of inlogcode. Controleer je account bij de officiële dienst.
Verbreek het contact en controleer het verzoek zelf. Haast is geen reden om meteen te betalen.
Controleer betaling en bestelling in de app van de site; geef de koper geen kaartgegevens.
Maak niets over naar de genoemde rekening. Verbreek het contact en bel zelf je bank.
Controleer de teruggave bij de officiële belastingdienst, niet via een toegestuurd formulier.
Controleer je saldo bij de leverancier via de bekende site of app.
Controleer de melding bij de officiële dienst van de instantie.
Open zelf je account en controleer het abonnement zonder gegevens uit het bericht in te vullen.
Controleer de werkgever zelf; betaal niets vooraf.
Betaal niet voor een ongecontroleerde prijs. Controleer wie de actie organiseert.
Controleer de geldverstrekker en het contract voordat je geld stuurt.
Betaal geen onbekende tussenpersoon; neem zelf contact op met je bank of de bevoegde instantie.
Stuur geen codes van cadeaukaarten. Controleer wie erom vraagt.
Laat het nieuwe rekeningnummer vóór betaling bevestigen via bekende contactgegevens van de leverancier.
Vraag je leidinggevende via een bekend kanaal en volg de goedkeuringsregels van het bedrijf.
Keur geen aanmelding goed die je niet zelf startte. Controleer het account bij de officiële dienst.
Deel geen activeringscode. Neem bij een onverwacht verzoek zelf contact op met je provider.
Controleer ontvanger, bedrag en bestemming; scan geen onbekende code om te betalen.
Beslis niet onder emotionele druk. Controleer de identiteit en praat met iemand die je vertrouwt.
Bel de zorgverlener op het officiële nummer om het verzoek te controleren.
Controleer pakket en kosten via het officiële contact van de bezorger.
Installeer geen bijlage en wijzig geen beveiliging op verzoek van een beller. Controleer de officiële bron.
Bescherming voor het gezin: seniorenmodus
Stop voordat je iets doet. Controleer een bericht of beantwoord een paar vragen over een gesprek. Het programma luistert geen gesprekken af en leest berichten niet automatisch.
Beantwoord elke vraag zelf. Kies bij twijfel ‘Weet ik niet’. Dit is een checklist, geen opname en geen oordeel van AI.
Vraagt iemand om een BLIK-code, overschrijving of betaling?
Vraagt iemand om je wachtwoord, bankgegevens of een verificatiecode?
Moet je een app voor toegang op afstand installeren of je scherm delen?
Zegt iemand familie, bankmedewerker of ambtenaar te zijn zonder onafhankelijke bevestiging?
Word je opgejaagd, bang gemaakt of mag je met niemand contact opnemen?
Moet je een link openen, een QR-code scannen of betalen op een onbekende site?
Vorige vraag
Vraag {current} van {total}
Stuur geen geld of codes en installeer geen toegang op afstand voordat je het verzoek zelf hebt gecontroleerd. Hang op als je druk voelt. Bel de persoon of instelling op een nummer dat je al kent.
Vraag iemand die je vertrouwt om hulp
Ik heb een verdacht verzoek gekregen. Neem contact met me op, dan controleren we het samen.
Neem zelf contact op met iemand die je vertrouwt. Je kunt de algemene tekst hieronder kopiëren; die bevat geen berichten, codes of resultaten.
Plak het bericht en kies ‘Controleren’. Er is geen automatische bewaking.
Het bericht kon niet worden geanalyseerd. Vertrouw niet op deze controle.
Bericht
Gesprek
Hulp
Opnieuw beginnen
Ja
Nee
Weet ik niet
Controleren
STOP: controleer eerst
Twijfel je: neem een pauze en controleer
Geen signalen gekozen; dat is geen garantie
Lengte van het wachtwoord (16–128)
Het wachtwoord wordt op deze computer gemaakt en niet opgeslagen. Dit is experimenteel: gebruik het niet voor belangrijke accounts. Kopieer alleen als het nodig is, want klembord en scherm kunnen worden bekeken.
Wissen
Wachtwoordgenerator
APK-controle
Waarschuwingslijst inschakelen
Waarschuwingslijst uitschakelen
Waarschuwingslijst uit
Waarschuwingslijst wordt gedownload…
Waarschuwingslijst niet beschikbaar, analyse onvolledig
Waarschuwingslijst verlopen, analyse onvolledig
Waarschuwingslijst van CERT Polska: {count} domeinen (alleen deze sessie)
Waarschuwingslijst uit; alleen tekst en regels zijn gecontroleerd.
Waarschuwingslijst niet beschikbaar: reputatie niet gecontroleerd.
Waarschuwingslijst verlopen: controle onvolledig.
Lokale controle met de waarschuwingslijst actief.
Let op: dit domein of het bovenliggende domein staat op de lijst van CERT Polska. Vul geen gegevens in en betaal niet voordat je het zelf hebt gecontroleerd.
Het domein staat niet op de gedownloade lijst. Dat bewijst niet dat het veilig is.
Reputatie niet gecontroleerd voor dit adres (IP of niet-ondersteunde vorm).
Gecontroleerde bestanden (SHA-256): {hashed} · Gevonden: {detected} · Verdacht: {review} · Beperkt: {limited} · Onbekend: {unknown}
Limiet van één scan bereikt ({limit} resultaten). De rest is niet gescand. Kies kleinere mappen.
Onbekend = geen duidelijk resultaat. Dat betekent niet dat het bestand veilig is.
Hashes en YARA
Ondertekende indicatoren
Openbare waarschuwingslijst
Versleutelde kopieën
Alle bestanden
De naam bevat tekens die de leesrichting veranderen
Na een document- of media-extensie volgt een uitvoerbare extensie
Het bestand heet een document, maar is een programma
De naam bevat een onzichtbaar teken
Spaties verbergen de uitvoerbare extensie achter een documentextensie
Uitvoerbare extensie gevolgd door spaties of punten
Een speciaal teken lijkt op de punt van de extensie
Het bestand heet een document, maar is een snelkoppeling
Het bestand heet een document, maar is een script
Het bestand is een ZIP, ondanks de naam
Een lokale regel komt overeen; controleer het bestand voordat je het opent
Limiet voor bestanden of resultaten bereikt
Het bestand is gewijzigd of verdwenen; eerdere resultaten vervallen
Geen bestanden gevonden op de gekozen plaatsen
Dagelijkse database hooguit 7 dagen oud (echtheid niet gecontroleerd)
Dagelijkse database ouder dan 7 dagen
Hoofd- of dagelijkse database ontbreekt
ClamAV bijwerken
Update annuleren
Geen update bezig
Handtekeningen worden gedownload en getest…
De database is bijgewerkt.
Automatisch bijwerken (deze sessie)
Database controleren
ClamAV loskoppelen""",
"cs": """Automatické nastavení ochrany
Zapnout automatické nastavení
Vypnout automatické stahování
Znovu připravit ClamAV
Stahovat automaticky oficiální ClamAV, jeho signatury a seznam varování CERT Polska? První stažení může trvat několik minut a mít stovky MB. Program bude hledat aktualizace i při dalších spuštěních, dokud je otevřený. Poskytovatelé uvidí vaši IP adresu a údaje o požadavku, ne však vaše soubory, otisky, zprávy ani kontrolované adresy. Stahování lze vypnout v části „Moduly a databáze“. Nespouští se žádné sledování na pozadí; nechte svůj antivirus zapnutý.
Připravuje se ClamAV a signatury…
ClamAV se nepodařilo připravit. Zkontrolujte připojení nebo sami vyberte důvěryhodný modul.
Program se zavírá, čekejte prosím…
Testovací beta verze · nechte svůj antivirus zapnutý. Místní analýza; stahování dat je volitelné, soubory se neodesílají.
ClamAV není připojen
Zpráva je prázdná nebo není podporována.
Žádost o kód BLIK
Žádost o kód BLIK s nátlakem nebo podezřelými okolnostmi
Žádost o instalaci vzdáleného přístupu
Žádost o vzdálený přístup s nátlakem nebo jménem banky
Nouze v rodině a žádost o peníze
Údajná nouze v rodině
Banka nebo úřad, varování o účtu a žádost o platbu
Nové číslo a žádost o peníze
Nové číslo a platby
Nátlak, utajení nebo slib vrácení se žádostí o peníze
Žádost o heslo nebo ověřovací kód
Žádost o heslo nebo kód s nátlakem či falešnou identitou
Varování o účtu
Problém s doručením, odkaz a žádost o platbu nebo údaje
Problém s doručením, ověřte si to sami
Investice se slíbeným ziskem a výzvou k akci
Investice se zaručeným ziskem
Varování o účtu s odkazem a výzvou k akci
Inzertní portál a údajné přijetí platby
Žádost o převod peněz na údajně bezpečný účet
Údajné vrácení daně a žádost o údaje
Hrozba odpojením elektřiny, plynu nebo vody
Požadavek zaplatit údajnou pokutu
Údajný konec předplatného nebo neúspěšná platba
Nabídka práce s poplatkem předem
Výhra, za kterou se chce poplatek
Půjčka s poplatkem předem
Slib vrácení peněz za poplatek
Žádost o zaslání kódu dárkové karty
Změněné číslo účtu u faktury
Údajný příkaz k platbě od nadřízeného
Žádost o schválení nečekaného přihlášení
Aktivace SIM a žádost o kód
QR kód spolu se žádostí o platbu
Citová slova spolu se žádostí o peníze
Údajný poplatek za zdravotní služby
Údajný celní poplatek za zásilku
Žádost o instalaci aplikace z neověřeného zdroje
Experimentální pravidla, ne verdikt AI. Na žádost cizích neposílejte kódy ani peníze a neinstalujte vzdálený přístup. Ověřte si to na čísle, které už znáte.
Zkontrolujte zásilku přímo v oficiální aplikaci dopravce, ne přes odkaz.
Nevkládejte peníze na základě zprávy. Společnost si ověřte sami.
Sami otevřete oficiální aplikaci banky nebo zavolejte na oficiální číslo. Odkaz neotvírejte.
Než pošlete peníze, zavolejte dané osobě na její dosavadní číslo.
Neinstalujte vzdálené ovládání a nesdílejte obrazovku ani kódy s nečekaným volajícím. Pokud jste přístup už dali, sami ho ukončete a ověřte žádost přes oficiální kontakt.
Nesdělujte heslo ani přihlašovací kód. Účet zkontrolujte v oficiální službě.
Přerušte kontakt a žádost si ověřte. Spěch není důvod platit hned.
Platbu i objednávku zkontrolujte v aplikaci portálu; kupujícímu nedávejte údaje karty.
Na uvedený účet nic neposílejte. Ukončete kontakt a sami zavolejte bance.
Vrácení daně ověřte přímo u finanční správy, ne přes zaslaný formulář.
Stav účtu ověřte u dodavatele na známém webu nebo v aplikaci.
Oznámení ověřte v oficiální službě příslušného úřadu.
Sami otevřete svůj účet a předplatné zkontrolujte bez zadávání údajů ze zprávy.
Zaměstnavatele si ověřte; nic neplaťte předem.
Neplaťte za neověřenou výhru. Ověřte pořadatele.
Než pošlete peníze, ověřte poskytovatele půjčky i smlouvu.
Neplaťte neověřenému prostředníkovi; sami kontaktujte banku nebo příslušný úřad.
Neposílejte kódy dárkových karet. Ověřte, kdo o ně žádá.
Nový účet si před platbou potvrďte s dodavatelem přes dříve známé kontakty.
Ověřte si to u nadřízeného známou cestou a dodržte firemní postup.
Neschvalujte přihlášení, které jste nezahájili. Účet zkontrolujte v oficiální službě.
Aktivační kód nikomu nedávejte. Nečekali jste ho? Sami kontaktujte operátora.
Ověřte příjemce, částku a cíl; neznámý kód pro platbu neskenujte.
Nerozhodujte se pod citovým tlakem. Ověřte totožnost a promluvte si s někým, komu věříte.
Žádost ověřte u zdravotnického zařízení na jeho oficiálním čísle.
Zásilku a poplatky ověřte přes oficiální kontakt dopravce.
Neinstalujte přílohy a neměňte zabezpečení telefonu na žádost volajícího. Ověřte oficiální zdroj.
Ochrana rodiny: režim pro seniory
Než něco uděláte, zastavte se. Zkontrolujte zprávu nebo odpovězte na pár otázek o hovoru. Program neposlouchá hovory ani sám nečte zprávy.
Na každou otázku odpovězte sami. Nejste-li si jistí, zvolte „Nevím“. Je to kontrolní seznam, ne nahrávka ani verdikt AI.
Žádá někdo kód BLIK, převod peněz nebo platbu?
Žádá někdo vaše heslo, bankovní údaje nebo ověřovací kód?
Máte nainstalovat vzdálený přístup nebo sdílet obrazovku?
Vydává se někdo za příbuzného, pracovníka banky nebo úředníka bez nezávislého ověření?
Spěchá na vás, straší vás nebo říká, abyste nikoho nekontaktovali?
Máte otevřít odkaz, naskenovat QR kód nebo zaplatit na neznámém webu?
Předchozí otázka
Otázka {current} z {total}
Neposílejte peníze ani kódy a neinstalujte vzdálený přístup, dokud si žádost neověříte. Cítíte-li nátlak, zavěste. Zavolejte osobě nebo instituci na číslo, které už znáte.
Požádejte o pomoc někoho, komu věříte
Dostal(a) jsem podezřelou žádost. Ozvi se mi, ať ji spolu ověříme.
Sami kontaktujte někoho, komu věříte. Obecný text níže můžete zkopírovat; neobsahuje vaše zprávy, kódy ani výsledky.
Vložte zprávu a zvolte „Zkontrolovat“. Nic se nesleduje automaticky.
Zprávu se nepodařilo zkontrolovat. Na tuto kontrolu se nespoléhejte.
Zpráva
Hovor
Pomoc
Začít znovu
Ano
Ne
Nevím
Zkontrolovat
STOP: nejdřív ověřte
Nejste si jistí: dejte si pauzu a ověřte to
Nevybrali jste žádný příznak; není to záruka
Délka hesla (16–128)
Heslo vzniká na tomto počítači a neukládá se. Funkce je experimentální; nepoužívejte ji pro důležité účty. Kopírujte jen v nutném případě, schránku i obrazovku může někdo sledovat.
Vymazat
Generátor hesel
Kontrola APK
Zapnout seznam varování
Vypnout seznam varování
Seznam varování je vypnutý
Stahuje se seznam varování…
Seznam varování není dostupný, analýza je částečná
Seznam varování je zastaralý, analýza je částečná
Seznam varování CERT Polska: {count} domén (jen tato relace)
Seznam varování je vypnutý; zkontroloval se jen text a pravidla.
Seznam varování není dostupný: pověst adresy neověřena.
Seznam varování je zastaralý: kontrola není úplná.
Místní kontrola podle seznamu varování je zapnutá.
Varování: tato doména nebo nadřazená doména je na seznamu CERT Polska. Nezadávejte údaje a neplaťte, dokud si to neověříte.
Doména na staženém seznamu není. To nedokazuje, že je bezpečná.
Pověst této adresy se neověřila (IP adresa nebo nepodporovaný tvar).
Zkontrolované soubory (SHA-256): {hashed} · Nálezy: {detected} · Podezřelé: {review} · Omezené: {limited} · Neurčené: {unknown}
Dosažen limit jedné kontroly ({limit} výsledků). Zbytek se nezkontroloval. Vyberte menší složky.
Neurčené = bez jasného výsledku. Neznamená to, že je soubor bezpečný.
Otisky a YARA
Podepsané indikátory
Veřejný seznam varování
Šifrované kopie
Všechny soubory
Název obsahuje znaky měnící směr textu
Za příponou dokumentu nebo média je spustitelná přípona
Soubor se jmenuje jako dokument, ale je to program
Název obsahuje neviditelný znak
Mezery skrývají spustitelnou příponu za příponou dokumentu
Za spustitelnou příponou jsou mezery nebo tečky
Zvláštní znak napodobuje tečku před příponou
Soubor se jmenuje jako dokument, ale je to zástupce
Soubor se jmenuje jako dokument, ale je to skript
Soubor je ZIP, i když se jmenuje jinak
Odpovídá místnímu pravidlu; před otevřením soubor prověřte
Dosažen limit souborů nebo výsledků
Soubor se změnil nebo zmizel; dřívější výsledky neplatí
Na vybraných místech nejsou žádné soubory
Denní databáze nejvýše 7 dní stará (pravost neověřena)
Denní databáze starší než 7 dní
Chybí hlavní nebo denní databáze
Aktualizovat ClamAV
Zrušit aktualizaci
Žádná aktualizace neprobíhá
Stahují a testují se signatury…
Databáze je aktuální.
Automaticky aktualizovat (tato relace)
Zkontrolovat databázi
Odpojit ClamAV""",
"sk": """Automatické nastavenie ochrany
Zapnúť automatické nastavenie
Vypnúť automatické sťahovanie
Znova pripraviť ClamAV
Sťahovať automaticky oficiálny ClamAV, jeho signatúry a zoznam varovaní CERT Polska? Prvé stiahnutie môže trvať niekoľko minút a mať stovky MB. Program bude hľadať aktualizácie aj pri ďalších spusteniach, kým je otvorený. Poskytovatelia uvidia vašu IP adresu a údaje o požiadavke, no nie vaše súbory, odtlačky, správy ani kontrolované adresy. Sťahovanie možno vypnúť v časti „Moduly a databázy“. Nespúšťa sa žiadne sledovanie na pozadí; nechajte svoj antivírus zapnutý.
Pripravuje sa ClamAV a signatúry…
ClamAV sa nepodarilo pripraviť. Skontrolujte pripojenie alebo sami vyberte dôveryhodný modul.
Program sa zatvára, čakajte prosím…
Testovacia beta verzia · nechajte svoj antivírus zapnutý. Miestna analýza; sťahovanie údajov je voliteľné, súbory sa neodosielajú.
ClamAV nie je pripojený
Správa je prázdna alebo nie je podporovaná.
Žiadosť o kód BLIK
Žiadosť o kód BLIK s nátlakom alebo podozrivými okolnosťami
Žiadosť o inštaláciu vzdialeného prístupu
Žiadosť o vzdialený prístup s nátlakom alebo v mene banky
Núdza v rodine a žiadosť o peniaze
Údajná núdza v rodine
Banka alebo úrad, varovanie o účte a žiadosť o platbu
Nové číslo a žiadosť o peniaze
Nové číslo a platby
Nátlak, utajenie alebo sľub vrátenia so žiadosťou o peniaze
Žiadosť o heslo alebo overovací kód
Žiadosť o heslo alebo kód s nátlakom či falošnou identitou
Varovanie o účte
Problém s doručením, odkaz a žiadosť o platbu alebo údaje
Problém s doručením, overte si to sami
Investícia so sľúbeným ziskom a výzvou konať
Investícia so zaručeným ziskom
Varovanie o účte s odkazom a výzvou konať
Inzertný portál a údajné prijatie platby
Žiadosť o prevod peňazí na údajne bezpečný účet
Údajné vrátenie dane a žiadosť o údaje
Hrozba odpojením elektriny, plynu alebo vody
Požiadavka zaplatiť údajnú pokutu
Údajný koniec predplatného alebo neúspešná platba
Ponuka práce s poplatkom vopred
Výhra, za ktorú sa pýta poplatok
Pôžička s poplatkom vopred
Sľub vrátenia peňazí za poplatok
Žiadosť o zaslanie kódu darčekovej karty
Zmenené číslo účtu pri faktúre
Údajný príkaz na platbu od nadriadeného
Žiadosť o schválenie nečakaného prihlásenia
Aktivácia SIM a žiadosť o kód
QR kód spolu so žiadosťou o platbu
Citové slová spolu so žiadosťou o peniaze
Údajný poplatok za zdravotné služby
Údajný colný poplatok za zásielku
Žiadosť o inštaláciu aplikácie z neovereného zdroja
Experimentálne pravidlá, nie verdikt AI. Na žiadosť cudzích neposielajte kódy ani peniaze a neinštalujte vzdialený prístup. Overte si to na čísle, ktoré už poznáte.
Zásielku skontrolujte priamo v oficiálnej aplikácii dopravcu, nie cez odkaz.
Nevkladajte peniaze na základe správy. Spoločnosť si overte sami.
Sami otvorte oficiálnu aplikáciu banky alebo zavolajte na oficiálne číslo. Odkaz neotvárajte.
Skôr než pošlete peniaze, zavolajte danej osobe na jej doterajšie číslo.
Neinštalujte vzdialené ovládanie a nezdieľajte obrazovku ani kódy s nečakaným volajúcim. Ak ste prístup už dali, sami ho ukončite a žiadosť overte cez oficiálny kontakt.
Neprezrádzajte heslo ani prihlasovací kód. Účet skontrolujte v oficiálnej službe.
Prerušte kontakt a žiadosť si overte. Náhlenie nie je dôvod platiť hneď.
Platbu aj objednávku skontrolujte v aplikácii portálu; kupujúcemu nedávajte údaje karty.
Na uvedený účet nič neposielajte. Ukončite kontakt a sami zavolajte banke.
Vrátenie dane overte priamo na finančnej správe, nie cez zaslaný formulár.
Stav účtu overte u dodávateľa na známom webe alebo v aplikácii.
Oznámenie overte v oficiálnej službe príslušného úradu.
Sami otvorte svoj účet a predplatné skontrolujte bez zadávania údajov zo správy.
Zamestnávateľa si overte; nič neplaťte vopred.
Neplaťte za neoverenú výhru. Overte organizátora.
Skôr než pošlete peniaze, overte poskytovateľa pôžičky aj zmluvu.
Neplaťte neoverenému sprostredkovateľovi; sami kontaktujte banku alebo príslušný úrad.
Neposielajte kódy darčekových kariet. Overte, kto o ne žiada.
Nový účet si pred platbou potvrďte s dodávateľom cez skôr známe kontakty.
Overte si to u nadriadeného známou cestou a dodržte firemný postup.
Neschvaľujte prihlásenie, ktoré ste nezačali. Účet skontrolujte v oficiálnej službe.
Aktivačný kód nikomu nedávajte. Nečakali ste ho? Sami kontaktujte operátora.
Overte príjemcu, sumu a cieľ; neznámy kód na platbu neskenujte.
Nerozhodujte sa pod citovým tlakom. Overte totožnosť a porozprávajte sa s niekým, komu dôverujete.
Žiadosť overte v zdravotníckom zariadení na jeho oficiálnom čísle.
Zásielku a poplatky overte cez oficiálny kontakt dopravcu.
Neinštalujte prílohy a nemeňte zabezpečenie telefónu na žiadosť volajúceho. Overte oficiálny zdroj.
Ochrana rodiny: režim pre seniorov
Skôr než niečo urobíte, zastavte sa. Skontrolujte správu alebo odpovedzte na pár otázok o hovore. Program nepočúva hovory ani sám nečíta správy.
Na každú otázku odpovedzte sami. Ak si nie ste istí, zvoľte „Neviem“. Je to kontrolný zoznam, nie nahrávka ani verdikt AI.
Žiada niekto kód BLIK, prevod peňazí alebo platbu?
Žiada niekto vaše heslo, bankové údaje alebo overovací kód?
Máte nainštalovať vzdialený prístup alebo zdieľať obrazovku?
Vydáva sa niekto za príbuzného, pracovníka banky alebo úradníka bez nezávislého overenia?
Súri vás, straší vás alebo hovorí, aby ste nikoho nekontaktovali?
Máte otvoriť odkaz, naskenovať QR kód alebo zaplatiť na neznámom webe?
Predchádzajúca otázka
Otázka {current} z {total}
Neposielajte peniaze ani kódy a neinštalujte vzdialený prístup, kým si žiadosť neoveríte. Ak cítite nátlak, zložte. Zavolajte osobe alebo inštitúcii na číslo, ktoré už poznáte.
Požiadajte o pomoc niekoho, komu dôverujete
Dostal(a) som podozrivú žiadosť. Ozvi sa mi, nech ju spolu overíme.
Sami kontaktujte niekoho, komu dôverujete. Všeobecný text nižšie môžete skopírovať; neobsahuje vaše správy, kódy ani výsledky.
Vložte správu a zvoľte „Skontrolovať“. Nič sa nesleduje automaticky.
Správu sa nepodarilo skontrolovať. Na túto kontrolu sa nespoliehajte.
Správa
Hovor
Pomoc
Začať znova
Áno
Nie
Neviem
Skontrolovať
STOP: najprv overte
Nie ste si istí: dajte si pauzu a overte to
Nevybrali ste žiadny príznak; nie je to záruka
Dĺžka hesla (16–128)
Heslo vzniká na tomto počítači a neukladá sa. Funkcia je experimentálna; nepoužívajte ju pre dôležité účty. Kopírujte len v nutnom prípade, schránku aj obrazovku môže niekto sledovať.
Vymazať
Generátor hesiel
Kontrola APK
Zapnúť zoznam varovaní
Vypnúť zoznam varovaní
Zoznam varovaní je vypnutý
Sťahuje sa zoznam varovaní…
Zoznam varovaní nie je dostupný, analýza je čiastočná
Zoznam varovaní je zastaraný, analýza je čiastočná
Zoznam varovaní CERT Polska: {count} domén (len táto relácia)
Zoznam varovaní je vypnutý; skontroloval sa len text a pravidlá.
Zoznam varovaní nie je dostupný: povesť adresy neoverená.
Zoznam varovaní je zastaraný: kontrola nie je úplná.
Miestna kontrola podľa zoznamu varovaní je zapnutá.
Varovanie: táto doména alebo nadradená doména je na zozname CERT Polska. Nezadávajte údaje a neplaťte, kým si to neoveríte.
Doména na stiahnutom zozname nie je. To nedokazuje, že je bezpečná.
Povesť tejto adresy sa neoverila (IP adresa alebo nepodporovaný tvar).
Skontrolované súbory (SHA-256): {hashed} · Nálezy: {detected} · Podozrivé: {review} · Obmedzené: {limited} · Neurčené: {unknown}
Dosiahnutý limit jednej kontroly ({limit} výsledkov). Zvyšok sa neskontroloval. Vyberte menšie priečinky.
Neurčené = bez jasného výsledku. Neznamená to, že je súbor bezpečný.
Odtlačky a YARA
Podpísané indikátory
Verejný zoznam varovaní
Šifrované kópie
Všetky súbory
Názov obsahuje znaky meniace smer textu
Za príponou dokumentu alebo média je spustiteľná prípona
Súbor sa volá ako dokument, ale je to program
Názov obsahuje neviditeľný znak
Medzery skrývajú spustiteľnú príponu za príponou dokumentu
Za spustiteľnou príponou sú medzery alebo bodky
Zvláštny znak napodobňuje bodku pred príponou
Súbor sa volá ako dokument, ale je to odkaz
Súbor sa volá ako dokument, ale je to skript
Súbor je ZIP, hoci sa volá inak
Zodpovedá miestnemu pravidlu; pred otvorením súbor preverte
Dosiahnutý limit súborov alebo výsledkov
Súbor sa zmenil alebo zmizol; predchádzajúce výsledky neplatia
Na vybraných miestach nie sú žiadne súbory
Denná databáza najviac 7 dní stará (pravosť neoverená)
Denná databáza staršia ako 7 dní
Chýba hlavná alebo denná databáza
Aktualizovať ClamAV
Zrušiť aktualizáciu
Žiadna aktualizácia neprebieha
Sťahujú a testujú sa signatúry…
Databáza je aktuálna.
Automaticky aktualizovať (táto relácia)
Skontrolovať databázu
Odpojiť ClamAV""",
"uk": """Автоматичне налаштування захисту
Увімкнути автоматичне налаштування
Вимкнути автоматичне завантаження
Знову підготувати ClamAV
Автоматично завантажувати офіційний ClamAV, його сигнатури та список попереджень CERT Polska? Перше завантаження може тривати кілька хвилин і займати сотні МБ. Програма шукатиме оновлення й під час наступних запусків, поки вона відкрита. Постачальники бачать вашу IP-адресу та дані запиту, але не ваші файли, хеші, повідомлення чи перевірені адреси. Завантаження можна вимкнути в розділі «Модулі та бази». Стеження у фоні не запускається; залиште свій антивірус увімкненим.
Готуємо ClamAV і сигнатури…
Не вдалося підготувати ClamAV. Перевірте з’єднання або самі виберіть надійний модуль.
Програма закривається, зачекайте…
Тестова бета-версія · залиште свій антивірус увімкненим. Локальний аналіз; завантаження даних необов’язкове, файли не надсилаються.
ClamAV не підключено
Повідомлення порожнє або не підтримується.
Прохання надати код BLIK
Прохання надати код BLIK із тиском або підозрілими обставинами
Прохання встановити віддалений доступ
Вимога віддаленого доступу з тиском або від імені банку
Біда в родині та прохання про гроші
Нібито біда в родині
Банк або установа, попередження про рахунок і вимога платежу
Новий номер і прохання про гроші
Новий номер і платежі
Тиск, таємність або обіцянка повернути гроші
Запит пароля або коду підтвердження
Запит пароля або коду з тиском чи під чужим ім’ям
Попередження про обліковий запис
Проблема з доставкою, посилання та вимога платежу або даних
Проблема з доставкою, перевірте самостійно
Інвестиція з обіцяним прибутком і закликом діяти
Інвестиція з гарантованим прибутком
Попередження про рахунок із посиланням і закликом діяти
Сайт оголошень і нібито отримання оплати
Прохання переказати гроші на нібито безпечний рахунок
Нібито повернення податку та запит даних
Погроза вимкнути світло, газ або воду
Вимога сплатити нібито штраф
Нібито кінець підписки або невдалий платіж
Пропозиція роботи з платою наперед
Виграш, за який просять плату
Позика з платою наперед
Обіцянка повернути гроші за плату
Прохання надіслати код подарункової картки
Змінений рахунок для оплати фактури
Нібито розпорядження керівника про платіж
Прохання підтвердити неочікуваний вхід
Активація SIM і запит коду
QR-код разом із вимогою платежу
Слова про почуття разом із проханням про гроші
Нібито плата за медичні послуги
Нібито митний збір за посилку
Прохання встановити застосунок із неперевіреного джерела
Експериментальні правила, а не висновок ШІ. Не надсилайте кодів і грошей та не встановлюйте віддалений доступ на прохання незнайомців. Перевірте за номером, який ви вже знаєте.
Перевірте посилку в офіційному застосунку перевізника, а не за посиланням.
Не вносьте грошей через повідомлення. Перевірте компанію самостійно.
Самі відкрийте офіційний застосунок банку або зателефонуйте на офіційний номер. Не переходьте за посиланням.
Перш ніж надсилати гроші, зателефонуйте цій людині на її звичний номер.
Не встановлюйте програм віддаленого керування та не показуйте екран чи коди неочікуваному співрозмовнику. Якщо доступ уже надано, самі завершіть його й перевірте прохання через офіційний контакт.
Не повідомляйте пароль чи код входу. Перевірте обліковий запис в офіційному сервісі.
Перервіть розмову й перевірте прохання самостійно. Поспіх — не причина платити одразу.
Перевірте оплату й замовлення в застосунку сайту; не давайте покупцеві дані картки.
Нічого не переказуйте на вказаний рахунок. Завершіть розмову й самі зателефонуйте в банк.
Перевірте повернення податку в офіційній податковій службі, а не в надісланій формі.
Перевірте баланс у постачальника на знайомому сайті або в застосунку.
Перевірте повідомлення в офіційній службі відповідного органу.
Самі відкрийте свій обліковий запис і перевірте підписку, не вводячи даних із повідомлення.
Перевірте роботодавця самостійно; нічого не платіть наперед.
Не платіть за неперевірений виграш. Перевірте організатора.
Перевірте кредитора й договір, перш ніж надсилати гроші.
Не платіть неперевіреному посередникові; самі зверніться до банку або відповідного органу.
Не надсилайте кодів подарункових карток. Перевірте, хто просить.
Перед оплатою підтвердьте новий рахунок у постачальника через уже відомі контакти.
Перепитайте керівника звичним способом і дотримуйтеся правил компанії.
Не підтверджуйте вхід, якого ви не починали. Перевірте обліковий запис в офіційному сервісі.
Нікому не давайте код активації. Якщо запит неочікуваний, самі зверніться до оператора.
Перевірте одержувача, суму й призначення; не скануйте невідомий код для оплати.
Не вирішуйте під емоційним тиском. Перевірте особу й порадьтеся з людиною, якій довіряєте.
Зателефонуйте до медичного закладу на офіційний номер і перевірте вимогу.
Перевірте посилку й збори через офіційний контакт перевізника.
Не встановлюйте вкладень і не змінюйте захист телефону на прохання співрозмовника. Перевірте офіційне джерело.
Захист родини: режим для старших
Зупиніться, перш ніж діяти. Перевірте повідомлення або дайте відповідь на кілька запитань про розмову. Програма не слухає дзвінків і сама не читає повідомлень.
Відповідайте на кожне запитання самі. Якщо сумніваєтеся, виберіть «Не знаю». Це список для перевірки, а не запис і не висновок ШІ.
Хтось просить код BLIK, переказ або платіж?
Хтось питає ваш пароль, банківські дані або код підтвердження?
Вас просять встановити віддалений доступ або показати екран?
Хтось називає себе родичем, працівником банку чи посадовцем без незалежного підтвердження?
Вас підганяють, лякають або кажуть ні з ким не говорити?
Вас просять відкрити посилання, сканувати QR-код або платити на незнайомому сайті?
Попереднє запитання
Запитання {current} з {total}
Не надсилайте грошей і кодів та не встановлюйте віддалений доступ, доки не перевірите прохання. Якщо відчуваєте тиск, покладіть слухавку. Зателефонуйте людині чи установі на номер, який ви вже знаєте.
Попросіть про допомогу людину, якій довіряєте
Мені надійшло підозріле прохання. Зв’яжися зі мною, перевіримо його разом.
Самі зверніться до людини, якій довіряєте. Загальний текст нижче можна скопіювати; у ньому немає ваших повідомлень, кодів чи результатів.
Вставте повідомлення й виберіть «Перевірити». Автоматичного стеження немає.
Не вдалося перевірити повідомлення. Не покладайтеся на цю перевірку.
Повідомлення
Розмова
Допомога
Почати знову
Так
Ні
Не знаю
Перевірити
СТОП: спершу перевірте
Не впевнені: зробіть паузу й перевірте
Жодної ознаки не вибрано; це не гарантія
Довжина пароля (16–128)
Пароль створюється на цьому комп’ютері й не зберігається. Функція експериментальна: не використовуйте її для важливих облікових записів. Копіюйте лише за потреби, бо буфер обміну й екран можуть бачити інші.
Очистити
Генератор паролів
Перевірка APK
Увімкнути список попереджень
Вимкнути список попереджень
Список попереджень вимкнено
Завантажуємо список попереджень…
Список попереджень недоступний, аналіз частковий
Список попереджень застарів, аналіз частковий
Список попереджень CERT Polska: {count} доменів (лише цей сеанс)
Список попереджень вимкнено; перевірено лише текст і правила.
Список попереджень недоступний: репутацію не перевірено.
Список попереджень застарів: перевірка неповна.
Локальна перевірка за списком попереджень увімкнена.
Увага: цей домен або вищий домен є у списку CERT Polska. Не вводьте даних і не платіть, доки не перевірите самостійно.
Домену немає у завантаженому списку. Це не доводить, що він безпечний.
Репутацію цієї адреси не перевірено (IP-адреса або непідтримуваний формат).
Перевірено файлів (SHA-256): {hashed} · Виявлено: {detected} · Підозрілі: {review} · Обмежені: {limited} · Невизначені: {unknown}
Досягнуто межі однієї перевірки ({limit} результатів). Решту не перевірено. Виберіть менші папки.
Невизначено = немає чіткого результату. Це не означає, що файл безпечний.
Хеші та YARA
Підписані індикатори
Публічний список попереджень
Зашифровані копії
Усі файли
Назва містить символи, що змінюють напрямок тексту
Після розширення документа або медіа стоїть виконуване розширення
Файл названо як документ, але це програма
Назва містить невидимий символ
Пробіли ховають виконуване розширення після розширення документа
Після виконуваного розширення стоять пробіли або крапки
Особливий символ імітує крапку перед розширенням
Файл названо як документ, але це ярлик
Файл названо як документ, але це скрипт
Файл є ZIP-архівом, хоча названий інакше
Збіг із локальним правилом; перевірте файл, перш ніж відкривати
Досягнуто межі кількості файлів або результатів
Файл змінився або зник; попередні результати відкинуто
У вибраних місцях файлів не знайдено
Щоденній базі не більше 7 днів (справжність не перевірено)
Щоденна база старша за 7 днів
Немає основної або щоденної бази
Оновити ClamAV
Скасувати оновлення
Оновлення не виконується
Завантажуємо й перевіряємо сигнатури…
База актуальна.
Автоматично оновлювати (цей сеанс)
Перевірити базу
Відключити ClamAV""",
"ru": """Автоматическая настройка защиты
Включить автоматическую настройку
Отключить автоматические загрузки
Снова подготовить ClamAV
Автоматически загружать официальный ClamAV, его сигнатуры и список предупреждений CERT Polska? Первая загрузка может занять несколько минут и сотни МБ. Программа будет искать обновления и при следующих запусках, пока она открыта. Поставщики видят ваш IP-адрес и данные запроса, но не ваши файлы, хеши, сообщения или проверенные адреса. Загрузки можно отключить в разделе «Модули и базы». Слежение в фоне не запускается; оставьте свой антивирус включённым.
Готовим ClamAV и сигнатуры…
Не удалось подготовить ClamAV. Проверьте соединение или сами выберите надёжный модуль.
Программа закрывается, подождите…
Тестовая бета-версия · оставьте свой антивирус включённым. Локальный анализ; загрузка данных по желанию, файлы не отправляются.
ClamAV не подключён
Сообщение пустое или не поддерживается.
Просьба назвать код BLIK
Просьба назвать код BLIK с давлением или подозрительными обстоятельствами
Просьба установить удалённый доступ
Требование удалённого доступа с давлением или от имени банка
Беда в семье и просьба о деньгах
Якобы беда в семье
Банк или ведомство, предупреждение о счёте и требование платежа
Новый номер и просьба о деньгах
Новый номер и платежи
Давление, секретность или обещание вернуть деньги
Запрос пароля или кода подтверждения
Запрос пароля или кода с давлением или от чужого имени
Предупреждение об учётной записи
Проблема с доставкой, ссылка и требование платежа или данных
Проблема с доставкой, проверьте сами
Инвестиция с обещанной прибылью и призывом действовать
Инвестиция с гарантированной прибылью
Предупреждение о счёте со ссылкой и призывом действовать
Сайт объявлений и якобы полученная оплата
Просьба перевести деньги на якобы безопасный счёт
Якобы возврат налога и запрос данных
Угроза отключить свет, газ или воду
Требование оплатить якобы штраф
Якобы конец подписки или неудачный платёж
Предложение работы с платой вперёд
Выигрыш, за который просят плату
Заём с платой вперёд
Обещание вернуть деньги за плату
Просьба прислать код подарочной карты
Изменённый счёт для оплаты
Якобы распоряжение начальника о платеже
Просьба подтвердить неожиданный вход
Активация SIM и запрос кода
QR-код вместе с требованием платежа
Слова о чувствах вместе с просьбой о деньгах
Якобы плата за медицинские услуги
Якобы таможенный сбор за посылку
Просьба установить приложение из непроверенного источника
Экспериментальные правила, а не вывод ИИ. Не отправляйте коды и деньги и не устанавливайте удалённый доступ по просьбе незнакомых. Проверьте по номеру, который вы уже знаете.
Проверьте посылку в официальном приложении перевозчика, а не по ссылке.
Не вносите деньги из-за сообщения. Проверьте компанию сами.
Сами откройте официальное приложение банка или позвоните по официальному номеру. Не переходите по ссылке.
Прежде чем отправлять деньги, позвоните человеку на его прежний номер.
Не устанавливайте программы удалённого управления и не показывайте экран или коды неожиданному собеседнику. Если доступ уже дан, сами завершите его и проверьте просьбу через официальный контакт.
Не сообщайте пароль или код входа. Проверьте учётную запись в официальном сервисе.
Прервите разговор и проверьте просьбу сами. Спешка — не повод платить сразу.
Проверьте оплату и заказ в приложении сайта; не давайте покупателю данные карты.
Ничего не переводите на указанный счёт. Завершите разговор и сами позвоните в банк.
Проверьте возврат налога в официальной налоговой службе, а не в присланной форме.
Проверьте баланс у поставщика на знакомом сайте или в приложении.
Проверьте уведомление в официальной службе нужного ведомства.
Сами откройте свою учётную запись и проверьте подписку, не вводя данных из сообщения.
Проверьте работодателя сами; ничего не платите вперёд.
Не платите за непроверенный выигрыш. Проверьте организатора.
Проверьте кредитора и договор, прежде чем отправлять деньги.
Не платите непроверенному посреднику; сами обратитесь в банк или нужное ведомство.
Не отправляйте коды подарочных карт. Проверьте, кто просит.
Перед оплатой подтвердите новый счёт у поставщика по уже известным контактам.
Переспросите руководителя привычным способом и соблюдайте правила компании.
Не подтверждайте вход, который вы не начинали. Проверьте учётную запись в официальном сервисе.
Никому не давайте код активации. Если запрос неожиданный, сами обратитесь к оператору.
Проверьте получателя, сумму и назначение; не сканируйте неизвестный код для оплаты.
Не решайте под эмоциональным давлением. Проверьте личность и посоветуйтесь с тем, кому доверяете.
Позвоните в медучреждение по официальному номеру и проверьте требование.
Проверьте посылку и сборы через официальный контакт перевозчика.
Не устанавливайте вложения и не меняйте защиту телефона по просьбе собеседника. Проверьте официальный источник.
Защита семьи: режим для старших
Остановитесь, прежде чем действовать. Проверьте сообщение или ответьте на несколько вопросов о разговоре. Программа не слушает звонки и сама не читает сообщения.
Отвечайте на каждый вопрос сами. Если сомневаетесь, выберите «Не знаю». Это список для проверки, а не запись и не вывод ИИ.
Кто-то просит код BLIK, перевод или платёж?
Кто-то спрашивает ваш пароль, банковские данные или код подтверждения?
Вас просят установить удалённый доступ или показать экран?
Кто-то называет себя родственником, сотрудником банка или чиновником без независимого подтверждения?
Вас торопят, пугают или просят ни с кем не говорить?
Вас просят открыть ссылку, отсканировать QR-код или заплатить на незнакомом сайте?
Предыдущий вопрос
Вопрос {current} из {total}
Не отправляйте деньги и коды и не устанавливайте удалённый доступ, пока не проверите просьбу. Если чувствуете давление, положите трубку. Позвоните человеку или в организацию по номеру, который вы уже знаете.
Попросите о помощи того, кому доверяете
Мне пришла подозрительная просьба. Свяжись со мной, проверим её вместе.
Сами обратитесь к тому, кому доверяете. Общий текст ниже можно скопировать; в нём нет ваших сообщений, кодов или результатов.
Вставьте сообщение и выберите «Проверить». Автоматического слежения нет.
Не удалось проверить сообщение. Не полагайтесь на эту проверку.
Сообщение
Разговор
Помощь
Начать заново
Да
Нет
Не знаю
Проверить
СТОП: сначала проверьте
Не уверены: сделайте паузу и проверьте
Ни один признак не выбран; это не гарантия
Длина пароля (16–128)
Пароль создаётся на этом компьютере и не сохраняется. Функция экспериментальная: не используйте её для важных учётных записей. Копируйте только при необходимости, ведь буфер обмена и экран могут видеть другие.
Очистить
Генератор паролей
Проверка APK
Включить список предупреждений
Отключить список предупреждений
Список предупреждений отключён
Загружаем список предупреждений…
Список предупреждений недоступен, анализ частичный
Список предупреждений устарел, анализ частичный
Список предупреждений CERT Polska: {count} доменов (только этот сеанс)
Список предупреждений отключён; проверены только текст и правила.
Список предупреждений недоступен: репутация не проверена.
Список предупреждений устарел: проверка неполная.
Локальная проверка по списку предупреждений включена.
Внимание: этот домен или вышестоящий домен есть в списке CERT Polska. Не вводите данные и не платите, пока не проверите сами.
Домена нет в загруженном списке. Это не доказывает, что он безопасен.
Репутация этого адреса не проверена (IP-адрес или неподдерживаемый формат).
Проверено файлов (SHA-256): {hashed} · Обнаружено: {detected} · Подозрительные: {review} · Ограниченные: {limited} · Неясные: {unknown}
Достигнут предел одной проверки ({limit} результатов). Остальное не проверено. Выберите папки поменьше.
Неясно = нет однозначного результата. Это не значит, что файл безопасен.
Хеши и YARA
Подписанные индикаторы
Публичный список предупреждений
Зашифрованные копии
Все файлы
Имя содержит символы, меняющие направление текста
После расширения документа или медиа стоит исполняемое расширение
Файл назван как документ, но это программа
Имя содержит невидимый символ
Пробелы скрывают исполняемое расширение после расширения документа
После исполняемого расширения стоят пробелы или точки
Особый символ имитирует точку перед расширением
Файл назван как документ, но это ярлык
Файл назван как документ, но это скрипт
Файл является ZIP-архивом, хотя назван иначе
Совпадение с локальным правилом; проверьте файл, прежде чем открывать
Достигнут предел количества файлов или результатов
Файл изменился или исчез; прежние результаты отброшены
В выбранных местах файлы не найдены
Ежедневной базе не больше 7 дней (подлинность не проверена)
Ежедневная база старше 7 дней
Нет основной или ежедневной базы
Обновить ClamAV
Отменить обновление
Обновление не выполняется
Загружаем и проверяем сигнатуры…
База актуальна.
Обновлять автоматически (этот сеанс)
Проверить базу
Отключить ClamAV""",
"tr": """Korumanın otomatik ayarı
Otomatik ayarı aç
Otomatik indirmeleri kapat
ClamAV’ı yeniden hazırla
Resmî ClamAV motoru, imzaları ve CERT Polska uyarı listesi otomatik indirilsin mi? İlk indirme birkaç dakika sürebilir ve yüzlerce MB olabilir. Program sonraki açılışlarda da açık kaldığı sürece güncelleme arar. Sağlayıcılar IP adresinizi ve istek bilgilerini görür; dosyalarınızı, özetleri, mesajlarınızı veya denetlenen adresleri görmez. İndirmeleri “Motorlar ve veritabanları” bölümünden kapatabilirsiniz. Arka planda izleme başlamaz; antivirüsünüzü açık bırakın.
ClamAV ve imzalar hazırlanıyor…
ClamAV hazırlanamadı. Bağlantıyı denetleyin veya güvendiğiniz bir motoru kendiniz seçin.
Program kapanıyor, lütfen bekleyin…
Beta test sürümü · antivirüsünüzü açık bırakın. Yerel inceleme; veri indirme isteğe bağlıdır, dosya gönderilmez.
ClamAV bağlı değil
Mesaj boş veya desteklenmiyor.
BLIK kodu isteği
Baskıyla veya şüpheli koşullarla BLIK kodu isteği
Uzaktan erişim kurma isteği
Baskıyla veya banka adına uzaktan erişim isteği
Ailede acil durum ve para isteği
Sözde ailede acil durum
Banka veya kurum, hesap uyarısı ve ödeme isteği
Yeni numara ve para isteği
Yeni numara ve ödemeler
Para isteğinde baskı, gizlilik veya geri ödeme sözü
Parola veya doğrulama kodu isteği
Baskıyla veya sahte kimlikle parola ya da kod isteği
Hesap uyarısı
Teslimat sorunu, bağlantı ve ödeme ya da veri isteği
Teslimat sorunu, kendiniz doğrulayın
Kazanç sözü veren ve harekete çağıran yatırım
Garantili kazanç sözü veren yatırım
Bağlantılı hesap uyarısı ve harekete çağrı
İlan sitesi ve sözde ödeme tahsilatı
Sözde güvenli hesaba para aktarma isteği
Sözde vergi iadesi ve veri isteği
Elektrik, gaz veya suyu kesme tehdidi
Sözde cezayı ödeme talebi
Sözde biten abonelik veya başarısız ödeme
Önden ücret isteyen iş teklifi
Ücret istenen ödül
Önden ücret istenen kredi
Ücret karşılığı parayı geri alma sözü
Hediye kartı kodu gönderme isteği
Fatura için değişen banka hesabı
Sözde yöneticiden ödeme talimatı
Beklenmeyen girişi onaylama isteği
SIM etkinleştirme ve kod isteği
Ödeme isteğiyle birlikte QR kodu
Para isteğiyle birlikte duygusal sözler
Sözde sağlık hizmeti ücreti
Gönderi için sözde gümrük ücreti
Doğrulanmamış kaynaktan uygulama kurma isteği
Deneysel kurallar, yapay zekâ kararı değildir. Tanımadığınız birinin isteğiyle kod veya para göndermeyin, uzaktan erişim kurmayın. Zaten bildiğiniz bir numarayı arayarak doğrulayın.
Gönderiyi bağlantıyla değil, kargo şirketinin resmî uygulamasında denetleyin.
Bir mesaj yüzünden para yatırmayın. Şirketi kendiniz araştırın.
Bankanızın resmî uygulamasını kendiniz açın veya resmî numarayı arayın. Bağlantıyı izlemeyin.
Para göndermeden önce kişiyi bildiğiniz numarasından arayın.
Beklenmedik bir arayanın isteğiyle uzaktan denetim programı kurmayın, ekran veya kod paylaşmayın. Erişim verdiyseniz kendiniz sonlandırın ve resmî bir iletişim yoluyla doğrulayın.
Parola veya giriş kodu paylaşmayın. Hesabınızı resmî hizmette denetleyin.
Görüşmeyi kesin ve isteği kendiniz doğrulayın. Acele ettirilmek hemen ödemek için neden değildir.
Ödemeyi ve siparişi sitenin uygulamasında denetleyin; alıcıya kart bilgisi vermeyin.
Verilen hesaba para aktarmayın. Görüşmeyi bitirin ve bankanızı kendiniz arayın.
İadeyi gönderilen formdan değil, resmî vergi hizmetinden denetleyin.
Bakiyenizi sağlayıcının bildiğiniz sitesinden veya uygulamasından denetleyin.
Bildirimi ilgili kurumun resmî hizmetinden doğrulayın.
Hesabınızı kendiniz açın ve mesajdan veri girmeden aboneliği denetleyin.
İşvereni kendiniz araştırın; önden ücret ödemeyin.
Doğrulanmamış ödül için ödeme yapmayın. Düzenleyeni araştırın.
Para göndermeden önce kredi vereni ve sözleşmeyi doğrulayın.
Doğrulanmamış aracıya ödeme yapmayın; bankanıza veya ilgili kuruma kendiniz başvurun.
Hediye kartı kodu göndermeyin. İsteyenin kimliğini doğrulayın.
Ödemeden önce yeni hesabı, bildiğiniz iletişim bilgileriyle tedarikçiye doğrulatın.
Yöneticinize bildiğiniz bir yoldan sorun ve şirketin onay kurallarına uyun.
Sizin başlatmadığınız girişi onaylamayın. Hesabı resmî hizmette denetleyin.
Etkinleştirme kodunu paylaşmayın. İstek beklenmedikse operatörünüzü kendiniz arayın.
Alıcıyı, tutarı ve hedefi doğrulayın; ödeme için bilinmeyen kod taramayın.
Duygusal baskı altında karar vermeyin. Kimliği doğrulayın ve güvendiğiniz biriyle konuşun.
Ödeme isteğini doğrulamak için sağlık kurumunu resmî numarasından arayın.
Gönderiyi ve ücretleri kargo şirketinin resmî iletişiminden doğrulayın.
Arayanın isteğiyle ek kurmayın veya telefon güvenliğini değiştirmeyin. Resmî kaynağı denetleyin.
Aile koruması: yaşlı modu
Harekete geçmeden önce durun. Bir mesajı denetleyin veya bir görüşme hakkında birkaç soruyu yanıtlayın. Program aramaları dinlemez ve mesajları kendiliğinden okumaz.
Her soruyu kendiniz yanıtlayın. Emin değilseniz “Bilmiyorum”u seçin. Bu bir denetim listesidir; kayıt veya yapay zekâ kararı değildir.
Birisi BLIK kodu, havale veya ödeme mi istiyor?
Parolanızı, banka bilgilerinizi veya doğrulama kodunu mu soruyorlar?
Uzaktan erişim kurmanızı veya ekranınızı paylaşmanızı mı istiyorlar?
Bağımsız doğrulama olmadan yakınınız, banka çalışanı veya görevli olduğunu mu söylüyor?
Sizi acele ettiriyor, korkutuyor veya kimseyle konuşmamanızı mı söylüyorlar?
Bağlantı açmanızı, QR kodu taramanızı veya bilinmeyen bir sitede ödeme yapmanızı mı istiyorlar?
Önceki soru
Soru {current} / {total}
İsteği doğrulayana kadar para veya kod göndermeyin, uzaktan erişim kurmayın. Baskı hissederseniz telefonu kapatın. Kişiyi veya kurumu zaten bildiğiniz numaradan arayın.
Güvendiğiniz birinden yardım isteyin
Şüpheli bir istek aldım. Birlikte denetlemek için bana ulaş.
Güvendiğiniz birine kendiniz ulaşın. Aşağıdaki genel metni kopyalayabilirsiniz; mesajlarınızı, kodlarınızı veya sonuçları içermez.
Mesajı yapıştırın ve “Denetle”yi seçin. Otomatik izleme yoktur.
Mesaj incelenemedi. Bu denetime güvenmeyin.
Mesaj
Görüşme
Yardım
Yeniden başla
Evet
Hayır
Bilmiyorum
Denetle
DUR: önce doğrulayın
Emin değilsiniz: ara verin ve doğrulayın
Hiçbir işaret seçilmedi; bu bir güvence değildir
Parola uzunluğu (16–128)
Parola bu bilgisayarda oluşturulur ve kaydedilmez. Deneysel özelliktir; önemli hesaplarda kullanmayın. Yalnızca gerekirse kopyalayın, çünkü pano ve ekran izlenebilir.
Temizle
Parola oluşturucu
APK denetimi
Uyarı listesini aç
Uyarı listesini kapat
Uyarı listesi kapalı
Uyarı listesi indiriliyor…
Uyarı listesi yok, inceleme kısmi
Uyarı listesi eski, inceleme kısmi
CERT Polska uyarı listesi: {count} alan adı (yalnızca bu oturum)
Uyarı listesi kapalı; yalnızca metin ve kurallar denetlendi.
Uyarı listesi yok: adresin itibarı denetlenmedi.
Uyarı listesi eski: denetim eksik.
Uyarı listesiyle yerel denetim açık.
Uyarı: bu alan adı veya üst alan adı CERT Polska listesinde. Kendiniz doğrulayana kadar bilgi girmeyin ve ödeme yapmayın.
Alan adı indirilen listede yok. Bu, güvenli olduğunu kanıtlamaz.
Bu adresin itibarı denetlenmedi (IP adresi veya desteklenmeyen biçim).
Denetlenen dosyalar (SHA-256): {hashed} · Bulunan: {detected} · Şüpheli: {review} · Sınırlı: {limited} · Belirsiz: {unknown}
Tek tarama sınırına ulaşıldı ({limit} sonuç). Kalanlar taranmadı. Daha küçük klasörler seçin.
Belirsiz = kesin sonuç yok. Dosyanın güvenli olduğu anlamına gelmez.
Özetler ve YARA
İmzalı göstergeler
Herkese açık uyarı listesi
Şifreli kopyalar
Tüm dosyalar
Ad, yazı yönünü değiştiren karakterler içeriyor
Belge veya medya uzantısından sonra çalıştırılabilir uzantı var
Dosyanın adı belge gibi, ama bir program
Ad görünmez bir karakter içeriyor
Boşluklar, belge uzantısından sonraki çalıştırılabilir uzantıyı gizliyor
Çalıştırılabilir uzantıdan sonra boşluk veya nokta var
Özel bir karakter uzantı noktasını taklit ediyor
Dosyanın adı belge gibi, ama bir kısayol
Dosyanın adı belge gibi, ama bir betik
Dosya, adına rağmen bir ZIP arşivi
Yerel bir kurala uyuyor; açmadan önce dosyayı denetleyin
Dosya veya sonuç sınırına ulaşıldı
Dosya değişti veya kayboldu; önceki sonuçlar geçersiz
Seçilen yerlerde dosya bulunamadı
Günlük veritabanı en çok 7 günlük (gerçekliği doğrulanmadı)
Günlük veritabanı 7 günden eski
Ana veya günlük veritabanı eksik
ClamAV’ı güncelle
Güncellemeyi iptal et
Güncelleme yapılmıyor
İmzalar indiriliyor ve sınanıyor…
Veritabanı güncel.
Otomatik güncelle (bu oturum)
Veritabanını denetle
ClamAV bağlantısını kes""",
"zh": """自动设置防护
启用自动设置
关闭自动下载
重新准备 ClamAV
要自动下载官方 ClamAV 引擎、病毒特征库和 CERT Polska 警告名单吗？首次下载可能需要几分钟，大小为数百 MB。以后启动时，只要程序处于打开状态，也会检查更新。提供方能看到您的 IP 地址和请求信息，但看不到您的文件、哈希值、消息或检查过的网址。您可以在“引擎和数据库”中关闭下载。程序不会启动后台监控；请保持现有杀毒软件开启。
正在准备 ClamAV 和病毒特征库…
无法准备 ClamAV。请检查网络连接，或自行选择可信的引擎。
正在关闭程序，请稍候…
测试版 · 请保持现有杀毒软件开启。本地分析；可选择下载数据，不上传文件。
未连接 ClamAV
消息为空或不受支持。
索要 BLIK 验证码
带有施压或可疑情况的 BLIK 验证码请求
要求安装远程控制软件
以施压或银行名义要求远程访问
家人出事并要钱
所谓的家人出事
银行或机关、账户警告和付款要求
新号码并要钱
新号码与付款
要钱时施压、要求保密或承诺归还
索要密码或验证码
施压或冒充身份索要密码或验证码
账户警告
快递问题，附链接并要求付款或填写信息
快递问题，请自行核实
承诺收益并催促行动的投资
承诺保本收益的投资
带链接并催促行动的账户警告
交易平台与所谓收款
要求把钱转到所谓安全账户
所谓退税并索要信息
威胁停电、停气或停水
要求缴纳所谓罚款
所谓订阅到期或付款失败
需要预付费用的工作机会
需要付费才能领取的奖品
需要预付费用的贷款
承诺收费追回资金
要求发送礼品卡代码
账单收款账户变更
所谓上级的付款指示
要求批准意外的登录
激活 SIM 卡并索要验证码
二维码与付款要求
带感情的话语与要钱
所谓医疗服务费用
所谓包裹关税
要求安装来源不明的应用
这是实验性规则，不是人工智能的结论。不要应陌生人要求发送验证码、转账或安装远程控制软件。请拨打您已知的号码自行核实。
请直接在快递公司官方应用中查询包裹，不要使用链接。
不要因为一条消息就汇款。请自行核实公司。
请自行打开银行官方应用或拨打官方电话。不要点击链接。
汇款前，请拨打对方原来的号码。
不要应意外来电的要求安装远程控制软件，也不要共享屏幕或验证码。如果已经授权，请自行断开，并通过官方渠道核实。
不要透露密码或登录验证码。请在官方服务中检查账户。
请中断联系并自行核实。催促不是立即付款的理由。
请在平台应用中核对付款和订单；不要向买家提供银行卡信息。
不要向对方提供的账户转账。请结束联系并自行致电银行。
请直接通过官方税务服务核实退税，不要使用收到的表单。
请通过您熟悉的网站或应用向供应商查询余额。
请通过相关机关的官方服务核实通知。
请自行打开服务账户查看订阅，不要按消息填写信息。
请自行核实雇主；不要预付任何费用。
不要为未经核实的奖品付款。请核实主办方。
汇款前请核实贷款方和合同。
不要向未经核实的中间人付款；请自行联系银行或相关机关。
不要发送礼品卡代码。请核实是谁在索要。
付款前，请用以前已知的联系方式向供应商确认新账户。
请通过已知渠道向主管确认，并遵守公司审批流程。
不要批准并非由您发起的登录。请在官方服务中检查账户。
不要透露激活码。如果请求出乎意料，请自行联系运营商。
请核实收款人、金额和用途；不要扫描未知二维码付款。
不要在感情压力下做决定。请核实身份，并与信任的人商量。
请拨打医疗机构的官方电话核实付款要求。
请通过快递公司的官方渠道核实包裹和费用。
不要应来电者要求安装附件或更改手机安全设置。请查看官方来源。
家庭防护：长辈模式
行动之前先停一下。检查一条消息，或回答几个关于通话的问题。程序不会监听通话，也不会自动读取消息。
请自己回答每个问题。不确定时请选择“不确定”。这是一份检查清单，不是录音，也不是人工智能的结论。
有人索要 BLIK 验证码、转账或付款吗？
有人询问您的密码、银行信息或验证码吗？
有人要求您安装远程控制软件或共享屏幕吗？
有人自称亲属、银行员工或公职人员，却没有独立证实吗？
有人催促您、吓唬您，或叫您不要联系别人吗？
有人要求您打开链接、扫描二维码或在陌生网站付款吗？
上一个问题
第 {current} 题，共 {total} 题
在自行核实之前，不要汇款、发送验证码或安装远程控制软件。如果感到压力，请挂断电话。请拨打您已知的号码联系本人或机构。
请信任的人帮忙
我收到一个可疑的请求。请联系我，我们一起核实。
请自行联系信任的人。您可以复制下面的通用文字；其中不含您的消息、验证码或检查结果。
粘贴消息并选择“检查”。程序不会自动监控。
无法分析这条消息。请不要依赖这次检查。
消息
通话
帮助
重新开始
是
否
不确定
检查
停：先核实
不确定：先停一下再核实
未选择任何可疑迹象；这并不保证安全
密码长度（16–128）
密码在本机生成，不会保存。此功能为实验性质，请勿用于重要账户。仅在必要时复制，因为剪贴板和屏幕可能被他人看到。
清除
密码生成器
APK 检查
启用警告名单
关闭警告名单
警告名单已关闭
正在下载警告名单…
警告名单不可用，分析不完整
警告名单已过期，分析不完整
CERT Polska 警告名单：{count} 个域名（仅本次运行）
警告名单已关闭；仅检查了文字和规则。
警告名单不可用：未检查网址信誉。
警告名单已过期：检查不完整。
正在使用警告名单进行本地检查。
警告：该域名或其上级域名在 CERT Polska 名单中。在自行核实之前，不要填写信息或付款。
该域名不在已下载的名单中。这并不证明它是安全的。
未检查该网址的信誉（IP 地址或不支持的格式）。
已检查文件（SHA-256）：{hashed} · 发现：{detected} · 可疑：{review} · 受限：{limited} · 未定：{unknown}
已达到单次扫描上限（{limit} 个结果）。其余未扫描。请选择较小的文件夹。
未定 = 没有明确结果。这并不表示文件安全。
哈希值和 YARA
已签名的指标
公开警告名单
加密副本
所有文件
文件名包含改变文字方向的字符
文档或媒体扩展名后还有可执行扩展名
文件名像文档，实际上是程序
文件名包含不可见字符
空格把可执行扩展名藏在文档扩展名之后
可执行扩展名后有空格或句点
特殊字符冒充扩展名前的句点
文件名像文档，实际上是快捷方式
文件名像文档，实际上是脚本
文件实际上是 ZIP 压缩包，与名称不符
符合本地规则；打开前请先检查文件
已达到文件或结果数量上限
文件已更改或消失；先前结果作废
所选位置没有找到文件
每日数据库不超过 7 天（未验证真实性）
每日数据库已超过 7 天
缺少主数据库或每日数据库
更新 ClamAV
取消更新
当前没有更新
正在下载并测试病毒特征库…
数据库已是最新。
自动更新（本次运行）
检查数据库
断开 ClamAV""",
}
assert all(len(text.split("\n")) == len(KEYS) for text in TEXTS.values())


def apply(catalogue):
    """Replace English placeholders of one catalogue {language: {key: text}}."""
    for keys, texts in ((KEYS, TEXTS), (_TOOL_KEYS, _TOOL_TEXTS)):
        for lang, text in texts.items():
            for key, value in zip(keys, text.split("\n")):
                for name in (key, "evidence_" + key) if key.startswith("clam_db_") else (key,):
                    if name in catalogue[lang]:
                        catalogue[lang][name] = value
