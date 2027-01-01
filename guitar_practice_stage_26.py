# === Stage 26: Серии по дням ===
# Project: GuitarPractice
import calendar
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from typing import Iterable, List, Optional


@dataclass
class Exercise:
    name: str
    bpm: int
    duration: int
    level: str


@dataclass
class Session:
    exercise: Exercise
    performed_on: date
    minutes: int = 15


def _is_consecutive(dates: List[date]) -> bool:
    ordered = sorted(dates)
    for i in range(1, len(ordered)):
        gap = (ordered[i] - ordered[i - 1]).days
        if gap != 1:
            return False
    return True


def find_streaks(
    sessions: Iterable[Session],
    *,
    min_length: int = 1,
) -> List[List[date]]:
    """Return every run of consecutive days that have at least one session."""
    by_day: Counter = Counter(s.performed_on for s in sessions)
    present: List[date] = sorted(by_day)
    streaks: List[List[date]] = []
    current: List[date] = []
    for day in present:
        if not current:
            current = [day]
        elif (day - current[-1]).days == 1:
            current.append(day)
        else:
            if len(current) >= min_length:
                streaks.append(current)
            current = [day]
    if len(current) >= min_length:
        streaks.append(current)
    return streaks


def longest_streak(sessions: Iterable[Session]) -> Optional[List[date]]:
    if not sessions:
        return None
    return max(find_streaks(sessions, min_length=1), key=len)


def current_streak(sessions: Iterable[Session], today: Optional[date] = None) -> int:
    """Days since the last missed day, counting back while sessions exist."""
    if not sessions:
        return 0
    today = today or date.today()
    present: List[date] = sorted({s.performed_on for s in sessions})
    if present and present[-1] > today:
        return 0
    count = 0
    for day in reversed(present):
        if (today - day).days > 1:
            break
        if (today - day).days <= 1:
            count += 1
    return count


def best_day_of_week(sessions: Iterable[Session]) -> Optional[str]:
    """Most common weekday among session days, e.g. 'Monday'."""
    if not sessions:
        return None
    names = [day.name for day in {s.performed_on for s in sessions}]
    return Counter(names).most_common(1)[0][0]


def calendar_view(
    sessions: Iterable[Session],
    *,
    start: date,
    end: date,
) -> str:
    lines: List[str] = []
    for month in calendar.Calendar().monthrange(start.year, start.month):
        header = calendar.header(start.year, month)
        lines.append(header)
        grid = calendar.monthcalendar(start.year, month)
        for row in grid:
            labels = [
                day.day if day.month == start.month else ""
                for day in row
            ]
            lines.append(" ".join(labels))
    performed = {s.performed_on for s in sessions}
    for day in performed:
        if start <= day <= end:
            lines.append(f"[{day}] {day.strftime('%A')}")
    return "\n".join(lines)


def average_streak_length(sessions: Iterable[Session]) -> float:
    if not sessions:
        return 0.0
    all_days = {s.performed_on for s in sessions}
    if len(all_days) < 2:
        return float(len(all_days))
    ordered = sorted(all_days)
    lengths = []
    for i in range(1, len(ordered)):
        if (ordered[i] - ordered[i - 1]).days == 1:
            lengths.append(1)
        else:
            lengths.append(2)
    return round(sum(lengths) / len(lengths), 2)


def sessions_for_day(sessions: Iterable[Session], day: date) -> List[Session]:
    return [s for s in sessions if s.performed_on == day]


def summary(sessions: Iterable[Session]) -> dict:
    data = list(sessions)
    return {
        "total_sessions": len(data),
        "total_minutes": sum(s.minutes for s in data),
        "longest_streak": longest_streak(data),
        "current_streak": current_streak(data),
        "best_day_of_week": best_day_of_week(data),
    }
