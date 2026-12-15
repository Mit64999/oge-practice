import random
from modules.loader import load_questions, save_stats
from modules.generator import has_generator, generate_questions


class QuizEngine:
    def __init__(self, data_path="questions.json", stats_path="stats.json"):
        self.bank = load_questions(data_path)
        self.stats_path = stats_path
        self.current_subject = None
        self.questions = []
        self.index = 0
        self.correct_count = 0
        self.wrong_questions = []
        self.history = {}
        self.shuffle = True
        self.generated_mode = False

    def load_subject(self, subject_key, use_generator=False):
        self.current_subject = subject_key
        self.generated_mode = use_generator and has_generator(subject_key)

        if self.generated_mode:
            self.questions = generate_questions(subject_key, count=7)
        else:
            self.questions = [dict(q) for q in self.bank[subject_key]["questions"]]
            if self.shuffle:
                random.shuffle(self.questions)

        self.index = 0
        self.correct_count = 0
        self.wrong_questions = []

    def load_mistakes(self, subject_key):
        if subject_key not in self.history:
            return False
        wrong = self.history[subject_key].get("wrong", [])
        if not wrong:
            return False
        self.current_subject = subject_key
        self.questions = [dict(q) for q in wrong]
        self.index = 0
        self.correct_count = 0
        self.wrong_questions = []
        self.generated_mode = False
        return True

    def current_question(self):
        if self.index < len(self.questions):
            return self.questions[self.index]
        return None

    def submit_answer(self, user_answer: str) -> bool:
        q = self.current_question()
        if not q:
            return False
        user_norm = self._normalize(user_answer)
        correct_norm = self._normalize(q["answer"])
        is_correct = (user_norm == correct_norm)
        if is_correct:
            self.correct_count += 1
        else:
            self.wrong_questions.append(q)
        self.index += 1
        return is_correct

    @staticmethod
    def _normalize(text: str) -> str:
        return text.strip().lower().replace(" ", "").replace("ё", "е")

    def is_finished(self):
        return self.index >= len(self.questions)

    def score(self):
        return self.correct_count, len(self.questions)

    def finish_quiz(self):
        if self.current_subject:
            # В режиме генерации не перезаписываем историю банка,
            # но фиксируем статистику по предмету
            self.history[self.current_subject] = {
                "correct": self.correct_count,
                "total": len(self.questions),
                "wrong": self.wrong_questions,
                "generated": self.generated_mode
            }
            save_stats(self.history, self.stats_path)