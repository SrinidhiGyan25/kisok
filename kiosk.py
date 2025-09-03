# kiosk_window.py
import tkinter as tk
from tkinter import messagebox

# ---------- Developer settings ----------
WINDOW_WIDTH  = 1280
WINDOW_HEIGHT = 720
WINDOW_X      = 100
WINDOW_Y      = 100
ALWAYS_ON_TOP = True

# Secret hotkeys (for you only)
SECRET_TOGGLE_EDIT = "<Control-Shift-E>"   # toggles edit mode (adds border + resizable)
SECRET_QUIT        = "<Control-Shift-Q>"   # safe quit
SECRET_RELOCATE    = "<Control-Shift-R>"   # re-apply geometry
# ----------------------------------------

class KioskApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # base geometry
        self.apply_geometry()

        # kiosk look: no title bar / buttons
        self.overrideredirect(True)

        # top-most
        self.attributes("-topmost", ALWAYS_ON_TOP)

        # block default window close
        self.protocol("WM_DELETE_WINDOW", self.noop)

        # absorb common “close” combos
        self.bind_all("<Alt-F4>", self.noop)
        self.bind_all("<Escape>", self.noop)         # remove if you want Esc allowed
        self.bind_all("<Control-w>", self.noop)
        self.bind_all("<Command-w>", self.noop)      # mac-style, harmless on Windows

        # developer-only controls
        self.bind_all(SECRET_TOGGLE_EDIT, self.toggle_edit_mode)
        self.bind_all(SECRET_QUIT, self.safe_quit)
        self.bind_all(SECRET_RELOCATE, lambda e: self.apply_geometry())

        # simple demo UI area (put your camera widget/viewer here)
        wrapper = tk.Frame(self, bg="#111111")
        wrapper.pack(fill="both", expand=True)

        lbl = tk.Label(wrapper, text="CAMERA VIEW HERE", fg="#ffffff", bg="#111111",
                       font=("Segoe UI", 24))
        lbl.pack(expand=True)

        # optional: disable right-click + selection inside app
        self.bind_all("<Button-3>", self.noop)

        # dragging window (when in edit mode) from any blank space:
        wrapper.bind("<ButtonPress-1>", self._start_move)
        wrapper.bind("<B1-Motion>", self._on_move)

        self._edit_mode = False
        self._drag = {"x": 0, "y": 0}

    def apply_geometry(self):
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{WINDOW_X}+{WINDOW_Y}")

    def noop(self, event=None):
        return "break"  # swallow the event

    def toggle_edit_mode(self, event=None):
        # Edit mode: add border, allow resize, not always-on-top (so you can configure)
        self._edit_mode = not self._edit_mode
        if self._edit_mode:
            self.overrideredirect(False)
            self.resizable(True, True)
            self.attributes("-topmost", False)
            self.title("Kiosk (EDIT MODE) – press Ctrl+Shift+E to lock, Ctrl+Shift+Q to quit")
        else:
            self.overrideredirect(True)
            self.resizable(False, False)
            self.attributes("-topmost", ALWAYS_ON_TOP)

    def safe_quit(self, event=None):
        # Optional confirmation so students can’t stumble into it
        if self._edit_mode:
            self.destroy()
        else:
            # ignore if not in edit mode
            return "break"

    def _start_move(self, event):
        if self._edit_mode and not self.overrideredirect():
            self._drag["x"] = event.x
            self._drag["y"] = event.y

    def _on_move(self, event):
        if self._edit_mode and not self.overrideredirect():
            x = self.winfo_x() + (event.x - self._drag["x"])
            y = self.winfo_y() + (event.y - self._drag["y"])
            self.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    app = KioskApp()
    app.mainloop()
