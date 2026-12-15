import tkinter as tk
from tkinter import messagebox, ttk
from ui import theme


def build_quiz_screen(app):
    for w in app.root.winfo_children():
        w.destroy()

    q = app.engine.current_question()
    if not q:
        app.show_result()
        return

    # Прогресс-бар
    app.progress = ttk.Progressbar(app.root, length=640, maximum=len(app.engine.questions))
    theme.style_progressbar(app.progress)
    app.progress.pack(pady=(18, 6))
    app.progress["value"] = app.engine.index

    # Верхняя строка
    top = tk.Frame(app.root, bg=theme.BG)
    top.pack(fill="x", padx=25, pady=4)
    tk.Label(top, text=f"ВОПРОС {app.engine.index + 1} / {len(app.engine.questions)}",
             font=("Segoe UI", 11, "bold"), bg=theme.BG, fg=theme.PRIMARY).pack(side="left")
    app.timer_label = tk.Label(top, text="", font=("Consolas", 12, "bold"),
                               bg=theme.BG, fg=theme.DANGER)
    app.timer_label.pack(side="right")

    # Карточка вопроса
    card = tk.Frame(app.root, bg=theme.CARD, highlightbackground=theme.BORDER,
                    highlightthickness=1, padx=25, pady=25)
    card.pack(pady=18, padx=30, fill="x")
    tk.Label(card, text=q["stem"], wraplength=640, justify="left",
             font=("Segoe UI", 14), bg=theme.CARD, fg=theme.TEXT).pack()

    # Поле ввода
    app.answer_entry = tk.Entry(app.root, width=42)
    theme.style_entry(app.answer_entry)
    app.answer_entry.pack(pady=18)
    app.answer_entry.bind("<Return>", lambda e: check_answer(app))
    app.answer_entry.focus()

    btn = tk.Button(app.root, text="ОТВЕТИТЬ", width=20, height=2,
                    command=lambda: check_answer(app))
    btn.pack(pady=5)
    theme.style_button(btn, primary=True)

    back = tk.Button(app.root, text="← НАЗАД К ПРЕДМЕТАМ", width=26,
                     command=app.stop_timer_and_subjects)
    back.pack(pady=5)
    theme.style_button(back, primary=False)

    tk.Label(app.root, text="Esc — назад  |  Enter — ответить",
             font=theme.FONT_SMALL, bg=theme.BG, fg=theme.DIM).pack(side="bottom", pady=5)

    app.start_timer()


def check_answer(app):
    user_ans = app.answer_entry.get()
    current_q = app.engine.current_question()
    is_correct = app.engine.submit_answer(user_ans)

    explanation = current_q.get("explanation", "")
    if is_correct:
        feedback = "✓ ВЕРНО"
    else:
        feedback = f"✗ НЕВЕРНО\nПравильный ответ: {current_q['answer']}"
    if explanation:
        feedback += f"\n\n💡 {explanation}"

    messagebox.showinfo("Результат", feedback)
    build_quiz_screen(app)