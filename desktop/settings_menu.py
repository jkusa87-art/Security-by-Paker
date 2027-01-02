"""The small settings menu every Paker program opens from its gear button."""
import tkinter as tk
from tkinter import ttk
import webbrowser

from shared.brand import SITE, resolve_language
from .appearance import FONT, RoundedCard, palette
from .i18n import LANGUAGES

THEMES = ("system", "light", "dark")
# look, automatic, light, dark, system (short), program settings, website
TEXT = {
    "en": "Appearance|Automatic|Light|Dark|System|Program settings|Program website",
    "pl": "Wygląd|Automatyczny|Jasny|Ciemny|Systemu|Ustawienia programu|Strona programu",
    "de": "Design|Automatisch|Hell|Dunkel|System|Programmeinstellungen|Programm-Website",
    "fr": "Apparence|Automatique|Clair|Sombre|Système|Paramètres du programme|Site du programme",
    "es": "Apariencia|Automática|Clara|Oscura|Del sistema|Ajustes del programa|Sitio del programa",
    "it": "Aspetto|Automatico|Chiaro|Scuro|Di sistema|Impostazioni del programma|Sito del programma",
    "pt": "Aspeto|Automático|Claro|Escuro|Do sistema|Definições do programa|Site do programa",
    "nl": "Weergave|Automatisch|Licht|Donker|Systeem|Programma-instellingen|Website van het programma",
    "cs": "Vzhled|Automatický|Světlý|Tmavý|Systému|Nastavení programu|Web programu",
    "sk": "Vzhľad|Automatický|Svetlý|Tmavý|Systému|Nastavenia programu|Web programu",
    "uk": "Вигляд|Автоматичний|Світлий|Темний|Системи|Налаштування програми|Сайт програми",
    "ru": "Оформление|Автоматическое|Светлое|Тёмное|Системы|Настройки программы|Сайт программы",
    "tr": "Görünüm|Otomatik|Açık|Koyu|Sistem|Program ayarları|Program web sitesi",
    "zh": "外观|自动|浅色|深色|跟随系统|程序设置|程序网站",
}


class SettingsMenu:
    """Look (one button), language (a list that opens on click), settings, website."""

    def __init__(self, app, gear):
        self.app, self.gear = app, gear
        self.card = None
        self.languages_open = False
        root = app.root
        root.bind("<Button-1>", self._clicked, add="+")
        root.bind("<Escape>", lambda _event: self.close(focus=True), add="+")

    def toggle(self):
        self.close() if self.card else self.open()

    def open(self):
        if self.card or self.app.closing:
            return
        self.languages_open = False
        self._draw()
        self.rows[0].focus_set()

    def close(self, focus=False):
        if not self.card:
            return
        self.card.destroy()
        self.card = None
        if focus:
            self.gear.focus_set()

    def refresh(self):
        """Redraw in the current language and colours, keeping the focused row."""
        if not self.card:
            return
        focused = self.app.root.focus_get()
        index = self.rows.index(focused) if focused in self.rows else None
        self.card.destroy()
        self._draw()
        if index is not None:
            self.rows[index].focus_set()

    def _clicked(self, event):
        if self.card and not str(event.widget).startswith((str(self.card), str(self.gear))):
            self.close()

    def _draw(self):
        app = self.app
        self.p = palette(app.dark())
        text = TEXT[resolve_language(app.lang, app.system_language())].split("|")
        self.rows = []
        self.card = RoundedCard(app.root, padding=(6, 6))
        self._row("theme", text[0], text[1 + THEMES.index(app.theme)], self._next_theme)
        arrow = "▴" if self.languages_open else "▾"
        now = text[4] if app.lang == "auto" else LANGUAGES[app.lang]
        self._line()
        self._row("language", app.tr("language_label"), f"{now}  {arrow}", self._toggle_languages)
        if self.languages_open:
            self._languages()
        self._line()
        self._row("settings", text[5], "", lambda: self._leave(lambda: app.tabs.select(app.settings_tab)))
        self._line()
        self._row("site", text[6], "", lambda: self._leave(lambda: webbrowser.open(SITE)))
        self.card.place(in_=self.gear, relx=1, rely=1, y=6, anchor="ne", width=340)
        self.card.lift()

    def _line(self):
        tk.Frame(self.card, height=1, bd=0, bg=self.p.line).pack(fill="x", padx=8)

    def _item(self, parent, labels, command, chosen=False):
        """A row that works with the mouse, Tab, arrows, Enter and Space."""
        p = self.p
        normal = p.warm if chosen else p.card
        item = tk.Frame(parent, bg=normal, takefocus=1, cursor="hand2", highlightthickness=1,
                        highlightbackground=normal, highlightcolor=p.brand)

        def paint(color):
            for widget in (item, *item.winfo_children()):
                widget.configure(bg=color)

        def run(_event=None):
            command()
            return "break"
        for side, options in labels:
            tk.Label(item, bg=normal, bd=0, **options).pack(side=side, padx=(8, 4), pady=7)
        for widget in (item, *item.winfo_children()):
            widget.bind("<ButtonRelease-1>", run)
        item.bind("<Enter>", lambda _event: paint(p.warm))
        item.bind("<Leave>", lambda _event: paint(normal))
        item.bind("<Return>", run)
        item.bind("<space>", run)
        item.bind("<Down>", lambda _event: self._step(item, 1))
        item.bind("<Up>", lambda _event: self._step(item, -1))
        self.rows.append(item)
        return item

    def _step(self, item, by):
        self.rows[(self.rows.index(item) + by) % len(self.rows)].focus_set()
        return "break"

    def _row(self, icon, name, value, command):
        p = self.p
        labels = [("left", dict(image=self.app.art.nav(icon, False))),
                  ("left", dict(text=name, fg=p.ink, font=(FONT, 10)))]
        if value:
            labels.append(("right", dict(text=value, fg=p.notice, font=(FONT, 10, "bold"))))
        self._item(self.card, labels, command).pack(fill="x", pady=1)

    def _languages(self):
        p, app = self.p, self.app
        grid = ttk.Frame(self.card, style="Surface.TFrame", padding=(4, 0, 4, 6))
        grid.pack(fill="x")
        grid.columnconfigure((0, 1), weight=1, uniform="languages")
        for index, (code, name) in enumerate((("auto", app.tr("system_language")), *LANGUAGES.items())):
            chosen = code == app.lang
            label = dict(text=name, fg=p.notice if chosen else p.ink, font=(FONT, 10, "bold" if chosen else "normal"))
            item = self._item(grid, [("left", label)], lambda c=code: self._pick(c), chosen)
            if index:
                item.grid(row=(index + 1) // 2, column=(index + 1) % 2, sticky="ew", padx=1, pady=1)
            else:
                item.grid(row=0, column=0, columnspan=2, sticky="ew", padx=1, pady=1)

    def _next_theme(self):
        # Theme changes redraw this menu through App.apply_theme().
        self.app.change_theme(THEMES[(THEMES.index(self.app.theme) + 1) % 3])

    def _toggle_languages(self):
        self.languages_open = not self.languages_open
        self.refresh()

    def _pick(self, code):
        self.close(focus=True)
        self.app.change_language(code)

    def _leave(self, action):
        self.close()
        action()
