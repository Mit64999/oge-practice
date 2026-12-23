import tkinter as tk
from tkinter import messagebox, ttk

from modules.quiz import QuizEngine
from modules.loader import load_settings, save_settings, load_stats
from ui import theme
from ui.subject_page import build_subject_screen
from ui.quiz_page import build_quiz_screen


class OGEApp:
    def __init__(self):
        self.root = tk.Tk()  # главное окно
        self.root.geometry("920x700")  # размер
        self.root.configure(bg=theme.BG)  # тёмный фон

        self.engine = QuizEngine("questions.json", "stats.json")
        self.engine.history = load_stats("stats.json")
        self.settings = load_settings("settings.json")
        self.engine.shuffle = self.settings.get("shuffle", True)
        self.timer_minutes = self.settings.get("timer_minutes", 180)

        self.answer_entry = None  # поле ввода (создаётся в quiz_page)
        self.shuffle_var = None  # BooleanVar для чекбокса
        self.timer_label = None  # метка таймера
        self.timer_id = None  # id after() для отмены
        self.time_left = 0  # секунд осталось

        self.root.bind("<Escape>", lambda e: self.stop_timer_and_home())
        self.build_home_screen()

    # ---------- ТАЙМЕР ----------
    def start_timer(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        self.time_left = self.timer_minutes * 60
        self.update_timer()

    def update_timer(self):
        if self.time_left <= 0:
            messagebox.showinfo("Время вышло", "Время экзамена истекло")
            self.stop_timer()
            self.show_result()
            return
        mins, secs = divmod(self.time_left, 60)
        if self.timer_label:
            self.timer_label.config(text=f"⏱ {mins:02d}:{secs:02d}")
        self.time_left -= 1
        self.timer_id = self.root.after(1000, self.update_timer)

    def stop_timer(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

    def stop_timer_and_subjects(self):
        self.stop_timer()
        self.build_subject_screen()

    def stop_timer_and_home(self):
        self.stop_timer()
        self.build_home_screen()

    # ---------- ПРОКРУТКА ----------
    def make_scrollable(self):
        canvas = tk.Canvas(self.root, highlightthickness=0, bg=theme.BG)
        scroll = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=theme.BG)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return inner

    # ---------- 1. ГЛАВНОЕ МЕНЮ ----------
    def build_home_screen(self):
        self.stop_timer()
        for w in self.root.winfo_children():
            w.destroy()

        # Неоновая "вывеска"
        tk.Label(self.root, text=" ТРЕНАЖЁР ОГЭ ", font=("Segoe UI", 30, "bold"),
                 bg=theme.BG, fg=theme.PRIMARY).pack(pady=(45, 5))
        tk.Label(self.root, text="N E O N   E D I T I O N", font=("Consolas", 11),
                 bg=theme.BG, fg=theme.ACCENT).pack(pady=(0, 5))
        tk.Label(self.root, text="задания с краткими ответами • 7 предметов",
                 font=theme.FONT_SUBTITLE, bg=theme.BG, fg=theme.MUTED).pack(pady=5)

        frame = tk.Frame(self.root, bg=theme.BG)
        frame.pack(pady=30)
        items = [
            ("▶  НАЧАТЬ ТРЕНИРОВКУ", self.build_subject_screen, True, False, False),
            ("📊  СТАТИСТИКА", self.build_stats_screen, False, False, False),
            ("❌  РАБОТА НАД ОШИБКАМИ", self.build_mistakes_screen, False, False, False),
            ("⚙  НАСТРОЙКИ", self.build_settings_screen, False, False, False),
            ("ℹ  О ПРОГРАММЕ", self.build_about_screen, False, False, False),
            ("✖  ВЫХОД", self.root.quit, False, True, False),
        ]
        for text, cmd, primary, danger, accent in items:
            b = tk.Button(frame, text=text, width=30, height=2, command=cmd)
            b.pack(pady=6)
            theme.style_button(b, primary=primary, danger=danger, accent=accent)

        tk.Label(self.root, text="v4.0 • Python + Tkinter",
                 font=theme.FONT_SMALL, bg=theme.BG, fg=theme.DIM).pack(side="bottom", pady=10)

    # ---------- 2. ВЫБОР ПРЕДМЕТА ----------
    def build_subject_screen(self):
        self.stop_timer()
        build_subject_screen(self)

    # ---------- 3. ВИКТОРИНА ----------
    def start_quiz(self, subject_key, use_generator=False):
        self.engine.load_subject(subject_key, use_generator=use_generator)
        self.build_quiz_screen()

    def build_quiz_screen(self):
        build_quiz_screen(self)

    # ---------- 4. РЕЗУЛЬТАТ ----------
    def show_result(self):
        self.stop_timer()
        self.engine.finish_quiz()
        correct, total = self.engine.score()
        for w in self.root.winfo_children():
            w.destroy()

        inner = self.make_scrollable()
        mode = "🎲 ГЕНЕРАТОР" if self.engine.generated_mode else "📚 БАНК ВОПРОСОВ"

        tk.Label(inner, text="ТЕСТ ЗАВЕРШЁН", font=theme.FONT_TITLE,
                 bg=theme.BG, fg=theme.PRIMARY).pack(pady=20)
        tk.Label(inner, text=mode, font=theme.FONT_SMALL,
                 bg=theme.BG, fg=theme.ACCENT).pack()

        percent = int(100 * correct / total) if total else 0
        color = theme.SUCCESS if percent >= 80 else (theme.WARNING if percent >= 50 else theme.DANGER)

        tk.Label(inner, text=f"{correct} / {total}", font=("Segoe UI", 30, "bold"),
                 bg=theme.BG, fg=color).pack(pady=10)
        tk.Label(inner, text=f"{percent}%", font=("Consolas", 16, "bold"),
                 bg=theme.BG, fg=color).pack(pady=(0, 15))

        if self.engine.wrong_questions:
            tk.Label(inner, text="ОШИБКИ:", font=("Segoe UI", 12, "bold"),
                     bg=theme.BG, fg=theme.DANGER).pack(pady=10, anchor="w", padx=25)
            for q in self.engine.wrong_questions:
                card = tk.Frame(inner, bg=theme.CARD, highlightbackground=theme.DANGER,
                                highlightthickness=1, padx=14, pady=10)
                card.pack(fill="x", padx=25, pady=4)
                tk.Label(card, text=f"• {q['stem']}", wraplength=740, justify="left",
                         font=theme.FONT_BODY, bg=theme.CARD, fg=theme.TEXT).pack(anchor="w")
                tk.Label(card, text=f"→ {q['answer']}", font=("Segoe UI", 11, "bold"),
                         bg=theme.CARD, fg=theme.SUCCESS).pack(anchor="w", pady=(4, 0))
                if q.get("explanation"):
                    tk.Label(card, text=f"💡 {q['explanation']}", wraplength=740, justify="left",
                             font=theme.FONT_SMALL, bg=theme.CARD, fg=theme.MUTED).pack(anchor="w", pady=(2, 0))

        btns = tk.Frame(inner, bg=theme.BG)
        btns.pack(pady=20)
        if self.engine.wrong_questions:
            b = tk.Button(btns, text="🔁 ПОВТОРИТЬ ОШИБКИ", width=22, command=self.retry_mistakes)
            b.pack(side="left", padx=6); theme.style_button(b, primary=True)
        b = tk.Button(btns, text="К ПРЕДМЕТАМ", width=18, command=self.build_subject_screen)
        b.pack(side="left", padx=6); theme.style_button(b, primary=False)
        b = tk.Button(btns, text="🏠 В МЕНЮ", width=16, command=self.build_home_screen)
        b.pack(side="left", padx=6); theme.style_button(b, primary=False)

    def retry_mistakes(self):
        if not self.engine.wrong_questions:
            return
        self.engine.questions = [dict(q) for q in self.engine.wrong_questions]
        self.engine.index = 0
        self.engine.correct_count = 0
        self.engine.wrong_questions = []
        self.build_quiz_screen()

    # ---------- 5. СТАТИСТИКА ----------
    def build_stats_screen(self):
        self.stop_timer()
        for w in self.root.winfo_children():
            w.destroy()

        inner = self.make_scrollable()
        tk.Label(inner, text="СТАТИСТИКА", font=theme.FONT_TITLE,
                 bg=theme.BG, fg=theme.PRIMARY).pack(pady=20)

        if not self.engine.history:
            tk.Label(inner, text="Пока нет данных. Пройдите тест по любому предмету.",
                     font=theme.FONT_BODY, bg=theme.BG, fg=theme.MUTED).pack(pady=20)
        else:
            card = tk.Frame(inner, bg=theme.CARD, highlightbackground=theme.BORDER,
                            highlightthickness=1, padx=18, pady=18)
            card.pack(pady=10)
            headers = ["ПРЕДМЕТ", "ВЕРНО", "ВСЕГО", "%", "РЕЖИМ"]
            widths = [26, 10, 10, 8, 14]
            for c, h in enumerate(headers):
                tk.Label(card, text=h, width=widths[c], anchor="w",
                         font=("Segoe UI", 10, "bold"), bg=theme.CARD,
                         fg=theme.PRIMARY).grid(row=0, column=c, pady=6)
            tk.Frame(card, bg=theme.BORDER, height=1).grid(row=1, column=0, columnspan=5, sticky="we", pady=4)
            row = 2
            for key, stat in self.engine.history.items():
                name = self.engine.bank.get(key, {}).get("name", key)
                percent = int(100 * stat["correct"] / stat["total"]) if stat["total"] else 0
                color = theme.SUCCESS if percent >= 80 else (theme.WARNING if percent >= 50 else theme.DANGER)
                mode = "Генератор" if stat.get("generated") else "Банк"
                vals = [name, str(stat["correct"]), str(stat["total"]), f"{percent}%", mode]
                for c, v in enumerate(vals):
                    fg = color if c == 3 else theme.TEXT
                    tk.Label(card, text=v, width=widths[c], anchor="w",
                             font=theme.FONT_BODY, bg=theme.CARD, fg=fg).grid(row=row, column=c, pady=3)
                row += 1

        b = tk.Button(inner, text="← НАЗАД", width=18, command=self.build_home_screen)
        b.pack(pady=20); theme.style_button(b, primary=False)

    # ---------- 6. РАБОТА НАД ОШИБКАМИ ----------
    def build_mistakes_screen(self):
        self.stop_timer()
        for w in self.root.winfo_children():
            w.destroy()

        inner = self.make_scrollable()
        tk.Label(inner, text="РАБОТА НАД ОШИБКАМИ", font=theme.FONT_TITLE,
                 bg=theme.BG, fg=theme.DANGER).pack(pady=20)

        all_wrong = []
        for key, stat in self.engine.history.items():
            for q in stat.get("wrong", []):
                all_wrong.append((self.engine.bank.get(key, {}).get("name", key), q))

        if not all_wrong:
            tk.Label(inner, text="Ошибок нет — отличная работа! ✨", font=theme.FONT_BODY,
                     bg=theme.BG, fg=theme.SUCCESS).pack(pady=20)
        else:
            for subj, q in all_wrong:
                card = tk.Frame(inner, bg=theme.CARD, highlightbackground=theme.DANGER,
                                highlightthickness=1, padx=14, pady=10)
                card.pack(fill="x", padx=25, pady=4)
                tk.Label(card, text=f"[{subj}]", font=theme.FONT_SMALL,
                         bg=theme.CARD, fg=theme.ACCENT).pack(anchor="w")
                tk.Label(card, text=q["stem"], wraplength=740, justify="left",
                         font=theme.FONT_BODY, bg=theme.CARD, fg=theme.TEXT).pack(anchor="w")
                tk.Label(card, text=f"→ {q['answer']}", font=("Segoe UI", 11, "bold"),
                         bg=theme.CARD, fg=theme.SUCCESS).pack(anchor="w", pady=(4, 0))
                if q.get("explanation"):
                    tk.Label(card, text=f"💡 {q['explanation']}", wraplength=740, justify="left",
                             font=theme.FONT_SMALL, bg=theme.CARD, fg=theme.MUTED).pack(anchor="w", pady=(2, 0))

        b = tk.Button(inner, text="← НАЗАД", width=18, command=self.build_home_screen)
        b.pack(pady=20); theme.style_button(b, primary=False)

    # ---------- 7. НАСТРОЙКИ ----------
    def build_settings_screen(self):
        self.stop_timer()
        for w in self.root.winfo_children():
            w.destroy()

        tk.Label(self.root, text="НАСТРОЙКИ", font=theme.FONT_TITLE,
                 bg=theme.BG, fg=theme.PRIMARY).pack(pady=25)

        card = tk.Frame(self.root, bg=theme.CARD, highlightbackground=theme.BORDER,
                        highlightthickness=1, padx=30, pady=25)
        card.pack(pady=10)

        self.shuffle_var = tk.BooleanVar(value=self.engine.shuffle)
        tk.Checkbutton(card, text="Перемешивать вопросы", variable=self.shuffle_var,
                       font=theme.FONT_BODY, bg=theme.CARD, fg=theme.TEXT,
                       activebackground=theme.CARD, activeforeground=theme.PRIMARY,
                       selectcolor=theme.CARD).pack(pady=10, anchor="w")

        tk.Label(card, text="Время на тест (минут):", font=theme.FONT_BODY,
                 bg=theme.CARD, fg=theme.MUTED).pack(pady=(10, 5), anchor="w")
        self.timer_entry = tk.Entry(card, width=12)
        theme.style_entry(self.timer_entry)
        self.timer_entry.insert(0, str(self.timer_minutes))
        self.timer_entry.pack(pady=5, anchor="w")

        b = tk.Button(card, text="СОХРАНИТЬ", width=20, height=2, command=self.save_settings)
        b.pack(pady=15); theme.style_button(b, primary=True)

        b = tk.Button(self.root, text="← НАЗАД", width=18, command=self.build_home_screen)
        b.pack(pady=10); theme.style_button(b, primary=False)

    def save_settings(self):
        self.engine.shuffle = self.shuffle_var.get()
        try:
            self.timer_minutes = max(1, int(self.timer_entry.get()))
        except ValueError:
            self.timer_minutes = 180
        self.settings["shuffle"] = self.engine.shuffle
        self.settings["timer_minutes"] = self.timer_minutes
        save_settings(self.settings, "settings.json")
        tk.Label(self.root, text="✓ НАСТРОЙКИ СОХРАНЕНЫ", font=theme.FONT_SMALL,
                 bg=theme.BG, fg=theme.SUCCESS).pack(pady=5)

    # ---------- 8. О ПРОГРАММЕ ----------
    def build_about_screen(self):
        self.stop_timer()
        for w in self.root.winfo_children():
            w.destroy()

        tk.Label(self.root, text="О ПРОГРАММЕ", font=theme.FONT_TITLE,
                 bg=theme.BG, fg=theme.PRIMARY).pack(pady=25)

        card = tk.Frame(self.root, bg=theme.CARD, highlightbackground=theme.ACCENT,
                        highlightthickness=2, padx=30, pady=25)
        card.pack(pady=10)

        lines = [
            ("⚡ ТРЕНАЖЁР ОГЭ", theme.PRIMARY, ("Segoe UI", 14, "bold")),
            ("NEON EDITION", theme.ACCENT, ("Consolas", 11)),
            ("", theme.TEXT, theme.FONT_BODY),
            ("7 предметов • банк вопросов + генератор", theme.TEXT, theme.FONT_BODY),
            ("математика • информатика • физика", theme.MUTED, theme.FONT_SMALL),
            ("биология • история • география • обществознание", theme.MUTED, theme.FONT_SMALL),
            ("", theme.TEXT, theme.FONT_BODY),
            (" Генератор вопросов для всех предметов", theme.SUCCESS, theme.FONT_BODY),
            (" Банк вопросов ФИПИ", theme.SUCCESS, theme.FONT_BODY),
            (" Статистика и настройки сохраняются", theme.SUCCESS, theme.FONT_BODY),
            ("", theme.TEXT, theme.FONT_BODY),
            ("Python + Tkinter • v4.0", theme.DIM, theme.FONT_SMALL),
        ]
        for text, color, font in lines:
            tk.Label(card, text=text, font=font, bg=theme.CARD, fg=color).pack(pady=2)

        b = tk.Button(self.root, text="← НАЗАД", width=18, command=self.build_home_screen)
        b.pack(pady=20); theme.style_button(b, primary=False)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    OGEApp().run()