# === Stage 4: Редактирование записей ===
# Project: GuitarPractice
VALID_EXERCISE_FIELDS = ("name", "tempo", "duration", "level")


def edit_exercise(exercise_id, changes, exercises):
    for idx, ex in enumerate(exercises):
        if ex["id"] == exercise_id:
            changed = {}
            for field in VALID_EXERCISE_FIELDS:
                if field in changes:
                    value = changes[field]
                    if field == "name":
                        if not isinstance(value, str) or not value.strip():
                            raise ValueError("name must be a non-empty string")
                        value = value.strip()
                    elif field == "tempo":
                        if not isinstance(value, int) or value <= 0:
                            raise ValueError("tempo must be a positive integer")
                    elif field == "duration":
                        if not isinstance(value, int) or value <= 0:
                            raise ValueError("duration must be a positive integer")
                    elif field == "level":
                        if value not in ("beginner", "intermediate", "advanced"):
                            raise ValueError("level must be beginner, intermediate, or advanced")
                    changed[field] = value
            for field, value in changed.items():
                exercises[idx][field] = value
            return changed
    return None
