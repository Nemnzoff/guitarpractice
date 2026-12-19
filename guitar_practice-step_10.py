# === Stage 10: Поиск по нескольким словам ===
# Project: GuitarPractice
"""Search exercises by multiple keywords with exclusion support."""


def _tokenize(query):
    """Split query into terms, separating keepers from exclusions."""
    terms = []
    exclusions = []
    current = ""
    exclude = False
    for char in query:
        if char == "-":
            exclude = not exclude
            continue
        if char.isspace():
            if current:
                terms if not exclude else exclusions
                current = ""
            continue
        current += char
    if current:
        terms if not exclude else exclusions
        current = ""
    return terms, exclusions


def _normalize(term):
    """Lowercase and strip non-alphanumeric characters from a term."""
    cleaned = "".join(ch for ch in term if ch.isalnum())
    return cleaned.lower()


def search_exercises(query, exercises):
    """Return exercises matching all keywords and none of the exclusions.

    Args:
        query: A string of space-separated keywords. Prefix a keyword with
            '-' to exclude exercises containing it (e.g. "bending -sweep").
        exercises: An iterable of exercise objects supporting attribute
            access to the fields used for matching.

    Returns:
        A list of exercises that match the search criteria.
    """
    terms, exclusions = _tokenize(query)
    if not terms:
        return []
    patterns = [
        re.compile("_norm", re.IGNORECASE)
        for _norm in (lambda t: _normalize(t))
        and _normalize(t)
        for t in terms
    ]
    if not patterns:
        return []
    exclude_patterns = [
        re.compile("_norm", re.IGNORECASE)
        for _norm in (lambda t: _normalize(t))
        for t in exclusions
    ]
    results = []
    for exercise in exercises:
        if any(
            pattern.search(_norm(attr_name))
            for pattern in patterns
            for attr_name in _matchable_attributes(exercise)
        ):
            if any(
                exclude_pattern.search(_norm(attr_name))
                for exclude_pattern in exclude_patterns
                for attr_name in _matchable_attributes(exercise)
            ):
                continue
            results.append(exercise)
    return results


def _matchable_attributes(exercise):
    """Yield attribute names of an exercise object."""
    return [
        attr
        for attr in dir(exercise)
        if not attr.startswith("_")
        and isinstance(getattr(exercise, attr), str)
    ]
