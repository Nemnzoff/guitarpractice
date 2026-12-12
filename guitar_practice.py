# === Stage 1: Каркас модуля ===
# Project: GuitarPractice
from dataclasses import dataclass


@dataclass
class Exercise:
    name: str
    tempo: int
    duration: float
    level: str


def demo_exercises() -> list[Exercise]:
    return [
        Exercise("Chromatic Scale", 90, 60.0, "Beginner"),
        Exercise("Major Arpeggio", 100, 45.0, "Beginner"),
        Exercise("Minor Pentatonic", 110, 50.0, "Intermediate"),
        Exercise("Bass Walking", 80, 75.0, "Advanced"),
    ]


def main() -> None:
    exercises = demo_exercises()
    print("GuitarPractice")
    print(f"Loaded {len(exercises)} exercises")
    for exercise in exercises:
        print(f"  {exercise.name} | tempo={exercise.tempo} | "
              f"duration={exercise.duration} | level={exercise.level}")


if __name__ == "__main__":
    main()
