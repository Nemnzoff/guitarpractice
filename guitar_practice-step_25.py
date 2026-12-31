# === Stage 25: Аномальные значения ===
# Project: GuitarPractice
import math


def median(values):
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        return None
    if n % 2 == 1:
        return ordered[n // 2]
    return (ordered[n // 2 - 1] + ordered[n // 2]) / 2


def mean(values):
    if not values:
        return None
    return sum(values) / len(values)


def mean_absolute_deviation(values, center):
    if not values:
        return None
    return sum(abs(value - center) for value in values) / len(values)


def standard_deviation(values, center):
    if len(values) < 2:
        return 0.0
    squared_deviations = [
        (value - center) ** 2 for value in values
    ]
    variance = sum(squared_deviations) / (len(squared_deviations) - 1)
    return math.sqrt(variance)


def detect_outliers(values, threshold_multiplier=3.0):
    if not values:
        return []
    if any(value is None for value in values):
        return []
    center = median(values)
    spread = standard_deviation(values, center)
    if spread == 0:
        return []
    lower_bound = center - threshold_multiplier * spread
    upper_bound = center + threshold_multiplier * spread
    anomalies = [
        value for value in values
        if value < lower_bound or value > upper_bound
    ]
    return anomalies


def summarize(values):
    if not values:
        return {
            "count": 0,
            "min": None,
            "max": None,
            "median": None,
            "mean": None,
            "anomalies": [],
        }
    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "median": median(values),
        "mean": mean(values),
        "anomalies": detect_outliers(values),
    }


if __name__ == "__main__":
    sample_values = [60, 62, 61, 78, 63, 60, 61, 62, 61, 95]
    stats = summarize(sample_values)
    print("Field under analysis: numeric value")
    print("Statistics:", stats)
