# === Stage 27: Топ записей ===
# Project: GuitarPractice
def top_n_by_field(records, field, n):
    """Return the n longest records sorted by a chosen field descending.

    Each record is a mapping. The field must exist in every record.
    Missing records for the field are skipped.
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    ordered = sorted(
        (rec for rec in records if field in rec),
        key=lambda rec: rec.get(field, 0),
        reverse=True,
    )

    return ordered[:n]
