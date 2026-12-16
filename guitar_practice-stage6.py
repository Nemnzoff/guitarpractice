# === Stage 6: Связанная сущность ===
# Project: GuitarPractice
from datetime import datetime

SESSION = "session"

class Session:
    def __init__(self, title, exercise_id, duration_seconds, level):
        self.id = str(datetime.now().strftime("%Y%m%d%H%M%S"))
        self.title = title
        self.exercise_id = exercise_id
        self.duration_seconds = duration_seconds
        self.level = level
        self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return {
            SESSION: self,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            exercise_id=data["exercise_id"],
            duration_seconds=data["duration_seconds"],
            level=data["level"],
        )

def add_session(title, exercise_id, duration_seconds, level):
    session = Session(title, exercise_id, duration_seconds, level)
    return session
