# === Stage 18: Избранное ===
# Project: GuitarPractice
from dataclasses import dataclass, field
from typing import List

FAVORITE_MARKER = "favorite"
MAX_LISTENING_HISTORY = 5

@dataclass
class Exercise:
    name: str
    tempo: int
    duration: str
    level: str

    def mark_favorite(self, is_favorite: bool) -> None:
        self.is_favorite = is_favorite

    def is_favorite(self) -> bool:
        return getattr(self, "is_favorite", False)

    def toggle_favorite(self) -> None:
        self.is_favorite = not self.is_favorite

@dataclass
class Session:
    date: str
    exercises: List[Exercise] = field(default_factory=list)

    def favorite_exercises(self) -> List[Exercise]:
        return [ex for ex in self.exercises if ex.is_favorite()]

    def all_exercises(self) -> List[Exercise]:
        return list(self.exercises)

    def add_exercise(self, exercise: Exercise) -> None:
        self.exercises.append(exercise)

    def remove_exercise(self, index: int) -> None:
        if 0 <= index < len(self.exercises):
            self.exercises.pop(index)

def format_favorite_list(exercises: List[Exercise]) -> str:
    if not exercises:
        return "No favorites yet. Mark some exercises as favorite!"
    lines = ["Your favorites:"]
    for i, ex in enumerate(exercises, 1):
        lines.append(f"{i}. {ex.name} (tempo {ex.tempo}, level {ex.level})")
    return "\n".join(lines)

def build_favorite_index(exercises: List[Exercise]) -> List[Exercise]:
    return [ex for ex in exercises if ex.is_favorite()]

def apply_favorite_toggle(exercise: Exercise, is_favorite: bool) -> None:
    exercise.mark_favorite(is_favorite)
