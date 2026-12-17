# === Stage 8: Фильтрация записей ===
# Project: GuitarPractice
def filter_sessions_by_tempo_and_date(sessions, tempo, start_date, end_date):
    """
    Filter practice sessions by the 'tempo' field value and by a date range.

    Args:
        sessions: iterable of session-like objects or dicts.
        tempo: exact tempo value that sessions must match.
        start_date: comparable lower date bound (e.g., a date or datetime).
        end_date: comparable upper date bound (e.g., a date or datetime).

    Returns:
        A list of sessions whose tempo equals the given tempo and whose
        recorded date falls within [start_date, end_date] inclusive.
    """
    result = []
    for session in sessions:
        tempo_value = _get_tempo(session)
        session_date = _get_date(session)
        if tempo_value == tempo:
            if session_date is not None and start_date <= session_date <= end_date:
                result.append(session)
    return result


def _get_tempo(session):
    """Return the tempo field value from a session, handling dict or object."""
    if isinstance(session, dict):
        return session.get("tempo")
    return getattr(session, "tempo", None)


def _get_date(session):
    """Return the date-like field value from a session, handling dict or object."""
    if isinstance(session, dict):
        return session.get("date")
    return getattr(session, "date", None)


def build_exercise_filter(tempo, start_date, end_date):
    """
    Build a reusable predicate that filters exercise sessions by tempo and date.

    Args:
        tempo: exact tempo value that sessions must match.
        start_date: comparable lower date bound (inclusive).
        end_date: comparable upper date bound (inclusive).

    Returns:
        A callable accepting a session and returning True when it matches.
    """
    def matches(session):
        tempo_value = _get_tempo(session)
        session_date = _get_date(session)
        if tempo_value != tempo:
            return False
        if session_date is None:
            return False
        return start_date <= session_date <= end_date
    return matches


def group_sessions_by_tempo_range(sessions, min_tempo, max_tempo):
    """
    Group sessions into buckets by tempo range.

    Args:
        sessions: iterable of session-like objects or dicts.
        min_tempo: inclusive lower tempo bound.
        max_tempo: inclusive upper tempo bound.

    Returns:
        A list of (tempo, [sessions]) tuples for each tempo within the range.
    """
    buckets = {}
    for session in sessions:
        tempo_value = _get_tempo(session)
        if tempo_value is not None and min_tempo <= tempo_value <= max_tempo:
            buckets.setdefault(tempo_value, []).append(session)
    return sorted(buckets.items(), key=lambda item: item[0])
