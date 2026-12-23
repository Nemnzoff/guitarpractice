# === Stage 14: Быстрые фильтры ===
# Project: GuitarPractice
from datetime import date, timedelta

def _today():
    return date.today()

def _start_of_week(d):
    week_start = d - timedelta(days=d.weekday())
    return week_start

def _is_overdue(d, due):
    return due < d

def exercise_due_on(exercise, due):
    if exercise.get("due") != due:
        return False
    return _is_overdue(_today(), due)

def exercise_due_this_week(exercise):
    if exercise.get("due") is None:
        return False
    due = _start_of_week(exercise["due"])
    today = _start_of_week(_today())
    return due <= today

def exercise_due_today(exercise):
    if exercise.get("due") != _today():
        return False
    return _is_overdue(_today(), exercise["due"])

def filter_exercises(records, category):
    if category == "today":
        return [r for r in records if exercise_due_today(r)]
    if category == "this_week":
        return [r for r in records if exercise_due_this_week(r)]
    if category == "overdue":
        return [r for r in records if exercise_due_on(r, _today())]
    return []
