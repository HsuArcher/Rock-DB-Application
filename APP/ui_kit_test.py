"""Shared colors, widgets and the type-to-filter field."""
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

ctk.set_appearance_mode("system")

# (light mode, dark mode)
BG = ("#E9E7E2", "#1C2023")
CARD = ("#FFFFFF", "#272D31")
TEXT = ("#20282C", "#ECEAE4")
MUTED = ("#66737A", "#9AA7AD")
BORDER = ("#C3C8C9", "#475157")
ACCENT = ("#1F6F5F", "#2F8F7A")
ACCENT_HOVER = ("#165346", "#267563")
DANGER = ("#A93F32", "#B94B3D")
DANGER_HOVER = ("#842F25", "#97392E")
STRATA = ("#D9C8A0", "#C9A66B", "#A8503A", "#6F8A72", "#4A4F5C")


def font(size=13, bold=False):
    return ctk.CTkFont(size=size, weight="bold" if bold else "normal")


def header(master, title, subtitle):
    """Title with rock-layer stripes underneath."""
    box = ctk.CTkFrame(master, fg_color="transparent")
    ctk.CTkLabel(box, text=title, font=font(26, True), text_color=TEXT).pack(anchor="w")
    ctk.CTkLabel(box, text=subtitle, font=font(13), text_color=MUTED).pack(anchor="w")
    for color, height in zip(STRATA, (5, 3, 7, 3, 5)):
        ctk.CTkFrame(box, height=height, corner_radius=0, fg_color=color).pack(fill="x")
    return box


def card(master, title):
    frame = ctk.CTkFrame(master, fg_color=CARD, corner_radius=12)
    frame.columnconfigure(1, weight=1)
    ctk.CTkLabel(frame, text=title, font=font(15, True), text_color=TEXT).grid(
        row=0, column=0, columnspan=3, sticky="w", padx=16, pady=(12, 4))
    return frame


def label(master, text, row):
    ctk.CTkLabel(master, text=text, text_color=MUTED, justify="left").grid(
        row=row, column=0, sticky="w", padx=(16, 12), pady=6)


def entry(master, placeholder=None):
    return ctk.CTkEntry(master, height=34, placeholder_text=placeholder,
                        border_color=BORDER, text_color=TEXT)


def button(master, text, command, danger=False, **options):
    options.setdefault("height", 38)
    return ctk.CTkButton(
        master, text=text, command=command, corner_radius=8, font=font(13, True),
        fg_color=DANGER if danger else ACCENT, text_color="#FFFFFF",
        hover_color=DANGER_HOVER if danger else ACCENT_HOVER, **options)


def bring_forward(window):
    """CTkToplevel windows can open behind their parent, so lift them."""
    window.after(150, lambda: (window.lift(), window.focus_force()))


class SuggestField(ctk.CTkFrame):
    """Entry with a list that filters as you type.

    strict=True: get() returns "" unless the text matches a list item.
    strict=False: any typed text is allowed.
    """

    def __init__(self, master, get_values, placeholder="Type to search",
                 strict=True, on_change=None):
        super().__init__(master, fg_color="transparent")
        self.get_values = get_values
        self.strict = strict
        self.on_change = on_change
        self._last = ""
        self._typed = ""
        self._popup = None
        self.columnconfigure(0, weight=1)
        self.entry = entry(self, placeholder)
        self.entry.grid(row=0, column=0, sticky="ew")
        ctk.CTkButton(self, text="▾", width=30, height=34, fg_color="transparent",
                      text_color=MUTED, hover_color=BORDER,
                      command=self._open_all).grid(row=0, column=1, padx=(4, 0))
        self.entry.bind("<KeyRelease>", self._typing)
        self.entry.bind("<Button-1>", lambda e: self.after(10, self._open_all))
        self.entry.bind("<Down>", lambda e: self._move(1))
        self.entry.bind("<Up>", lambda e: self._move(-1))
        self.entry.bind("<Return>", self._enter)
        self.entry.bind("<Tab>", lambda e: self._tab())
        self.entry.bind("<Escape>", lambda e: self._close())

    # ---------- values ----------
    def _items(self):
        return [str(v[0]) if isinstance(v, (tuple, list)) and len(v) == 1 else str(v)
                for v in (self.get_values() or [])]

    def get(self):
        text = self.entry.get().strip()
        if not self.strict:
            return text
        return next((v for v in self._items() if v.lower() == text.lower()), "")

    def set(self, value):
        value = "" if value is None else str(value)
        if not value:
            self.winfo_toplevel().focus_set()   # lets the placeholder return
        self.entry.delete(0, tk.END)
        if value:
            self.entry.insert(0, value)
        self._typed = value
        self._close()
        self._changed()

    def _changed(self):
        value = self.get()
        wrong = self.strict and self.entry.get().strip() and not value
        self.entry.configure(border_color=DANGER if wrong else BORDER)
        if value != self._last:
            self._last = value
            if self.on_change:
                self.on_change()

    # ---------- dropdown ----------
    def _typing(self, event):
        text = self.entry.get()
        if text == self._typed:
            return
        self._typed = text
        self._changed()
        typed = text.strip().lower()
        self._show([v for v in self._items() if typed in v.lower()])

    def _open_all(self):
        self.entry.focus_set()
        self._show(self._items())

    def _show(self, matches):
        if not matches:
            self._close()
            return
        if self._popup is None:
            dark = ctk.get_appearance_mode() == "Dark"
            mode = 1 if dark else 0
            size = int(13 * ctk.ScalingTracker.get_widget_scaling(self))
            self._popup = tk.Frame(self.winfo_toplevel(), bg=ACCENT[mode])
            self._list = tk.Listbox(
                self._popup, activestyle="none", borderwidth=0, highlightthickness=0,
                font=("TkDefaultFont", -size), bg=CARD[mode], fg=TEXT[mode],
                selectbackground=ACCENT[mode], selectforeground="#FFFFFF",
                exportselection=False)
            self._list.pack(fill="both", expand=True, padx=1, pady=1)
            self._list.bind("<ButtonPress-1>", self._click)
            self.after(60, self._follow)
        self._list.delete(0, tk.END)
        self._list.insert(tk.END, *matches)
        self._list.configure(height=min(len(matches), 6))
        self._list.selection_set(0)
        self._place()

    def _place(self):
        top = self.winfo_toplevel()
        self._popup.update_idletasks()
        height = self._popup.winfo_reqheight()
        x = self.entry.winfo_rootx() - top.winfo_rootx()
        y = self.entry.winfo_rooty() - top.winfo_rooty() + self.entry.winfo_height()
        if y + height > top.winfo_height():      # open upward if no room below
            y -= self.entry.winfo_height() + height
        self._popup.place(x=x, y=y, width=self.entry.winfo_width(), height=height)
        self._popup.lift()

    def _follow(self):
        """Stay attached while scrolling; close when focus leaves."""
        if self._popup is None:
            return
        try:
            focus = str(self.focus_get())
        except KeyError:
            focus = ""
        if not focus.startswith(str(self.entry)):
            self._close()
            return
        self._place()
        self.after(60, self._follow)

    def _close(self):
        if self._popup is not None:
            self._popup.destroy()
            self._popup = None

    def _move(self, step):
        if self._popup is None:
            self._open_all()
        else:
            current = self._list.curselection()
            index = (current[0] if current else 0) + step
            index = max(0, min(index, self._list.size() - 1))
            self._list.selection_clear(0, tk.END)
            self._list.selection_set(index)
            self._list.see(index)
        return "break"

    def _pick(self):
        current = self._list.curselection()
        if current:
            self.set(self._list.get(current[0]))

    def _click(self, event):
        self._list.selection_clear(0, tk.END)
        self._list.selection_set(self._list.nearest(event.y))
        self._pick()
        return "break"

    def _enter(self, event):
        if self._popup is not None:
            self._pick()
            return "break"

    def _tab(self):
        if self._popup is not None and self.strict and self.entry.get() and not self.get():
            self._pick()
        self._close()


def form_dialog(parent, title, fields, on_save):
    """Small pop-up form. fields: list of (label, widget_factory)."""
    popup = ctk.CTkToplevel(parent)
    popup.title(title)
    popup.configure(fg_color=BG)
    popup.transient(parent)
    box = card(popup, title)
    box.pack(fill="both", expand=True, padx=16, pady=16)
    widgets = []
    for row, (text, factory) in enumerate(fields, start=1):
        label(box, text, row)
        widget = factory(box)
        widget.grid(row=row, column=1, sticky="ew", padx=(0, 8), pady=6)
        widgets.append(widget)

    def close():
        popup.destroy()
        if isinstance(parent, ctk.CTkToplevel) and parent.transient():
            parent.grab_set()

    def save():
        try:
            if on_save(*[w.get().strip() for w in widgets]) is not False:
                close()
        except Exception as error:
            messagebox.showerror("Database Error", str(error), parent=popup)

    button(box, "Save", save).grid(
        row=len(fields) + 1, column=1, sticky="e", padx=(0, 8), pady=(10, 14))
    popup.protocol("WM_DELETE_WINDOW", close)
    extra = 170 if any(isinstance(w, SuggestField) for w in widgets) else 0
    popup.geometry(f"480x{150 + 46 * len(fields) + extra}")
    bring_forward(popup)
    popup.after(200, popup.grab_set)
    return box
