# === Stage 17: Массовое обновление ===
# Project: GuitarPractice
import copy


class Exercise:
    def __init__(self, name, tempo, duration, level):
        self.name = name
        self.tempo = tempo
        self.duration = duration
        self.level = level

    def __repr__(self):
        return f"Exercise(name={self.name!r}, tempo={self.tempo}, duration={self.duration}, level={self.level})"


class Lesson:
    def __init__(self, title):
        self.title = title
        self.exercises = []

    def add(self, exercise):
        self.exercises.append(exercise)


def preview_changes(lesson, criteria):
    """Return a list of (index, exercise, old_value, new_value) for changes that would be applied."""
    changes = []
    for index, exercise in enumerate(lesson.exercises):
        if not _matches(exercise, criteria):
            continue
        for field, value in criteria.items():
            old = getattr(exercise, field)
            new = value
            if old != new:
                changes.append((index, exercise.name, old, new))
    return changes


def apply_changes(lesson, criteria):
    """Apply field updates to all exercises matching the criteria."""
    for index, exercise in enumerate(lesson.exercises):
        if _matches(exercise, criteria):
            for field, value in criteria.items():
                setattr(exercise, field, value)


def _matches(exercise, criteria):
    return all(getattr(exercise, field) == value for field, value in criteria.items())


if __name__ == "__main__":
    lesson = Lesson("Daily Practice")
    lesson.add(Exercise("Open Chords", 100, 5, "beginner"))
    lesson.add(Exercise("Scales", 120, 10, "intermediate"))
    lesson.add(Exercise("Open Chords", 90, 5, "intermediate"))

    criteria = {"level": "advanced"}
    print("Preview:", preview_changes(lesson, criteria))
    apply_changes(lesson, criteria)
    for exercise in lesson.exercises:
        print(exercise)
