# === Stage 23: Рост темпа ===
# Project: GuitarPractice
import matplotlib.pyplot as plt


def build_tempo_growth_chart(session_records, exercise_labels):
    """
    Build a tempo-growth chart over sessions for each exercise.

    Parameters
    ----------
    session_records : list of dict
        Each record holds a session entry with the keys:
        "exercise" (str), "session" (int), and "tempo" (int).
    exercise_labels : list of str
        Ordered list of exercise names to plot.

    Returns
    -------
    matplotlib.axes.Axes
        The axes carrying the plotted lines and legend.
    """
    ordered = {name: [] for name in exercise_labels}
    for record in session_records:
        name = record["exercise"]
        if name in ordered:
            ordered[name].append((record["session"], record["tempo"]))

    ordered = {name: sorted(entries) for name, entries in ordered.items()}

    fig, ax = plt.subplots()
    for name in exercise_labels:
        points = ordered.get(name, [])
        if not points:
            continue
        sessions = [item[0] for item in points]
        tempos = [item[1] for item in points]
        ax.plot(sessions, tempos, marker="o", label=name)

    ax.set_xlabel("Session")
    ax.set_ylabel("Tempo (BPM)")
    ax.set_title("Tempo Growth Over Sessions")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(title="Exercise")
    return ax


def main():
    data = [
        {"exercise": "Chromatic Scale", "session": 1, "tempo": 60},
        {"exercise": "Chromatic Scale", "session": 2, "tempo": 70},
        {"exercise": "Chromatic Scale", "session": 3, "tempo": 80},
        {"exercise": "Minor Pentatonic", "session": 1, "tempo": 75},
        {"exercise": "Minor Pentatonic", "session": 2, "tempo": 85},
        {"exercise": "Minor Pentatonic", "session": 3, "tempo": 95},
    ]
    labels = ["Chromatic Scale", "Minor Pentatonic"]
    build_tempo_growth_chart(data, labels)
    plt.show()


if __name__ == "__main__":
    main()
