# ---------- ТЁМНАЯ НЕОНОВАЯ ПАЛИТРА ----------
BG = "#0d0f1a"
BG_ALT = "#111528"
CARD = "#161a2b"
CARD_HOVER = "#1e2440"
BORDER = "#2a2f45"

TEXT = "#e8ecff"
MUTED = "#7a82a8"
DIM = "#4a5070"

PRIMARY = "#00e5ff"        # неоновый голубой
PRIMARY_HOVER = "#33ecff"
PRIMARY_DARK = "#0099b3"

ACCENT = "#ff2bd6"         # неоновый розовый
ACCENT_HOVER = "#ff5ce0"

SUCCESS = "#39ff88"        # неоновый зелёный
SUCCESS_HOVER = "#6bffa6"

DANGER = "#ff4d6d"         # неоновый красный
DANGER_HOVER = "#ff7089"

WARNING = "#ffb347"        # неоновый оранжевый

# Шрифты
FONT_TITLE = ("Segoe UI", 24, "bold")
FONT_SUBTITLE = ("Segoe UI", 13)
FONT_BODY = ("Segoe UI", 12)
FONT_BUTTON = ("Segoe UI", 11, "bold")
FONT_SMALL = ("Segoe UI", 9)
FONT_MONO = ("Consolas", 12)

# Неоновые цвета предметов
SUBJECT_COLORS = {
    "math": "#00e5ff",
    "informatics": "#b967ff",
    "physics": "#ffb347",
    "biology": "#39ff88",
    "history": "#ff4d6d",
    "geography": "#00ffc8",
    "social": "#ff2bd6",
}


def style_button(btn, primary=True, danger=False, accent=False):
    """Применяет неоновый стиль и hover-эффект к кнопке."""
    if danger:
        bg, fg, hover = DANGER, "#0d0f1a", DANGER_HOVER
    elif accent:
        bg, fg, hover = ACCENT, "#0d0f1a", ACCENT_HOVER
    elif primary:
        bg, fg, hover = PRIMARY, "#0d0f1a", PRIMARY_HOVER
    else:
        bg, fg, hover = CARD, TEXT, CARD_HOVER
    btn.configure(bg=bg, fg=fg, activebackground=hover, activeforeground=fg,
                  relief="flat", bd=0, highlightthickness=0,
                  font=FONT_BUTTON, cursor="hand2", padx=16, pady=9)
    btn.bind("<Enter>", lambda e: btn.configure(bg=hover))
    btn.bind("<Leave>", lambda e: btn.configure(bg=bg))
    return btn


def style_entry(entry):
    """Тёмное поле ввода с неоновой рамкой."""
    entry.configure(bg=CARD, fg=TEXT, insertbackground=PRIMARY,
                    relief="flat", highlightthickness=1,
                    highlightbackground=BORDER, highlightcolor=PRIMARY,
                    font=("Segoe UI", 13))
    return entry


def style_progressbar(pb):
    """Стилизация ttk.Progressbar под тёмную тему."""
    from tkinter import ttk
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except Exception:
        pass
    style.configure("Neon.Horizontal.TProgressbar",
                    background=PRIMARY, troughcolor=CARD,
                    bordercolor=BORDER, lightcolor=PRIMARY,
                    darkcolor=PRIMARY)
    pb.configure(style="Neon.Horizontal.TProgressbar")
    return pb