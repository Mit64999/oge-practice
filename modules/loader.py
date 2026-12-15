import json
import os
import sys


def get_base_dir():
    """Папка, где лежит exe (в сборке) или main.py (в исходниках)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resource_path(filename):
    """Ищет файл: рядом с exe → в _MEIPASS → рядом со скриптом."""
    base = get_base_dir()
    candidates = [os.path.join(base, filename)]
    if hasattr(sys, "_MEIPASS"):
        candidates.append(os.path.join(sys._MEIPASS, filename))
    candidates.append(os.path.join(os.getcwd(), filename))
    for c in candidates:
        if os.path.exists(c):
            return c
    return candidates[0]


def data_path(filename):
    """Путь для записи (stats.json, settings.json) — рядом с exe/скриптом."""
    return os.path.join(get_base_dir(), filename)


def load_questions(path=None):
    path = path or resource_path("questions.json")
    if not os.path.exists(path):
        print(f"[WARN] questions.json не найден: {path}")
        return {}
    with open(path, "r", encoding="utf-8") as f:
        bank = json.load(f)
    return validate_questions(bank)


def validate_questions(bank):
    required = ("id", "stem", "answer")
    for key, info in bank.items():
        valid = []
        for q in info.get("questions", []):
            if all(k in q and str(q[k]).strip() for k in required):
                valid.append(q)
            else:
                print(f"[WARN] Пропущен вопрос в '{key}': {q}")
        info["questions"] = valid
    return bank


def save_json(data, path=None):
    path = path or data_path("questions.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_settings(path=None):
    path = path or data_path("settings.json")
    if not os.path.exists(path):
        return {"shuffle": True, "timer_minutes": 180}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_settings(settings, path=None):
    path = path or data_path("settings.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(settings, f, ensure_ascii=False, indent=2)


def load_stats(path=None):
    path = path or data_path("stats.json")
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_stats(stats, path=None):
    path = path or data_path("stats.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)