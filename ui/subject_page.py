import tkinter as tk
from ui import theme
from modules.generator import has_generator


def build_subject_screen(app):
    for w in app.root.winfo_children():
        w.destroy()

    header = tk.Frame(app.root, bg=theme.BG)
    header.pack(fill="x", pady=(20, 10))
    tk.Label(header, text="ВЫБЕРИТЕ ПРЕДМЕТ", font=theme.FONT_TITLE,
             bg=theme.BG, fg=theme.PRIMARY).pack()
    tk.Label(header, text="банк вопросов или генератор", font=theme.FONT_SMALL,
             bg=theme.BG, fg=theme.MUTED).pack(pady=(2, 0))

    grid = tk.Frame(app.root, bg=theme.BG)
    grid.pack(pady=10)

    for i, (key, info) in enumerate(app.engine.bank.items()):
        color = theme.SUBJECT_COLORS.get(key, theme.PRIMARY)
        card = tk.Frame(grid, bg=theme.CARD, highlightbackground=color,
                        highlightthickness=2, padx=14, pady=12)
        card.grid(row=i // 3, column=i % 3, padx=10, pady=10, sticky="nsew")

        tk.Label(card, text=info["name"].upper(), font=("Segoe UI", 12, "bold"),
                 bg=theme.CARD, fg=color).pack(pady=(0, 10))

        b1 = tk.Button(card, text=" БАНК", width=14,
                       command=lambda k=key: app.start_quiz(k, False))
        b1.pack(pady=3)
        theme.style_button(b1, primary=True)

        if has_generator(key):
            b2 = tk.Button(card, text=" ГЕНЕРАТОР", width=14,
                           command=lambda k=key: app.start_quiz(k, True))
            b2.pack(pady=3)
            theme.style_button(b2, accent=True)

    nav = tk.Frame(app.root, bg=theme.BG)
    nav.pack(pady=20)
    for text, cmd in [(" СТАТИСТИКА", app.build_stats_screen),
                      (" НАСТРОЙКИ", app.build_settings_screen),
                      (" В МЕНЮ", app.build_home_screen)]:
        b = tk.Button(nav, text=text, width=18, command=cmd)
        b.pack(side="left", padx=6)
        theme.style_button(b, primary=False)

    tk.Label(app.root, text="Esc — назад в меню", font=theme.FONT_SMALL,
             bg=theme.BG, fg=theme.DIM).pack(side="bottom", pady=5)