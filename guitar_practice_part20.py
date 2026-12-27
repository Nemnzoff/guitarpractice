# === Stage 20: Смена статуса ===
# Project: GuitarPractice
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ExerciseStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class ExerciseTransitionError(ValueError):
    pass


@dataclass
class TransitionRule:
    source: ExerciseStatus
    target: ExerciseStatus
    reason: str


ALLOWED_TRANSITIONS: dict[ExerciseStatus, dict[ExerciseStatus, str]] = {
    ExerciseStatus.PENDING: {
        ExerciseStatus.IN_PROGRESS: "Practice started",
        ExerciseStatus.COMPLETED: "Completed without playing",
    },
    ExerciseStatus.IN_PROGRESS: {
        ExerciseStatus.COMPLETED: "Practice finished",
        ExerciseStatus.PENDING: "Reverted to unstarted",
    },
    ExerciseStatus.COMPLETED: {
        ExerciseStatus.IN_PROGRESS: "Replayed",
    },
}


@dataclass
class Exercise:
    name: str
    tempo: int
    duration: int
    level: str
    status: ExerciseStatus = ExerciseStatus.PENDING
    reason: Optional[str] = None
    history: list[str] = field(default_factory=list)

    def change_status(
        self,
        target: ExerciseStatus,
        reason: Optional[str] = None,
    ) -> None:
        if target not in ALLOWED_TRANSITIONS.get(self.status, {}):
            raise ExerciseTransitionError(
                f"Invalid transition from {self.status.value} to {target.value}"
            )
        allowed_reason = ALLOWED_TRANSITIONS[self.status][target]
        self.status = target
        self.reason = reason if reason is not None else allowed_reason
        self.history.append(
            f"{self.status.value} (reason: {self.reason})"
        )

    def can_transition_to(self, target: ExerciseStatus) -> bool:
        return target in ALLOWED_TRANSITIONS.get(self.status, {})

    def __repr__(self) -> str:
        return (
            f"Exercise(name={self.name!r}, tempo={self.tempo}, "
            f"duration={self.duration}, level={self.level!r}, "
            f"status={self.status.value!r}, reason={self.reason!r})"
        )


if __name__ == "__main__":
    demo = Exercise("Minor pentatonic scale", 90, 120, "beginner")
    print(demo)
    demo.change_status(ExerciseStatus.IN_PROGRESS)
    demo.change_status(ExerciseStatus.COMPLETED)
    print(demo)
    print(demo.history)
    try:
        demo.change_status(ExerciseStatus.PENDING)
    except ExerciseTransitionError as exc:
        print(exc)
