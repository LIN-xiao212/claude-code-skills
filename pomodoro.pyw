"""
Pomodoro Timer - Native Windows Desktop App
Python + customtkinter + tkinter Canvas
Run: pythonw pomodoro.pyw  (no console)
"""
import json
import math
import os
import sys
import time
import winsound
from pathlib import Path

import customtkinter as ctk

# ── Config ───────────────────────────────────────────────
APP_NAME = "Pomodoro"
CONFIG_DIR = Path(os.environ.get("APPDATA", ".")) / APP_NAME
CONFIG_FILE = CONFIG_DIR / "settings.json"
CONFIG_DIR.mkdir(parents=True, exist_ok=True)

DEFAULTS = {
    "work_minutes": 25,
    "short_break_minutes": 5,
    "long_break_minutes": 15,
    "long_break_interval": 4,
    "auto_start_break": True,
    "auto_start_work": False,
    "sound_enabled": True,
    "always_on_top": False,
}

# ── Settings Persistence ─────────────────────────────────
def load_settings():
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            return {**DEFAULTS, **data}
        except Exception:
            pass
    return {**DEFAULTS}

def save_settings(s):
    try:
        CONFIG_FILE.write_text(json.dumps(s, indent=2), encoding="utf-8")
    except Exception:
        pass

# ── Color Theme ──────────────────────────────────────────
CLR_BG         = "#0f0f1a"
CLR_SURFACE    = "#1a1a2e"
CLR_SURFACE2   = "#16213e"
CLR_TEXT       = "#e0e0e0"
CLR_TEXT_DIM   = "#888888"
CLR_ACCENT     = "#ff6347"   # tomato red
CLR_BREAK      = "#4ecdc4"   # teal
CLR_RING_BG    = "#1e1e3a"
CLR_DOT_EMPTY  = "#2a2a4a"

FONT_MONO = ("Consolas", 50)
FONT_LABEL = ("Microsoft YaHei UI", 12)
FONT_BTN = ("Microsoft YaHei UI", 14)

# ── Main Application ─────────────────────────────────────
class PomodoroApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ── Settings ──
        self.settings = load_settings()

        # ── State ──
        self.timer_state = "IDLE"  # IDLE | WORK_RUNNING | WORK_PAUSED | BREAK_RUNNING | BREAK_PAUSED
        self.session_type = "work"
        self.end_timestamp = 0.0
        self.remaining_ms = 0.0
        self.completed_sessions = 0
        self.tick_after_id = None

        # ── Window Setup ──
        self.title("Pomodoro Timer")
        self.geometry("420x600")
        self.resizable(False, False)
        self.configure(fg_color=CLR_BG)
        self.attributes("-topmost", self.settings["always_on_top"])
        self.protocol("WM_DELETE_WINDOW", self.on_close)

        # Center window
        self.update_idletasks()
        w, h = 420, 600
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

        # ── Build UI ──
        self._build_titlebar()
        self._build_timer()
        self._build_mode_tabs()
        self._build_controls()
        self._build_session_dots()
        self._build_settings()

        # ── Keyboard ──
        self.bind("<space>", lambda e: self.on_start())
        self.bind("<KeyPress-r>", lambda e: self.on_reset())
        self.bind("<KeyPress-w>", lambda e: self.switch_mode("work"))
        self.bind("<KeyPress-b>", lambda e: self.switch_mode("break"))
        self.bind("<Escape>", lambda e: self.hide_settings())
        self.bind("<KeyPress-s>", lambda e: self.toggle_settings())

        # ── Init ──
        self.apply_theme()
        self.update_display()
        self.update_button_state()
        self.update_mode_tabs()
        self.update_session_dots()

        # Focus for keyboard
        self.focus_set()

    # ── Titlebar ──────────────────────────────────────
    def _build_titlebar(self):
        bar = ctk.CTkFrame(self, height=36, fg_color="#0a0a14", corner_radius=0)
        bar.pack(fill="x", side="top")
        bar.pack_propagate(False)

        title = ctk.CTkLabel(bar, text="Pomodoro Timer", font=("Microsoft YaHei UI", 11),
                             text_color=CLR_TEXT_DIM)
        title.pack(side="left", padx=14)

        self.btn_pin = ctk.CTkButton(bar, text="[^]", width=30, height=28,
                                      fg_color="transparent", hover_color="#2a2a4a",
                                      font=("Consolas", 12), text_color=CLR_TEXT_DIM,
                                      command=self.toggle_always_on_top)
        self.btn_pin.pack(side="right", padx=2)

        btn_min = ctk.CTkButton(bar, text="_", width=30, height=28,
                                 fg_color="transparent", hover_color="#2a2a4a",
                                 font=("Consolas", 12), text_color=CLR_TEXT_DIM,
                                 command=lambda: self.iconify())
        btn_min.pack(side="right")

        btn_close = ctk.CTkButton(bar, text="X", width=30, height=28,
                                   fg_color="transparent", hover_color="#e74c3c",
                                   font=("Consolas", 12, "bold"), text_color=CLR_TEXT_DIM,
                                   command=self.on_close)
        btn_close.pack(side="right")

    # ── Timer Circle ──────────────────────────────────
    def _build_timer(self):
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(pady=(20, 0))

        self.canvas_size = 280
        self.circle_cx = self.canvas_size / 2
        self.circle_cy = self.canvas_size / 2
        self.circle_r = 115

        self.canvas = ctk.CTkCanvas(container, width=self.canvas_size, height=self.canvas_size,
                                     bg=CLR_BG, highlightthickness=0)
        self.canvas.pack()

        # Background ring
        x1 = self.circle_cx - self.circle_r
        y1 = self.circle_cy - self.circle_r
        x2 = self.circle_cx + self.circle_r
        y2 = self.circle_cy + self.circle_r
        self.canvas.create_oval(x1, y1, x2, y2, outline=CLR_RING_BG, width=9, tags="ring_bg")

        # Progress arc (drawn dynamically)
        self.arc_id = self.canvas.create_arc(x1 - 2, y1 - 2, x2 + 2, y2 + 2,
                                              outline=CLR_ACCENT, width=9,
                                              style="arc", start=90, extent=0,
                                              tags="progress")

        # Timer text (overlay on canvas)
        self.timer_text = ctk.CTkLabel(container, text="25:00", font=("Consolas", 52, "bold"),
                                        text_color=CLR_TEXT)
        self.timer_text.place(relx=0.5, rely=0.5, anchor="center")

    def update_arc(self, progress):
        """Update the circular progress arc. progress in [0, 1]"""
        if progress <= 0.001:
            self.canvas.itemconfig("progress", extent=0)
        else:
            extent = -progress * 359.9  # negative = clockwise in tkinter
            self.canvas.itemconfig("progress", extent=extent)

    # ── Mode Tabs ─────────────────────────────────────
    def _build_mode_tabs(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(pady=(16, 0))

        self.btn_work = ctk.CTkButton(frame, text=">>  Focus", width=110, height=36,
                                       corner_radius=20, font=FONT_BTN,
                                       command=lambda: self.switch_mode("work"))
        self.btn_work.pack(side="left", padx=4)

        self.btn_break = ctk.CTkButton(frame, text="Break", width=110, height=36,
                                        corner_radius=20, font=FONT_BTN,
                                        command=lambda: self.switch_mode("break"))
        self.btn_break.pack(side="left", padx=4)

    # ── Control Buttons ───────────────────────────────
    def _build_controls(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(pady=(16, 0))

        self.btn_start = ctk.CTkButton(frame, text="Start", width=140, height=44,
                                        corner_radius=28, font=("Microsoft YaHei UI", 15, "bold"),
                                        command=self.on_start)
        self.btn_start.pack(side="left", padx=6)

        self.btn_reset = ctk.CTkButton(frame, text="Reset", width=90, height=44,
                                        corner_radius=28, font=FONT_BTN,
                                        fg_color="transparent", border_width=1,
                                        border_color="#555555", hover_color="#2a2a4a",
                                        text_color=CLR_TEXT_DIM,
                                        command=self.on_reset)
        self.btn_reset.pack(side="left", padx=6)

    # ── Session Dots ──────────────────────────────────
    def _build_session_dots(self):
        self.session_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.session_frame.pack(pady=(18, 0))

        self.session_label = ctk.CTkLabel(self.session_frame, text="Session 0 / 4",
                                           font=FONT_LABEL, text_color=CLR_TEXT_DIM)
        self.session_label.pack()

        self.dots_frame = ctk.CTkFrame(self.session_frame, fg_color="transparent")
        self.dots_frame.pack(pady=(6, 0))

        self.dot_labels = []

    # ── Settings Panel ────────────────────────────────
    def _build_settings(self):
        self.btn_settings = ctk.CTkButton(self, text="Settings", width=100, height=32,
                                           corner_radius=20, font=("Microsoft YaHei UI", 11),
                                           fg_color="transparent", border_width=1,
                                           border_color="#555555", hover_color="#2a2a4a",
                                           text_color=CLR_TEXT_DIM,
                                           command=self.toggle_settings)
        self.btn_settings.pack(pady=(12, 0))

        # Settings panel (hidden by default)
        self.settings_panel = ctk.CTkFrame(self, fg_color=CLR_SURFACE,
                                            corner_radius=14, border_width=1,
                                            border_color="#2a2a4a")

        # Init dicts BEFORE adding rows
        self.setting_entries = {}
        self.setting_labels = {}
        self.toggle_vars = {}

        # Duration settings
        self._add_setting_row("Work (min):", "work", 1, 120)
        self._add_setting_row("Short Break (min):", "short_break", 1, 60)
        self._add_setting_row("Long Break (min):", "long_break", 1, 60)
        self._add_setting_row("Long Break Every:", "interval", 1, 10)

        # Toggles
        self.toggle_auto_break = self._add_toggle("Auto-start Break")
        self.toggle_auto_work = self._add_toggle("Auto-start Focus")
        self.toggle_sound = self._add_toggle("Sound Alert")

        # Bottom buttons
        btn_row = ctk.CTkFrame(self.settings_panel, fg_color="transparent")
        btn_row.pack(fill="x", pady=(12, 0))

        ctk.CTkButton(btn_row, text="Cancel", width=70, height=32, corner_radius=20,
                       fg_color="transparent", border_width=1, border_color="#555555",
                       hover_color="#2a2a4a", font=("Microsoft YaHei UI", 11),
                       text_color=CLR_TEXT_DIM,
                       command=self.hide_settings).pack(side="right", padx=4)
        ctk.CTkButton(btn_row, text="Save", width=70, height=32, corner_radius=20,
                       font=("Microsoft YaHei UI", 11),
                       command=self.on_save_settings).pack(side="right", padx=4)

    def _add_setting_row(self, label, key, vmin, vmax):
        row = ctk.CTkFrame(self.settings_panel, fg_color="transparent")
        row.pack(fill="x", pady=3)

        lbl = ctk.CTkLabel(row, text=label, font=("Microsoft YaHei UI", 12), text_color="#cccccc")
        lbl.pack(side="left")

        var = ctk.StringVar()
        entry = ctk.CTkEntry(row, width=70, height=30, textvariable=var,
                              fg_color=CLR_BG, border_color="#333355",
                              font=("Consolas", 13), justify="center")
        entry.pack(side="right")
        self.setting_entries[key] = var
        self.setting_labels[key] = label

    def _add_toggle(self, label):
        row = ctk.CTkFrame(self.settings_panel, fg_color="transparent")
        row.pack(fill="x", pady=3)

        lbl = ctk.CTkLabel(row, text=label, font=("Microsoft YaHei UI", 12), text_color="#cccccc")
        lbl.pack(side="left")

        var = ctk.BooleanVar()
        sw = ctk.CTkSwitch(row, variable=var, text="", width=44)
        sw.pack(side="right")
        self.toggle_vars[label] = var
        return var

    def toggle_settings(self):
        if self.settings_panel.winfo_ismapped():
            self.hide_settings()
        else:
            self.show_settings()

    def show_settings(self):
        self._populate_settings_ui()
        self.settings_panel.pack(pady=(10, 0), padx=30, fill="x", ipady=12)
        # Scroll to make room
        self.geometry("420x780")
        self.update_idletasks()
        # Re-center
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"420x780+{(sw-420)//2}+{(sh-780)//2}")

    def hide_settings(self):
        self.settings_panel.pack_forget()
        self.geometry("420x600")
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"420x600+{(sw-420)//2}+{(sh-600)//2}")
        self.focus_set()

    def _populate_settings_ui(self):
        self.setting_entries["work"].set(str(self.settings["work_minutes"]))
        self.setting_entries["short_break"].set(str(self.settings["short_break_minutes"]))
        self.setting_entries["long_break"].set(str(self.settings["long_break_minutes"]))
        self.setting_entries["interval"].set(str(self.settings["long_break_interval"]))
        self.toggle_vars["Auto-start Break"].set(self.settings["auto_start_break"])
        self.toggle_vars["Auto-start Focus"].set(self.settings["auto_start_work"])
        self.toggle_vars["Sound Alert"].set(self.settings["sound_enabled"])

    def on_save_settings(self):
        try:
            self.settings["work_minutes"] = max(1, min(120, int(self.setting_entries["work"].get() or "25")))
        except ValueError:
            self.settings["work_minutes"] = 25
        try:
            self.settings["short_break_minutes"] = max(1, min(60, int(self.setting_entries["short_break"].get() or "5")))
        except ValueError:
            self.settings["short_break_minutes"] = 5
        try:
            self.settings["long_break_minutes"] = max(1, min(60, int(self.setting_entries["long_break"].get() or "15")))
        except ValueError:
            self.settings["long_break_minutes"] = 15
        try:
            self.settings["long_break_interval"] = max(1, min(10, int(self.setting_entries["interval"].get() or "4")))
        except ValueError:
            self.settings["long_break_interval"] = 4

        self.settings["auto_start_break"] = self.toggle_vars["Auto-start Break"].get()
        self.settings["auto_start_work"] = self.toggle_vars["Auto-start Focus"].get()
        self.settings["sound_enabled"] = self.toggle_vars["Sound Alert"].get()

        save_settings(self.settings)
        self.attributes("-topmost", self.settings["always_on_top"])
        self.update_pin_button()

        self.hide_settings()
        if self.timer_state == "IDLE":
            self.update_display()
        self.update_session_dots()

    # ── Helper: Duration ──────────────────────────────
    def get_duration_ms(self):
        if self.session_type == "work":
            return self.settings["work_minutes"] * 60 * 1000
        n = self.settings["long_break_interval"]
        if self.completed_sessions > 0 and self.completed_sessions % n == 0:
            return self.settings["long_break_minutes"] * 60 * 1000
        return self.settings["short_break_minutes"] * 60 * 1000

    def get_duration_label(self):
        if self.session_type == "work":
            return "Focus"
        n = self.settings["long_break_interval"]
        if self.completed_sessions > 0 and self.completed_sessions % n == 0:
            return "Long Break"
        return "Short Break"

    # ── Timer Logic ───────────────────────────────────
    def on_start(self):
        if self.timer_state.endswith("RUNNING"):
            # Pause
            self.remaining_ms = max(0.0, self.end_timestamp - time.time() * 1000.0)
            self.timer_state = self.timer_state.replace("RUNNING", "PAUSED")
            self.stop_tick()
        elif self.timer_state.endswith("PAUSED"):
            # Resume
            self.end_timestamp = time.time() * 1000.0 + self.remaining_ms
            self.timer_state = self.timer_state.replace("PAUSED", "RUNNING")
            self.start_tick()
        else:
            # Start fresh
            self.remaining_ms = self.get_duration_ms()
            self.end_timestamp = time.time() * 1000.0 + self.remaining_ms
            self.timer_state = ("WORK_RUNNING" if self.session_type == "work"
                          else "BREAK_RUNNING")
            self.start_tick()

        self.update_display()
        self.update_button_state()

    def on_reset(self):
        self.stop_tick()
        self.timer_state = "IDLE"
        self.session_type = "work"
        self.remaining_ms = self.get_duration_ms()
        self.end_timestamp = 0.0
        self.apply_theme()
        self.update_display()
        self.update_button_state()
        self.update_mode_tabs()

    def start_tick(self):
        self.stop_tick()
        self._tick()

    def stop_tick(self):
        if self.tick_after_id is not None:
            self.after_cancel(self.tick_after_id)
            self.tick_after_id = None

    def _tick(self):
        if self.timer_state.endswith("RUNNING"):
            remaining = max(0.0, self.end_timestamp - time.time() * 1000.0)
            if remaining <= 0:
                self.on_timer_complete()
                return
            self.update_display()
        self.tick_after_id = self.after(100, self._tick)

    def on_timer_complete(self):
        self.stop_tick()

        # Flash effect
        orig = self.timer_text.cget("text_color")
        self.timer_text.configure(text_color=CLR_BREAK if self.session_type == "work" else CLR_ACCENT)
        self.after(400, lambda: self.timer_text.configure(text_color=CLR_TEXT))

        # Sound
        if self.settings["sound_enabled"]:
            try:
                winsound.MessageBeep(winsound.MB_ICONASTERISK)
            except Exception:
                pass

        if self.session_type == "work":
            self.completed_sessions += 1
            self.update_session_dots()

            if self.settings["auto_start_break"]:
                self.session_type = "break"
                self.remaining_ms = self.get_duration_ms()
                self.end_timestamp = time.time() * 1000.0 + self.remaining_ms
                self.timer_state = "BREAK_RUNNING"
                self.apply_theme()
                self.update_mode_tabs()
                self.start_tick()
                self.update_display()
            else:
                self.timer_state = "IDLE"
                self.session_type = "break"
                self.apply_theme()
                self.update_button_state()
                self.update_mode_tabs()
                self.update_display()
        else:
            if self.settings["auto_start_work"]:
                self.session_type = "work"
                self.remaining_ms = self.get_duration_ms()
                self.end_timestamp = time.time() * 1000.0 + self.remaining_ms
                self.timer_state = "WORK_RUNNING"
                self.apply_theme()
                self.update_mode_tabs()
                self.start_tick()
                self.update_display()
            else:
                self.timer_state = "IDLE"
                self.session_type = "work"
                self.apply_theme()
                self.update_button_state()
                self.update_mode_tabs()
                self.update_display()

    # ── Display Update ────────────────────────────────
    def update_display(self):
        total = self.get_duration_ms()

        if self.timer_state.endswith("RUNNING"):
            remaining = max(0.0, self.end_timestamp - time.time() * 1000.0)
        elif self.timer_state.endswith("PAUSED"):
            remaining = self.remaining_ms
        else:
            remaining = total

        total_sec = math.ceil(remaining / 1000.0)
        mins = total_sec // 60
        secs = total_sec % 60
        self.timer_text.configure(text=f"{mins:02d}:{secs:02d}")

        if total > 0:
            progress = (total - remaining) / total
            self.update_arc(progress)

        label = self.get_duration_label()
        self.title(f"{mins:02d}:{secs:02d} - {label} | Pomodoro")

    def update_button_state(self):
        if self.timer_state.endswith("RUNNING"):
            self.btn_start.configure(text="Pause", fg_color="#f39c12", hover_color="#e67e22")
        elif self.timer_state.endswith("PAUSED"):
            self.btn_start.configure(text="Resume", fg_color="#f39c12", hover_color="#e67e22")
        else:
            self.btn_start.configure(text="Start", fg_color=CLR_ACCENT, hover_color="#e55540")

    # ── Mode Tabs ─────────────────────────────────────
    def switch_mode(self, mode):
        if self.timer_state != "IDLE":
            return
        self.session_type = mode
        self.remaining_ms = self.get_duration_ms()
        self.apply_theme()
        self.update_mode_tabs()
        self.update_display()
        self.update_button_state()

    def update_mode_tabs(self):
        if self.session_type == "work":
            self.btn_work.configure(fg_color="#2a1520", border_color=CLR_ACCENT,
                                     text_color=CLR_ACCENT, border_width=1)
            self.btn_break.configure(fg_color=CLR_SURFACE2, border_color=CLR_SURFACE2,
                                      text_color=CLR_TEXT_DIM, border_width=1)
            self.btn_work.configure(text=">>  Focus")
        else:
            label = "Long Break" if (self.completed_sessions > 0 and
                     self.completed_sessions % self.settings["long_break_interval"] == 0) else "Break"
            self.btn_break.configure(fg_color="#152a28", border_color=CLR_BREAK,
                                      text_color=CLR_BREAK, border_width=1)
            self.btn_work.configure(fg_color=CLR_SURFACE2, border_color=CLR_SURFACE2,
                                     text_color=CLR_TEXT_DIM, border_width=1)
            self.btn_break.configure(text=label)

    # ── Session Dots ──────────────────────────────────
    def update_session_dots(self):
        n = self.settings["long_break_interval"]
        mod = self.completed_sessions % n
        current = n if (mod == 0 and self.completed_sessions > 0) else mod

        # Clear old dots
        for lbl in self.dot_labels:
            lbl.destroy()
        self.dot_labels.clear()

        for i in range(n):
            color = CLR_ACCENT if i < current else CLR_DOT_EMPTY
            if self.session_type == "break" or self.timer_state.startswith("BREAK"):
                color = CLR_BREAK if i < current else CLR_DOT_EMPTY
            dot = ctk.CTkLabel(self.dots_frame, text="", width=12, height=12,
                                fg_color=color, corner_radius=6, text_color=color)
            dot.pack(side="left", padx=4)
            self.dot_labels.append(dot)

        self.session_label.configure(text=f"Session {current} / {n}")

    # ── Theme ─────────────────────────────────────────
    def apply_theme(self):
        if self.session_type == "break" or self.timer_state.startswith("BREAK"):
            self.canvas.itemconfig("progress", outline=CLR_BREAK)
        else:
            self.canvas.itemconfig("progress", outline=CLR_ACCENT)

    # ── Always on Top ─────────────────────────────────
    def toggle_always_on_top(self):
        self.settings["always_on_top"] = not self.settings["always_on_top"]
        self.attributes("-topmost", self.settings["always_on_top"])
        save_settings(self.settings)
        self.update_pin_button()

    def update_pin_button(self):
        if self.settings["always_on_top"]:
            self.btn_pin.configure(text_color=CLR_ACCENT, text="[^]")
        else:
            self.btn_pin.configure(text_color=CLR_TEXT_DIM, text="[^]")

    # ── Close ─────────────────────────────────────────
    def on_close(self):
        self.stop_tick()
        self.destroy()


# ── Run ───────────────────────────────────────────────────
if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")
    app = PomodoroApp()
    app.mainloop()
