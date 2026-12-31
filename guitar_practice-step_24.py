# === Stage 24: Скользящее среднее ===
# Project: GuitarPractice
"""GuitarPractice: calculate a sliding mean over a numeric metric."""

from collections import deque

Exercise = dict


def build_exercise(name: str, bpm: int, duration: float, level: str) -> Exercise:
    """Create an exercise record with a numeric metric field."""
    return Exercise(
        name=name,
        bpm=bpm,
        duration=duration,
        level=level,
        metric=0.0,
    )


def record_metric(exercise: Exercise, value: float) -> None:
    """Append a value to the exercise metric history."""
    exercise["metric"].append(value)


def sliding_mean(values, window: int = 3) -> list:
    """Return a list of means computed over a sliding window of values."""
    if window < 1:
        raise ValueError("window must be at least 1")
    means: list = []
    windowed: deque = deque(maxlen=window)
    for value in values:
        windowed.append(value)
        means.append(sum(windowed) / len(windowed))
    return means


def exercise_sliding_mean(exercise: Exercise, window: int = 3) -> list:
    """Return the sliding mean of an exercise numeric metric history."""
    return sliding_mean(list(exercise["metric"]), window=window)


def latest_trend(exercise: Exercise, window: int = 3) -> float:
    """Return the most recent sliding mean of an exercise metric."""
    return exercise_sliding_mean(exercise, window=window)[-1]


def main() -> None:
    """Demonstrate the sliding mean calculation over a practice metric."""
    demo = build_exercise("Metronome Drills", bpm=72, duration=5.0, level="Beginner")
    for value in [0.4, 0.6, 0.5, 0.8, 0.7, 0.9, 0.85]:
        record_metric(demo, value)

    window = 3
    means = exercise_sliding_mean(demo, window=window)
    print(f"Metric history: {list(demo['metric'])}")
    print(f"Sliding mean (window={window}): {means}")
    print(f"Latest trend: {latest_trend(demo, window=window)}")


if __name__ == "__main__":
    main()
