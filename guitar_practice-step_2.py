# === Stage 2: Проверка полей ===
# Project: GuitarPractice
def normalize_str(value):
    if value is None:
        return ""
    return value.strip()


def normalize_int(value, default):
    if value is None:
        return default
    text = value.strip()
    if text == "":
        return default
    try:
        return int(text)
    except ValueError:
        return default


def normalize_float(value, default):
    if value is None:
        return default
    text = value.strip()
    if text == "":
        return default
    try:
        return float(text)
    except ValueError:
        return default


def normalize_enum(value, valid_values, default):
    if value is None:
        return default
    text = value.strip().lower()
    if text == "":
        return default
    options = [str(v).strip().lower() for v in valid_values]
    if text in options:
        return text
    return default


def validate_exercise_name(name):
    if name is None:
        return None, "Название упражнения обязательно."
    text = normalize_str(name)
    if text == "":
        return None, "Название упражнения не может быть пустым."
    if len(text) > 100:
        return None, "Название упражнения не должно превышать 100 символов."
    return text, None


def validate_exercise_tempo(tempo):
    value = normalize_int(tempo, None)
    if value is None:
        return None, "Темп должен быть целым числом."
    if value < 20 or value > 300:
        return None, "Темп должен находиться в диапазоне от 20 до 300 BPM."
    return value, None


def validate_exercise_duration(duration):
    value = normalize_float(duration, None)
    if value is None:
        return None, "Длительность должна быть положительным числом."
    if value <= 0:
        return None, "Длительность должна быть положительным числом."
    return value, None


def validate_exercise_level(level):
    value = normalize_enum(level, ["beginner", "intermediate", "advanced"], None)
    if value is None:
        return None, "Уровень должен быть одним из: beginner, intermediate, advanced."
    return value, None
