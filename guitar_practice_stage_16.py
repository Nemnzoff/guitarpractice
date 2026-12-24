# === Stage 16: Слияние записей ===
# Project: GuitarPractice
import random


def merge_records(record_a, record_b, strategy):
    """Merge two practice records by choosing a winner for each field.

    Each record is a dictionary with the fields: title, tempo, duration, level.
    The strategy is a callable that receives two values and returns the winner.
    A field may be missing in one or both records; None is skipped in that case.
    """
    merged = {}
    for field in record_a:
        if field not in record_b:
            merged[field] = record_a[field]
        else:
            merged[field] = strategy(record_a[field], record_b[field])
    return merged


def merge_records_random(record_a, record_b):
    """Merge two records by randomly choosing a winner for each field."""
    return merge_records(record_a, record_b, lambda x, y: random.choice([x, y]))


def merge_records_max(record_a, record_b):
    """Merge two records by choosing the larger value for each field.

    Numeric fields are compared numerically; other fields fall back to the
    first record's value. This is useful when a higher tempo, longer duration,
    or higher level represents a tougher practice session.
    """
    return merge_records(record_a, record_b, lambda x, y: max(x, y, key=_to_number))


def merge_records_min(record_a, record_b):
    """Merge two records by choosing the smaller value for each field."""
    return merge_records(record_a, record_b, lambda x, y: min(x, y, key=_to_number))


def merge_records_first(record_a, record_b):
    """Merge two records by always preferring the first record's value."""
    return merge_records(record_a, record_b, lambda x, y: x)


def merge_records_last(record_a, record_b):
    """Merge two records by always preferring the second record's value."""
    return merge_records(record_a, record_b, lambda x, y: y)


def _to_number(value):
    """Convert a value to a number for comparison, or return zero."""
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, (int, float)):
        return value
    return 0
