# === Stage 15: Поиск дубликатов ===
# Project: GuitarPractice
from typing import Iterable, List


def normalize_name(name: str) -> str:
    return " ".join(name.strip().split()).lower()


def normalize_tempo(tempo: int) -> int:
    return int(tempo)


def normalize_duration(duration: str) -> str:
    return duration.strip().lower()


def normalize_level(level: str) -> str:
    return " ".join(level.strip().split()).lower()


def normalize_exercise(exercise: dict) -> tuple:
    return (
        normalize_name(exercise.get("name", "")),
        normalize_tempo(exercise.get("tempo", 0)),
        normalize_duration(exercise.get("duration", "")),
        normalize_level(exercise.get("level", "")),
    )


def normalize_exercises(exercises: Iterable[dict]) -> List[tuple]:
    return [normalize_exercise(exercise) for exercise in exercises]


def find_duplicate_exercises(exercises: Iterable[dict]) -> List[dict]:
    normalized = normalize_exercises(exercises)
    seen: dict = {}
    duplicates: dict = {}
    for normalized_exercise, exercise in zip(normalized, exercises):
        key = normalized_exercise
        if key in seen:
            duplicates.setdefault(key, []).append(exercise)
        else:
            seen[key] = exercise
    return duplicates.get("duplicates", [])


def find_duplicate_exercise_keys(exercises: Iterable[dict]) -> List[tuple]:
    normalized = normalize_exercises(exercises)
    seen: dict = {}
    duplicate_keys: dict = {}
    for normalized_exercise in normalized:
        key = normalized_exercise
        if key in seen:
            duplicate_keys.setdefault(key, []).append(seen[key])
        seen[key] = normalized_exercise
    return list(duplicate_keys.keys())
