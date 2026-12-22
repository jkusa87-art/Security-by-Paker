"""Pages of the desktop window. Engine work and dialogs stay in app.py."""
from __future__ import annotations

from datetime import datetime
import os
from pathlib import Path
import subprocess
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import webbrowser

from shared.brand import CATALOG, SITE, resolve_language
from shared.cert_feed import inspect_message_with_cert, inspect_with_cert
from shared.quarantine import QuarantineError, eligible as can_quarantine
from shared.scanner import VERSION
from shared import windows_integration as windows
from .appearance import (RoundedCard, ScrollPage, SidebarPages, blend, fill_wrap, palette)
from .banner import BannerBar
from .i18n import LANGUAGES
from .safe_text import safe_text
from .verdicts import check_text, engine_used, explanation, unverified_reason, group, overview

FONT = "Segoe UI"
CARD_LIMIT = 15
ASSETS = Path(__file__).resolve().parents[1] / "shared/assets"


def when_text(stamp):
    moment = datetime.fromtimestamp(stamp)
    return moment.strftime("%H:%M" if moment.date() == datetime.now().date() else "%d.%m.%Y %H:%M")


class Pages:
    """Mixin for App: builds widgets once, then refreshes text, colours and state."""

    # ---- small building blocks -------------------------------------------------
    def label(self, parent, key=None, style="Card.TLabel", wrap=False, **options):
        widget = ttk.Label(parent, style=style, justify="left", **options)
        if key:
            widget.configure(text=self.tr(key))
            self.copy_labels.setdefault(key, []).append(widget)
        return fill_wrap(widget) if wrap else widget

    def text_button(self, parent, key, command, style="TButton"):
        """A button whose text follows the language; the same key may repeat."""
        widget = ttk.Button(parent, command=command, style=style, text=self.tr(key))
        self.copy_labels.setdefault(key, []).append(widget)
        return widget

    def button(self, parent, key, command, style="TButton"):
        """A button that update_status() enables and disables by key."""
        widget = ttk.Button(parent, command=command, style=style)
        self.widgets[key] = widget
        return widget

    def page(self, icon=None, parent=None):
        page = ScrollPage(self.tabs)
        self.scroll_pages.append(page)
        self.tabs.add(page, icon, parent)
        page.body.configure(padding=(28, 8, 28, 24))
        return page

    def panel(self, parent, tone="line", padding=(22, 18), pady=(0, 14)):
        card = RoundedCard(parent, tone, padding=padding)
        card.pack(fill="x", pady=pady)
        return card

    def row(self, parent, **options):
        frame = ttk.Frame(parent, style="Surface.TFrame", **options)
        frame.pack(fill="x")
        return frame

    def rule(self, parent, pady=0):
        line = tk.Frame(parent, height=1, bd=0, bg=palette(self.dark()).line)
        line.pack(fill="x", pady=pady)
        self.lines.append(line)
        return line

    def switch(self, parent, key, variable, command, note=None):
        box = self.row(parent, padding=(0, 6))
        widget = ttk.Checkbutton(box, variable=variable, command=command, style="Card.TCheckbutton",
                                 image=self.art.toggle_spec(), compound="left", text=self.tr(key))
        widget.pack(anchor="w")
        self.copy_labels.setdefault(key, []).append(widget)
        if note:
            self.label(box, note, "CardMuted.TLabel", wrap=True).pack(fill="x", padx=(48, 0))
        return widget

    def bar_image(self, name):
        if name not in self.bar_images:
            self.bar_images[name] = tk.PhotoImage(master=self.root, file=str(ASSETS / "bar" / (name + ".png")))
        return self.bar_images[name]

    # ---- construction ----------------------------------------------------------
    def build(self):
        self.scroll_pages = []
        self.plain_texts = []
        self.lines = []
        self.bar_images = {}
        self.banner = BannerBar(self.root, self.banner_feed)
        self.banner.pack(side="bottom", fill="x")
        outer = ttk.Frame(self.root)
        outer.pack(fill="both", expand=True)
        sidebar = ttk.Frame(outer, style="Sidebar.TFrame", width=212, padding=(12, 18, 12, 14))
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        self.edge = tk.Frame(outer, width=1)
        self.edge.pack(side="left", fill="y")
        identity = ttk.Frame(sidebar, style="Surface.TFrame")
        identity.pack(fill="x", padx=6, pady=(0, 18))
        self._brand_image = tk.PhotoImage(file=str(Path(__file__).resolve().parents[1] / "shared/assets/security-48.png"))
        self.root.iconphoto(True, self._brand_image)
        ttk.Label(identity, image=self._brand_image, style="Card.TLabel").pack(side="left", padx=(0, 8))
        names = ttk.Frame(identity, style="Surface.TFrame")
        names.pack(side="left", fill="x", expand=True)
        self.brand_title = fill_wrap(ttk.Label(names, style="Brand.TLabel"), minimum=60)
        self.brand_title.pack(anchor="w", fill="x")
        ttk.Label(names, text="by Paker", style="SideMuted.TLabel").pack(anchor="w")
        navigation = ttk.Frame(sidebar, style="Surface.TFrame")
        footer = self.sidebar_footer = ttk.Frame(sidebar, style="Surface.TFrame")
        footer.pack(side="bottom", fill="x")
        navigation.pack(fill="x")
        self.warning = self.label(footer, "b_note", "SideMuted.TLabel", wrap=True)
        self.warning.pack(fill="x", padx=6, pady=(0, 8))
        ttk.Button(footer, text="pakersoft.com", style="Link.TButton",
                   command=lambda: webbrowser.open(CATALOG)).pack(fill="x", pady=(6, 0))

        main = ttk.Frame(outer)
        main.pack(side="left", fill="both", expand=True)
        # The family bar: round 36 px buttons, 8 px from the top and 12 px from
        # the right edge. From the right: settings, theme, language.
        bar = ttk.Frame(main, height=48)
        bar.pack(fill="x")
        bar.pack_propagate(False)
        self.toolbar_settings = ttk.Button(bar, style="Round.TButton", command=lambda: self.tabs.select(self.settings_tab))
        self.toolbar_theme = ttk.Button(bar, style="Round.TButton", command=self.cycle_theme)
        self.toolbar_lang = ttk.Button(bar, style="Round.TButton", command=self.language_popup)
        for index, widget in enumerate((self.toolbar_settings, self.toolbar_theme, self.toolbar_lang)):
            widget.pack(side="right", anchor="n", padx=(0, 6 if index else 12), pady=(8, 0))
        self.tabs = SidebarPages(main, navigation, self.art)
        self.tabs.pack(fill="both", expand=True)
        self.start_tab = self.page("start")
        self.scan_tab = self.page("scan")
        self.scam_tab = self.page("scam")
        self.quarantine_tab = self.page("quarantine")
        self.history_tab = self.page("history")
        self.tools_tab = self.page("tools")
        self.settings_tab = self.page("settings")
        self.engines_tab = self.page(parent=self.settings_tab)
        self.startup_tab = self.page(parent=self.tools_tab)
        self.nav_keys = ((self.start_tab, "n_start"), (self.scan_tab, "tab_scan"), (self.scam_tab, "n_scam"),
                         (self.quarantine_tab, "n_quar"), (self.history_tab, "n_hist"), (self.tools_tab, "n_tools"),
                         (self.settings_tab, "settings"))
        self.build_start(self.start_tab.body)
        self.build_scan(self.scan_tab.body)
        self.build_scam(self.scam_tab.body)
        self.build_quarantine(self.quarantine_tab.body)
        self.build_history(self.history_tab.body)
        self.build_tools(self.tools_tab.body)
        self.build_settings(self.settings_tab.body)
        self.build_engines(self.engines_tab.body)
        self.build_startup(self.startup_tab.body)
        self.tabs.bind("<<PageChanged>>", self.page_changed)
        for page in self.scroll_pages:
            page.bind_wheel()

    def heading(self, parent, key, note=None, back=None):
        box = ttk.Frame(parent)
        box.pack(fill="x", pady=(0, 16))
        if back is not None:
            self.text_button(box, "g_back", lambda: self.tabs.select(back)).pack(side="right", anchor="n")
        self.label(box, key, "Title.TLabel").pack(anchor="w")
        if note:
            self.label(box, note, "Sub.TLabel", wrap=True).pack(anchor="w", fill="x", pady=(2, 0))

    def hero(self, parent):
        card = self.panel(parent, padding=(24, 22))
        image = ttk.Label(card, style="Card.TLabel")
        image.pack(side="left", padx=(0, 20))
        action = ttk.Frame(card, style="Surface.TFrame")
        action.pack(side="right", padx=(16, 0))
        text = ttk.Frame(card, style="Surface.TFrame")
        text.pack(side="left", fill="x", expand=True)
        title = fill_wrap(ttk.Label(text, style="Hero.TLabel", justify="left"))
        title.pack(fill="x")
        note = fill_wrap(ttk.Label(text, style="CardMuted.TLabel", justify="left"))
        note.pack(fill="x", pady=(4, 0))
        return image, title, note, action

    def tiles(self, parent, entries):
        grid = ttk.Frame(parent)
        grid.pack(fill="x", pady=(0, 14))
        for i, (key, command) in enumerate(entries):
            grid.columnconfigure(i, weight=1, uniform="tiles")
            if key in ("files", "folder"):
                if key in self.widgets:
                    self.twins.append((self.widgets[key], key))
                widget = self.button(grid, key, command)
            else:
                widget = self.text_button(grid, key, command)
            widget.configure(style="Big.TButton")
            widget.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0 if i == len(entries) - 1 else 6))
            self.scan_buttons.append(widget)

    def build_start(self, body):
        self.scan_buttons = []
        self.hero_image, self.hero_title, self.hero_note, action = self.hero(body)
        self.hero_button = ttk.Button(action, style="Big.Accent.TButton", command=self.hero_action)
        self.hero_button.pack(fill="x")
        self.hero_second = self.text_button(action, "s_quick", self.quick_scan, "Link.TButton")
        self.tiles(body, (("files", self.files), ("folder", self.folder), ("s_usb", self.usb_scan)))
        ask = self.panel(body)
        self.label(ask, "s_msg", "CardTitle.TLabel").pack(anchor="w", pady=(0, 10))
        line = self.row(ask)
        self.quick_text = tk.StringVar()
        self.text_button(line, "s_check", self.check_quick_text, "Dark.TButton").pack(side="right", padx=(10, 0))
        entry = ttk.Entry(line, textvariable=self.quick_text, font=(FONT, 11))
        entry.pack(side="left", fill="x", expand=True, ipady=6)
        entry.bind("<Return>", lambda _e: self.check_quick_text())
        self.label(ask, "s_local", "CardMuted.TLabel").pack(anchor="w", pady=(8, 0))
        status = self.panel(body, padding=(22, 16, 22, 8))
        self.label(status, "s_status", "CardTitle.TLabel").pack(anchor="w", pady=(0, 8))
        rows = self.row(status)
        rows.columnconfigure(0, weight=1)
        self.status_rows = {}
        for key, command in (("s_av", None), ("s_def", self.enable_defender), ("s_db", self.database_action),
                             ("s_cert", self.toggle_cert)):
            box = ttk.Frame(rows, style="Surface.TFrame")
            self.rule(box)
            line = ttk.Frame(box, style="Surface.TFrame", padding=(0, 1))
            line.pack(fill="x")
            self.label(line, key, "CardStrong.TLabel").pack(side="left", pady=11)
            value = ttk.Label(line, style="CardMuted.TLabel")
            value.pack(side="right")
            extra = ttk.Button(line, style="Link.TButton", command=command) if command else None
            self.status_rows[key] = (box, value, extra)

    def build_scan(self, body):
        self.scan_image, self.scan_title, self.scan_note, action = self.hero(body)
        self.again = self.text_button(action, "r_again", self.scan_again, "Big.Accent.TButton")
        self.button(action, "cancel", self.cancel, "Big.TButton")
        self.scan_card = self.scan_title.master.master
        self.progress = ttk.Progressbar(body, mode="determinate", value=0)
        self.tiles(body, (("files", self.files), ("folder", self.folder), ("s_usb", self.usb_scan)))
        self.findings = ttk.Frame(body)
        self.findings.pack(fill="x")
        self.groups = self.panel(body, padding=(22, 6))
        rows = self.row(self.groups)
        rows.columnconfigure(0, weight=1)
        self.group_rows = {}
        for key in ("ok", "unchecked"):
            outer = ttk.Frame(rows, style="Surface.TFrame")
            box = self.row(outer, padding=(0, 10))
            self.rule(outer)
            title = ttk.Label(box, style="CardStrong.TLabel")
            title.pack(anchor="w")
            note = fill_wrap(ttk.Label(box, style="CardMuted.TLabel", justify="left"))
            note.pack(fill="x")
            if key == "ok":
                self.database_button = ttk.Button(box, style="TButton", command=self.database_action)
            self.group_rows[key] = (outer, title, note)
        foot = self.row(self.groups, padding=(0, 10))
        self.details_button = self.text_button(foot, "r_details", self.toggle_details, "Link.TButton")
        self.details_button.pack(side="left")
        self.button(foot, "export", self.export).pack(side="right")
        self.details_box = RoundedCard(body, padding=(14, 12))
        self.status = fill_wrap(ttk.Label(self.details_box, style="CardMuted.TLabel", justify="left"))
        self.status.pack(fill="x", pady=(0, 8))
        table = ttk.Frame(self.details_box, style="Surface.TFrame")
        table.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(table, columns=("state", "path", "size"), show="headings", selectmode="browse", height=8)
        self.tree.column("state", width=170, minwidth=108, stretch=False)
        self.tree.column("path", width=300, minwidth=120)
        self.tree.column("size", width=90, minwidth=76, anchor="e", stretch=False)
        bar = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.show_detail)
        self.details = self.plain_text(self.details_box, height=6)
        self.details.configure(state="disabled")
        self.details.pack(fill="x", pady=(10, 0))
        self.details_open = False

    def plain_text(self, parent, **options):
        widget = tk.Text(parent, wrap="word", relief="flat", padx=12, pady=10, font=(FONT, 10), undo=False,
                         highlightthickness=1, **options)
        self.plain_texts.append(widget)
        return widget

    def build_scam(self, body):
        self.heading(body, "c_title")
        grid = ttk.Frame(body)
        grid.pack(fill="x", pady=(0, 14))
        left = RoundedCard(grid, padding=(20, 18))
        right = self.scam_result = RoundedCard(grid, padding=(20, 18))

        # One calculation from the page width. Labels here do not measure
        # themselves: two equal columns would keep adjusting to each other.
        self.scam_wrap = 300

        def arrange(event):
            width = event.width - 56
            wide = width >= 660
            column = (width - 14) // 2 if wide else width
            grid.columnconfigure(0, weight=1, minsize=column)
            grid.columnconfigure(1, weight=int(wide), minsize=column if wide else 0)
            left.grid(row=0, column=0, sticky="nsew", padx=(0, 7) if wide else 0, pady=0 if wide else (0, 14))
            right.grid(row=0 if wide else 1, column=int(wide), sticky="nsew", padx=(7, 0) if wide else 0)
            self.scam_wrap = max(150, column - 60)
            for card in (left, self.scam_content):
                for child in card.winfo_children():
                    if isinstance(child, ttk.Label):
                        child.configure(wraplength=self.scam_wrap)
        self.scam_tab.canvas.bind("<Configure>", arrange, add="+")
        self.label(left, "c_label", "CardStrong.TLabel", wraplength=self.scam_wrap).pack(fill="x", pady=(0, 8))
        field = ttk.Frame(left, style="Field.TFrame", padding=5)
        field.pack(fill="both", expand=True)
        self.scam_text = self.plain_text(field, height=9, width=20)
        self.scam_text.configure(font=(FONT, 11), highlightthickness=0, pady=6, padx=8)
        self.scam_text.pack(fill="both", expand=True)
        line = self.row(left, padding=(0, 10, 0, 0))
        self.text_button(line, "g_clear", self.clear_scam).pack(side="right", padx=(8, 0))
        self.text_button(line, "s_check", self.check_scam, "Accent.TButton").pack(side="left", fill="x", expand=True)
        self.label(left, "s_local", "CardMuted.TLabel", wraplength=self.scam_wrap).pack(fill="x", pady=(10, 0))
        self.scam_content = ttk.Frame(right, style="Surface.TFrame")
        self.scam_content.pack(fill="both", expand=True)
        self.render_scam()
        call = self.panel(body)
        self.text_button(call, "c_call_btn", lambda: self.open_senior(call=True), "Dark.TButton").pack(side="right", padx=(16, 0))
        self.label(call, "c_call", "CardTitle.TLabel", wrap=True).pack(fill="x")
        self.label(call, "c_call_sub", "CardMuted.TLabel", wrap=True).pack(fill="x", pady=(2, 0))
        guard = self.panel(body, padding=(22, 12))
        self.clip_enabled = tk.BooleanVar(value=self.pref.get("clipboard_guard") is True)
        self.switch(guard, "c_clip", self.clip_enabled, self.store, "c_clip_sub")

    def build_quarantine(self, body):
        self.heading(body, "n_quar", "q_sub")
        self.quarantine_list = ttk.Frame(body)
        self.quarantine_list.pack(fill="x")

    def build_history(self, body):
        self.heading(body, "n_hist")
        self.history_list = ttk.Frame(body)
        self.history_list.pack(fill="x")

    def build_tools(self, body):
        self.heading(body, "n_tools")
        card = self.panel(body, padding=(22, 6))
        entries = (("t_startup", "t_startup_sub", None, lambda: self.tabs.select(self.startup_tab)),
                   ("monitor_title", None, "monitor_title", self.open_monitor),
                   ("process_title", None, "process_title", self.open_process_monitor),
                   ("module_apk", None, None, self.apk_dialog), ("module_password", None, None, self.password_dialog),
                   ("vault_preview", None, None, self.launch_vault), ("family_title", None, None, self.open_senior))
        for i, (title, note, key, command) in enumerate(entries):
            if i:
                self.rule(card)
            line = self.row(card, padding=(0, 11))
            widget = self.button(line, key, command) if key else self.text_button(line, "t_open", command)
            widget.pack(side="right", padx=(16, 0))
            self.label(line, title, "CardStrong.TLabel").pack(anchor="w")
            if note:
                self.label(line, note, "CardMuted.TLabel", wrap=True).pack(fill="x")

    def build_settings(self, body):
        self.heading(body, "settings")
        card = self.panel(body)
        self.label(card, "g_look", "CardTitle.TLabel").pack(anchor="w", pady=(0, 6))
        form = self.row(card)
        form.columnconfigure(1, weight=1)
        self.language_var, self.theme_var = tk.StringVar(), tk.StringVar()
        self.language = ttk.Combobox(form, textvariable=self.language_var, state="readonly", width=24)
        self.theme_select = ttk.Combobox(form, textvariable=self.theme_var, state="readonly", width=24)
        for i, (key, box, command) in enumerate((("language_label", self.language, self.change_language),
                                                 ("theme_label", self.theme_select, self.change_theme))):
            self.label(form, key).grid(row=i, column=0, sticky="w", padx=(0, 24), pady=6)
            box.grid(row=i, column=1, sticky="w", pady=6)
            box.bind("<<ComboboxSelected>>", command)
        guard = self.panel(body)
        self.label(guard, "s_status", "CardTitle.TLabel").pack(anchor="w", pady=(0, 6))
        self.defender_enabled = tk.BooleanVar(value=self.pref.get("defender_scan") is not False)
        self.menu_enabled = tk.BooleanVar(value=windows.context_menu_enabled())
        self.defender_switch = self.switch(guard, "g_def", self.defender_enabled, self.defender_changed)
        self.menu_switch = self.switch(guard, "g_menu", self.menu_enabled, self.menu_changed)
        line = self.row(guard, padding=(0, 8, 0, 0))
        self.button(line, "auto_enable", self.toggle_auto_setup).pack(side="left")
        self.known_row = self.row(guard, padding=(0, 10, 0, 0))
        self.known_label = ttk.Label(self.known_row, style="CardMuted.TLabel")
        self.known_label.pack(side="left")
        self.text_button(self.known_row, "g_clear", self.clear_known, "Link.TButton").pack(side="left", padx=8)
        more = self.panel(body)
        self.text_button(more, "t_open", lambda: self.tabs.select(self.engines_tab)).pack(side="right", padx=(16, 0))
        self.label(more, "g_adv", "CardTitle.TLabel").pack(anchor="w")
        self.label(more, "g_adv_sub", "CardMuted.TLabel").pack(anchor="w")
        links = self.panel(body, padding=(14, 8))
        for i, (key, command) in enumerate((("about", self.about), ("settings_site", lambda: webbrowser.open(SITE)),
                                            ("family_apps", lambda: webbrowser.open(CATALOG)), ("feedback", self.open_feedback))):
            links.columnconfigure(i, weight=1)
            self.text_button(links, key, command, "Link.TButton").grid(row=0, column=i, sticky="ew")

    def build_startup(self, body):
        self.heading(body, "t_startup", "t_startup_sub", back=self.tools_tab)
        self.startup_list = ttk.Frame(body)
        self.startup_list.pack(fill="x")

    def build_engines(self, body):
        self.heading(body, "g_adv", "g_adv_sub", back=self.settings_tab)

        def section(title, key):
            card = self.panel(body)
            if title in LITERAL:
                ttk.Label(card, text=title, style="CardTitle.TLabel").pack(anchor="w")
            else:
                self.label(card, title, "CardTitle.TLabel").pack(anchor="w")
            label = fill_wrap(ttk.Label(card, style="CardMuted.TLabel", justify="left"))
            label.pack(fill="x", pady=(2, 8))
            return card, label

        def buttons(card, *entries):
            flow = ttk.Frame(card, style="Surface.TFrame")
            flow.pack(fill="x", pady=(0, 4))
            made = [self.button(flow, key, command) for key, command in entries]

            def place(_event=None):
                x = y = 0
                height = max(b.winfo_reqheight() for b in made)
                width = max(flow.winfo_width(), 200)
                for b in made:
                    if x and x + b.winfo_reqwidth() > width:
                        x, y = 0, y + height + 6
                    b.place(x=x, y=y)
                    x += b.winfo_reqwidth() + 8
                if int(flow.cget("height") or 0) != y + height:
                    flow.configure(height=y + height)
            flow.bind("<Configure>", place)
            for b in made:
                b.bind("<Configure>", place, add="+")
            return flow
        LITERAL = ("ClamAV",)
        clam, self.engine_label = section("ClamAV", "clam")
        self.clam_label = fill_wrap(ttk.Label(clam, style="CardMuted.TLabel", justify="left"))
        self.clam_connect_row = buttons(clam, ("engine", self.connect_clam), ("clam_disconnect", self.disconnect_clam),
                                        ("clam_recheck", self.recheck_clam))
        buttons(clam, ("clam_update", self.request_clam_update), ("clam_update_cancel", self.cancel_clam_update),
                ("auto_retry", self.retry_auto_setup))
        self.clam_auto_toggle = self.switch(clam, "clam_auto", self.clam_auto, self.toggle_clam_auto)
        self.clam_update_label = fill_wrap(ttk.Label(clam, style="CardMuted.TLabel", justify="left"))
        self.clam_update_label.pack(fill="x")
        rules, self.yara_label = section("dash_hashes", "yara")
        buttons(rules, ("hashes", self.import_hashes), ("yara_load", self.load_yara),
                ("yara_starter_enable", self.enable_starter_yara), ("yara_off", self.unload_yara))
        self.ai_toggle = self.switch(rules, "ai_lab", self.ai_enabled, self.toggle_ai, "ai_warning")
        feed, self.feed_label = section("dash_feed", "feed")
        buttons(feed, ("feed_import", self.load_feed), ("feed_update", self.update_remote_feed), ("feed_cancel", self.cancel_feed_update))
        cert, self.cert_label = section("dash_local_url", "cert")
        self.cert_toggle_var = tk.BooleanVar(value=self.cert.enabled)
        self.widgets["cert_toggle"] = ttk.Checkbutton(cert, variable=self.cert_toggle_var, command=self.toggle_cert,
                                                      style="Card.TCheckbutton", image=self.art.toggle_spec(), compound="left")
        self.widgets["cert_toggle"].pack(anchor="w")
        copies, note = section("dash_isolation", "isolation")
        note.pack_forget()
        buttons(copies, ("isolation_create", self.create_isolation), ("isolation_verify", self.verify_isolation),
                ("isolation_recover", self.recover_isolation))

    # ---- colours ---------------------------------------------------------------
    def apply_theme(self):
        dark = self.dark()
        self._last_dark = dark
        p = palette(dark)
        style = self.style
        self.root.configure(bg=p.bg)
        self.edge.configure(bg=p.line)
        self.art.apply(p)
        font = (FONT, 10)
        style.configure(".", background=p.bg, foreground=p.ink, font=font)
        style.configure("Title.TLabel", font=(FONT, 20, "bold"))
        style.configure("Sub.TLabel", foreground=p.muted)
        style.configure("Notice.TLabel", background=p.warm, foreground=p.notice, padding=(10, 6))
        for name in ("Face", "FaceDanger", "FaceReview"):
            style.configure(name + ".TFrame", background=p.bg)
        for name in ("Surface.TFrame", "Sidebar.TFrame", "Card.TFrame"):
            style.configure(name, background=p.card, borderwidth=0)
        for name, size, weight, color in (("Card", 10, "normal", p.ink), ("CardStrong", 10, "bold", p.ink),
                                          ("CardTitle", 12, "bold", p.ink), ("CardMuted", 10, "normal", p.muted),
                                          ("Hero", 18, "bold", p.ink), ("Brand", 12, "bold", p.ink),
                                          ("SideMuted", 9, "normal", p.muted), ("Danger", 10, "bold", p.danger_text),
                                          ("Review", 10, "bold", p.review_text), ("DangerHero", 15, "bold", p.danger_text),
                                          ("ReviewHero", 15, "bold", p.review_text), ("PlainHero", 15, "bold", p.ink),
                                          ("Good", 10, "bold", "#34d399" if dark else "#047857")):
            style.configure(name + ".TLabel", background=p.card, foreground=color, font=(FONT, size, weight))
        style.configure("Field.TFrame", background=p.card)
        style.configure("TSeparator", background=p.line)
        # Buttons: the face is an image, the colour behind it is the parent's.
        for name, color, pad, size, weight, back in (
                ("TButton", p.ink, (12, 5), 10, "normal", p.card), ("Header.TButton", p.ink, (6, 2), 9, "normal", p.card),
                ("Link.TButton", p.notice, (8, 4), 10, "bold", p.card), ("Accent.TButton", p.on_brand, (14, 6), 10, "bold", p.card),
                ("Dark.TButton", p.card, (16, 6), 10, "bold", p.card), ("Big.TButton", p.ink, (14, 11), 11, "bold", p.bg),
                ("Big.Accent.TButton", p.on_brand, (22, 11), 12, "bold", p.card)):
            style.configure(name, background=back, foreground=color, padding=pad, font=(FONT, size, weight), anchor="center")
            style.map(name, foreground=[("disabled", blend(p.muted, p.card, .25))], background=[])
        style.configure("Link.TButton", width=0)
        style.configure("Round.TButton", background=p.bg, padding=0, width=0)
        style.map("Round.TButton", background=[])
        for name, color, weight in (("Nav.TButton", p.ink, "normal"), ("NavActive.TButton", p.notice, "bold")):
            style.configure(name, background=p.card, foreground=color, padding=(4, 6), font=(FONT, 10, weight), anchor="w")
            style.map(name, foreground=[], background=[])
        style.configure("Card.TCheckbutton", background=p.card, foreground=p.ink, font=font, focuscolor=p.brand, padding=2)
        style.map("Card.TCheckbutton", background=[("active", p.card)], foreground=[("disabled", p.muted)])
        style.configure("Treeview", background=p.card, fieldbackground=p.card, foreground=p.ink, bordercolor=p.line,
                        lightcolor=p.line, darkcolor=p.line, font=font, rowheight=max(27, int(self.root.tk.call("tk", "scaling") * 22)))
        style.configure("Treeview.Heading", background=p.bg, foreground=p.muted, padding=7, relief="flat",
                        bordercolor=p.line, lightcolor=p.bg, darkcolor=p.bg, font=(FONT, 9, "bold"))
        style.map("Treeview.Heading", background=[("active", p.bg)])
        style.map("Treeview", background=[("selected", p.warm)], foreground=[("selected", p.ink)])
        self.tree.tag_configure("detected", foreground=p.danger_text)
        self.tree.tag_configure("review", foreground=p.review_text)
        field = dict(fieldbackground=p.card, foreground=p.ink, bordercolor=p.edge, lightcolor=p.card, darkcolor=p.card)
        style.configure("TCombobox", background=p.card, arrowcolor=p.muted, padding=5, selectbackground=p.card,
                        selectforeground=p.ink, **field)
        style.map("TCombobox", fieldbackground=[("readonly", p.card)], foreground=[("disabled", p.muted), ("readonly", p.ink)],
                  background=[("active", p.card)], bordercolor=[("focus", p.brand)])
        style.configure("TEntry", padding=(6, 3), insertcolor=p.ink, background=p.card, selectbackground=p.warm,
                        selectforeground=p.ink, **field)
        for option, value in (("background", p.card), ("foreground", p.ink), ("selectBackground", p.warm), ("selectForeground", p.ink)):
            self.root.option_add("*TCombobox*Listbox." + option, value)
        style.configure("Horizontal.TProgressbar", background=p.brand, troughcolor=p.line, bordercolor=p.bg,
                        lightcolor=p.brand, darkcolor=p.brand, thickness=6)
        for name in ("Vertical.TScrollbar", "Horizontal.TScrollbar"):
            style.configure(name, background=blend(p.bg, p.edge, .6), troughcolor=p.bg, arrowcolor=p.muted, bordercolor=p.bg,
                            lightcolor=p.bg, darkcolor=p.bg, gripcount=0, relief="flat")
            style.map(name, background=[("active", p.edge)])
        for page in self.scroll_pages:
            page.canvas.configure(bg=p.bg)
        self.lines = [line for line in self.lines if line.winfo_exists()]
        for line in self.lines:
            line.configure(bg=p.line)
        for text in self.plain_texts:
            text.configure(bg=p.card, fg=p.ink, insertbackground=p.ink, selectbackground=p.warm, selectforeground=p.ink,
                           highlightbackground=blend(p.card, p.edge, .75), highlightcolor=p.brand)
        shade = "-dark" if dark else "-light"
        self.toolbar_theme.configure(image=self.bar_image(self.theme + shade))
        self.toolbar_settings.configure(image=self.bar_image("settings" + shade))
        self.banner.show(resolve_language(self.lang, self.system_language()), dark)
        self.update_overview()

    # ---- language --------------------------------------------------------------
    def refresh(self):
        self.root.title(self.tr("app_name") + f" · {VERSION}" + (" · " + self.tr("ui_closing") if self.closing else ""))
        self.brand_title.configure(text=self.tr("app_name").replace(" by Paker", ""))
        self.copy_labels = {k: [w for w in v if w.winfo_exists()] for k, v in self.copy_labels.items()}
        for key, items in self.copy_labels.items():
            for widget in items:
                widget.configure(text=self.tr(key))
        for page, key in self.nav_keys:
            self.tabs.tab(page, text=self.tr(key))
        names = {"files": "ui_files", "folder": "ui_folder", "monitor_title": "t_open", "process_title": "t_open"}
        for key, widget in self.widgets.items():
            widget.configure(text=self.tr(names.get(key, key)))
        for widget, key in self.twins:
            widget.configure(text=self.tr(names[key]))
        self.language.configure(values=[self.tr("system_language")] + list(LANGUAGES.values()))
        self.language.current((["auto"] + list(LANGUAGES)).index(self.lang))
        self.toolbar_lang.configure(image=self.bar_image("flag-" + resolve_language(self.lang, self.system_language())))
        self.theme_select.configure(values=[self.tr(k) for k in ("system", "light", "dark")])
        self.theme_select.current(("system", "light", "dark").index(self.theme))
        for key in ("state", "path", "size"):
            self.tree.heading(key, text=self.tr(key))
        for index, result in enumerate(self.results):
            self.tree.item(str(index), values=self.result_row(result), tags=(result.state,))
        self._findings_key = None
        self.apply_theme()
        self.update_status()
        if self.scam_outcome is not None:
            self.check_scam()  # rebuild the answer in the chosen language
        else:
            self.render_scam()
        self.page_changed()

    # ---- state shown on Start and Scan ------------------------------------------
    def attention(self):
        """Indexes of results that still need the user's decision."""
        return [i for i, r in enumerate(self.results) if i not in self.resolved and group(r, self.known) == "attention"]

    def defender_ready(self):
        return self.defender_tool is not None and self.defender_enabled.get()

    def database_state(self):
        if self.clam_update_stop is not None:
            return "setup"
        if self.clam is None:
            return "missing"
        return {"recent_header": "fresh", "missing": "missing"}.get(self.clam.last_database_status.state, "old")

    def update_overview(self):
        """Cheap enough to call on every status tick; redraws only what changed."""
        p = palette(self.dark())
        database = self.database_state()
        pending = len(self.attention())
        last = self.history.items[0] if self.history.items else None
        clean = last is not None and not last["detected"] and not last["review"] and last["count"] > 0
        tone, mark, title, action = overview(
            closing=self.closing, running=self.running, setup=database == "setup" and not self.defender_ready(),
            engine=self.clam is not None and database != "missing", fresh=database == "fresh", defender=self.defender_ready(), pending=pending,
            danger=any(self.results[i].state == "detected" for i in self.attention()), last=clean)
        self._hero_action = action
        color = {"review": "#d97706", "danger": "#b91c1c", "success": "#047857"}[tone]
        self.hero_image.configure(image=self.art.shield(color, p.card, mark))
        self.hero_title.configure(text=self.tr(title).format(count=pending))
        note = {"s_nodb": "s_nodb_sub", "s_setup": "s_setup_sub", "s_ready": "s_ready_sub"}.get(title)
        if note:
            text = self.tr(note)
        elif self.running:
            text = self.tr("r_def") if self.defender_running else self.tr("r_progress").format(count=len(self.results))
        elif last is not None:
            text = self.tr("s_last").format(when=when_text(last["time"]), count=last["count"])
        else:
            text = ""
        self.hero_note.configure(text=text)
        button = {"show": "s_show", "database": "s_getdb", "update": "s_update", "quick": "s_quick"}.get(action, "s_quick")
        busy = self.busy()
        blocked = self.scan_blocked()
        ready = action == "show" or not (busy if action in ("database", "update") else blocked)
        self.hero_button.configure(text=self.tr(button), state="normal" if ready else "disabled")
        second = action in ("database", "update", "show") and not self.running
        if second != bool(self.hero_second.winfo_manager()):
            self.hero_second.pack(fill="x", pady=(6, 0)) if second else self.hero_second.pack_forget()
        for widget in (*self.scan_buttons, self.hero_second, self.again):
            widget.configure(state="disabled" if blocked else "normal")
        self.update_rows(database, busy)
        self.update_scan(p, pending)

    def update_rows(self, database, busy):
        def show(key, value, style, action=None, visible=True):
            box, label, button = self.status_rows[key]
            box.grid(row=list(self.status_rows).index(key), column=0, sticky="ew") if visible else box.grid_remove()
            label.configure(text=value, style=style + ".TLabel")
            if button is not None:
                if action:
                    button.configure(text=self.tr(action), state="disabled" if busy else "normal")
                    if not button.winfo_manager():
                        label.pack_forget()
                        button.pack(side="right")
                elif button.winfo_manager():
                    button.pack_forget()
                if not action and not label.winfo_manager():
                    label.pack(side="right")
        health = self.antivirus
        show("s_av", self.tr("s_on" if health == "good" else "s_attention"), "Good" if health == "good" else "Review", visible=health is not None)
        on = self.defender_ready()
        show("s_def", self.tr("s_on"), "Good", None if on else "s_enable", visible=self.defender_tool is not None)
        texts = {"fresh": ("s_fresh", "Good", None), "old": ("s_old", "Review", "s_update" if os.name == "nt" else None),
                 "missing": ("s_missing", "Review", "s_getdb"), "setup": ("s_setup", "CardMuted", None)}[database]
        show("s_db", self.tr(texts[0]), texts[1], texts[2])
        cert = self.cert.status()
        show("s_cert", self.tr("s_on") if cert == "active" else self.tr("cert_state_" + cert),
             "Good" if cert == "active" else "CardMuted", None if self.cert.enabled else "s_enable")

    def update_scan(self, p, pending):
        started = self.running or bool(self.results) or self.phase != "ready"
        detected = sum(self.results[i].state == "detected" for i in self.attention())
        if self.running:
            tone, mark, title = "#d97706", "scan", self.tr("scanning")
            note = self.tr("r_def") if self.defender_running else self.tr("r_progress").format(count=len(self.results))
        elif not started:
            tone, mark, title, note = p.muted, "scan", self.tr("s_ready"), self.tr("r_none")
        else:
            note = self.tr("r_progress").format(count=sum(r.sha256 is not None and r.state != "cancelled" for r in self.results))
            if pending:
                tone, mark = ("#b91c1c" if detected else "#d97706"), "alert"
                title = self.tr("s_action").format(count=pending)
            elif self.phase == "cancelled":
                tone, mark, title = p.muted, "alert", self.tr("r_cut")
            elif not any(group(r, self.known) == "ok" for r in self.results) and not self.resolved:
                tone, mark, title = "#d97706", "alert", self.tr("r_fail").format(count=len(self.results))
            elif not engine_used(self.results):
                # Nothing suspicious by name, but no current virus database was used.
                tone, mark, title = "#d97706", "alert", self.tr("s_old" if unverified_reason(self.results) == "s_old" else "s_nodb")
            else:
                tone, mark, title = "#047857", "check", self.tr("s_clean")
        self.scan_image.configure(image=self.art.shield(tone, p.card, mark))
        self.scan_title.configure(text=title)
        self.scan_note.configure(text=note)
        cancel = self.widgets["cancel"]
        for widget, visible in ((cancel, self.running), (self.again, not self.running and bool(self.last_paths))):
            if visible != bool(widget.winfo_manager()):
                widget.pack(fill="x") if visible else widget.pack_forget()
        if self.running != bool(self.progress.winfo_manager()):
            self.progress.pack(fill="x", pady=(0, 14), after=self.scan_card) if self.running else self.progress.pack_forget()
        have = bool(self.results)
        if have != bool(self.groups.winfo_manager()):
            self.groups.pack(fill="x", pady=(0, 14), after=self.findings) if have else self.groups.pack_forget()
        if have:
            ok = sum(group(r, self.known) == "ok" for r in self.results)
            # The file being read when the user pressed Cancel is not a failure.
            failed = sum(group(r, self.known) == "unchecked" and r.state != "cancelled" for r in self.results)
            text = "r_ok_text" if engine_used(self.results) else unverified_reason(self.results, self.phase == "cancelled")
            database = self.database_state()
            fix = os.name == "nt" and not self.running and text in ("s_old", "r_ok_weak") and database in ("old", "missing")
            self.database_button.configure(text=self.tr("s_update" if database == "old" else "s_getdb"),
                                           state="disabled" if self.busy() else "normal")
            if fix != bool(self.database_button.winfo_manager()):
                self.database_button.pack(side="right", padx=(16, 0), before=self.group_rows["ok"][1]) if fix else self.database_button.pack_forget()
            for key, count, title, text in (("ok", ok, "r_ok", text),
                                            ("unchecked", failed, "r_fail", "r_fail_text")):
                box, heading, body = self.group_rows[key]
                heading.configure(text=self.tr(title).format(count=count))
                body.configure(text=self.tr(text))
                box.grid(row=0 if key == "ok" else 1, column=0, sticky="ew") if count else box.grid_remove()
        self.show_details(self.details_open and have)
        self.render_findings()

    def render_findings(self):
        waiting = self.attention()
        order = sorted(waiting, key=lambda i: {"detected": 0, "review": 1}.get(self.results[i].state, 2))[:CARD_LIMIT]
        key = (tuple(order), len(waiting) > CARD_LIMIT, self.scan_blocked(), self.lang)
        if key == self._findings_key:
            return
        self._findings_key = key
        for child in self.findings.winfo_children():
            child.destroy()
        for index in order:
            result = self.results[index]
            bad = result.state == "detected"
            card = self.panel(self.findings, "danger" if bad else "review")
            top = self.row(card)
            badge = {"detected": "r_virus", "review": "r_susp"}.get(result.state, "test")
            ttk.Label(top, text=self.tr(badge), style=("Danger" if bad else "Review") + ".TLabel").pack(side="left", padx=(0, 12))
            path = Path(result.path)
            ttk.Label(top, text=safe_text(path.name), style="CardTitle.TLabel").pack(side="left")
            fill_wrap(ttk.Label(card, text=safe_text(path.parent), style="CardMuted.TLabel", justify="left")).pack(fill="x", pady=(2, 0))
            fill_wrap(ttk.Label(card, text=explanation(self.tr, result), style="Card.TLabel", justify="left")).pack(fill="x", pady=(8, 10))
            line = self.row(card)
            state = "disabled" if self.scan_blocked() else "normal"
            if can_quarantine(result):
                ttk.Button(line, text=self.tr("r_quar"), style="Accent.TButton" if bad else "TButton", state=state,
                           command=lambda i=index: self.move_to_quarantine(i)).pack(side="left", padx=(0, 8))
            ttk.Button(line, text=self.tr("r_folder"), command=lambda f=result.path: self.show_in_folder(f)).pack(side="left", padx=(0, 8))
            if not bad:
                ttk.Button(line, text=self.tr("r_keep"), command=lambda i=index: self.keep_file(i)).pack(side="left")
        if len(waiting) > CARD_LIMIT:
            fill_wrap(ttk.Label(self.findings, text=self.tr("r_more").format(count=CARD_LIMIT), style="Sub.TLabel")).pack(fill="x", pady=(0, 12))
        self.scan_tab.bind_wheel(self.findings)

    def toggle_details(self):
        self.details_open = not self.details_open
        self.show_details(self.details_open)

    def show_details(self, visible):
        if visible != bool(self.details_box.winfo_manager()):
            self.details_box.pack(fill="x", after=self.groups) if visible else self.details_box.pack_forget()

    # ---- actions ---------------------------------------------------------------
    def hero_action(self):
        {"show": lambda: self.tabs.select(self.scan_tab), "database": self.database_action, "update": self.database_action,
         "quick": self.quick_scan}.get(self._hero_action, lambda: None)()

    def database_action(self):
        if self.busy():
            return
        if self.clam is not None:
            self.request_clam_update()
        elif os.name != "nt":
            self.connect_clam()
        elif self.auto_options.network is True:
            self.retry_auto_setup()
        else:
            self.toggle_auto_setup()

    def quick_scan(self):
        paths = windows.quick_locations()
        if paths:
            self.start(paths, kind="s_quick")
        else:
            self.folder()

    def usb_scan(self):
        drives = windows.removable_drives()
        if not drives:
            messagebox.showinfo(self.tr("s_usb"), self.tr("s_usb_none"), parent=self.root)
        else:
            self.start(drives, kind="s_usb")

    def scan_again(self):
        if self.last_paths:
            self.start(self.last_paths, kind=self.last_kind)

    def show_in_folder(self, path):
        try:
            if os.name == "nt":
                # Explorer parses its own command line; the quotes are required.
                if '"' not in path:
                    subprocess.Popen(f'explorer.exe /select,"{path}"')
            else:
                subprocess.Popen(["xdg-open", str(Path(path).parent)])
        except OSError:
            pass

    def keep_file(self, index):
        self.known.add(self.results[index].sha256)
        self.resolved.add(index)
        self.update_status()
        self.page_changed()

    def clear_known(self):
        self.known.clear()
        self.update_status()
        self.page_changed()

    def quarantine_problem(self, exc):
        code = str(exc)
        key = {"changed": "q_changed", "in_use": "q_in_use", "access": "q_access", "system_file": "q_system_file",
               "destination_exists": "q_destination_exists", "missing": "q_missing", "destination_missing": "q_missing"}.get(code, "q_other")
        messagebox.showwarning(self.tr("n_quar"), self.tr(key), parent=self.root)

    def move_to_quarantine(self, index):
        if self.scan_blocked():
            return
        result = self.results[index]
        self.root.configure(cursor="watch")
        self.root.update_idletasks()
        try:
            found = next((e.detail for e in result.evidence if e.state == "detected"), "")
            self.quarantine.add(result, found or explanation(self.tr, result))
        except QuarantineError as exc:
            self.quarantine_problem(exc)
            return
        finally:
            self.root.configure(cursor="")
        self.resolved.add(index)
        self.update_status()

    def restore_item(self, item):
        if not messagebox.askyesno(self.tr("q_restore"), safe_text(item.path) + "\n\n" + self.tr("q_restore_ask"),
                                   icon="warning", default="no", parent=self.root):
            return
        try:
            self.quarantine.restore(item.id)
        except QuarantineError as exc:
            self.quarantine_problem(exc)
            if str(exc) in ("destination_exists", "destination_missing"):
                target = filedialog.asksaveasfilename(parent=self.root, initialfile=item.name)
                if target:
                    try:
                        self.quarantine.restore(item.id, target)
                    except QuarantineError as again:
                        self.quarantine_problem(again)
        self.render_quarantine()

    def delete_item(self, item):
        if messagebox.askyesno(self.tr("q_delete"), safe_text(item.path) + "\n\n" + self.tr("q_delete_ask"),
                               icon="warning", default="no", parent=self.root):
            try:
                self.quarantine.delete(item.id)
            except QuarantineError as exc:
                self.quarantine_problem(exc)
            self.render_quarantine()

    # ---- pages filled when opened ------------------------------------------------
    def page_changed(self, _event=None):
        current = self.tabs.select()
        if current == str(self.quarantine_tab):
            self.render_quarantine()
        elif current == str(self.history_tab):
            self.render_history()
        elif current == str(self.startup_tab):
            self.render_startup()
        elif current == str(self.settings_tab):
            self.known_label.configure(text=self.tr("g_ignored").format(count=len(self.known)))
            self.known_row.pack(fill="x") if len(self.known) else self.known_row.pack_forget()

    def listing(self, frame, items, empty, draw):
        for child in frame.winfo_children():
            child.destroy()
        card = self.panel(frame, padding=(22, 6))
        if not items:
            fill_wrap(ttk.Label(card, text=self.tr(empty), style="CardMuted.TLabel")).pack(fill="x", pady=16)
        for i, item in enumerate(items):
            if i:
                self.rule(card)
            draw(self.row(card, padding=(0, 11)), item)
        page = frame.master.master.master
        page.bind_wheel(frame)

    def render_quarantine(self):
        def draw(line, item):
            ttk.Button(line, text=self.tr("q_delete"), style="Link.TButton", command=lambda: self.delete_item(item)).pack(side="right")
            ttk.Button(line, text=self.tr("q_restore"), command=lambda: self.restore_item(item)).pack(side="right", padx=8)
            ttk.Label(line, text=safe_text(item.name), style="CardStrong.TLabel").pack(anchor="w")
            text = when_text(item.moved) + " · " + safe_text(item.reason or self.tr(item.state))
            fill_wrap(ttk.Label(line, text=text, style="CardMuted.TLabel", justify="left")).pack(fill="x")
        self.listing(self.quarantine_list, self.quarantine.items()[:200], "q_empty", draw)

    def render_history(self):
        def draw(line, item):
            bad = item["detected"] or item["review"]
            ttk.Label(line, text=when_text(item["time"]), style="CardMuted.TLabel").pack(side="right")
            ttk.Label(line, text=self.tr(item["kind"]), style="CardStrong.TLabel").pack(anchor="w")
            ttk.Label(line, text=self.tr("h_row").format(**item), style="Review.TLabel" if bad else "CardMuted.TLabel").pack(anchor="w")
        self.listing(self.history_list, self.history.items, "h_empty", draw)
        if self.history.items:
            ttk.Button(self.history_list, text=self.tr("h_clear"), style="TButton", command=self.clear_history).pack(anchor="w")

    def clear_history(self):
        self.history.clear()
        self.render_history()
        self.update_overview()

    def render_startup(self):
        items = [(i, windows.startup_signal(i)) for i in windows.startup_items()]
        items.sort(key=lambda pair: (pair[1] is None, pair[0].name.lower()))

        def draw(line, pair):
            item, signal = pair
            target = item.target
            if target and os.path.isfile(target):
                ttk.Button(line, text=self.tr("r_folder"), command=lambda: self.show_in_folder(target)).pack(side="right", padx=(8, 0))
                ttk.Button(line, text=self.tr("s_check"), command=lambda: self.start([target])).pack(side="right", padx=(16, 0))
            ttk.Label(line, text=safe_text(item.name)[:80], style="CardStrong.TLabel").pack(anchor="w")
            state = self.tr("t_look") + ": " + self.tr("t_" + signal) if signal else self.tr("t_ok") if item.enabled else self.tr("s_off")
            ttk.Label(line, text=state, style="Review.TLabel" if signal else "CardMuted.TLabel").pack(anchor="w")
            fill_wrap(ttk.Label(line, text=safe_text(item.command)[:300], style="CardMuted.TLabel", justify="left")).pack(fill="x")
        self.listing(self.startup_list, items, "t_none", draw)

    # ---- scam check --------------------------------------------------------------
    def check_quick_text(self):
        value = self.quick_text.get()
        self.quick_text.set("")
        self.tabs.select(self.scam_tab)
        self.scam_text.delete("1.0", "end")
        self.scam_text.insert("1.0", value)
        if value.strip():
            self.check_scam()
        else:
            self.scam_text.focus_set()

    def clear_scam(self):
        self.scam_text.delete("1.0", "end")
        self.scam_outcome = None
        self.render_scam()
        self.scam_text.focus_set()

    def check_scam(self):
        text = self.scam_text.get("1.0", "end-1c")
        try:
            self.scam_outcome = check_text(
                self.tr, text, lambda url: inspect_with_cert(url, self.cert.snapshot, enabled=self.cert.enabled),
                lambda message: inspect_message_with_cert(message, self.cert.snapshot, enabled=self.cert.enabled))
        except (OSError, ValueError):
            self.scam_outcome = ("neutral", self.tr("scam_invalid"), [], [])
        self.render_scam()

    def render_scam(self):
        for child in self.scam_content.winfo_children():
            child.destroy()
        outcome = self.scam_outcome
        self.scam_result.configure(style=RoundedCard.STYLES[{"danger": "danger", "review": "review"}.get(outcome and outcome[0], "line")])
        if outcome is None:
            ttk.Label(self.scam_content, text=self.tr("c_idle"), style="CardMuted.TLabel", wraplength=self.scam_wrap).pack(fill="x")
            return
        tone, title, reasons, advice = outcome
        style = {"danger": "DangerHero", "review": "ReviewHero"}.get(tone, "PlainHero")
        ttk.Label(self.scam_content, text=title, style=style + ".TLabel", justify="left", wraplength=self.scam_wrap).pack(fill="x", pady=(0, 12))
        for heading, lines in (("c_why" if tone != "neutral" else None, reasons), ("c_do", advice)):
            if not lines:
                continue
            if heading:
                ttk.Label(self.scam_content, text=self.tr(heading), style="CardStrong.TLabel").pack(anchor="w")
            for text in lines[:6]:
                ttk.Label(self.scam_content, text=("• " if len(lines) > 1 else "") + text, style="Card.TLabel", justify="left", wraplength=self.scam_wrap).pack(fill="x", pady=(2, 4))
            ttk.Frame(self.scam_content, style="Surface.TFrame", height=8).pack()

    # ---- switches ------------------------------------------------------------------
    def enable_defender(self):
        self.defender_enabled.set(True)
        self.defender_changed()

    def defender_changed(self):
        self.store()
        self.update_overview()

    def menu_changed(self):
        wanted = self.menu_enabled.get()
        try:
            windows.set_context_menu(wanted, self.tr("g_menu_label"))
        except OSError:
            messagebox.showwarning(self.tr("settings"), self.tr("q_other"), parent=self.root)
        self.menu_enabled.set(windows.context_menu_enabled())

    def clipboard_tick(self):
        """Optional: looks only when enabled and only at a changed clipboard."""
        if self.closing:
            return
        if self.clip_enabled.get():
            try:
                changed = True
                if os.name == "nt":
                    import ctypes
                    number = ctypes.windll.user32.GetClipboardSequenceNumber()
                    changed, self._clip_number = number != self._clip_number, number
                text = self.root.clipboard_get() if changed else ""
            except tk.TclError:
                text = ""
            digest = hash(text)
            if text and digest != self._clip_seen:
                self._clip_seen = digest
                from shared.clickfix import inspect_command
                if inspect_command(text) == "trap":
                    self.root.deiconify()
                    self.root.lift()
                    messagebox.showwarning(self.tr("c_trap"), self.tr("c_trap_why") + "\n\n" + self.tr("c_trap_do"), parent=self.root)
        self.root.after(1500, self.clipboard_tick)
