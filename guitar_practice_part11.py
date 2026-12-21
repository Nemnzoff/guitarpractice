# === Stage 11: Теги ===
# Project: GuitarPractice
class GuitarTag:
    """A tag (label) that can be attached to a guitar exercise."""

    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, GuitarTag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"GuitarTag({self.name!r})"


def create_tag(name):
    """Build a new tag from a string name. Raises ValueError on empty input."""
    if not isinstance(name, str) or name.strip() == "":
        raise ValueError("Tag name must be a non-empty string")
    return GuitarTag(name.strip())


def tag_exists(tags, target):
    """Return True if target is present among the provided tags."""
    for tag in tags:
        if tag == target:
            return True
    return False


def add_tag(exercise, tag):
    """Attach tag to exercise if not already present. Return the updated set."""
    if tag not in exercise.tags:
        exercise.tags.add(tag)
    return exercise.tags


def remove_tag(exercise, tag):
    """Detach tag from exercise. Return True if it was removed."""
    if tag in exercise.tags:
        exercise.tags.discard(tag)
        return True
    return False


def search_by_tag(exercise, tag):
    """Return True if exercise matches the given tag."""
    return tag_exists(exercise.tags, tag)


def list_tags(exercise):
    """Return a sorted copy of the tags attached to the exercise."""
    return sorted(exercise.tags, key=lambda t: t.name)
