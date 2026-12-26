# === Stage 19: Статусы записей ===
# Project: GuitarPractice
from enum import Enum
from typing import Dict, List, Tuple


class ExerciseStatus(Enum):
    DRAFT = "draft"
    ASSIGNED = "assigned"
    PRACTICING = "practicing"
    MASTERED = "mastered"
    ARCHIVED = "archived"


VALID_TRANSITIONS: Dict[ExerciseStatus, List[ExerciseStatus]] = {
    ExerciseStatus.DRAFT: [ExerciseStatus.ASSIGNED],
    ExerciseStatus.ASSIGNED: [ExerciseStatus.PRACTICING, ExerciseStatus.DRAFT],
    ExerciseStatus.PRACTICING: [ExerciseStatus.MASTERED, ExerciseStatus.ASSIGNED, ExerciseStatus.DRAFT],
    ExerciseStatus.MASTERED: [ExerciseStatus.ARCHIVED, ExerciseStatus.PRACTICING],
    ExerciseStatus.ARCHIVED: [],
}


def can_transition(from_status: ExerciseStatus, to_status: ExerciseStatus) -> bool:
    return to_status in VALID_TRANSITIONS.get(from_status, [])


def transitions_from(status: ExerciseStatus) -> List[ExerciseStatus]:
    return list(VALID_TRANSITIONS.get(status, []))


class Exercise:
    def __init__(self, name: str, tempo: int, duration: float, level: int, status: ExerciseStatus = ExerciseStatus.DRAFT):
        self.name = name
        self.tempo = tempo
        self.duration = duration
        self.level = level
        self.status = status

    def set_status(self, new_status: ExerciseStatus) -> bool:
        if new_status == self.status:
            return True
        return can_transition(self.status, new_status)

    def get_status(self) -> ExerciseStatus:
        return self.status

    def __repr__(self):
        return f"Exercise(name={self.name!r}, status={self.status.value})"
