# === Stage 3: Хранилище в памяти ===
# Project: GuitarPractice
import uuid


class Exercise:
    def __init__(self, name, bpm, duration, level):
        self.id = uuid.uuid4().hex
        self.name = name
        self.bpm = bpm
        self.duration = duration
        self.level = level

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "bpm": self.bpm,
            "duration": self.duration,
            "level": self.level,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            bpm=data["bpm"],
            duration=data["duration"],
            level=data["level"],
        )

    def __repr__(self):
        return f"Exercise(id={self.id!r}, name={self.name!r}, bpm={self.bpm}, duration={self.duration}, level={self.level!r})"


class ExerciseStore:
    def __init__(self):
        self._exercises = {}

    def add(self, exercise):
        self._exercises[exercise.id] = exercise
        return exercise

    def get(self, exercise_id):
        return self._exercises.get(exercise_id)

    def list(self):
        return list(self._exercises.values())

    def remove(self, exercise_id):
        return self._exercises.pop(exercise_id, None)

    def __len__(self):
        return len(self._exercises)
