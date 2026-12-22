"""Small alpha UI dictionary. GPL-3.0-only."""
KEYS = """subtitle warning files folder cancel export hashes engine engine_off settings about system light dark state path size detail ready scanning finished no_detections unknown detected review test incomplete skipped cancelled count""".split()
LANGUAGES = {"en":"English","pl":"Polski","de":"Deutsch","fr":"Français","es":"Español",
             "it":"Italiano","pt":"Português","nl":"Nederlands","cs":"Čeština","sk":"Slovenčina",
             "uk":"Українська","ru":"Русский","tr":"Türkçe","zh":"中文"}
RAW = {
"en": "Local security scanner|Early alpha · keep your existing antivirus enabled. Offline; no files are uploaded.|Choose files|Choose folder|Cancel|Export report|Import hash list|Connect ClamAV|No ClamAV — hash check only|Settings|About|System|Light|Dark|Result|File|Bytes|Details|Ready|Scanning…|Scan ended|No detections reported|Unknown|Detection reported|Needs review|Test file|Incomplete|Skipped|Cancelled|Results",
"pl": "Lokalny skaner bezpieczeństwa|Wczesna alfa · pozostaw obecny antywirus włączony. Offline; bez wysyłania plików.|Wybierz pliki|Wybierz folder|Anuluj|Eksportuj raport|Importuj listę skrótów|Podłącz ClamAV|Bez ClamAV — tylko skróty|Ustawienia|O programie|Systemowy|Jasny|Ciemny|Wynik|Plik|Bajty|Szczegóły|Gotowy|Skanowanie…|Skan zakończony|Nie wykryto zagrożeń przez silnik|Nieznany|Zgłoszone wykrycie|Do weryfikacji|Plik testowy|Niepełny|Pominięty|Anulowany|Wyniki",
"de": "Lokaler Sicherheitsscanner|Frühe Alpha · vorhandenen Virenschutz aktiv lassen. Offline; kein Datei-Upload.|Dateien wählen|Ordner wählen|Abbrechen|Bericht exportieren|Hashliste importieren|ClamAV verbinden|Kein ClamAV — nur Hashprüfung|Einstellungen|Über|System|Hell|Dunkel|Ergebnis|Datei|Bytes|Details|Bereit|Scan läuft…|Scan beendet|Keine Funde gemeldet|Unbekannt|Fund gemeldet|Prüfen|Testdatei|Unvollständig|Übersprungen|Abgebrochen|Ergebnisse",
"fr": "Scanner de sécurité local|Alpha · laissez votre antivirus actif. Hors ligne, sans envoi de fichiers.|Choisir des fichiers|Choisir un dossier|Annuler|Exporter le rapport|Importer des empreintes|Connecter ClamAV|Sans ClamAV — empreintes uniquement|Paramètres|À propos|Système|Clair|Sombre|Résultat|Fichier|Octets|Détails|Prêt|Analyse…|Analyse terminée|Aucune détection signalée|Inconnu|Détection signalée|À vérifier|Fichier de test|Incomplet|Ignoré|Annulé|Résultats",
"es": "Escáner de seguridad local|Alfa inicial · mantén tu antivirus activo. Sin conexión; sin subir archivos.|Elegir archivos|Elegir carpeta|Cancelar|Exportar informe|Importar hashes|Conectar ClamAV|Sin ClamAV — solo hashes|Ajustes|Acerca de|Sistema|Claro|Oscuro|Resultado|Archivo|Bytes|Detalles|Listo|Analizando…|Análisis finalizado|Sin detecciones notificadas|Desconocido|Detección notificada|Revisar|Archivo de prueba|Incompleto|Omitido|Cancelado|Resultados",
"it": "Scanner di sicurezza locale|Alpha iniziale · mantieni attivo il tuo antivirus. Offline; nessun invio.|Scegli file|Scegli cartella|Annulla|Esporta rapporto|Importa hash|Collega ClamAV|Senza ClamAV — solo hash|Impostazioni|Informazioni|Sistema|Chiaro|Scuro|Esito|File|Byte|Dettagli|Pronto|Scansione…|Scansione terminata|Nessun rilevamento segnalato|Sconosciuto|Rilevamento segnalato|Da verificare|File di prova|Incompleto|Ignorato|Annullato|Risultati",
"pt": "Scanner de segurança local|Alfa inicial · mantenha o antivírus ativo. Offline; sem envio de arquivos.|Escolher arquivos|Escolher pasta|Cancelar|Exportar relatório|Importar hashes|Conectar ClamAV|Sem ClamAV — apenas hashes|Configurações|Sobre|Sistema|Claro|Escuro|Resultado|Arquivo|Bytes|Detalhes|Pronto|Analisando…|Análise concluída|Nenhuma detecção relatada|Desconhecido|Detecção relatada|Revisar|Arquivo de teste|Incompleto|Ignorado|Cancelado|Resultados",
"nl": "Lokale beveiligingsscanner|Vroege alfa · laat uw antivirus aan. Offline; geen uploads.|Bestanden kiezen|Map kiezen|Annuleren|Rapport exporteren|Hashlijst importeren|ClamAV verbinden|Geen ClamAV — alleen hashes|Instellingen|Over|Systeem|Licht|Donker|Resultaat|Bestand|Bytes|Details|Gereed|Scannen…|Scan beëindigd|Geen detecties gemeld|Onbekend|Detectie gemeld|Controleren|Testbestand|Onvolledig|Overgeslagen|Geannuleerd|Resultaten",
"cs": "Místní bezpečnostní skener|Raná alfa · ponechte antivir zapnutý. Offline; bez odesílání souborů.|Vybrat soubory|Vybrat složku|Zrušit|Exportovat zprávu|Importovat hashe|Připojit ClamAV|Bez ClamAV — pouze hashe|Nastavení|O aplikaci|Systém|Světlý|Tmavý|Výsledek|Soubor|Bajty|Podrobnosti|Připraveno|Kontrola…|Kontrola ukončena|Bez hlášených nálezů|Neznámý|Hlášený nález|Prověřit|Testovací soubor|Neúplný|Přeskočeno|Zrušeno|Výsledky",
"sk": "Lokálny bezpečnostný skener|Raná alfa · ponechajte antivírus zapnutý. Offline; bez odosielania súborov.|Vybrať súbory|Vybrať priečinok|Zrušiť|Exportovať správu|Importovať hashe|Pripojiť ClamAV|Bez ClamAV — iba hashe|Nastavenia|O aplikácii|Systém|Svetlý|Tmavý|Výsledok|Súbor|Bajty|Podrobnosti|Pripravené|Kontrola…|Kontrola ukončená|Bez hlásených nálezov|Neznámy|Hlásený nález|Preveriť|Testovací súbor|Neúplný|Preskočený|Zrušený|Výsledky",
"uk": "Локальний сканер безпеки|Рання альфа · залишайте антивірус увімкненим. Офлайн; без надсилання файлів.|Вибрати файли|Вибрати папку|Скасувати|Експорт звіту|Імпорт хешів|Підключити ClamAV|Без ClamAV — лише хеші|Налаштування|Про програму|Системна|Світла|Темна|Результат|Файл|Байти|Деталі|Готово|Сканування…|Сканування завершено|Виявлень не повідомлено|Невідомо|Повідомлено про виявлення|Потрібна перевірка|Тестовий файл|Неповний|Пропущено|Скасовано|Результати",
"ru": "Локальный сканер безопасности|Ранняя альфа · оставьте антивирус включённым. Офлайн; без отправки файлов.|Выбрать файлы|Выбрать папку|Отмена|Экспорт отчёта|Импорт хешей|Подключить ClamAV|Без ClamAV — только хеши|Настройки|О программе|Системная|Светлая|Тёмная|Результат|Файл|Байты|Подробности|Готово|Сканирование…|Сканирование завершено|Обнаружений не сообщено|Неизвестно|Сообщено об обнаружении|Требует проверки|Тестовый файл|Неполный|Пропущено|Отменено|Результаты",
"tr": "Yerel güvenlik tarayıcısı|Erken alfa · mevcut antivirüsü açık tutun. Çevrimdışı; dosya yüklenmez.|Dosya seç|Klasör seç|İptal|Raporu dışa aktar|Özet listesini içe aktar|ClamAV bağla|ClamAV yok — sadece özet|Ayarlar|Hakkında|Sistem|Açık|Koyu|Sonuç|Dosya|Bayt|Ayrıntılar|Hazır|Taranıyor…|Tarama bitti|Algılama bildirilmedi|Bilinmiyor|Algılama bildirildi|İnceleme gerekli|Test dosyası|Eksik|Atlandı|İptal edildi|Sonuçlar",
"zh": "本地安全扫描器|早期测试版 · 请保持现有杀毒软件启用。离线运行，不上传文件。|选择文件|选择文件夹|取消|导出报告|导入哈希列表|连接 ClamAV|无 ClamAV — 仅哈希检查|设置|关于|跟随系统|浅色|深色|结果|文件|字节|详情|就绪|扫描中…|扫描结束|未报告检测结果|未知|报告检测结果|需要审查|测试文件|不完整|已跳过|已取消|结果数量"
}
assert all(len(value.split("|")) == len(KEYS) for value in RAW.values())
STRINGS = {lang:dict(zip(KEYS, value.split("|"))) for lang,value in RAW.items()}

# Explicit, translated caveat for the experimental local model. Technical model
# IDs and codes are deliberately stable across locales.
_AI = {
"en":("AI Lab (experimental)","Synthetic byte profile, not a malware probability","AI Lab score","AI analysis unavailable"),
"pl":("AI Lab (eksperymentalne)","Profil bajtów z modelu syntetycznego, nie prawdopodobieństwo wirusa","Wynik AI Lab","Analiza AI niedostępna"),
"de":("KI-Labor (experimentell)","Synthetisches Byteprofil, keine Malware-Wahrscheinlichkeit","KI-Laborwert","KI-Analyse nicht verfügbar"),
"fr":("Labo IA (expérimental)","Profil d’octets synthétique, pas une probabilité de logiciel malveillant","Score du labo IA","Analyse IA indisponible"),
"es":("Laboratorio IA (experimental)","Perfil sintético de bytes, no probabilidad de malware","Puntuación del laboratorio IA","Análisis IA no disponible"),
"it":("Laboratorio IA (sperimentale)","Profilo sintetico dei byte, non probabilità di malware","Punteggio del laboratorio IA","Analisi IA non disponibile"),
"pt":("Laboratório IA (experimental)","Perfil sintético de bytes, não probabilidade de malware","Pontuação do laboratório IA","Análise IA indisponível"),
"nl":("AI-lab (experimenteel)","Synthetisch byteprofiel, geen malwarekans","AI-labscore","AI-analyse niet beschikbaar"),
"cs":("AI laboratoř (experimentální)","Syntetický bajtový profil, nikoli pravděpodobnost malwaru","Skóre AI laboratoře","AI analýza nedostupná"),
"sk":("AI laboratórium (experimentálne)","Syntetický bajtový profil, nie pravdepodobnosť malvéru","Skóre AI laboratória","AI analýza nedostupná"),
"uk":("AI Lab (експериментально)","Синтетичний профіль байтів, не ймовірність шкідливого ПЗ","Оцінка AI Lab","AI-аналіз недоступний"),
"ru":("AI Lab (экспериментально)","Синтетический профиль байтов, не вероятность вредоносного ПО","Оценка AI Lab","AI-анализ недоступен"),
"tr":("AI Lab (deneysel)","Sentetik bayt profili, zararlı yazılım olasılığı değil","AI Lab puanı","AI analizi kullanılamıyor"),
"zh":("AI 实验室（实验功能）","合成字节特征，不代表恶意软件概率","AI 实验室评分","AI 分析不可用"),
}
for _lang,_values in _AI.items():
    STRINGS[_lang].update(zip(("ai_lab","ai_warning","ai_score","ai_unavailable"),_values))
KEYS += ["ai_lab","ai_warning","ai_score","ai_unavailable"]

# URL module: localized safety-critical wording. Model IDs remain stable.
URL_KEYS = ("url_check","url_prompt","url_error","url_high_signal","url_review","url_low_signal",
            "url_score","url_caveat","url_credentials","url_ip_literal","url_host_punycode","url_explicit_port")
_URL = {
"en": "Check link with AI|Paste a full HTTP(S) URL (it will not be opened or saved).|Unsupported URL or unavailable model.|High phishing signal|Review this link|Low model signal (not safe)|Model score|Offline lexical analysis only. A low score does not establish safety. Do not enter credentials on suspicious sites.|Credentials in URL|IP address as host|Internationalized domain (Punycode)|Explicit port",
"pl": "Sprawdź link z AI|Wklej pełny adres HTTP(S) (nie zostanie otwarty ani zapisany).|Nieobsługiwany adres lub niedostępny model.|Silny sygnał phishingu|Sprawdź ten link|Niski sygnał modelu (nie oznacza bezpieczeństwa)|Wynik modelu|Tylko analiza tekstu adresu offline. Niski wynik nie gwarantuje bezpieczeństwa. Nie wpisuj danych logowania na podejrzanych stronach.|Dane logowania w adresie|Adres IP zamiast domeny|Domena międzynarodowa (Punycode)|Jawnie podany port",
"de": "Link mit KI prüfen|Vollständige HTTP(S)-URL einfügen (wird nicht geöffnet oder gespeichert).|Nicht unterstützte URL oder Modell nicht verfügbar.|Starkes Phishing-Signal|Link überprüfen|Niedriges Modellsignal (nicht sicher)|Modellwert|Nur Offline-Textanalyse. Ein niedriger Wert garantiert keine Sicherheit. Keine Zugangsdaten auf verdächtigen Seiten eingeben.|Zugangsdaten in URL|IP-Adresse als Host|Internationalisierte Domain (Punycode)|Expliziter Port",
"fr": "Vérifier le lien avec IA|Collez une URL HTTP(S) complète (sans ouverture ni enregistrement).|URL non prise en charge ou modèle indisponible.|Signal de phishing élevé|Lien à vérifier|Signal faible (pas une preuve de sécurité)|Score du modèle|Analyse textuelle hors ligne uniquement. Un score faible ne garantit pas la sécurité. Ne saisissez pas vos identifiants sur un site suspect.|Identifiants dans l’URL|Adresse IP comme hôte|Domaine internationalisé (Punycode)|Port explicite",
"es": "Comprobar enlace con IA|Pega una URL HTTP(S) completa (no se abre ni guarda).|URL no compatible o modelo no disponible.|Señal alta de phishing|Revisar enlace|Señal baja (no demuestra seguridad)|Puntuación del modelo|Solo análisis textual sin conexión. Una señal baja no demuestra seguridad. No introduzcas credenciales en sitios sospechosos.|Credenciales en la URL|Dirección IP como host|Dominio internacionalizado (Punycode)|Puerto explícito",
"it": "Controlla link con IA|Incolla un URL HTTP(S) completo (non verrà aperto né salvato).|URL non supportato o modello non disponibile.|Segnale phishing elevato|Verifica il link|Segnale basso (non prova sicurezza)|Punteggio del modello|Solo analisi testuale offline. Un punteggio basso non garantisce sicurezza. Non inserire credenziali su siti sospetti.|Credenziali nell’URL|Indirizzo IP come host|Dominio internazionalizzato (Punycode)|Porta esplicita",
"pt": "Verificar link com IA|Cole um URL HTTP(S) completo (não será aberto nem salvo).|URL incompatível ou modelo indisponível.|Sinal alto de phishing|Revise o link|Sinal baixo (não prova segurança)|Pontuação do modelo|Apenas análise textual offline. Uma pontuação baixa não garante segurança. Não insira credenciais em sites suspeitos.|Credenciais no URL|Endereço IP como host|Domínio internacionalizado (Punycode)|Porta explícita",
"nl": "Link controleren met AI|Plak een volledige HTTP(S)-URL (wordt niet geopend of opgeslagen).|Niet-ondersteunde URL of model niet beschikbaar.|Sterk phishingsignaal|Controleer de link|Laag signaal (geen bewijs van veiligheid)|Modelscore|Alleen offline tekstanalyse. Een lage score garandeert geen veiligheid. Voer geen inloggegevens in op verdachte sites.|Inloggegevens in URL|IP-adres als host|Internationaal domein (Punycode)|Expliciete poort",
"cs": "Zkontrolovat odkaz s AI|Vložte úplnou HTTP(S) URL (neotevře se ani neuloží).|Nepodporovaná URL nebo nedostupný model.|Silný signál phishingu|Prověřte odkaz|Nízký signál (neznamená bezpečí)|Skóre modelu|Pouze offline textová analýza. Nízké skóre nezaručuje bezpečnost. Nezadávejte přihlašovací údaje na podezřelých webech.|Přihlašovací údaje v URL|IP adresa jako hostitel|Mezinárodní doména (Punycode)|Výslovný port",
"sk": "Skontrolovať odkaz s AI|Vložte úplnú HTTP(S) URL (neotvorí sa ani neuloží).|Nepodporovaná URL alebo nedostupný model.|Silný signál phishingu|Preverte odkaz|Nízky signál (neznamená bezpečnosť)|Skóre modelu|Iba offline textová analýza. Nízke skóre nezaručuje bezpečnosť. Nezadávajte prihlasovacie údaje na podozrivých stránkach.|Prihlasovacie údaje v URL|IP adresa ako hostiteľ|Medzinárodná doména (Punycode)|Výslovný port",
"uk": "Перевірити посилання з ШІ|Вставте повну HTTP(S) URL (не буде відкрито або збережено).|URL не підтримується або модель недоступна.|Сильний сигнал фішингу|Перевірте посилання|Низький сигнал (не гарантує безпеку)|Оцінка моделі|Лише офлайн-аналіз тексту. Низька оцінка не гарантує безпеку. Не вводьте паролі на підозрілих сайтах.|Облікові дані в URL|IP-адреса як хост|Міжнародний домен (Punycode)|Явний порт",
"ru": "Проверить ссылку с ИИ|Вставьте полную HTTP(S) URL (не будет открыта или сохранена).|URL не поддерживается или модель недоступна.|Сильный сигнал фишинга|Проверьте ссылку|Низкий сигнал (не гарантирует безопасность)|Оценка модели|Только офлайн-анализ текста. Низкая оценка не гарантирует безопасность. Не вводите пароли на подозрительных сайтах.|Учётные данные в URL|IP-адрес в качестве хоста|Интернациональный домен (Punycode)|Явный порт",
"tr": "Bağlantıyı AI ile denetle|Tam HTTP(S) URL yapıştırın (açılmaz veya kaydedilmez).|Desteklenmeyen URL veya model kullanılamıyor.|Güçlü kimlik avı sinyali|Bağlantıyı inceleyin|Düşük sinyal (güvenliği kanıtlamaz)|Model puanı|Yalnızca çevrimdışı metin analizi. Düşük puan güvenliği garanti etmez. Şüpheli sitelere giriş bilgilerinizi yazmayın.|URL içinde kimlik bilgileri|Ana makine olarak IP adresi|Uluslararası alan adı (Punycode)|Açık bağlantı noktası",
"zh": "用 AI 检查链接|粘贴完整 HTTP(S) 链接（不会打开或保存）。|不支持的 URL 或模型不可用。|强网络钓鱼信号|请核查链接|低信号（不代表安全）|模型分数|仅离线文本分析。低分不保证安全。不要在可疑网站输入登录信息。|URL 含登录凭据|使用 IP 地址作为主机|国际化域名（Punycode）|显式端口"
}
assert all(len(value.split("|"))==len(URL_KEYS) for value in _URL.values())
for lang,value in _URL.items():
    STRINGS[lang].update(zip(URL_KEYS,value.split("|")))

KEYS += list(URL_KEYS)

# Starter anti-scam rules target Polish; English fallback for other locales.
SCAM_EN = {
 "scam_check":"Check suspicious message", "scam_prompt":"Paste a suspicious message (Polish-first rules; local only).",
 "scam_invalid":"Empty or unsupported message.", "scam_strong_signals":"Strong scam indicators — pause",
 "scam_review":"Verify this message", "scam_no_pattern":"No known rule matched — not a safety guarantee",
 "scam_blik_pressure":"BLIK request with pressure or other context", "scam_remote_access_pressure":"Remote access request with pressure or bank context",
 "scam_family_emergency":"Family emergency and money request", "scam_bank_impersonation":"Bank or authority, account warning and payment request",
 "scam_new_number_payment":"New number and money request", "scam_coercive_payment":"Pressure, secrecy or repayment promise with money request",
 "scam_blik_request":"BLIK request", "scam_credential_request":"Request for a password or verification code", "scam_credential_pressure":"Request for a password or verification code with pressure or impersonation", "scam_remote_access_request":"Remote access installation request",
 "scam_account_warning":"Account warning", "scam_family_emergency_context":"Family emergency context", "scam_new_number_context":"New number and payments",
 "scam_guidance":"Experimental contextual rules, not an AI verdict. Do not send codes, money or install remote access on a stranger’s request. Verify independently by calling a known number.",
 "scam_share":"Ask a trusted person for help", "scam_share_text":"I received a suspicious request. Please contact me so we can verify it.",
 "scam_intro":"Paste a message or share text explicitly from another app. Nothing is monitored in the background. Analysis is local.",
}
SCAM_PL = {
 "scam_check":"Sprawdź podejrzaną wiadomość", "scam_prompt":"Wklej podejrzaną wiadomość (reguły głównie polskie, tylko lokalnie).",
 "scam_invalid":"Pusta lub nieobsługiwana wiadomość.", "scam_strong_signals":"Silne oznaki oszustwa — zatrzymaj się",
 "scam_review":"Zweryfikuj tę wiadomość", "scam_no_pattern":"Brak trafienia reguł — nie jest to gwarancja bezpieczeństwa",
 "scam_blik_pressure":"Prośba o BLIK z presją lub innymi sygnałami", "scam_remote_access_pressure":"Prośba o zdalny dostęp w kontekście presji lub banku",
 "scam_family_emergency":"Rodzinny wypadek i prośba o pieniądze", "scam_bank_impersonation":"Bank lub instytucja, ostrzeżenie o koncie i żądanie płatności",
 "scam_new_number_payment":"Nowy numer i prośba o pieniądze", "scam_coercive_payment":"Presja, tajemnica lub obietnica zwrotu przy prośbie o pieniądze",
 "scam_blik_request":"Prośba o BLIK", "scam_credential_request":"Prośba o hasło lub kod weryfikacyjny", "scam_credential_pressure":"Prośba o hasło lub kod w kontekście presji lub podszywania się", "scam_remote_access_request":"Prośba o instalację zdalnego dostępu",
 "scam_account_warning":"Ostrzeżenie dotyczące konta", "scam_family_emergency_context":"Rodzinna sytuacja awaryjna", "scam_new_number_context":"Nowy numer i płatności",
 "scam_guidance":"Eksperymentalne reguły kontekstowe, nie werdykt AI. Nie podawaj kodów, nie przelewaj pieniędzy ani nie instaluj zdalnego dostępu na prośbę niezweryfikowanej osoby. Zadzwoń na znany numer.",
 "scam_share":"Poproś zaufaną osobę o pomoc", "scam_share_text":"Otrzymałem podejrzaną prośbę. Skontaktuj się ze mną, abyśmy mogli ją sprawdzić.",
 "scam_intro":"Wklej wiadomość lub świadomie udostępnij tekst z innej aplikacji. Brak monitoringu w tle. Analiza jest lokalna.",
}
KEYS += list(SCAM_EN)
for lang,strings in STRINGS.items():
    strings.update(SCAM_PL if lang=="pl" else SCAM_EN)

_PW_EN={
 "password_generate":"Generate password",
 "password_length":"Password length (16–128)",
 "password_notice":"Experimental local generator only. No vault or storage. Do not use this prototype for critical accounts. Copy only if necessary; clipboard and screen may be observed.",
 "password_clear":"Clear",
 "password_invalid":"Choose a length from 16 to 128.",
}
_PW_PL={
 "password_generate":"Generuj hasło",
 "password_length":"Długość hasła (16–128)",
 "password_notice":"Eksperymentalny lokalny generator. Bez sejfu i zapisywania. Nie używaj tego prototypu do kont krytycznych. Kopiuj tylko w razie potrzeby; schowek i ekran mogą być odczytane.",
 "password_clear":"Wyczyść",
 "password_invalid":"Wybierz długość od 16 do 128.",
}
KEYS += list(_PW_EN)
for lang,strings in STRINGS.items():
    strings.update(_PW_PL if lang=="pl" else _PW_EN)

_APK_EN={"apk_check":"Inspect APK","apk_notice":"Archive metadata only. Signature unverified. No file was extracted or run. Even without flags, safety remains unknown.","apk_error":"APK structure is invalid, unsupported, or could not be inspected."}
_APK_PL={"apk_check":"Sprawdź strukturę APK","apk_notice":"Tylko metadane archiwum. Podpis niezweryfikowany. Niczego nie wypakowano ani nie uruchomiono. Brak sygnałów nie oznacza bezpieczeństwa.","apk_error":"Nieprawidłowa lub nieobsługiwana struktura APK albo błąd odczytu."}
KEYS += list(_APK_EN)
for lang,strings in STRINGS.items():
    strings.update(_APK_PL if lang=="pl" else _APK_EN)

# Product names are translated; technical identifiers and brand Paker stay stable.
MODULE_EN = {"module_scanner":"File scanner", "module_ai":"AI Lab (experimental)",
             "module_url":"AI Link protection", "module_scam":"Anti-Scam",
             "module_password":"Password generator", "module_apk":"APK inspector",
             "module_threats":"Threat indicators", "module_family":"Family protection",
             "module_banking":"Banking protection", "module_remote":"Remote access protection",
             "module_vault":"Password manager"}
MODULE_PL = {"module_scanner":"Skaner plików", "module_ai":"Laboratorium AI (eksperymentalne)",
             "module_url":"Ochrona przed fałszywymi linkami", "module_scam":"Ochrona przed oszustwami",
             "module_password":"Generator haseł", "module_apk":"Analiza plików APK",
             "module_threats":"Bazy zagrożeń", "module_family":"Ochrona rodziny",
             "module_banking":"Ochrona bankowości", "module_remote":"Ochrona przed zdalnym dostępem",
             "module_vault":"Menedżer haseł"}
SCAM_EN.update({
 "scam_delivery_payment_link":"Delivery issue combined with a link and request for payment or data",
 "scam_delivery_link":"Delivery issue — check independently",
 "scam_investment_pressure":"Investment with promised returns and a request for action",
 "scam_investment_promise":"Investment promising guaranteed returns",
 "scam_account_link":"Account warning with a link and request for action",
 "scam_action_delivery":"Check your parcel directly in the carrier’s official app, without using the message link.",
 "scam_action_investment":"Do not deposit money on the basis of a message. Verify the provider independently.",
 "scam_action_account":"Open your bank’s official app yourself or call the official number. Do not follow the supplied link.",
 "scam_action_family":"Call the person on their previously known number before sending money.",
 "scam_action_remote":"Do not install remote-control software, share your screen or provide access codes at an unexpected caller’s request. If you already granted access, end the sharing yourself and verify the request through an independent official contact.",
})
SCAM_PL.update({
 "scam_delivery_payment_link":"Problem z przesyłką, link oraz prośba o płatność lub dane",
 "scam_delivery_link":"Problem z przesyłką — zweryfikuj niezależnie",
 "scam_investment_pressure":"Inwestycja z obietnicą zysku i prośbą o działanie",
 "scam_investment_promise":"Inwestycja z obietnicą gwarantowanego zysku",
 "scam_account_link":"Ostrzeżenie o koncie połączone z linkiem i prośbą o działanie",
 "scam_action_delivery":"Sprawdź przesyłkę w oficjalnej aplikacji przewoźnika. Nie korzystaj z linku w wiadomości.",
 "scam_action_investment":"Nie wpłacaj pieniędzy na podstawie wiadomości. Zweryfikuj usługodawcę niezależnie.",
 "scam_action_account":"Samodzielnie otwórz oficjalną aplikację banku lub zadzwoń na oficjalny numer. Nie korzystaj z podanego linku.",
 "scam_action_family":"Zadzwoń do bliskiej osoby na wcześniej znany numer, zanim wyślesz pieniądze.",
 "scam_action_remote":"Nie instaluj zdalnego dostępu, nie udostępniaj ekranu ani kodów na prośbę nieoczekiwanego rozmówcy. Jeśli dostęp został już udzielony, samodzielnie zakończ udostępnianie i zweryfikuj prośbę przez niezależny oficjalny kontakt.",
})
SCAM_PL.update({
 "scam_action_credential":"Nie przekazuj hasła ani kodu logowania innej osobie. Sprawdź konto w oficjalnej usłudze.",
 "scam_action_coercion":"Przerwij kontakt i zweryfikuj żądanie niezależnie. Presja czasu nie jest powodem do natychmiastowej płatności.",
 "scam_clear":"Wyczyść", "scam_input_count":"Długość", "scam_oversized":"Wiadomość jest za długa. Skróć ją świadomie przed sprawdzeniem.",
 "scam_close":"Zamknij", "scam_result":"Wynik analizy",
})
SCAM_EN.update({
 "scam_action_credential":"Do not share a password or login code. Check your account in its official service.",
 "scam_action_coercion":"Pause the contact and verify the request independently. Time pressure is not a reason to pay immediately.",
 "scam_clear":"Clear", "scam_input_count":"Length", "scam_oversized":"The message is too long. Shorten it deliberately before checking.",
 "scam_close":"Close", "scam_result":"Analysis result",
})
from shared.scam_catalog import SCENARIOS as _SCAM_SCENARIOS
for _scenario in _SCAM_SCENARIOS:
    SCAM_PL["scam_"+_scenario.code]=_scenario.pl
    SCAM_EN["scam_"+_scenario.code]=_scenario.en
    SCAM_PL["scam_action_"+_scenario.code]=_scenario.advice_pl
    SCAM_EN["scam_action_"+_scenario.code]=_scenario.advice_en
for lang,strings in STRINGS.items():
    strings.update(MODULE_PL if lang=="pl" else MODULE_EN)
    strings.update(SCAM_PL if lang=="pl" else SCAM_EN)
STRINGS["pl"].update(ai_lab=MODULE_PL["module_ai"],ai_score="Wynik laboratorium AI")
KEYS=list(dict.fromkeys(KEYS+list(MODULE_EN)+list(SCAM_EN)))

_DETAIL_EN={"all_files":"All files","apk_entry_count":"Archive entries","apk_dex_entries":"DEX entries","apk_manifest_entry_present":"Manifest entry present","apk_legacy_signature_entries":"Legacy signature entries","apk_signing_block_marker":"Signing block marker","apk_flags":"Flags"}
_DETAIL_PL={"all_files":"Wszystkie pliki","apk_entry_count":"Liczba wpisów archiwum","apk_dex_entries":"Wpisy DEX","apk_manifest_entry_present":"Obecność wpisu manifestu","apk_legacy_signature_entries":"Wpisy starszego podpisu","apk_signing_block_marker":"Znacznik bloku podpisu","apk_flags":"Sygnały do weryfikacji"}
for lang,strings in STRINGS.items():
    strings.update(_DETAIL_PL if lang=="pl" else _DETAIL_EN)
KEYS.extend(_DETAIL_EN)

_VAULT_EN={
"vault_preview":"Password manager — test preview",
"vault_warning":"Experimental, not independently audited. Use fictitious data only. Files are encrypted locally; old copies are never overwritten. The working copy clears after 5 minutes of inactivity; if a system dialog is open, its result is discarded and the window closes when the dialog returns. Unsaved changes are lost.",
"vault_open":"Open encrypted vault","vault_new":"New vault","vault_save":"Save new encrypted copy","vault_lock":"Lock and close",
"vault_add":"New entry","vault_apply":"Apply entry","vault_delete":"Remove entry","vault_title":"Entry name","vault_user":"Username","vault_site":"Website (text only)","vault_secret":"Password",
"vault_reveal":"Show for 15 seconds","vault_generate":"Generate password","vault_master":"Master password (16–1024 characters). Use a unique test passphrase.",
"vault_confirm":"Repeat master password","vault_mismatch":"Passwords do not match.","vault_dirty":"Unsaved changes will be lost. Continue?",
"vault_remove_confirm":"Remove the selected entry from this working copy? Existing encrypted files will remain unchanged.",
"vault_draft":"Apply or clear the current entry before saving.","vault_entry_invalid":"Invalid entry or size limit. Name and password are required.",
"vault_error":"Vault operation failed. Check the password, file type, and location. No existing file was overwritten.",
"vault_exists":"This filename already exists. Choose a new filename; old copies are preserved.",
"vault_missing":"The optional encryption backend is unavailable. See requirements-vault.txt. No unencrypted fallback.",
"vault_saved":"New encrypted copy saved. Keep a test backup; there is no password recovery.",
"vault_locked":"Vault closed after inactivity. Unsaved changes were discarded.",
"vault_idle":"Auto-lock in {seconds} s","vault_count":"Entries: {count} / 200","vault_discard_draft":"Discard the current unapplied entry?",
"vault_filter":"Encrypted vaults",
}
_VAULT_PL={
"vault_preview":"Menedżer haseł — wersja testowa",
"vault_warning":"Wersja eksperymentalna, bez niezależnego audytu. Używaj tylko fikcyjnych danych. Pliki są szyfrowane lokalnie, stare kopie nie są nadpisywane. Po 5 minutach bezczynności kopia robocza jest czyszczona; otwarte okno dialogowe nie zapisze wyniku, a sejf zamknie się po jego zamknięciu. Niezapisane zmiany przepadają.",
"vault_open":"Otwórz zaszyfrowany sejf","vault_new":"Nowy sejf","vault_save":"Zapisz nową zaszyfrowaną kopię","vault_lock":"Zablokuj i zamknij",
"vault_add":"Nowy wpis","vault_apply":"Zatwierdź wpis","vault_delete":"Usuń wpis","vault_title":"Nazwa wpisu","vault_user":"Nazwa użytkownika","vault_site":"Strona WWW (tylko tekst)","vault_secret":"Hasło",
"vault_reveal":"Pokaż przez 15 sekund","vault_generate":"Wygeneruj hasło","vault_master":"Hasło główne (16–1024 znaki). Użyj unikalnego hasła testowego.",
"vault_confirm":"Powtórz hasło główne","vault_mismatch":"Hasła nie są identyczne.","vault_dirty":"Niezapisane zmiany przepadną. Kontynuować?",
"vault_remove_confirm":"Usunąć wybrany wpis z kopii roboczej? Istniejące zaszyfrowane pliki pozostaną bez zmian.",
"vault_draft":"Zatwierdź lub wyczyść bieżący wpis przed zapisaniem.","vault_entry_invalid":"Nieprawidłowy wpis lub przekroczony limit. Nazwa i hasło są wymagane.",
"vault_error":"Operacja sejfu nie powiodła się. Sprawdź hasło, typ pliku i lokalizację. Żaden istniejący plik nie został nadpisany.",
"vault_exists":"Plik o tej nazwie już istnieje. Wybierz nową nazwę; stare kopie pozostają bez zmian.",
"vault_missing":"Brak opcjonalnej biblioteki szyfrującej. Zobacz requirements-vault.txt. Bez szyfrowania sejf nie działa.",
"vault_saved":"Zapisano nową zaszyfrowaną kopię. Zachowaj testową kopię zapasową; brak odzyskiwania hasła.",
"vault_locked":"Sejf zamknięty po okresie bezczynności. Niezapisane zmiany odrzucono.",
"vault_idle":"Automatyczna blokada za {seconds} s","vault_count":"Wpisy: {count} / 200","vault_discard_draft":"Odrzucić bieżący niezatwierdzony wpis?",
"vault_filter":"Zaszyfrowane sejfy",
}
for lang,strings in STRINGS.items():
    strings.update(_VAULT_PL if lang=="pl" else _VAULT_EN)
KEYS.extend(_VAULT_EN)

# Shared, translated senior/family messages. The help draft is fixed text:
# never interpolate a pasted message, contact detail, code or analysis result.
FAMILY_EN={
 "family_title":"Family protection — senior mode","family_tab_message":"Message","family_tab_call":"Call","family_tab_help":"Help",
 "family_intro":"Stop before acting. Check a message or answer a few questions about a conversation. This does not listen to calls or read messages automatically.",
 "family_senior":"Senior mode",
 "family_regular":"Standard view",
 "family_call":"Check a conversation",
 "family_call_intro":"Answer each question yourself. If unsure, choose “Not sure”. This is a checklist, not a call recording or an AI verdict.",
 "family_question_payment":"Is someone asking for a BLIK code, money transfer or payment?",
 "family_question_credentials":"Are they asking for your password, banking details or a verification code?",
 "family_question_remote":"Are they asking you to install a remote-access app or share your screen?",
 "family_question_identity":"Are they claiming to be a relative, a bank employee or an official without independent confirmation?",
 "family_question_pressure":"Are they rushing you, frightening you or telling you not to contact anyone?",
 "family_question_link":"Are they asking you to open a link, scan a QR code or pay through an unfamiliar site?",
 "family_yes":"Yes","family_no":"No","family_unknown":"Not sure",
 "family_check":"Review answers","family_reset":"Start again","family_back":"Previous question",
 "family_question_number":"Question {current} of {total}",
 "family_pause":"STOP — verify before acting",
 "family_uncertain":"Not sure — take a break and verify",
 "family_no_selected_signals":"No listed signs selected — not a guarantee of safety",
 "family_advice":"Do not send money or codes or install remote access until you independently verify the request. End the call if you feel pressured. Contact the person or institution using a number you already know.",
 "family_help":"Ask someone you trust for help",
 "family_help_text":"I received a suspicious request. Please contact me so we can check it together.",
 "family_help_manual":"Contact a trusted person yourself. You can manually copy the general text below; it does not contain your messages, codes or check results.",
 "family_contact":"Trusted person",
 "family_contact_hint":"Enter a known number manually. No contact-list access. It is stored locally on this device only, not encrypted separately.",
 "family_number":"Phone number (e.g. +48 123 456 789)",
 "family_save_number":"Save trusted number","family_forget_number":"Remove number",
 "family_number_saved":"Saved on this device.","family_number_removed":"Removed from this app.",
 "family_number_invalid":"Enter 7–15 digits, optionally starting with +. Spaces and hyphens are allowed.",
 "family_number_required":"First save a number that you know belongs to a trusted person.",
 "family_number_confirm":"Save this number as your trusted contact? Make sure it is correct and the person agrees to be contacted.",
 "family_remove_confirm":"Remove the saved trusted number?",
 "family_dial":"Open phone dialer","family_sms":"Prepare help SMS",
 "family_dial_confirm":"The phone app will open with this number. You decide whether to call.",
 "family_sms_confirm":"Your messaging app will open with this number and the general request below. You decide whether to send it. No original text or result is included.",
 "family_no_app":"No suitable phone or messaging app is available on this device.",
 "family_contact_write_failed":"Could not update the saved number. Check it before continuing.",
 "family_sms_local":"The recipient and draft go only to the phone/messaging app you open. Sending or calling is a separate choice and may incur normal operator charges.",
 "family_empty":"No number saved.",
 "family_message_title":"Check a suspicious message",
 "family_message_ready":"Paste the message and select Check. No automatic monitoring.",
 "family_incomplete":"Could not analyze the message. Do not rely on this check.",
}
FAMILY_PL={
 "family_title":"Ochrona rodziny — Tryb Seniora","family_tab_message":"Wiadomość","family_tab_call":"Rozmowa","family_tab_help":"Pomoc",
 "family_intro":"Zatrzymaj się, zanim podejmiesz działanie. Sprawdź wiadomość lub odpowiedz na kilka pytań o rozmowę. Program nie podsłuchuje rozmów i nie czyta wiadomości automatycznie.",
 "family_senior":"Tryb Seniora",
 "family_regular":"Widok standardowy",
 "family_call":"Sprawdź rozmowę",
 "family_call_intro":"Odpowiedz samodzielnie na każde pytanie. Jeśli nie masz pewności, wybierz „Nie wiem”. To lista kontrolna, nie nagrywanie rozmowy ani werdykt AI.",
 "family_question_payment":"Czy ktoś prosi o kod BLIK, przelew lub płatność?",
 "family_question_credentials":"Czy prosi o hasło, dane bankowe lub kod weryfikacyjny?",
 "family_question_remote":"Czy prosi o instalację programu zdalnego dostępu lub udostępnienie ekranu?",
 "family_question_identity":"Czy podaje się za bliską osobę, pracownika banku lub urzędnika bez niezależnego potwierdzenia tożsamości?",
 "family_question_pressure":"Czy Cię pogania, straszy lub namawia, aby nikomu nie mówić?",
 "family_question_link":"Czy prosi o otwarcie linku, zeskanowanie kodu QR lub płatność na nieznanej stronie?",
 "family_yes":"Tak","family_no":"Nie","family_unknown":"Nie wiem",
 "family_check":"Sprawdź odpowiedzi","family_reset":"Zacznij od nowa","family_back":"Poprzednie pytanie",
 "family_question_number":"Pytanie {current} z {total}",
 "family_pause":"STOP — zweryfikuj, zanim zadziałasz",
 "family_uncertain":"Nie masz pewności — zrób przerwę i sprawdź",
 "family_no_selected_signals":"Nie zaznaczono sygnałów — to nie dowód bezpieczeństwa",
 "family_advice":"Nie wysyłaj pieniędzy ani kodów i nie instaluj zdalnego dostępu, zanim niezależnie zweryfikujesz prośbę. Jeśli czujesz presję, zakończ rozmowę. Skontaktuj się z osobą lub instytucją pod znanym wcześniej numerem.",
 "family_help":"Poproś zaufaną osobę o pomoc",
 "family_help_text":"Otrzymałem podejrzaną prośbę. Skontaktuj się ze mną, żebyśmy mogli ją wspólnie sprawdzić.",
 "family_help_manual":"Samodzielnie skontaktuj się z zaufaną osobą. Możesz ręcznie skopiować poniższy ogólny tekst; nie zawiera Twoich wiadomości, kodów ani wyników sprawdzenia.",
 "family_contact":"Zaufana osoba",
 "family_contact_hint":"Wpisz znany Ci numer ręcznie. Bez dostępu do kontaktów. Jest zapisany tylko lokalnie na tym urządzeniu, bez osobnego szyfrowania.",
 "family_number":"Numer telefonu (np. +48 123 456 789)",
 "family_save_number":"Zapisz zaufany numer","family_forget_number":"Usuń numer",
 "family_number_saved":"Zapisano na tym urządzeniu.","family_number_removed":"Usunięto z tej aplikacji.",
 "family_number_invalid":"Wpisz 7–15 cyfr, opcjonalnie z + na początku. Dozwolone są spacje i myślniki.",
 "family_number_required":"Najpierw zapisz numer, o którym wiesz, że należy do zaufanej osoby.",
 "family_number_confirm":"Zapisać ten numer jako zaufany kontakt? Upewnij się, że jest prawidłowy, a ta osoba zgadza się na kontakt.",
 "family_remove_confirm":"Usunąć zapisany zaufany numer?",
 "family_dial":"Otwórz aplikację telefonu","family_sms":"Przygotuj SMS z prośbą o pomoc",
 "family_dial_confirm":"Otworzy się aplikacja telefonu z tym numerem. Samodzielnie zdecydujesz, czy zadzwonić.",
 "family_sms_confirm":"Otworzy się aplikacja wiadomości z tym numerem i poniższą ogólną prośbą. Samodzielnie zdecydujesz, czy ją wysłać. Bez treści rozmowy i wyniku.",
 "family_no_app":"Na urządzeniu nie ma odpowiedniej aplikacji telefonu lub wiadomości.",
 "family_contact_write_failed":"Nie udało się zmienić zapisanego numeru. Sprawdź go przed kontynuowaniem.",
 "family_sms_local":"Adresat i szkic trafiają tylko do otwieranej aplikacji telefonu lub wiadomości. Wysłanie lub połączenie to osobna decyzja; mogą obowiązywać opłaty operatora.",
 "family_empty":"Nie zapisano numeru.",
 "family_message_title":"Sprawdź podejrzaną wiadomość",
 "family_message_ready":"Wklej wiadomość i wybierz Sprawdź. Bez automatycznego monitorowania.",
 "family_incomplete":"Nie udało się sprawdzić wiadomości. Nie polegaj na tej analizie.",
}
assert set(FAMILY_EN)==set(FAMILY_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(FAMILY_PL if _lang=="pl" else FAMILY_EN)
KEYS.extend(FAMILY_EN)

MONITOR_EN = {
    "monitor_title":"Folder monitoring",
    "monitor_notice":"Experimental added protection. Checks direct files in one explicitly selected folder while this window is open. Does not block execution, quarantine or delete anything. Keep your antivirus enabled.",
    "monitor_no_folder":"No folder selected.",
    "monitor_hash_only":"No ClamAV — hashes and file signals",
    "monitor_choose":"Select folder",
    "monitor_start":"Start monitoring",
    "monitor_stop":"Stop monitoring",
    "monitor_confirm":"Monitor and read existing, new and changed files directly inside this folder? Subfolders, linked and offline objects are omitted. Limit: 1,000 entries, 64 MiB per file. No uploads or automatic removal. You can stop anytime.",
    "monitor_initial":"Starting — coverage not established",
    "monitor_active":"Monitoring — periodic checks, not pre-execution protection",
    "monitor_off":"Monitoring stopped",
    "monitor_stopping":"Stopping — waiting for current operation",
    "monitor_progress":"Last observation: {files} files · {pending} queued · {waiting} awaiting stability · {omitted} omitted objects · {retrying} retry later",
    "monitor_counts":"Scan results: {total} · Alerts/test: {alerts} · Unknown/incomplete/skipped: {incomplete}",
    "monitor_not_current":"Monitoring is not active; previous results are historical.",
    "monitor_history":"Last 250 results for this session; earlier counts retained until restart. A result refers to an earlier observation, not the current security of the file.",
    "monitor_error_root":"Monitoring stopped — choose a folder, not the whole volume.",
    "monitor_error_volume":"Monitoring stopped — only fixed local Windows drives supported.",
    "monitor_error_directory":"Monitoring stopped — folder missing, inaccessible or unsupported.",
    "monitor_error_root_changed":"Monitoring stopped — monitored directory disappeared or changed identity.",
    "monitor_error_entry_limit":"Monitoring stopped — more than 1,000 entries. Choose a smaller folder.",
    "monitor_error_unexpected":"Monitoring stopped — unexpected error. Coverage not established.",
}
MONITOR_PL = {
    "monitor_title":"Monitorowanie folderu",
    "monitor_notice":"Eksperymentalna dodatkowa ochrona. Sprawdza pliki bezpośrednio w jednym wybranym folderze, gdy to okno jest otwarte. Nie blokuje uruchamiania, nie przenosi do kwarantanny i niczego nie usuwa. Pozostaw antywirusa włączonego.",
    "monitor_no_folder":"Nie wybrano folderu.",
    "monitor_hash_only":"Bez ClamAV — skróty i analiza plików",
    "monitor_choose":"Wybierz folder",
    "monitor_start":"Rozpocznij monitorowanie",
    "monitor_stop":"Zatrzymaj monitorowanie",
    "monitor_confirm":"Monitorować i odczytywać istniejące, nowe i zmienione pliki bezpośrednio w tym folderze? Podfoldery, dowiązania i obiekty offline są pomijane. Limit: 1000 wpisów, 64 MiB na plik. Bez przesyłania i automatycznego usuwania. Możesz zatrzymać w każdej chwili.",
    "monitor_initial":"Uruchamianie — zakres jeszcze niepotwierdzony",
    "monitor_active":"Monitorowanie — okresowe sprawdzanie, nie blokowanie przed uruchomieniem",
    "monitor_off":"Monitorowanie zatrzymane",
    "monitor_stopping":"Zatrzymywanie — oczekiwanie na bieżącą operację",
    "monitor_progress":"Ostatnia obserwacja: {files} plików · {pending} w kolejce · {waiting} oczekuje na stabilizację · {omitted} pominiętych obiektów · {retrying} oczekuje na ponowienie",
    "monitor_counts":"Wyniki skanowania: {total} · Ostrzeżenia/test: {alerts} · Nieznane/niepełne/pominięte: {incomplete}",
    "monitor_not_current":"Monitorowanie nieaktywne; poprzednie wyniki są historyczne.",
    "monitor_history":"Ostatnie 250 wyników tej sesji; liczniki wcześniejszych zachowane do ponownego startu. Wynik dotyczy wcześniejszej obserwacji, nie aktualnego bezpieczeństwa pliku.",
    "monitor_error_root":"Monitorowanie zatrzymane — wybierz folder, nie cały dysk.",
    "monitor_error_volume":"Monitorowanie zatrzymane — obsługiwane tylko stałe lokalne dyski Windows.",
    "monitor_error_directory":"Monitorowanie zatrzymane — folder nie istnieje, jest niedostępny lub nieobsługiwany.",
    "monitor_error_root_changed":"Monitorowanie zatrzymane — folder zniknął lub zmieniła się jego tożsamość.",
    "monitor_error_entry_limit":"Monitorowanie zatrzymane — więcej niż 1000 wpisów. Wybierz mniejszy folder.",
    "monitor_error_unexpected":"Monitorowanie zatrzymane — nieoczekiwany błąd. Zakres niepotwierdzony.",
}
assert set(MONITOR_EN)==set(MONITOR_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(MONITOR_PL if _lang=="pl" else MONITOR_EN)
KEYS.extend(MONITOR_EN)

ISOLATION_EN = {
    "isolation_title":"Encrypted incident copy",
    "isolation_create":"Save encrypted incident copy",
    "isolation_recover":"Recover copy",
    "isolation_verify":"Verify copy",
    "isolation_verified":"Container authentication and content SHA-256 verified. No plaintext file written. This is not a safety verdict.",
    "isolation_confirm":"Create an encrypted copy of the selected scan result after checking its SHA-256 again? Experimental, harmless test files only. The original remains in place and may still be dangerous. This does not quarantine or block it. Max. 16 MiB. No upload or automatic removal.",
    "isolation_filter":"Encrypted incident copy",
    "isolation_recovered_filter":"Recovered data (nonstandard extension)",
    "isolation_password":"Enter a unique passphrase of at least 16 characters for this copy. Keep it safe; there is no password recovery.",
    "isolation_repeat":"Repeat passphrase.",
    "isolation_mismatch":"Passphrases do not match. No copy was created.",
    "isolation_password_open":"Enter the passphrase for this copy.",
    "isolation_recover_confirm":"WARNING: restoring the contents creates a plaintext file, potentially unsafe even with a nonstandard extension. Only recover harmless test data in an isolated location. Do not execute it, rename to an executable extension, or open it in another application. The original and encrypted copy will not be removed.",
    "isolation_saved":"Encrypted copy saved. The original has NOT been moved or made safe. Keep your antivirus enabled.",
    "isolation_recovered":"Contents recovered to a new .paker-recovered file. Do NOT execute or open the recovered file. The encrypted copy remains unchanged.",
    "isolation_error_invalid_result":"Choose a detected, review or test result with a known SHA-256 and size up to 16 MiB.",
    "isolation_error_size_limit":"File or container exceeds the supported size.",
    "isolation_error_source_changed":"File contents or metadata changed since the scan/read. Scan again before saving.",
    "isolation_error_read_failed":"Cannot read this file safely. No copy created.",
    "isolation_error_unsupported":"Unsupported path or file type.",
    "isolation_error_invalid_extension":"Choose the indicated file extension.",
    "isolation_error_destination_exists":"Destination exists. Select a different name. Nothing overwritten.",
    "isolation_error_write_failed":"Could not create the file without overwriting. Check disk space and filesystem support. An interrupted write may leave a temporary file.",
    "isolation_error_destination_changed":"Destination directory or temporary file changed. Operation stopped.",
    "isolation_error_crypto_unavailable":"Encryption backend unavailable. Install the tested optional requirements. No unencrypted fallback.",
    "isolation_error_invalid_password":"Passphrase must contain at least 16 characters and at most 1024. No unencrypted fallback.",
    "isolation_error_invalid_container":"Invalid or unsupported encrypted container.",
    "isolation_error_authentication_failed":"Wrong passphrase or damaged/modified encrypted container. No recovery.",
    "isolation_error_unexpected":"Unexpected error. No guarantee that the operation completed.",
}
ISOLATION_PL = {
    "isolation_title":"Szyfrowana kopia izolacyjna",
    "isolation_create":"Zapisz kopię izolacyjną",
    "isolation_recover":"Odzyskaj kopię",
    "isolation_verify":"Sprawdź kopię",
    "isolation_verified":"Uwierzytelnienie kontenera i SHA-256 treści zgodne. Nie zapisano nieszyfrowanego pliku. To nie werdykt bezpieczeństwa.",
    "isolation_confirm":"Utworzyć zaszyfrowaną kopię wybranego wyniku po ponownym sprawdzeniu SHA-256? Funkcja eksperymentalna, tylko nieszkodliwe pliki testowe. Oryginał pozostaje na miejscu i może nadal być niebezpieczny. To nie przeniesienie do kwarantanny ani blokada. Limit 16 MiB. Bez przesyłania i automatycznego usuwania.",
    "isolation_filter":"Szyfrowana kopia izolacyjna",
    "isolation_recovered_filter":"Odzyskane dane (niestandardowe rozszerzenie)",
    "isolation_password":"Wpisz unikalne hasło dla tej kopii, co najmniej 16 znaków. Zachowaj je bezpiecznie; nie ma odzyskiwania hasła.",
    "isolation_repeat":"Powtórz hasło.",
    "isolation_mismatch":"Hasła nie są identyczne. Nie utworzono kopii.",
    "isolation_password_open":"Wpisz hasło tej kopii.",
    "isolation_recover_confirm":"UWAGA: odzyskanie treści tworzy nieszyfrowany plik, który może być niebezpieczny nawet z niestandardowym rozszerzeniem. Odzyskuj wyłącznie nieszkodliwe dane testowe w odizolowanej lokalizacji. Nie uruchamiaj go, nie zmieniaj rozszerzenia na wykonywalne i nie otwieraj w innej aplikacji. Oryginał i szyfrowana kopia nie zostaną usunięte.",
    "isolation_saved":"Zapisano szyfrowaną kopię. Oryginał NIE został przeniesiony ani zabezpieczony. Pozostaw antywirusa włączonego.",
    "isolation_recovered":"Odzyskano treść do nowego pliku .paker-recovered. NIE uruchamiaj ani nie otwieraj odzyskanego pliku. Zaszyfrowana kopia pozostaje bez zmian.",
    "isolation_error_invalid_result":"Wybierz wynik wykrycia, do weryfikacji lub testowy ze znanym SHA-256 i rozmiarem do 16 MiB.",
    "isolation_error_size_limit":"Plik lub kontener przekracza obsługiwany rozmiar.",
    "isolation_error_source_changed":"Treść lub metadane pliku zmieniły się od skanowania/odczytu. Przeskanuj go ponownie przed zapisem.",
    "isolation_error_read_failed":"Nie można bezpiecznie odczytać tego pliku. Nie utworzono kopii.",
    "isolation_error_unsupported":"Nieobsługiwana ścieżka lub typ pliku.",
    "isolation_error_invalid_extension":"Wybierz wskazane rozszerzenie pliku.",
    "isolation_error_destination_exists":"Plik docelowy istnieje. Wybierz inną nazwę. Niczego nie nadpisano.",
    "isolation_error_write_failed":"Nie można utworzyć pliku bez nadpisywania. Sprawdź wolne miejsce i obsługę systemu plików. Przerwany zapis może pozostawić plik tymczasowy.",
    "isolation_error_destination_changed":"Folder docelowy lub plik tymczasowy zmienił się. Operację przerwano.",
    "isolation_error_crypto_unavailable":"Biblioteka szyfrowania niedostępna. Zainstaluj przetestowane wymagania opcjonalne. Brak zapisu bez szyfrowania.",
    "isolation_error_invalid_password":"Hasło musi mieć od 16 do 1024 znaków. Brak zapisu bez szyfrowania.",
    "isolation_error_invalid_container":"Nieprawidłowy lub nieobsługiwany kontener.",
    "isolation_error_authentication_failed":"Błędne hasło lub uszkodzona/zmodyfikowana kopia szyfrowana. Nie odzyskano danych.",
    "isolation_error_unexpected":"Nieoczekiwany błąd. Brak gwarancji zakończenia operacji.",
}
assert set(ISOLATION_EN)==set(ISOLATION_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(ISOLATION_PL if _lang=="pl" else ISOLATION_EN)
KEYS.extend(ISOLATION_EN)

DETECTION_EN={
    "yara_load":"Load YARA rules","yara_off":"Disconnect YARA",
    "yara_active":"YARA configured: {digest}…",
    "yara_inactive":"YARA not configured",
    "yara_confirm":"Compile this explicitly trusted text rule file locally? Experimental adapter only. ASCII rules up to 128 KiB; includes and imports disabled. Files up to 16 MiB checked; rule matches require review, not a confirmed malware verdict.",
    "yara_loaded":"Rules compiled. They apply to subsequent manual and folder-monitor scans. Rule hash identifies the exact source, not its authenticity.",
    "yara_previous":"Previously configured rules (if any) remain unchanged.",
    "yara_generic_error":"Unable to compile rules. No new engine configured.",
    "yara_error_unavailable":"YARA engine unavailable. Install the optional pinned package in the app's Python environment.",
    "yara_error_version_mismatch":"YARA version differs from the supported optional package.",
    "yara_error_compile_error":"The rule file failed compilation or triggered a compiler warning.",
    "yara_error_rule_format":"Unsupported rule file: ASCII source only, .yar/.yara, no imports/includes.",
    "yara_error_rule_size":"Rule file is empty or exceeds 128 KiB.",
    "yara_error_rule_read":"Rule file is inaccessible, linked, unsupported or changed.",
    "yara_error_worker_timeout":"Rule compilation exceeded the time limit.",
    "evidence_bidi_filename":"Filename contains direction-changing Unicode characters",
    "evidence_double_extension":"Document or media extension followed by an active extension",
    "evidence_executable_disguised":"Executable-like header in a file named as document/media",
    "evidence_invisible_filename":"Filename contains an invisible formatting character",
    "evidence_padded_extension":"Document extension padded with spaces before an active extension",
    "evidence_trailing_extension":"Active filename suffix followed by trailing spaces or dots",
    "evidence_lookalike_extension":"Fullwidth dot resembles an extension separator",
    "evidence_shortcut_disguised":"Shortcut-like header in a file named as document or media",
    "evidence_script_disguised":"Script interpreter header in a file named as document or media",
    "evidence_archive_disguised":"ZIP-like header in a file with a different expected format",
    "evidence_yara_match":"Local rule match — review before acting",
    "evidence_yara_match_bounded":"Local rule matches — output limited to 12",
    "evidence_yara_no_match":"No selected rule matched; not a safety verdict",
    "evidence_yara_size_limit":"YARA sample limit exceeded (16 MiB)",
    "evidence_yara_unavailable":"Engine unavailable",
    "evidence_yara_version_mismatch":"Unsupported engine version",
    "evidence_yara_compile_error":"Rule compilation failed",
    "evidence_yara_worker_timeout":"Scan process exceeded time limit",
    "evidence_yara_scan_timeout":"YARA scan exceeded time limit",
    "evidence_yara_worker_error":"Scan process failed",
    "evidence_yara_worker_reply":"Invalid scan process response",
    "evidence_yara_scan_error":"YARA scan failed",
    "evidence_yara_worker_limit_failed":"Resource limit setup failed",
    "evidence_yara_invalid_input":"Invalid scan input",
}
DETECTION_PL={
    "yara_load":"Wczytaj reguły YARA","yara_off":"Odłącz YARA",
    "yara_active":"Skonfigurowano YARA: {digest}…",
    "yara_inactive":"Brak konfiguracji YARA",
    "yara_confirm":"Skompilować lokalnie świadomie wybrany zaufany plik reguł? Adapter eksperymentalny. Reguły ASCII do 128 KiB, bez poleceń include/import. Sprawdzanie plików do 16 MiB; trafienie wymaga weryfikacji, nie jest potwierdzeniem malware.",
    "yara_loaded":"Skompilowano reguły. Obowiązują w kolejnych skanach manualnych i monitorowaniu folderu. Skrót identyfikuje dokładną treść reguł, nie ich autentyczność.",
    "yara_previous":"Wcześniejsza konfiguracja reguł (jeśli istniała) pozostaje bez zmian.",
    "yara_generic_error":"Nie udało się skompilować reguł. Nie skonfigurowano nowego silnika.",
    "yara_error_unavailable":"Silnik YARA niedostępny. Zainstaluj opcjonalny pakiet we wskazanej wersji w środowisku Python aplikacji.",
    "yara_error_version_mismatch":"Wersja YARA różni się od obsługiwanej wersji opcjonalnego pakietu.",
    "yara_error_compile_error":"Kompilacja pliku reguł zakończyła się błędem lub ostrzeżeniem.",
    "yara_error_rule_format":"Nieobsługiwany plik reguł: tylko tekst ASCII .yar/.yara, bez import/include.",
    "yara_error_rule_size":"Plik reguł jest pusty lub przekracza 128 KiB.",
    "yara_error_rule_read":"Plik reguł niedostępny, dowiązany, nieobsługiwany lub podmieniony.",
    "yara_error_worker_timeout":"Przekroczono limit czasu kompilacji reguł.",
    "evidence_bidi_filename":"Nazwa zawiera znaki Unicode zmieniające kierunek wyświetlania",
    "evidence_double_extension":"Rozszerzenie dokumentu lub multimediów połączone z aktywnym rozszerzeniem",
    "evidence_executable_disguised":"Nagłówek przypominający plik wykonywalny w pliku nazwanym jak dokument lub multimedia",
    "evidence_invisible_filename":"Nazwa zawiera niewidoczny znak formatujący",
    "evidence_padded_extension":"Rozszerzenie dokumentu ze spacjami przed aktywnym rozszerzeniem",
    "evidence_trailing_extension":"Aktywne rozszerzenie z końcowymi spacjami lub kropkami",
    "evidence_lookalike_extension":"Znak przypominający kropkę może maskować rozszerzenie",
    "evidence_shortcut_disguised":"Nagłówek przypominający skrót w pliku nazwanym jak dokument lub multimedia",
    "evidence_script_disguised":"Nagłówek interpretera skryptu w pliku nazwanym jak dokument lub multimedia",
    "evidence_archive_disguised":"Nagłówek przypominający ZIP w pliku o innym oczekiwanym formacie",
    "evidence_yara_match":"Dopasowanie lokalnej reguły — zweryfikuj przed działaniem",
    "evidence_yara_match_bounded":"Dopasowania lokalnych reguł — wynik ograniczony do 12",
    "evidence_yara_no_match":"Brak dopasowania wybranych reguł; to nie werdykt bezpieczeństwa",
    "evidence_yara_size_limit":"Przekroczono limit próbki YARA (16 MiB)",
    "evidence_yara_unavailable":"Silnik niedostępny",
    "evidence_yara_version_mismatch":"Nieobsługiwana wersja silnika",
    "evidence_yara_compile_error":"Błąd kompilacji reguł",
    "evidence_yara_worker_timeout":"Przekroczono limit czasu procesu skanowania",
    "evidence_yara_scan_timeout":"Przekroczono limit czasu skanowania YARA",
    "evidence_yara_worker_error":"Błąd procesu skanowania",
    "evidence_yara_worker_reply":"Nieprawidłowa odpowiedź procesu skanowania",
    "evidence_yara_scan_error":"Błąd skanowania YARA",
    "evidence_yara_worker_limit_failed":"Nie udało się ustawić limitów zasobów",
    "evidence_yara_invalid_input":"Nieprawidłowe dane skanowania",
}
assert set(DETECTION_EN)==set(DETECTION_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(DETECTION_PL if _lang=="pl" else DETECTION_EN)
KEYS.extend(DETECTION_EN)

# The default scanner now has filename/header signals even without ClamAV.
for _lang,_strings in STRINGS.items():
    _strings["engine_off"]="ClamAV wyłączony" if _lang=="pl" else "ClamAV not connected"
    _strings["monitor_hash_only"]="Bez ClamAV — skróty i analiza plików" if _lang=="pl" else "No ClamAV — hashes and file signals"

FEED_EN={
    "feed_title":"Signed threat database",
    "feed_import":"Import signed database",
    "feed_unconfigured":"Signed database not configured",
    "feed_invalid":"Signed database invalid or inaccessible — scans incomplete",
    "feed_active":"Signed DB: v{sequence} · {count} hashes · valid until {expiry} · key {pin}…",
    "feed_inactive":"Signed DB v{sequence} not currently valid ({expiry}) — scans incomplete",
    "feed_pin_warning":"First import establishes local trust. Use only a public key and its SHA-256 fingerprint independently verified with a trusted issuer. Do not trust a fingerprint merely supplied with the database. No production Paker issuer is configured. Continue?",
    "feed_choose_key":"Select raw 32-byte Ed25519 public key",
    "feed_pin":"Enter the independently verified SHA-256 public-key fingerprint (64 hex digits).",
    "feed_floor":"Enter the independently verified minimum acceptable sequence.",
    "feed_choose_manifest":"Select signed manifest (JSON)",
    "feed_choose_signature":"Select detached 64-byte signature",
    "feed_choose_payload":"Select signed SHA-256 TSV payload",
    "feed_confirm":"Verify and store this local signed database? The same pinned key and a strictly newer sequence are required for later updates. No network request or automatic file deletion.",
    "feed_error_generic":"The database was not successfully imported. Check the files, pinned key, local state and permissions. Do not delete the store to bypass rollback protection.",
    "feed_error_rollback_or_bad_sequence":"Rejected: the sequence is not newer or is outside the acceptable range.",
    "feed_error_untrusted_key":"Rejected: the key does not match the independently verified fingerprint.",
    "feed_error_expired_or_invalid_lifetime":"Rejected: the database is expired, not yet valid or has an invalid validity interval.",
    "feed_error_invalid_signature":"Rejected: invalid signature.",
    "feed_error_feed_payload_invalid":"Rejected: malformed, empty, duplicate or oversized indicator data.",
    "evidence_signed_feed_match":"Signed hash match — requires review, not a confirmed malware verdict",
    "evidence_signed_feed_no_match":"No matching signed hash — not a safety verdict",
    "evidence_signed_feed_invalid":"Signed database invalid or inaccessible",
    "evidence_signed_feed_inactive":"Signed database expired or not yet valid",
}
FEED_PL={
    "feed_title":"Podpisana baza zagrożeń",
    "feed_import":"Importuj podpisaną bazę",
    "feed_unconfigured":"Nie skonfigurowano podpisanej bazy",
    "feed_invalid":"Podpisana baza uszkodzona lub niedostępna — skany niepełne",
    "feed_active":"Podpisana baza: v{sequence} · {count} skrótów · ważna do {expiry} · klucz {pin}…",
    "feed_inactive":"Podpisana baza v{sequence} nieważna ({expiry}) — skany niepełne",
    "feed_pin_warning":"Pierwszy import ustanawia lokalne zaufanie. Użyj klucza publicznego i jego odcisku SHA-256 zweryfikowanego niezależnie u zaufanego wydawcy. Nie ufaj odciskowi dostarczonemu wyłącznie razem z bazą. Nie skonfigurowano produkcyjnego wydawcy Paker. Kontynuować?",
    "feed_choose_key":"Wybierz surowy 32-bajtowy klucz publiczny Ed25519",
    "feed_pin":"Wpisz niezależnie zweryfikowany odcisk SHA-256 klucza publicznego (64 cyfry szesnastkowe).",
    "feed_floor":"Wpisz niezależnie zweryfikowany minimalny numer wersji.",
    "feed_choose_manifest":"Wybierz podpisany manifest (JSON)",
    "feed_choose_signature":"Wybierz osobny podpis 64-bajtowy",
    "feed_choose_payload":"Wybierz podpisane dane SHA-256 TSV",
    "feed_confirm":"Zweryfikować i zapisać tę lokalną podpisaną bazę? Kolejne aktualizacje wymagają tego samego przypiętego klucza i ściśle wyższego numeru wersji. Brak połączenia sieciowego i automatycznego usuwania plików.",
    "feed_error_generic":"Nie udało się zaimportować bazy. Sprawdź pliki, przypięty klucz, stan lokalny i uprawnienia. Nie usuwaj bazy w celu obejścia ochrony przed cofnięciem wersji.",
    "feed_error_rollback_or_bad_sequence":"Odrzucono: numer wersji nie jest wyższy lub jest poza dopuszczalnym zakresem.",
    "feed_error_untrusted_key":"Odrzucono: klucz nie odpowiada niezależnie zweryfikowanemu odciskowi.",
    "feed_error_expired_or_invalid_lifetime":"Odrzucono: baza wygasła, nie jest jeszcze ważna lub ma nieprawidłowy okres ważności.",
    "feed_error_invalid_signature":"Odrzucono: nieprawidłowy podpis.",
    "feed_error_feed_payload_invalid":"Odrzucono: dane wskaźników są nieprawidłowe, puste, powtórzone lub zbyt duże.",
    "evidence_signed_feed_match":"Dopasowanie podpisanego skrótu — wymaga weryfikacji, nie potwierdza malware",
    "evidence_signed_feed_no_match":"Brak dopasowania podpisanego skrótu — nie oznacza bezpieczeństwa",
    "evidence_signed_feed_invalid":"Podpisana baza uszkodzona lub niedostępna",
    "evidence_signed_feed_inactive":"Podpisana baza wygasła lub nie jest jeszcze ważna",
}
assert set(FEED_EN)==set(FEED_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(FEED_PL if _lang=="pl" else FEED_EN)
KEYS.extend(FEED_EN)

NETWORK_EN={
    "feed_update":"Update signed database",
    "feed_cancel":"Cancel download",
    "feed_update_requires_pin":"First import a locally verified database and independently pin its publisher key.",
    "feed_update_url":"Enter your trusted publisher's public HTTPS base URL ending in /. No credentials, query, redirects or nonstandard port. No provider is preconfigured.",
    "feed_update_bad_url":"Unsupported HTTPS source address.",
    "feed_update_confirm":"Download only manifest.json, manifest.sig and indicators.tsv (if needed) from this source? No file hashes or private data are uploaded. The existing pinned key, version and signature will be checked.",
    "feed_update_updated":"New signed database verified and stored.",
    "feed_update_unchanged":"The signed manifest matches the current local version; no data was replaced.",
    "feed_update_failed":"Update failed or cancelled. No unverified data was activated. The local database status is shown below.",
    "cert_toggle":"Enable warning list",
    "cert_disable":"Disable warning list",
    "cert_consent":"Enable optional CERT Polska public warning-list downloads for this session? A bulk HTTPS GET runs now and every five minutes while the program is open. Your IP and request metadata are visible to the source; checked links, messages, file hashes and files are not sent. Data stays in RAM. No affiliation or endorsement.",
    "cert_state_off":"Warning list off",
    "cert_state_loading":"Downloading warning list…",
    "cert_state_unavailable":"Warning list unavailable — partial analysis",
    "cert_state_stale":"Warning list expired — partial analysis",
    "cert_state_active":"CERT Polska warning list: {count} domains (session only)",
    "cert_refresh_failed":"Refresh failed",
    "cert_result_off":"Warning list disabled; lexical/rule analysis only.",
    "cert_result_unavailable":"Warning list unavailable: reputation not checked.",
    "cert_result_stale":"Warning list expired: reputation check incomplete.",
    "cert_result_active":"Local warning-list check active.",
    "cert_result_match":"Warning: domain or parent domain listed by CERT Polska. Do not enter credentials or pay until independently verified.",
    "cert_result_no_match":"No matching domain in the current downloaded list. This does not establish safety.",
    "cert_result_not_applicable":"Domain reputation not checked for this address (unsupported host format or IP).",
    "cert_message_counts":"Explicit links checked: {checked}; listed: {matches}; unsupported: {unsupported}.",
    "cert_message_limit":"Only the first 20 explicit links were considered; remaining links not checked.",
}
NETWORK_PL={
    "feed_update":"Aktualizuj podpisaną bazę",
    "feed_cancel":"Anuluj pobieranie",
    "feed_update_requires_pin":"Najpierw zaimportuj lokalnie zweryfikowaną bazę i niezależnie przypnij klucz wydawcy.",
    "feed_update_url":"Wpisz publiczny adres bazowy HTTPS zaufanego wydawcy, zakończony /. Bez haseł, parametrów, przekierowań i niestandardowego portu. Nie skonfigurowano dostawcy.",
    "feed_update_bad_url":"Nieobsługiwany adres źródła HTTPS.",
    "feed_update_confirm":"Pobrać wyłącznie manifest.json, manifest.sig i indicators.tsv (w razie potrzeby) z tego źródła? Żadne skróty plików ani dane prywatne nie zostaną wysłane. Sprawdzimy przypięty klucz, wersję i podpis.",
    "feed_update_updated":"Zweryfikowano i zapisano nową podpisaną bazę.",
    "feed_update_unchanged":"Podpisany manifest odpowiada bieżącej wersji lokalnej; nie zastąpiono danych.",
    "feed_update_failed":"Aktualizacja nie powiodła się lub została anulowana. Nie aktywowano niezweryfikowanych danych. Poniżej stan lokalnej bazy.",
    "cert_toggle":"Włącz listę ostrzeżeń",
    "cert_disable":"Wyłącz listę ostrzeżeń",
    "cert_consent":"Włączyć opcjonalne pobieranie publicznej Listy Ostrzeżeń CERT Polska na tę sesję? Pobranie zbiorcze HTTPS nastąpi teraz i co pięć minut, dopóki program jest otwarty. Dostawca widzi adres IP i metadane żądania; nie wysyłamy sprawdzanych linków, wiadomości, skrótów ani plików. Dane pozostają w RAM. Brak współpracy i rekomendacji ze strony CERT Polska.",
    "cert_state_off":"Lista ostrzeżeń wyłączona",
    "cert_state_loading":"Pobieranie listy ostrzeżeń…",
    "cert_state_unavailable":"Lista ostrzeżeń niedostępna — analiza niepełna",
    "cert_state_stale":"Lista ostrzeżeń wygasła — analiza niepełna",
    "cert_state_active":"Lista Ostrzeżeń CERT Polska: {count} domen (tylko ta sesja)",
    "cert_refresh_failed":"Odświeżenie nie powiodło się",
    "cert_result_off":"Lista ostrzeżeń wyłączona; tylko analiza cech tekstu i reguły.",
    "cert_result_unavailable":"Lista ostrzeżeń niedostępna: nie sprawdzono reputacji.",
    "cert_result_stale":"Lista ostrzeżeń wygasła: sprawdzanie reputacji niepełne.",
    "cert_result_active":"Lokalne sprawdzanie listy ostrzeżeń aktywne.",
    "cert_result_match":"Uwaga: domena lub domena nadrzędna znajduje się na Liście Ostrzeżeń CERT Polska. Nie podawaj danych ani nie płać przed niezależną weryfikacją.",
    "cert_result_no_match":"Brak dopasowania domeny na aktualnie pobranej liście. Nie oznacza to bezpieczeństwa.",
    "cert_result_not_applicable":"Nie sprawdzono reputacji tego adresu (nieobsługiwany format hosta lub IP).",
    "cert_message_counts":"Sprawdzone jawne linki: {checked}; na liście: {matches}; nieobsługiwane: {unsupported}.",
    "cert_message_limit":"Uwzględniono tylko pierwsze 20 jawnych linków; pozostałych nie sprawdzono.",
}
assert set(NETWORK_EN)==set(NETWORK_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(NETWORK_PL if _lang=="pl" else NETWORK_EN)
    # File analysis is local; optional user-authorized feed downloads are separate.
    _strings["warning"]=("Wersja testowa beta · pozostaw obecny antywirus włączony. Lokalna analiza; opcjonalne pobieranie baz, bez wysyłania plików."
                         if _lang=="pl" else "Beta test version · keep existing antivirus enabled. Local analysis; optional data downloads, no file uploads.")
    if _lang in ("pl","en"):
        _strings["url_caveat"]=("Model analizuje tekst adresu lokalnie. Brak sygnału nie oznacza bezpieczeństwa. Nie wpisuj danych logowania na podejrzanych stronach."
                                if _lang=="pl" else "The model analyzes the URL text locally. No signal does not establish safety. Do not enter credentials on suspicious sites.")
KEYS.extend(NETWORK_EN)

# Only the timestamp declared in a bounded CVD/CLD header is assessed.
# No update/network or signature-authentication claim is made by this UI.
_CLAM_EN={
    "clam_recheck":"Check signature database",
    "clam_disconnect":"Disconnect ClamAV",
    "clam_db_recent_header":"Daily header: ≤7 days (not authenticated)",
    "clam_db_stale":"Daily signature header older than 7 days",
    "clam_db_missing":"Main or daily CVD/CLD missing",
    "clam_db_ambiguous":"Conflicting CVD and CLD files",
    "clam_db_future":"Database timestamp is in the future",
    "clam_db_implicit":"Signature directory not specified",
    "clam_db_unverified":"Database header unavailable or invalid",
    "clam_db_changed":"Database changed during scan",
    "clam_db_explanation":"Paker reads local headers only. They are not cryptographically authenticated by this check. Use official FreshClam to keep trusted databases current. A non-match with stale, absent, invalid or changed data is incomplete, not evidence of safety."
}
_CLAM_PL={
    "clam_recheck":"Sprawdź bazę sygnatur",
    "clam_disconnect":"Odłącz ClamAV",
    "clam_db_recent_header":"Nagłówek daily: ≤7 dni (niezweryfikowany)",
    "clam_db_stale":"Nagłówek daily starszy niż 7 dni",
    "clam_db_missing":"Brak bazy main lub daily (CVD/CLD)",
    "clam_db_ambiguous":"Konflikt plików CVD i CLD",
    "clam_db_future":"Data bazy z przyszłości",
    "clam_db_implicit":"Nie wskazano katalogu sygnatur",
    "clam_db_unverified":"Brak poprawnego nagłówka bazy",
    "clam_db_changed":"Baza zmieniła się podczas skanowania",
    "clam_db_explanation":"Paker odczytuje tylko lokalne nagłówki. Ta kontrola nie uwierzytelnia ich kryptograficznie. Aktualizuj zaufane bazy oficjalnym FreshClam. Brak trafienia przy starej, brakującej, niepoprawnej lub zmienionej bazie oznacza niepełny skan, a nie bezpieczeństwo."
}
assert set(_CLAM_EN)==set(_CLAM_PL)
for _lang,_strings in STRINGS.items():
    _labels=_CLAM_PL if _lang=="pl" else _CLAM_EN
    _strings.update(_labels)
    for _key,_value in _labels.items():
        if _key.startswith("clam_db_") and _key!="clam_db_explanation":
            _strings["evidence_"+_key]=_value
KEYS.extend(_CLAM_EN)
KEYS.extend("evidence_"+k for k in _CLAM_EN if k.startswith("clam_db_") and k!="clam_db_explanation")

_SCAN_EN={
    "scan_summary":"Files hashed (SHA-256): {hashed} · Detections: {detected} · Review: {review} · Limited: {limited} · Unknown: {unknown}",
    "scan_file_limit_notice":"Single-scan limit reached ({limit} results). Remaining entries were not scanned. Select smaller folders.",
    "scan_unknown_notice":"Unknown = no conclusive result. This does not mean the file is safe.",
    "evidence_visit_limit":"Traversal limit reached; remaining entries not examined (including empty folders)",
    "evidence_empty_selection":"No files found in the selected locations",
    "evidence_directory_changed":"Directory changed during traversal; coverage is incomplete",
    "evidence_offline_placeholder":"Offline or cloud-recall placeholder skipped",
    "evidence_layer_error":"Optional analysis layer failed",
    "evidence_layer_invalid_reply":"Invalid analysis layer reply",
    "evidence_file_limit":"File/result count limit reached",
    "evidence_depth_limit":"Directory depth limit reached",
    "evidence_changed":"File changed or disappeared; previous evidence discarded",
}
_SCAN_PL={
    "scan_summary":"Pliki z SHA-256: {hashed} · Wykrycia: {detected} · Do sprawdzenia: {review} · Niepełne: {limited} · Nieznane: {unknown}",
    "scan_file_limit_notice":"Limit jednego skanu ({limit} wyników). Pozostałych elementów nie sprawdzono. Wybierz mniejsze foldery.",
    "scan_unknown_notice":"Nieznany = brak rozstrzygającej oceny. Nie oznacza to, że plik jest bezpieczny.",
    "evidence_visit_limit":"Limit przeglądania; pozostałych elementów (także pustych folderów) nie sprawdzono",
    "evidence_empty_selection":"Nie znaleziono plików w wybranych lokalizacjach",
    "evidence_directory_changed":"Folder zmienił się podczas przeglądania; skan niepełny",
    "evidence_offline_placeholder":"Pominięto plik lub folder niedostępny lokalnie (chmura)",
    "evidence_layer_error":"Błąd dodatkowej warstwy analizy",
    "evidence_layer_invalid_reply":"Nieprawidłowa odpowiedź warstwy analizy",
    "evidence_file_limit":"Osiągnięto limit liczby plików/wyników",
    "evidence_depth_limit":"Osiągnięto limit zagnieżdżenia folderów",
    "evidence_changed":"Plik zmienił się lub zniknął; odrzucono wcześniejsze dowody",
}
assert set(_SCAN_EN)==set(_SCAN_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(_SCAN_PL if _lang=="pl" else _SCAN_EN)
for _key in _SCAN_EN:
    if _key not in KEYS:KEYS.append(_key)

_UPDATE_EN={
    "clam_update":"Update ClamAV",
    "clam_update_cancel":"Cancel update",
    "clam_auto":"Auto-update (session)",
    "clam_choose_managed":"Use Paker's separate signature directory? Yes: create/open the local Paker cache (no network yet). No: select your existing trusted database. Cancel: leave unchanged.",
    "clam_update_consent":"Run official FreshClam from the selected ClamAV installation? It will download and test public signatures in a separate per-user Paker directory. The provider receives IP and network metadata, not your files or messages. After success and a recent header check, Paker will select that directory. Your existing external database is not modified. Keep existing antivirus enabled.",
    "clam_auto_consent":"For this session only, check while Paker is open and idle, at most every six hours. Failed or interrupted network attempts suspend retries for 24 hours, including after app restart. Next session requires consent again.",
    "clam_update_off":"Updater idle",
    "clam_update_running":"Downloading/testing signatures…",
    "clam_update_updated":"FreshClam succeeded; Paker cache selected",
    "clam_update_failed":"Update failed; not switched. Retry after 24 h.",
    "clam_update_incomplete":"Update not confirmed; not switched. Retry after 24 h.",
    "clam_update_limited":"Provider restriction; no retry for 24 h.",
    "clam_update_timeout":"Update time limit reached; not switched.",
    "clam_update_output_limit":"Updater diagnostic output limit; not switched.",
    "clam_update_cooldown":"Waiting for the local update cooldown; not switched.",
    "clam_update_cache_invalid":"Invalid or interrupted local cache/state; not modified or switched.",
    "clam_update_current":"FreshClam finished; existing recent cache selected.",
    "clam_update_worker_failed":"Local updater process failed; not switched.",
    "clam_update_connection_failed":"FreshClam connection failed; not switched.",
    "clam_update_validation_failed":"FreshClam database validation failed; not switched.",
    "clam_update_config_failed":"FreshClam rejected configuration; not switched.",
    "clam_update_code":"Exit code: {code}",
    "clam_update_diagnostic":"Local diagnostic: {detail}",
    "clam_update_cancelled":"Cancelled; not switched.",
    "clam_update_unsupported":"Updater available on Windows only.",
}
_UPDATE_PL={
    "clam_update":"Aktualizuj ClamAV",
    "clam_update_cancel":"Anuluj aktualizację",
    "clam_auto":"Autoaktualizacja (sesja)",
    "clam_choose_managed":"Użyć osobnego katalogu sygnatur Paker? Tak: otwórz/utwórz lokalną bazę Paker (bez sieci). Nie: wskaż istniejącą zaufaną bazę. Anuluj: bez zmian.",
    "clam_update_consent":"Uruchomić oficjalny FreshClam z wybranej instalacji ClamAV? Pobierze i przetestuje publiczne sygnatury w osobnym katalogu Paker dla tego użytkownika. Dostawca otrzyma adres IP i metadane połączenia, nie Twoje pliki ani wiadomości. Po sukcesie i kontroli daty nagłówka Paker wybierze ten katalog. Istniejąca zewnętrzna baza nie będzie modyfikowana. Pozostaw obecny antywirus włączony.",
    "clam_auto_consent":"Tylko w tej sesji: gdy Paker jest otwarty i bezczynny, nie częściej niż co sześć godzin. Błąd lub przerwanie próby sieciowej wstrzymuje kolejne próby na 24 godziny, także po restarcie. Następna sesja wymaga nowej zgody.",
    "clam_update_off":"Aktualizator bezczynny",
    "clam_update_running":"Pobieranie/testowanie sygnatur…",
    "clam_update_updated":"FreshClam zakończony poprawnie; wybrano bazę Paker",
    "clam_update_failed":"Błąd; nie przełączono bazy. Ponów po 24 h.",
    "clam_update_incomplete":"Aktualizacji nie potwierdzono; nie przełączono. Ponów po 24 h.",
    "clam_update_limited":"Ograniczenie dostawcy; bez prób przez 24 h.",
    "clam_update_timeout":"Limit czasu aktualizacji; nie przełączono bazy.",
    "clam_update_output_limit":"Limit logu aktualizatora; nie przełączono bazy.",
    "clam_update_cooldown":"Trwa lokalna przerwa między próbami; nie przełączono bazy.",
    "clam_update_cache_invalid":"Nieprawidłowa lub przerwana lokalna baza/stan; nie zmieniono ani nie przełączono.",
    "clam_update_current":"FreshClam zakończony; wybrano istniejącą świeżą bazę.",
    "clam_update_worker_failed":"Błąd lokalnego procesu aktualizacji; nie przełączono.",
    "clam_update_connection_failed":"Błąd połączenia FreshClam; nie przełączono.",
    "clam_update_validation_failed":"Nieudana weryfikacja bazy FreshClam; nie przełączono.",
    "clam_update_config_failed":"FreshClam odrzucił konfigurację; nie przełączono.",
    "clam_update_code":"Kod wyjścia: {code}",
    "clam_update_diagnostic":"Kod diagnostyczny: {detail}",
    "clam_update_cancelled":"Anulowano; nie przełączono bazy.",
    "clam_update_unsupported":"Aktualizator dostępny tylko na Windows.",
}
assert set(_UPDATE_EN)==set(_UPDATE_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(_UPDATE_PL if _lang=="pl" else _UPDATE_EN)
KEYS.extend(_UPDATE_EN)

# Process review is deliberately observational, not a blocking security service.
PROCESS_EN={
    "process_title":"Process review",
    "process_notice":"Experimental Windows process review. While running, observe process names and accessible executable paths approximately every five seconds. No memory, command lines or file contents are read. It does not block or stop apps. Keep your antivirus enabled.",
    "process_start":"Start review",
    "process_stop":"Stop and clear",
    "process_off":"Review off",
    "process_loading":"Collecting first snapshot…",
    "process_stopping":"Stopping…",
    "process_active":"Last snapshot · monitoring active (not on-access protection)",
    "process_consent":"Start local process review for this session? Process names, identifiers and accessible executable paths will appear in this window. Data and up to 50 minimal review events remain in memory, are not uploaded or saved, and are cleared on stop. Some processes may be inaccessible or too short-lived to observe.",
    "process_col_pid":"PID",
    "process_col_name":"Image name",
    "process_col_state":"Review hints",
    "process_col_observation":"Observation",
    "process_no_selection":"Select a process to review its available path and hints.",
    "process_review":"Review suggested",
    "process_limited":"Limited metadata",
    "process_no_signal":"No matching hint",
    "process_observed":"Observed",
    "process_new":"Newly observed",
    "process_path_unavailable":"Executable path unavailable",
    "process_limited_detail":"Metadata is incomplete.",
    "process_caveat":"A hint is not a detection. A lack of hints is not a safety verdict.",
    "process_scam_context":"Additional caution: the recent, explicitly enabled local process review observed a name matching a remote-support tool. This does not establish that remote access is active or related to this message. Do not grant access on an unexpected caller’s request.",
    "process_signal_remote_support":"Name matches a known remote-support tool. Such tools can be legitimate; do not allow remote access requested by an unexpected caller.",
    "process_signal_temporary_location":"Executable path is under a configured temporary directory.",
    "process_signal_downloads_location":"Executable path is under the default Downloads folder.",
    "process_signal_system_name_location":"System-like executable name outside the expected Windows directories; verify independently.",
    "process_counts":"Observed: {observed} · Review hints: {flagged} · Limited metadata: {limited}",
    "process_truncated":"Snapshot entry limit reached",
    "process_budget":"Metadata query time budget reached",
    "process_error_snapshot":"Could not read the process snapshot. Review stopped; coverage unavailable.",
    "process_error_unsupported":"Process review is available only on Windows.",
}
PROCESS_PL={
    "process_title":"Monitoring procesów",
    "process_notice":"Eksperymentalna kontrola procesów Windows. Podczas pracy co około pięć sekund odczytuje nazwy procesów i dostępne ścieżki programów. Nie odczytuje pamięci, poleceń ani zawartości plików. Nie blokuje i nie zatrzymuje aplikacji. Pozostaw antywirusa włączonego.",
    "process_start":"Rozpocznij monitoring",
    "process_stop":"Zatrzymaj i wyczyść",
    "process_off":"Monitoring wyłączony",
    "process_loading":"Pobieranie pierwszej listy…",
    "process_stopping":"Zatrzymywanie…",
    "process_active":"Ostatnia obserwacja · monitoring aktywny (bez blokowania dostępu)",
    "process_consent":"Włączyć lokalny monitoring procesów na tę sesję? Nazwy, identyfikatory i dostępne ścieżki będą widoczne w tym oknie. Dane i maksymalnie 50 skróconych wskazań pozostają w pamięci, nie są wysyłane ani zapisywane, po zatrzymaniu zostaną wyczyszczone. Niektóre procesy mogą być niedostępne lub działać zbyt krótko.",
    "process_col_pid":"PID",
    "process_col_name":"Nazwa programu",
    "process_col_state":"Sygnały do sprawdzenia",
    "process_col_observation":"Obserwacja",
    "process_no_selection":"Wybierz proces, aby zobaczyć dostępną ścieżkę i przyczyny wskazania.",
    "process_review":"Warto sprawdzić",
    "process_limited":"Ograniczone dane",
    "process_no_signal":"Brak dopasowania",
    "process_observed":"Zaobserwowany",
    "process_new":"Nowo zaobserwowany",
    "process_path_unavailable":"Ścieżka programu niedostępna",
    "process_limited_detail":"Dane niepełne.",
    "process_caveat":"Sygnał nie oznacza wykrycia zagrożenia. Brak sygnału nie oznacza bezpieczeństwa.",
    "process_scam_context":"Dodatkowa ostrożność: w niedawnej obserwacji włączonego przez Ciebie lokalnego monitoru znaleziono nazwę narzędzia zdalnej pomocy. Nie oznacza to aktywnego zdalnego dostępu ani związku z tą wiadomością. Nie udzielaj dostępu na prośbę nieoczekiwanego rozmówcy.",
    "process_signal_remote_support":"Nazwa pasuje do znanego narzędzia zdalnej pomocy. Może być używane zgodnie z przeznaczeniem; nie udzielaj zdalnego dostępu na prośbę nieoczekiwanego rozmówcy.",
    "process_signal_temporary_location":"Ścieżka programu znajduje się w katalogu plików tymczasowych.",
    "process_signal_downloads_location":"Ścieżka programu znajduje się w domyślnym katalogu pobranych plików.",
    "process_signal_system_name_location":"Nazwa przypomina proces systemowy, ale ścieżka jest poza spodziewanymi katalogami Windows; zweryfikuj niezależnie.",
    "process_counts":"Zaobserwowane: {observed} · Do sprawdzenia: {flagged} · Dane niepełne: {limited}",
    "process_truncated":"Osiągnięto limit wpisów listy",
    "process_budget":"Osiągnięto limit czasu odczytu metadanych",
    "process_error_snapshot":"Nie udało się odczytać listy procesów. Monitoring wstrzymany; brak pokrycia.",
    "process_error_unsupported":"Monitoring procesów dostępny tylko na Windows.",
}
assert set(PROCESS_EN)==set(PROCESS_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(PROCESS_PL if _lang=="pl" else PROCESS_EN)
KEYS.extend(PROCESS_EN)

_PROCESS_NEXT_EN={
    "process_scan_image":"Scan selected file",
    "process_scan_consent":"Scan only the indicated on-disk executable with the selected local engines? This replaces the previous scan results. Paker rechecks the process identity and path before and after the file read; this is not a scan of loaded memory.",
    "process_scan_busy":"Scan unavailable: another operation is running, or this observation is no longer current.",
    "process_search":"Name or PID",
    "process_filter_all":"All observations",
    "process_filter_review":"Review hints only",
    "process_filter_new":"New observations",
    "process_filter_limited":"Limited metadata",
    "process_current_tab":"Current snapshot",
    "process_history_tab":"Recent review hints (session)",
    "process_col_age":"Age",
    "process_col_signals":"Review hints",
    "process_age":"{seconds} s ago",
    "process_visible_count":"Visible: {count}",
    "process_stale":"Snapshot no longer current — wait for a new observation.",
    "process_signal_document_like_executable":"Executable name contains a document/image/archive extension before .exe. Review the actual file type.",
    "process_signal_startup_location":"Executable path is under a default Windows Startup folder. This is a location hint, not proof of persistence.",
    "process_event_remote_support":"Remote support name",
    "process_event_temporary_location":"Temporary directory",
    "process_event_downloads_location":"Downloads",
    "process_event_system_name_location":"System-like name",
    "process_event_document_like_executable":"Document-like .exe",
    "process_event_startup_location":"Startup folder",
}
_PROCESS_NEXT_PL={
    "process_scan_image":"Skanuj wybrany plik",
    "process_scan_consent":"Przeskanować wyłącznie wskazany plik na dysku wybranymi lokalnymi silnikami? Zastąpi to poprzednie wyniki skanowania. Paker sprawdza tożsamość procesu i ścieżkę przed odczytem i po nim. Nie jest to skanowanie pamięci procesu.",
    "process_scan_busy":"Skan niedostępny: trwa inna operacja albo obserwacja nie jest aktualna.",
    "process_search":"Nazwa lub PID",
    "process_filter_all":"Wszystkie obserwacje",
    "process_filter_review":"Tylko do sprawdzenia",
    "process_filter_new":"Nowe obserwacje",
    "process_filter_limited":"Dane niepełne",
    "process_current_tab":"Aktualna lista",
    "process_history_tab":"Ostatnie wskazania (sesja)",
    "process_col_age":"Wiek",
    "process_col_signals":"Sygnały",
    "process_age":"{seconds} s temu",
    "process_visible_count":"Widoczne: {count}",
    "process_stale":"Lista nieaktualna — poczekaj na kolejną obserwację.",
    "process_signal_document_like_executable":"Nazwa pliku wykonywalnego zawiera rozszerzenie dokumentu, obrazu lub archiwum przed .exe. Sprawdź rzeczywisty typ pliku.",
    "process_signal_startup_location":"Ścieżka programu jest w domyślnym folderze Autostart Windows. To wskazówka dotycząca lokalizacji, nie dowód trwałego uruchamiania.",
    "process_event_remote_support":"Zdalna pomoc",
    "process_event_temporary_location":"Katalog tymczasowy",
    "process_event_downloads_location":"Pobrane pliki",
    "process_event_system_name_location":"Nazwa systemowa",
    "process_event_document_like_executable":"Dokument podobny do .exe",
    "process_event_startup_location":"Folder Autostart",
}
assert set(_PROCESS_NEXT_EN)==set(_PROCESS_NEXT_PL)
PROCESS_EN.update(_PROCESS_NEXT_EN)
PROCESS_PL.update(_PROCESS_NEXT_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(_PROCESS_NEXT_PL if _lang=="pl" else _PROCESS_NEXT_EN)
    _strings["evidence_process_identity_changed"]=("Proces lub wskazana ścieżka nieaktualne; wynik niepełny." if _lang=="pl" else "Process identity or indicated path no longer current; incomplete result.")
KEYS.extend(_PROCESS_NEXT_EN)
KEYS.append("evidence_process_identity_changed")

# Product and navigation names follow the 14-language Paker family contract.
from shared.brand import BRAND as _BRAND, KEYS as _BRAND_KEYS
for _locale,_labels in _BRAND.items():
    STRINGS[_locale].update(_labels)
KEYS.extend(k for k in _BRAND_KEYS if k not in KEYS)

# New dashboard presentation. Preserve PL/EN and use the existing EN fallback
# for specialized new copy in the remaining twelve languages.
_DASHBOARD_EN={
    "dash_title":"On-demand scan",
    "dash_caption":"Choose files or a folder to analyze locally.",
    "dash_results":"Results",
    "dash_detected":"Detections",
    "dash_review":"To review",
    "dash_limited":"Incomplete / skipped",
    "dash_empty":"No scan results yet. Choose files or a folder above.",
    "dash_engines":"Detection engines",
    "dash_engines_caption":"Connect a local engine or load verified indicators.",
    "dash_hashes":"File hashes and YARA",
    "dash_feed":"Signed indicators",
    "dash_local_url":"Public warning list",
    "dash_tools":"Protection tools",
    "dash_tools_caption":"Review suspicious messages, passwords, files and processes.",
    "dash_passwords":"Passwords",
    "dash_monitor":"File and process review",
    "dash_isolation":"Isolated copies",
    "dash_settings_caption":"Choose your language and appearance.",
}
_DASHBOARD_PL={
    "dash_title":"Skanowanie na żądanie",
    "dash_caption":"Wybierz pliki lub folder do lokalnej analizy.",
    "dash_results":"Wyniki",
    "dash_detected":"Wykrycia",
    "dash_review":"Do sprawdzenia",
    "dash_limited":"Niepełne / pominięte",
    "dash_empty":"Brak wyników skanowania. Wybierz pliki lub folder powyżej.",
    "dash_engines":"Silniki wykrywania",
    "dash_engines_caption":"Podłącz lokalny silnik lub wczytaj zweryfikowane wskaźniki.",
    "dash_hashes":"Skróty plików i YARA",
    "dash_feed":"Podpisane wskaźniki",
    "dash_local_url":"Publiczna lista ostrzeżeń",
    "dash_tools":"Narzędzia ochrony",
    "dash_tools_caption":"Sprawdzaj podejrzane wiadomości, hasła, pliki i procesy.",
    "dash_passwords":"Hasła",
    "dash_monitor":"Kontrola plików i procesów",
    "dash_isolation":"Izolowane kopie",
    "dash_settings_caption":"Wybierz język oraz wygląd programu.",
}
assert set(_DASHBOARD_EN)==set(_DASHBOARD_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(_DASHBOARD_PL if _lang=="pl" else _DASHBOARD_EN)
KEYS.extend(_DASHBOARD_EN)

_CONNECT_EN={
    "clam_connect_warning":"Choose only an officially installed ClamAV. The engine and optional FreshClam run with your permissions.",
    "clam_select_scanner":"Select trusted clamscan",
    "clam_select_database":"Select ClamAV signature database directory",
    "clam_connect_error":"Cannot connect engine:",
}
_CONNECT_PL={
    "clam_connect_warning":"Wybierz wyłącznie oficjalnie zainstalowany ClamAV. Silnik i opcjonalny FreshClam działają z Twoimi uprawnieniami.",
    "clam_select_scanner":"Wybierz zaufany clamscan",
    "clam_select_database":"Wybierz katalog bazy sygnatur ClamAV",
    "clam_connect_error":"Nie można podłączyć silnika:",
}
assert set(_CONNECT_EN)==set(_CONNECT_PL)
for _lang,_strings in STRINGS.items():
    _strings.update(_CONNECT_PL if _lang=="pl" else _CONNECT_EN)
KEYS.extend(_CONNECT_EN)

from .i18n_family import apply as _apply_family
_apply_family(STRINGS)
