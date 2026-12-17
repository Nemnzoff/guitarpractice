# === Stage 7: Генерация идентификаторов ===
# Project: GuitarPractice
PROJECT_PREFIX = "gpr"


def generate_unique_id(length=12):
    """Generate a unique identifier with the project prefix.

    The identifier is built from the project prefix, a random alphanumeric
    body of the requested length, and a numeric counter that guarantees
    uniqueness even when random generation produces a collision.

    Args:
        length: Length of the random body appended to the prefix.

    Returns:
        A unique string identifier in the form "gpr<random><counter>".
    """
    import random
    import string

    body = "".join(random.choices(string.ascii_lowercase + string.digits, k=length))
    counter = 0
    candidate = f"{PROJECT_PREFIX}{body}{counter}"
    while candidate in _used_ids:
        counter += 1
        candidate = f"{PROJECT_PREFIX}{body}{counter}"
    _used_ids.add(candidate)
    return candidate


_used_ids = set()


def clear_used_ids():
    """Remove all previously generated identifiers.

    Useful for tests and re-initializing the identifier namespace.
    """
    _used_ids.clear()


def is_reserved(prefix):
    """Check whether a prefix is currently reserved by a generated id.

    Args:
        prefix: Candidate prefix to check.

    Returns:
        True if any generated identifier starts with the given prefix,
        otherwise False.
    """
    return any(value.startswith(prefix) for value in _used_ids)
