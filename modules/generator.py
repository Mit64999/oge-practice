import random
from math import gcd


# ---------- МАТЕМАТИКА ----------
def gen_math():
    kind = random.choice(["linear", "percent", "square", "average", "fraction", "pythagor"])

    if kind == "linear":
        a = random.randint(2, 9); b = random.randint(1, 20); x = random.randint(1, 15)
        c = a * x + b
        return _q(f"Решите уравнение: {a}x + {b} = {c}", str(x),
                  f"{a}x = {c - b}, x = {x}")

    if kind == "percent":
        total = random.choice([20, 40, 50, 60, 80, 100, 200])
        part = random.randint(1, total // 2)
        percent = round(part / total * 100)
        return _q(f"Сколько процентов составляет число {part} от числа {total}?",
                  str(percent), f"{part}/{total}×100% = {percent}%")

    if kind == "square":
        side = random.randint(2, 15); area = side * side
        return _q(f"Площадь квадрата равна {area}. Найдите его периметр.",
                  str(4 * side), f"Сторона = {side}, периметр = {4 * side}")

    if kind == "average":
        nums = [random.randint(1, 20) for _ in range(4)]
        while sum(nums) % 4 != 0:
            nums[-1] += 1
        avg = sum(nums) // 4
        return _q(f"Найдите среднее арифметическое чисел {', '.join(map(str, nums))}",
                  str(avg), f"Сумма = {sum(nums)}, /4 = {avg}")

    if kind == "pythagor":
        triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
        a, b, c = random.choice(triples)
        return _q(f"Катеты прямоугольного треугольника равны {a} и {b}. Найдите гипотенузу.",
                  str(c), f"c = √({a}²+{b}²) = {c}")

    # fraction
    d = random.choice([2, 3, 4, 6, 12]); n1 = random.randint(1, d - 1); n2 = random.randint(1, d - 1)
    num = n1 + n2; g = gcd(num, d)
    ans = f"{num // g}/{d // g}" if d // g != 1 else str(num // g)
    return _q(f"Вычислите: {n1}/{d} + {n2}/{d}", ans, f"{n1 + n2}/{d} = {ans}")


# ---------- ИНФОРМАТИКА ----------
def gen_informatics():
    kind = random.choice(["bin_to_dec", "dec_to_bin", "bytes_to_bits", "kb_to_bytes", "logic"])

    if kind == "bin_to_dec":
        n = random.randint(1, 255); b = bin(n)[2:]
        return _q(f"Переведите число {b}₂ в десятичную систему", str(n), f"{b}₂ = {n}₁₀")

    if kind == "dec_to_bin":
        n = random.randint(1, 255); b = bin(n)[2:]
        return _q(f"Переведите число {n} из десятичной в двоичную систему", b, f"{n}₁₀ = {b}₂")

    if kind == "bytes_to_bits":
        n = random.randint(1, 10)
        return _q(f"Файл размером {n} байт. Сколько это бит?", str(n * 8),
                  f"1 байт = 8 бит, {n}×8 = {n * 8}")

    if kind == "kb_to_bytes":
        n = random.randint(1, 10)
        return _q(f"Сколько байт в {n} килобайтах?", str(n * 1024),
                  f"1 КБ = 1024 байт, {n}×1024 = {n * 1024}")

    # logic: AND/OR
    a = random.randint(0, 1); b = random.randint(0, 1)
    op = random.choice(["И", "ИЛИ"])
    res = (a & b) if op == "И" else (a | b)
    return _q(f"Вычислите: {a} {op} {b}", str(res),
              f"{a} {op} {b} = {res}")


# ---------- ФИЗИКА ----------
def gen_physics():
    kind = random.choice(["speed", "force", "work", "power", "pressure", "density", "energy"])

    if kind == "speed":
        v = random.randint(2, 20); t = random.randint(2, 20)
        return _q(f"Тело движется со скоростью {v} м/с. Какой путь за {t} с?",
                  str(v * t), f"S = v×t = {v * t} м")

    if kind == "force":
        m = random.randint(1, 10)
        return _q(f"Сила тяжести на тело массой {m} кг (g=10 м/с²)", str(m * 10),
                  f"F = mg = {m * 10} Н")

    if kind == "work":
        f = random.randint(5, 50); s = random.randint(1, 10)
        return _q(f"Работа силы {f} Н на пути {s} м (Дж)", str(f * s),
                  f"A = F×S = {f * s} Дж")

    if kind == "power":
        a = random.randint(10, 200); t = random.randint(2, 20)
        return _q(f"Мощность при работе {a} Дж за {t} с (Вт)", str(round(a / t, 2)),
                  f"N = A/t ≈ {round(a / t, 2)} Вт")

    if kind == "pressure":
        f = random.randint(50, 500); s = random.choice([0.5, 1, 2, 4])
        return _q(f"Давление силы {f} Н на площадь {s} м² (Па)", str(round(f / s, 2)),
                  f"p = F/S = {round(f / s, 2)} Па")

    if kind == "density":
        m = random.randint(100, 1000); v = random.randint(10, 200)
        return _q(f"Плотность тела массой {m} г и объёмом {v} см³ (г/см³)",
                  str(round(m / v, 2)), f"ρ = m/V ≈ {round(m / v, 2)} г/см³")

    # energy
    m = random.randint(1, 10); v = random.randint(2, 10)
    e = round(m * v * v / 2, 2)
    return _q(f"Кинетическая энергия тела {m} кг со скоростью {v} м/с (Дж)", str(e),
              f"E = mv²/2 = {e} Дж")


# ---------- БИОЛОГИЯ ----------
def gen_biology():
    kind = random.choice(["organelle", "heart", "photosynthesis", "division", "blood"])

    if kind == "organelle":
        organelle, function = random.choice([
            ("рибосома", "синтез белка"),
            ("митохондрия", "клеточное дыхание"),
            ("ядро", "хранение наследственной информации"),
            ("хлоропласт", "фотосинтез"),
            ("лизосома", "расщепление веществ"),
        ])
        return _q(f"Какой органоид отвечает за {function}?", organelle,
                  f"{organelle.capitalize()} — {function}")

    if kind == "heart":
        n = random.choice([2, 3, 4])
        return _q("Сколько камер в сердце человека?", str(n),
                  "2 предсердия + 2 желудочка = 4")

    if kind == "photosynthesis":
        return _q("Какой газ растение поглощает при фотосинтезе?", "углекислый газ",
                  "CO₂ поглощается, O₂ выделяется")

    if kind == "division":
        return _q("Как называется деление клетки, при котором образуются 2 одинаковые клетки?",
                  "митоз", "Митоз даёт 2 идентичные клетки")

    # blood
    group = random.choice(["I", "II", "III", "IV"])
    return _q(f"Какая группа крови является универсальным донором (римская цифра)?", "I",
              "I группа — универсальный донор")


# ---------- ИСТОРИЯ ----------
def gen_history():
    kind = random.choice(["date", "person", "event"])

    if kind == "date":
        event, year = random.choice([
            ("Крещение Руси", "988"),
            ("Куликовская битва", "1380"),
            ("Отечественная война", "1812"),
            ("Распад СССР", "1991"),
            ("Полёт Гагарина", "1961"),
            ("Октябрьская революция", "1917"),
            ("Бородинское сражение", "1812"),
        ])
        return _q(f"В каком году произошло событие: {event}?", year,
                  f"{event} — {year} год")

    if kind == "person":
        person, role = random.choice([
            ("Иван Грозный", "первый царь России"),
            ("Пётр I", "основатель Санкт-Петербурга"),
            ("Ельцин", "первый президент России"),
            ("Гагарин", "первый космонавт"),
            ("Ленин", "руководитель Октябрьской революции"),
        ])
        return _q(f"Кто был {role}?", person, f"{person} — {role}")

    # event
    event, result = random.choice([
        ("Куликовская битва", "победа русских войск"),
        ("Бородинское сражение", "ничья / стратегическая победа Наполеона"),
        ("Крещение Руси", "принятие христианства"),
    ])
    return _q(f"Каково значение события «{event}»?", result, f"{event}: {result}")


# ---------- ГЕОГРАФИЯ ----------
def gen_geography():
    kind = random.choice(["continent", "ocean", "river", "mountain", "capital"])

    if kind == "continent":
        return _q("Самый большой материк по площади?", "Евразия",
                  "Евразия — крупнейший материк")
    if kind == "ocean":
        return _q("Самый глубокий океан?", "Тихий",
                  "Тихий океан — Марианская впадина")
    if kind == "river":
        return _q("Самая длинная река в мире?", "Нил",
                  "Нил ~6670 км")
    if kind == "mountain":
        return _q("Самая высокая гора в мире?", "Эверест",
                  "Джомолунгма — 8848,86 м")
    # capital
    country, capital = random.choice([
        ("Россия", "Москва"), ("Франция", "Париж"), ("Германия", "Берлин"),
        ("Италия", "Рим"), ("Испания", "Мадрид"), ("Китай", "Пекин"),
    ])
    return _q(f"Столица страны: {country}?", capital, f"{capital} — столица {country}")


# ---------- ОБЩЕСТВОЗНАНИЕ ----------
def gen_social():
    kind = random.choice(["age", "law", "sphere", "form"])

    if kind == "age":
        q, ans, exp = random.choice([
            ("С какого возраста наступает полная дееспособность?", "18", "Полная дееспособность — с 18 лет"),
            ("С какого возраста наступает уголовная ответственность по общим правилам?", "16", "Общий возраст — 16 лет"),
            ("С какого возраста наступает административная ответственность?", "16", "Административная — с 16 лет"),
        ])
        return _q(q, ans, exp)

    if kind == "law":
        return _q("Как называется основной закон государства?", "Конституция",
                  "Конституция РФ — высший нормативный акт")

    if kind == "sphere":
        return _q("Что относится к духовной сфере общества?", "наука",
                  "Наука, искусство, религия — духовная сфера")

    # form
    form, desc = random.choice([
        ("монархия", "власть передаётся по наследству"),
        ("республика", "высшие органы избираются"),
    ])
    return _q(f"Как называется форма правления, при которой {desc}?", form,
              f"{form.capitalize()} — {desc}")


# ---------- УТИЛИТЫ ----------
def _q(stem, answer, explanation):
    return {
        "id": f"gen_{random.randint(1, 9999999)}",
        "stem": stem,
        "answer": answer,
        "explanation": explanation,
    }


GENERATORS = {
    "math": gen_math,
    "informatics": gen_informatics,
    "physics": gen_physics,
    "biology": gen_biology,
    "history": gen_history,
    "geography": gen_geography,
    "social": gen_social,
}


def has_generator(subject_key: str) -> bool:
    return subject_key in GENERATORS


def generate_questions(subject_key: str, count: int = 7) -> list:
    if subject_key not in GENERATORS:
        return []
    gen = GENERATORS[subject_key]
    return [gen() for _ in range(count)]