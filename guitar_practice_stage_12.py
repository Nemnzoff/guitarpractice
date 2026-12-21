# === Stage 12: Группировка ===
# Project: GuitarPractice
from collections import Counter


def group_exercises_by_tempo(exercises):
    """Group exercises by their tempo field and count each group."""
    counts = Counter(exercise["tempo"] for exercise in exercises)
    return dict(sorted(counts.items(), key=lambda item: item[0]))


def exercises_in_tempo_band(exercises, low, high):
    """Count exercises whose tempo falls within the inclusive [low, high] band."""
    return sum(
        1
        for exercise in exercises
        if low <= exercise["tempo"] <= high
    )


def summarize_tempo_distribution(exercises):
    """Return a compact summary of the tempo distribution across exercises."""
    counts = group_exercises_by_tempo(exercises)
    total = sum(counts.values())
    average_tempo = sum(exercise["tempo"] for exercise in exercises) / total if total else 0
    return {
        "groups": counts,
        "total": total,
        "average_tempo": round(average_tempo, 2),
    }
