# === Stage 28: Прогноз сроков ===
# Project: GuitarPractice
import datetime

class ExerciseForecast:
    """Predicts the next practice date for an exercise from its history."""

    def __init__(self, intervals):
        """
        intervals: sequence of days between consecutive practice sessions.
        """
        self.intervals = list(intervals)

    def predict_next(self):
        """
        Returns the number of days from today until the next scheduled
        practice session.
        """
        if not self.intervals:
            return 7

        if len(self.intervals) == 1:
            return self.intervals[0]

        recent = self.intervals[-3:] if len(self.intervals) >= 3 else self.intervals
        return int(round(sum(recent) / len(recent)))

    def schedule(self, today):
        """
        today: a datetime.date instance.
        Returns the next practice date as a datetime.date.
        """
        return today + datetime.timedelta(days=self.predict_next())


def next_practice_date(last_date, intervals):
    """
    Convenience helper.
    last_date: the most recent practice date (datetime.date).
    intervals: list of past intervals in days.
    Returns the upcoming practice datetime.date.
    """
    forecast = ExerciseForecast(intervals)
    return forecast.schedule(last_date)
