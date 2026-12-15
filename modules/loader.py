import json
import os


def load_questions(path="questions.json"):
    """Загружает банк вопросов и проверяет обязательные поля."""
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        bank = json.load(f)
    return validate_questions(bank)


def validate_questions(bank):
    """Удаляет вопросы без обязательных полей id/stem/answer."""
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


def save_json(data, path="questions.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_settings(path="settings.json"):
    if not os.path.exists(path):
        return {"shuffle": True, "timer_minutes": 180}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_settings(settings, path="settings.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(settings, f, ensure_ascii=False, indent=2)


def load_stats(path="stats.json"):
    """Загружает сохранённую статистику между запусками."""
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_stats(stats, path="stats.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)