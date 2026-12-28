# === Stage 21: Общая сводка ===
# Project: GuitarPractice
import statistics
from collections import Counter


def summarize_exercises(exercises):
    """Return a summary report for all practice exercises.

    The report contains the total number of exercises, the distribution
    across tempo (BPM) buckets, and the most recent recordings for each
    exercise.

    Args:
        exercises: an iterable of exercise-like objects. Each exercise must
            expose ``name`` (str), ``tempo`` (int, in BPM), and an optional
            ``last_recorded`` attribute (a datetime-like object or None).

    Returns:
        A dict with the keys ``total``, ``tempo_distribution``, and
        ``recent_recordings``. ``tempo_distribution`` maps a tempo bucket to
        the number of exercises falling into it. ``recent_recordings`` maps
        each exercise name to its most recent recording timestamp.
    """
    total = 0
    tempo_counts = Counter()
    recent = {}

    for exercise in exercises:
        total += 1
        tempo = exercise.tempo
        bucket = (tempo // 10) * 10
        tempo_counts[bucket] += 1

        last = getattr(exercise, "last_recorded", None)
        if last is not None:
            name = getattr(exercise, "name", "unnamed")
            if name not in recent or last > recent[name]:
                recent[name] = last

    ordered_recent = {
        name: timestamp
        for name, timestamp in sorted(recent.items(), key=lambda item: item[1], reverse=True)
    }

    return {
        "total": total,
        "tempo_distribution": dict(sorted(tempo_counts.items())),
        "recent_recordings": ordered_recent,
    }


def summarize_tempo_distribution(exercises):
    """Return only the tempo distribution for a set of exercises.

    Args:
        exercises: an iterable of exercise-like objects with a ``tempo``
            attribute (int, in BPM).

    Returns:
        A dict mapping each tempo bucket (a multiple of ten BPM) to the
        number of exercises recorded in that bucket, sorted by bucket.
    """
    counts = Counter((exercise.tempo // 10) * 10 for exercise in exercises)
    return dict(sorted(counts.items()))


def average_tempo(exercises):
    """Return the average tempo (BPM) across all exercises.

    Args:
        exercises: an iterable of exercise-like objects with a ``tempo``
            attribute (int, in BPM).

    Returns:
        The arithmetic mean of the exercise tempos, or ``None`` when there
        are no exercises to average.
    """
    tempos = [exercise.tempo for exercise in exercises]
    if not tempos:
        return None
    return statistics.mean(tempos)
