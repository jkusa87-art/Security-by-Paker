"""The Parental Control page. All rules live in the service; see shared/parental.py."""
from __future__ import annotations

import os
import queue
import threading
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from shared import parental
from shared.brand import resolve_language
from .appearance import FONT, fill_wrap, palette
from .i18n_parental import text as parental_text

DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
VIEWS = ("Today", "Time", "Games and apps", "Websites", "Report")
FORGET_AFTER = 600   # seconds away from the page until the PIN is needed again


def span(minutes):
    return f"{minutes // 60} h {minutes % 60:02d} min" if minutes >= 60 else f"{minutes} min"


def clock(minutes):
    return f"{minutes // 60}:{minutes % 60:02d}"


class ParentalPages:
    """Mixin for App. Service calls run in short threads; answers come back through a queue."""
    parental_tab = None

    def pt(self, key):
        return parental_text(key, resolve_language(self.lang, self.system_language()))

    def build_parental(self, body):
        self.heading(body, "t_parent", "t_parent_sub")
        self.pc_box = ttk.Frame(body)
        self.pc_box.pack(fill="x")
        self.pc_stage = None      # 'off', 'nopin', 'pin', 'open', 'offline', 'busy'
        self.pc_old = False       # installed, but older than the bundled version
        self.pc_pin = ""
        self.pc_accounts, self.pc_sel = [], -1
        self.pc_rules, self.pc_info, self.pc_report = parental.Rules(), [], []
        self.pc_view, self.pc_dirty, self.pc_left = "Today", False, 0.0
        self.pc_message, self.pc_bad, self.pc_answers, self.pc_calls = "", False, queue.Queue(), 0
        self.pc_ticking = False

    # ---- service calls -----------------------------------------------------------
    def pc_run(self, work, done):
        """work() in a thread; done(result, error) later in the window's thread."""
        self.pc_calls += 1

        def job():
            try:
                self.pc_answers.put((done, work(), None))
            except parental.ParentalError as exc:
                self.pc_answers.put((done, None, exc))
        threading.Thread(target=job, daemon=True).start()
        self.root.after(30, self.pc_collect)

    def pc_collect(self):
        if self.closing:
            return
        while True:
            try:
                done, result, error = self.pc_answers.get_nowait()
            except queue.Empty:
                break
            self.pc_calls -= 1
            done(result, error)
        if self.pc_calls:
            self.root.after(60, self.pc_collect)

    def pc_ask(self, done, command, *fields):
        pin = self.pc_pin
        self.pc_run(lambda: parental.ask(command, pin, *fields), done)

    def pc_problem(self, error):
        if error.code == "wait":
            return self.pt("Too many attempts. Try again in") + f" {error.detail} s."
        return self.pt({"pin": "Wrong PIN.", "short": "The PIN must have at least 4 characters.",
                        "admin": "This is an administrator account. The child could turn the program off, so only standard accounts can be managed.",
                        "offline": "The program's service is not responding. Restart the computer."}.get(error.code, "The command failed."))

    def pc_say(self, message, bad=False):
        self.pc_message, self.pc_bad = message, bad
        if getattr(self, "pc_note", None) is not None and self.pc_note.winfo_exists():
            self.pc_note.configure(text=message, style="Danger.TLabel" if bad else "Good.TLabel")

    # ---- entering ------------------------------------------------------------------
    def pc_enter(self):
        """The page became visible, or language changed."""
        away = time.monotonic() - self.pc_left if self.pc_left else 0
        self.pc_left = 0.0
        if self.pc_stage == "open" and away > FORGET_AFTER:
            self.pc_lock()
        if self.pc_stage in ("open", "busy"):
            self.pc_render()
            if not self.pc_ticking:
                self.pc_tick()
            return
        self.pc_look()

    def pc_leave(self):
        if not self.pc_left:
            self.pc_left = time.monotonic()

    def pc_lock(self):
        self.pc_pin, self.pc_stage, self.pc_accounts, self.pc_sel, self.pc_dirty = "", "pin", [], -1, False

    def pc_look(self):
        if parental.installed() is None:
            self.pc_stage = "off"
            self.pc_render()
            return

        def done(lines, error):
            if error:
                self.pc_stage = "offline"
            else:
                self.pc_stage = "pin" if lines and lines[0] == "1" else "nopin"
                self.pc_old = parental.setup_path() is not None and parental.older(lines[2] if len(lines) > 2 else "")
            self.pc_render()
        self.pc_run(lambda: parental.ask("HELLO"), done)

    def pc_install(self):
        self.pc_stage = "busy"
        self.pc_say("")
        self.pc_render()

        def done(ok, _error):
            self.pc_say("" if ok else self.pt("It could not be turned on. Administrator consent is needed."), not ok)
            self.root.after(1500 if ok else 0, self.pc_look)   # the service needs a moment to start
        self.pc_run(parental.install, done)

    def pc_first_pin(self):
        self.pc_say("")
        self.pc_run(parental.set_first_pin, lambda _ok, _error: self.pc_look())

    def pc_login(self, pin):
        if not pin:
            return
        self.pc_pin = pin

        def done(lines, error):
            if error:
                self.pc_pin = ""
                self.pc_say(self.pc_problem(error), True)
                return
            rows = [line.split("\t") for line in lines if line.count("\t") == 3]
            self.pc_accounts = [(sid, name, admin == "1", on == "1") for sid, name, admin, on in rows]
            order = sorted(range(len(rows)), key=lambda i: (not self.pc_accounts[i][3], self.pc_accounts[i][2]))
            self.pc_stage = "open"
            self.pc_view = "Today" if any(a[3] for a in self.pc_accounts) else "Time"
            self.pc_say("")
            if not self.pc_ticking:
                self.pc_tick()
            if order:
                self.pc_choose(order[0])
            else:
                self.pc_render()
        self.pc_ask(done, "LIST")

    def pc_choose(self, index):
        self.pc_sel, self.pc_info, self.pc_report, self.pc_dirty = index, [], [], False

        def done(lines, error):
            if error:
                self.pc_say(self.pc_problem(error), True)
            else:
                self.pc_rules = parental.Rules.parse(lines)
            self.pc_render()
            self.pc_refresh()
        self.pc_ask(done, "GET", self.pc_accounts[index][0])

    def pc_refresh(self):
        """Fresh numbers for the visible part."""
        if self.pc_stage != "open" or self.pc_sel < 0:
            return
        sid, view = self.pc_accounts[self.pc_sel][0], self.pc_view
        if view == "Today" or view == "Websites":
            def done(lines, error):
                if not error and lines != self.pc_info and view == self.pc_view and self.pc_sel >= 0 and sid == self.pc_accounts[self.pc_sel][0]:
                    self.pc_info = lines
                    if view == "Today":
                        self.pc_render()
            self.pc_ask(done, "INFO", sid)
        elif view == "Report":
            def done(lines, error):
                if error:
                    return
                self.pc_report = []
                for line in lines:
                    part = line.split("\t")
                    if part[0] == "day" and len(part) == 3:
                        self.pc_report.insert(0, (part[1], int(part[2]), []))
                    elif part[0] == "app" and len(part) == 3 and self.pc_report:
                        self.pc_report[0][2].append((int(part[2]), part[1]))
                if self.pc_view == "Report":
                    self.pc_render()
            self.pc_ask(done, "REPORT", sid)

    def pc_tick(self):
        if self.closing or self.pc_stage != "open" or self.tabs.select() != str(self.parental_tab):
            self.pc_ticking = False
            return
        if self.pc_view == "Today":
            self.pc_refresh()
        self.pc_ticking = True
        self.root.after(5000, self.pc_tick_again)

    def pc_tick_again(self):
        if self.pc_ticking:
            self.pc_tick()

    # ---- changes ---------------------------------------------------------------------
    def pc_minutes(self, minutes):
        def done(_lines, error):
            self.pc_say(self.pc_problem(error) if error else f'{self.pt("Added" if minutes > 0 else "Removed")} {abs(minutes)} min.', bool(error))
            self.pc_refresh()
        self.pc_ask(done, "ADD", self.pc_accounts[self.pc_sel][0], str(minutes))

    def pc_block(self, on):
        def done(_lines, error):
            if error:
                self.pc_say(self.pc_problem(error), True)
            self.pc_refresh()
        self.pc_ask(done, "LOCK", self.pc_accounts[self.pc_sel][0], str(int(on)))

    def pc_changed(self, *_):
        self.pc_dirty = True

    def pc_collect_sites(self):
        """Reads the text field; False when an address is wrong."""
        field = getattr(self, "pc_sites", None)
        if field is None or not field.winfo_exists():
            return True
        words = field.get("1.0", "end").replace(",", " ").replace(";", " ").split()
        bad = [w for w in words if not parental.clean_site(w)]
        if bad:
            messagebox.showinfo(self.pt("Parental Control"), self.pt("Please correct these addresses:") + "\n" + "\n".join(bad[:10]), parent=self.root)
            return False
        self.pc_rules.sites = list(dict.fromkeys(parental.clean_site(w) for w in words))
        return True

    def pc_save(self):
        if self.pc_sel < 0 or not self.pc_collect_sites():
            return
        rules, (sid, _name, admin, _on) = self.pc_rules, self.pc_accounts[self.pc_sel]
        for i, (start, end, _limit) in enumerate(rules.days):
            if end <= start:
                messagebox.showinfo(self.pt("Parental Control"), self.pt("The end time must be later than the start:") + " " + self.pt(DAYS[i]), parent=self.root)
                return
        if not rules.on and not admin and (rules.adult or rules.ai or rules.sites or rules.apps) and messagebox.askyesno(
                self.pt("Parental Control"), self.pt("This account is not managed, so the blocks will not work.\n\nTurn it on now?"), parent=self.root):
            rules.on = True

        def done(_lines, error):
            if error:
                self.pc_say(self.pc_problem(error), True)
                return
            self.pc_dirty = False
            self.pc_accounts[self.pc_sel] = (sid, *self.pc_accounts[self.pc_sel][1:3], rules.on)
            self.pc_say(self.pt("Saved. In effect now."))
            self.pc_render()
        self.pc_ask(done, "SET", sid, *rules.lines())

    def pc_show(self, view):
        if not self.pc_collect_sites():
            return
        self.pc_view = view
        self.pc_say("")
        self.pc_render()
        self.pc_refresh()

    def pc_switch_account(self, index):
        if index == self.pc_sel:
            return
        if self.pc_dirty and messagebox.askyesno(self.pt("Parental Control"), self.pt("Save changes?"), parent=self.root):
            self.pc_save()
        self.pc_choose(index)

    # ---- drawing -----------------------------------------------------------------------
    def pc_text(self, parent, key, style="Card.TLabel", raw=False, **pack):
        widget = fill_wrap(ttk.Label(parent, text=key if raw else self.pt(key), style=style, justify="left"))
        widget.pack(fill="x", **pack)
        return widget

    def pc_button(self, parent, key, command, style="TButton", raw=False):
        return ttk.Button(parent, text=key if raw else self.pt(key), command=command, style=style)

    def pc_combo(self, parent, values, index, chosen, width):
        box = ttk.Combobox(parent, values=values, state="readonly", width=width)
        if 0 <= index < len(values):
            box.current(index)
        box.bind("<<ComboboxSelected>>", lambda _e: chosen(box.current()))
        return box

    def pc_check(self, parent, key, value, command):
        variable = tk.BooleanVar(master=self.root, value=value)
        box = ttk.Checkbutton(parent, variable=variable, command=lambda: command(variable.get()), style="Card.TCheckbutton",
                              image=self.art.toggle_spec(), compound="left", text=self.pt(key))
        box.variable = variable
        box.pack(anchor="w", pady=4)
        return box

    def pc_render(self):
        if self.parental_tab is None:
            return
        for child in self.pc_box.winfo_children():
            child.destroy()
        self.pc_sites = self.pc_note = None
        getattr(self, "pc_draw_" + ("closed" if self.pc_stage != "open" else "open"))(self.pc_box)
        self.pc_say(self.pc_message, self.pc_bad)
        self.parental_tab.bind_wheel()

    def pc_draw_closed(self, box):
        card = self.panel(box)
        note = lambda: setattr(self, "pc_note", self.pc_text(card, "", raw=True, pady=(10, 0)))
        if self.pc_stage == "busy":
            self.pc_text(card, "Working…", "CardTitle.TLabel")
        elif self.pc_stage == "off":
            self.pc_text(card, "Windows will ask for consent. A small service then watches the time, even when this program is closed.", "CardMuted.TLabel", pady=(0, 14))
            button = self.pc_button(card, "Turn on Parental Control", self.pc_install, "Big.Accent.TButton")
            button.pack(anchor="w")
            if parental.setup_path() is None:
                button.state(["disabled"])
            note()
        elif self.pc_stage == "nopin":
            self.pc_text(card, "Set the parent PIN", "CardTitle.TLabel")
            self.pc_text(card, "At least 4 characters. Keep it from the child.", "CardMuted.TLabel", pady=(4, 14))
            self.pc_button(card, "Set the parent PIN", self.pc_first_pin, "Big.Accent.TButton").pack(anchor="w")
            note()
        elif self.pc_stage == "pin":
            self.pc_text(card, "Enter the parent PIN", "CardTitle.TLabel")
            self.pc_text(card, "This panel is for the parent only.", "CardMuted.TLabel", pady=(4, 12))
            line = self.row(card)
            entry = ttk.Entry(line, show="•", font=(FONT, 12), width=24)
            entry.pack(side="left", ipady=5)

            def go(_event=None):
                pin = entry.get()
                entry.delete(0, "end")
                self.pc_login(pin)
            entry.bind("<Return>", go)
            self.pc_button(line, "Open panel", go, "Accent.TButton").pack(side="left", padx=10)
            self.pc_button(line, "Set a new PIN", self.pc_first_pin, "Link.TButton").pack(side="left")
            entry.focus_set()
            note()
        else:
            self.pc_text(card, "The program's service is not responding. Restart the computer.", "Danger.TLabel")
            note()
        if self.pc_old and self.pc_stage in ("pin", "nopin"):
            self.pc_button(card, "Update Parental Control", self.pc_install, "Link.TButton").pack(anchor="w", pady=(10, 0))
        if self.pc_stage in ("off", "nopin"):
            tips = self.panel(box)
            self.pc_text(tips, "Before you start", "CardTitle.TLabel")
            self.pc_text(tips, "The child needs their own standard Windows account, and the parent account needs a password. Otherwise limits can be bypassed.",
                         "CardMuted.TLabel", pady=(4, 10))
            self.pc_button(tips, "Add a child account…", self.pc_accounts_window).pack(anchor="w")

    @staticmethod
    def pc_accounts_window():
        if os.name == "nt":
            os.startfile("ms-settings:otherusers")

    def pc_draw_open(self, box):
        top = self.panel(box, padding=(22, 14))
        line = self.row(top)
        ttk.Label(line, text=self.pt("Child's account:"), style="CardMuted.TLabel").pack(side="left", padx=(0, 10))
        names = [name + ("  " + self.pt("– administrator") if admin else "") for _sid, name, admin, _on in self.pc_accounts]
        self.pc_combo(line, names, self.pc_sel, self.pc_switch_account, 34).pack(side="left", fill="x", expand=True)
        line = self.row(top, padding=(0, 12, 0, 0))
        for i, view in enumerate(VIEWS):
            line.columnconfigure(i, weight=1)
            self.pc_button(line, view, lambda v=view: self.pc_show(v), "Accent.TButton" if view == self.pc_view else "TButton").grid(
                row=0, column=i, sticky="ew", padx=(0 if i == 0 else 3, 0 if i == len(VIEWS) - 1 else 3))
        if self.pc_sel < 0:
            return
        {"Today": self.pc_today, "Time": self.pc_time, "Games and apps": self.pc_games, "Websites": self.pc_web, "Report": self.pc_history}[self.pc_view](box)
        if self.pc_view in ("Time", "Games and apps", "Websites"):
            line = self.row(self.panel(box, padding=(22, 10)))
            self.pc_button(line, "Save", self.pc_save, "Accent.TButton").pack(side="right", padx=(16, 0))
            self.pc_note = fill_wrap(ttk.Label(line, style="Good.TLabel", justify="left"))
            self.pc_note.pack(side="left", fill="x", expand=True)

    def pc_number(self, index):
        try:
            return int(self.pc_info[index])
        except (IndexError, ValueError):
            return 0

    def pc_today(self, box):
        n = self.pc_number
        card = self.panel(box)
        on, allowed, left = n(0) == 1, n(1) == 1, n(2)
        title = "Not managed" if not on else "Time is up" if not allowed else "No limit" if left < 0 else None
        self.pc_text(card, "Left today" if on and allowed and left >= 0 else "Today", "CardMuted.TLabel")
        self.pc_text(card, title or span((left + 59) // 60), "Hero.TLabel" if allowed or not on else "DangerHero.TLabel", raw=title is None, pady=(2, 8))
        if on:
            limit = self.pt("none") if n(5) >= 1440 else span(n(5))
            self.pc_text(card, f'{self.pt("Used:")} {span(n(4) // 60)}     {self.pt("Limit:")} {limit}     {self.pt("Hours:")} {clock(n(6))}–{clock(n(7))}',
                         "CardMuted.TLabel", raw=True)
            if not allowed:
                self.pc_text(card, {3: "Locked by you.", 2: "Outside allowed hours."}.get(n(3), "Daily limit used up."), "CardStrong.TLabel", pady=(6, 0))
            elif left >= 0:
                bar = ttk.Progressbar(card, mode="determinate", maximum=max(1, n(4) + left), value=n(4))
                bar.pack(fill="x", pady=(12, 0))
        else:
            self.pc_text(card, "This account has no restrictions. Turn management on in the Time tab.", "CardMuted.TLabel")
            return
        card = self.panel(box)
        self.pc_text(card, "Change today's time", "CardTitle.TLabel", pady=(0, 10))
        line = self.row(card)
        for i, minutes in enumerate((15, 30, 60, -15)):
            line.columnconfigure(i, weight=1)
            self.pc_button(line, f"{'+' if minutes > 0 else '−'}{abs(minutes)} min", lambda m=minutes: self.pc_minutes(m), raw=True).grid(
                row=0, column=i, sticky="ew", padx=(0 if i == 0 else 4, 0 if i == 3 else 4))
        self.pc_text(card, "Added time also works after hours, for exactly as long as you add.", "CardMuted.TLabel", pady=(8, 14))
        self.pc_button(card, "Unlock" if n(8) else "Lock now", lambda: self.pc_block(not n(8)), "Dark.TButton").pack(anchor="w")
        self.pc_text(card, "Lock now returns to the sign-in screen. Open programs are kept.", "CardMuted.TLabel", pady=(8, 0))
        self.pc_note = self.pc_text(card, "", raw=True, pady=(10, 0))

    def pc_time(self, box):
        card, rules = self.panel(box), self.pc_rules
        admin = self.pc_accounts[self.pc_sel][2]

        def manage(value):
            rules.on, self.pc_dirty = value, True
            self.pc_render()
        switch = self.pc_check(card, "Manage time and blocks on this account", rules.on, manage)
        if admin:
            switch.state(["disabled"])
            self.pc_text(card, "Administrator accounts cannot be managed.", "Review.TLabel", pady=(4, 0))
            self.pc_text(card, "Create a separate standard Windows account for the child.", "CardMuted.TLabel", pady=(0, 10))
            self.pc_button(card, "Add a child account…", self.pc_accounts_window).pack(anchor="w")
            return
        grid = self.row(card, padding=(0, 10, 0, 0))
        grid.columnconfigure(0, weight=1)
        for column, key in enumerate(("From", "To", "Daily limit"), 1):
            ttk.Label(grid, text=self.pt(key), style="CardMuted.TLabel").grid(row=0, column=column, sticky="w", padx=6)
        hours = [clock(m) for m in range(0, 1441, 30)]
        limits = [self.pt("None at all") if m == 0 else self.pt("No limit") if m == 1440 else span(m) for m in parental.LIMITS]

        def put(day, part, value):
            rules.days[day] = [value if i == part else old for i, old in enumerate(rules.days[day])]
            self.pc_dirty = True
        for day, name in enumerate(DAYS):
            start, end, limit = rules.days[day]
            ttk.Label(grid, text=self.pt(name), style="Card.TLabel").grid(row=day + 1, column=0, sticky="w", pady=4)
            nearest = min(range(len(parental.LIMITS)), key=lambda i: abs(parental.LIMITS[i] - limit))
            boxes = (self.pc_combo(grid, hours, start // 30, lambda i, d=day: put(d, 0, i * 30), 7),
                     self.pc_combo(grid, hours, end // 30, lambda i, d=day: put(d, 1, i * 30), 7),
                     self.pc_combo(grid, limits, nearest, lambda i, d=day: put(d, 2, parental.LIMITS[i]), 14))
            for column, widget in enumerate(boxes, 1):
                widget.grid(row=day + 1, column=column, padx=6, pady=4)
                if not rules.on:
                    widget.state(["disabled"])

        def copy():
            rules.days = [list(rules.days[0]) for _ in DAYS]
            self.pc_dirty = True
            self.pc_render()
        button = self.pc_button(card, "Use Monday for all days", copy)
        button.pack(anchor="e", pady=(10, 0))
        if not rules.on:
            button.state(["disabled"])

    def pc_rule(self, minutes):
        return self.pt("Blocked") if minutes == 0 else f'{span(minutes)} {self.pt("a day")}'

    def pc_games(self, box):
        card, rules = self.panel(box), self.pc_rules
        self.pc_text(card, "Pick from the list, type the .exe file name, or browse for it.", "CardMuted.TLabel", pady=(0, 8))
        line = self.row(card)
        name = ttk.Combobox(line, values=[g for g, _exe in parental.GAMES])
        rule = self.pc_combo(line, [self.pc_rule(m) for m in parental.APP_LIMITS], 0, lambda _i: None, 18)

        def add(_event=None):
            exe = parental.clean_exe(name.get())
            if not exe:
                if name.get().strip():
                    self.pc_say(self.pt("This program cannot be blocked."), True)
                return
            rules.apps = [a for a in rules.apps if a[0] != exe] + [[exe, parental.APP_LIMITS[rule.current()]]]
            self.pc_dirty = True
            self.pc_say("")
            self.pc_render()

        def browse():
            path = filedialog.askopenfilename(parent=self.root, filetypes=[("*.exe", "*.exe")])
            if path:
                name.set(os.path.basename(path))
        name.bind("<Return>", add)
        self.pc_button(line, "Add", add, "Accent.TButton").pack(side="right", padx=(8, 0))
        rule.pack(side="right", padx=(8, 0))
        self.pc_button(line, "Choose a file…", browse).pack(side="right", padx=(8, 0))
        name.pack(side="left", fill="x", expand=True)
        if not rules.apps:
            return
        card = self.panel(box, padding=(22, 6))
        for i, (exe, minutes) in enumerate(rules.apps):
            if i:
                self.rule(card)
            line = self.row(card, padding=(0, 7))

            def remove(target=exe):
                rules.apps = [a for a in rules.apps if a[0] != target]
                self.pc_dirty = True
                self.pc_render()
            self.pc_button(line, "✕", remove, "Link.TButton", raw=True).pack(side="right")
            ttk.Label(line, text=self.pc_rule(minutes), style="CardMuted.TLabel").pack(side="right", padx=12)
            ttk.Label(line, text=parental.app_label(exe), style="CardStrong.TLabel").pack(side="left")

    def pc_web(self, box):
        rules = self.pc_rules
        card = self.panel(box)

        def put(field):
            def change(value):
                setattr(rules, field, value)
                self.pc_dirty = True
            return change
        self.pc_check(card, "Adult content, violence and drugs (DNS4EU child filter)", rules.adult, put("adult"))
        if self.pc_number(9):
            self.pc_text(card, "The 18+ filter is off: another program (e.g. AI Security site blocking or a VPN) already controls DNS. Turn it off there.",
                         "Review.TLabel", padx=(48, 0))
        self.pc_check(card, "AI chats: ChatGPT, Claude, Gemini, Copilot, Character.AI and similar", rules.ai, put("ai"))
        card = self.panel(box)
        self.pc_text(card, "Blocked websites", "CardTitle.TLabel")
        self.pc_text(card, "One per line, e.g. tiktok.com. Subpages and addresses like m.tiktok.com are included.", "CardMuted.TLabel", pady=(2, 8))
        self.pc_sites = self.plain_text(card, height=7)
        self.pc_sites.insert("1.0", "\n".join(rules.sites))
        self.pc_sites.pack(fill="x")
        self.pc_sites.bind("<KeyRelease>", self.pc_changed)
        self.paint_text(self.pc_sites, palette(self.dark()))
        self.pc_text(card, "Active only while the child is signed in. An open browser must be restarted once.", "CardMuted.TLabel", pady=(8, 0))

    def pc_history(self, box):
        card = self.panel(box)
        if not self.pc_report:
            self.pc_text(card, "Nothing recorded yet.", "CardMuted.TLabel")
        else:
            names = [f"{day}   –   {span(used // 60)}" for day, used, _apps in self.pc_report]
            rows = ttk.Frame(card, style="Surface.TFrame")

            def show(index):
                for child in rows.winfo_children():
                    child.destroy()
                for seconds, exe in sorted(self.pc_report[index][2], reverse=True):
                    if seconds < 60:
                        continue
                    line = self.row(rows, padding=(0, 6))
                    ttk.Label(line, text=span(seconds // 60), style="CardMuted.TLabel").pack(side="right")
                    ttk.Label(line, text=parental.app_label(exe), style="CardStrong.TLabel").pack(side="left")
            self.pc_combo(card, names, 0, show, 34).pack(anchor="w", pady=(0, 8))
            rows.pack(fill="x")
            show(0)
        self.pc_text(card, "Time in the foreground. The report stays on this computer and the child knows you can see it.", "CardMuted.TLabel", pady=(12, 0))
