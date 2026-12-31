"""Family display labels. Technical package IDs remain unchanged."""
from urllib.parse import urlencode

APP_ID="security"
SITE="https://pakersoft.com/ai-security/"
CATALOG="https://pakersoft.com/"
FEEDBACK="https://pakersoft.com/feedback/index.html"
# Product names deliberately describe the current scanner/anti-scam tools,
# without claiming that the experimental release replaces an antivirus.
KEYS=("app_name","tab_scan","tab_engines","tab_protection","theme_label","language_label","system_language",
      "family_apps","feedback","close_settings","settings_site")
LABELS={
"en":("AI Security by Paker","Scan","Engines and databases","Protection tools","Theme","Language","System language","Paker apps","Feedback","Close","Product website"),
"pl":("Ochrona AI by Paker","Skanowanie","Silniki i bazy","Narzędzia ochrony","Motyw","Język","Język systemu","Aplikacje Paker","Prześlij uwagi","Zamknij","Strona programu"),
"de":("KI-Sicherheit by Paker","Scan","Module und Datenbanken","Schutzwerkzeuge","Design","Sprache","Systemsprache","Paker-Apps","Feedback","Schließen","Produktwebsite"),
"fr":("Sécurité IA by Paker","Analyse","Moteurs et bases","Outils de protection","Thème","Langue","Langue du système","Applications Paker","Commentaires","Fermer","Site du produit"),
"es":("Seguridad IA by Paker","Análisis","Motores y bases","Herramientas de protección","Tema","Idioma","Idioma del sistema","Aplicaciones Paker","Comentarios","Cerrar","Sitio del producto"),
"it":("Sicurezza IA by Paker","Scansione","Motori e database","Strumenti di protezione","Tema","Lingua","Lingua di sistema","App Paker","Commenti","Chiudi","Sito del prodotto"),
"pt":("Segurança IA by Paker","Verificação","Motores e bases","Ferramentas de proteção","Tema","Idioma","Idioma do sistema","Apps Paker","Comentários","Fechar","Site do produto"),
"nl":("AI-beveiliging by Paker","Scan","Engines en databases","Beschermingshulpmiddelen","Thema","Taal","Systeemtaal","Paker-apps","Feedback","Sluiten","Productwebsite"),
"cs":("Zabezpečení AI by Paker","Kontrola","Moduly a databáze","Nástroje ochrany","Motiv","Jazyk","Jazyk systému","Aplikace Paker","Zpětná vazba","Zavřít","Web produktu"),
"sk":("Ochrana AI by Paker","Kontrola","Moduly a databázy","Ochranné nástroje","Motív","Jazyk","Jazyk systému","Aplikácie Paker","Spätná väzba","Zavrieť","Web produktu"),
"uk":("Захист ШІ by Paker","Сканування","Модулі й бази","Інструменти захисту","Тема","Мова","Мова системи","Програми Paker","Відгук","Закрити","Сайт програми"),
"ru":("Защита ИИ by Paker","Сканирование","Модули и базы","Средства защиты","Тема","Язык","Язык системы","Приложения Paker","Отзыв","Закрыть","Сайт программы"),
"tr":("YZ Güvenliği by Paker","Tarama","Motorlar ve veritabanları","Koruma araçları","Tema","Dil","Sistem dili","Paker uygulamaları","Geri bildirim","Kapat","Ürün sitesi"),
"zh":("AI 安全防护 by Paker","扫描","引擎和数据库","防护工具","主题","语言","系统语言","Paker 应用","反馈","关闭","产品网站"),
}
BRAND={k:dict(zip(KEYS,v)) for k,v in LABELS.items()}
_RESET={'en': 'Changing presentation will clear the current session’s scan results and imported hash list. Continue?', 'pl': 'Zmiana wyglądu lub języka wyczyści bieżące wyniki i wczytaną listę skrótów. Kontynuować?', 'de': 'Die Änderung löscht aktuelle Scanergebnisse und die importierte Hashliste. Fortfahren?', 'fr': 'Ce changement effacera les résultats et la liste d’empreintes importée. Continuer ?', 'es': 'El cambio borrará los resultados y la lista de hashes importada. ¿Continuar?', 'it': 'La modifica cancellerà i risultati e la lista di hash importata. Continuare?', 'pt': 'A alteração apagará os resultados e a lista de hashes importada. Continuar?', 'nl': 'De wijziging wist de scanresultaten en geïmporteerde hashlijst. Doorgaan?', 'cs': 'Změna vymaže výsledky a importovaný seznam hashů. Pokračovat?', 'sk': 'Zmena vymaže výsledky a importovaný zoznam hashov. Pokračovať?', 'uk': 'Зміна очистить результати сеансу та імпортований список хешів. Продовжити?', 'ru': 'Изменение очистит результаты и импортированный список хешей. Продолжить?', 'tr': 'Değişiklik tarama sonuçlarını ve içe aktarılan özet listesini temizler. Devam edilsin mi?', 'zh': '更改设置会清除当前扫描结果和导入的哈希列表。继续吗？'}
for _code,_value in _RESET.items(): BRAND[_code]['presentation_reset']=_value
KEYS=KEYS+('presentation_reset',)
NAMES={k:v["app_name"] for k,v in BRAND.items()}
# The installed product: the scanner and the optional Parental Control in one setup.
FULL_NAMES={
"en":"AI Security and Parental Control by Paker","pl":"Ochrona AI i Kontrola rodzicielska by Paker",
"de":"KI-Sicherheit und Kindersicherung by Paker","fr":"Sécurité IA et Contrôle parental by Paker",
"es":"Seguridad IA y Control parental by Paker","it":"Sicurezza IA e Controllo parentale by Paker",
"pt":"Segurança IA e Controle parental by Paker","nl":"AI-beveiliging en Ouderlijk toezicht by Paker",
"cs":"Zabezpečení AI a Rodičovská kontrola by Paker","sk":"Ochrana AI a Rodičovská kontrola by Paker",
"uk":"Захист ШІ та Батьківський контроль by Paker","ru":"Защита ИИ и Родительский контроль by Paker",
"tr":"YZ Güvenliği ve Ebeveyn Denetimi by Paker","zh":"AI 安全防护与家长控制 by Paker"}
def resolve_language(preference,system):
    candidate=system if preference in ("auto","system",None) else preference
    base=(candidate or "en").replace("_","-").split("-",1)[0].lower()
    return base if base in LABELS else "en"

def feedback_url(version,platform,lang):
    # No messages, file paths, diagnostics, identifiers or raw user data.
    import re
    if not isinstance(version,str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,32}",version):
        raise ValueError("invalid version")
    if platform not in ("Windows","Linux","Android","Web"):raise ValueError("invalid platform")
    return FEEDBACK+"#"+urlencode({"app":APP_ID,"version":version,"platform":platform,"lang":"pl" if lang=="pl" else "en"})
