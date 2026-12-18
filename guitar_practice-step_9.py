# === Stage 9: Сортировка записей ===
# Project: GuitarPractice
def sort_records(records, order):
    """Sort exercise records by title and creation date.

    Args:
        records: list of dicts with keys 'title' and 'created_at'.
        order: 'asc' for ascending, 'desc' for descending.

    Returns:
        A new list sorted by title, then by creation date.
    """
    reverse = order == "desc"
    return sorted(
        records,
        key=lambda r: (r.get("title", ""), r.get("created_at", "")),
        reverse=reverse,
    )


def sort_records_by_created(records, order):
    """Sort exercise records by creation date only.

    Args:
        records: list of dicts with keys 'created_at' and optional 'title'.
        order: 'asc' for ascending, 'desc' for descending.

    Returns:
        A new list sorted by creation date, then by title as tie-breaker.
    """
    reverse = order == "desc"
    return sorted(
        records,
        key=lambda r: (r.get("created_at", ""), r.get("title", "")),
        reverse=reverse,
    )
