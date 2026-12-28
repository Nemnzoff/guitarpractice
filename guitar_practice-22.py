# === Stage 22: Недельный отчёт ===
# Project: GuitarPractice
def generate_weekly_report(exercises, sessions):
    """
    Exercises: list of dicts with keys 'name', 'tempo', 'duration', 'level'.
    Sessions: list of dicts with keys 'date', 'exercise', 'duration', 'tempo'.
    Returns a text table summarizing weekly practice.
    """
    from collections import defaultdict

    weekly_totals = defaultdict(lambda: {"sessions": 0, "minutes": 0})
    exercise_stats = defaultdict(lambda: {"sessions": 0, "minutes": 0, "tempo": 0})

    for session in sessions:
        date = session["date"]
        week = date[:10]
        exercise = session["exercise"]
        duration = int(session["duration"])
        tempo = int(session["tempo"])

        weekly_totals[week]["sessions"] += 1
        weekly_totals[week]["minutes"] += duration

        exercise_stats[exercise]["sessions"] += 1
        exercise_stats[exercise]["minutes"] += duration
        exercise_stats[exercise]["tempo"] += tempo

    lines = []
    lines.append("Week:Date  Sessions  Minutes")
    lines.append("-" * 30)
    for week in sorted(weekly_totals.keys()):
        stats = weekly_totals[week]
        lines.append(
            f"{week}  {stats['sessions']:>8}  {stats['minutes']:>8}"
        )

    lines.append("")
    lines.append("Exercise:Name  Sessions  Minutes")
    lines.append("-" * 30)
    for exercise in sorted(exercise_stats.keys()):
        stats = exercise_stats[exercise]
        lines.append(
            f"{exercise}  {stats['sessions']:>8}  {stats['minutes']:>8}"
        )

    return "\n".join(lines)


def format_session_details(sessions):
    """
    Sessions: list of dicts with keys 'date', 'exercise', 'duration', 'tempo'.
    Returns a text table of individual session details.
    """
    lines = []
    lines.append("Date:YYYY-MM-DD  Exercise  Duration  Tempo")
    lines.append("-" * 45)
    for session in sorted(sessions, key=lambda x: x["date"]):
        lines.append(
            f"{session['date']}  {session['exercise']}  "
            f"{session['duration']}  {session['tempo']}"
        )
    return "\n".join(lines)
