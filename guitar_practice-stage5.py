# === Stage 5: Удаление и восстановление ===
# Project: GuitarPractice
"""Soft-delete support for guitar exercises with restore capability."""

import sqlite3
from datetime import datetime


class Exercise:
    def __init__(self, name, bpm, duration, level):
        self.name = name
        self.bpm = bpm
        self.duration = duration
        self.level = level

    def to_row(self):
        return (
            self.name,
            self.bpm,
            self.duration,
            self.level,
            self.is_deleted,
        )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "bpm": self.bpm,
            "duration": self.duration,
            "level": self.level,
            "is_deleted": self.is_deleted,
            "deleted_at": self.deleted_at,
        }


class ExerciseModel:
    def __init__(self, db_path):
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS exercises (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                bpm INTEGER NOT NULL,
                duration REAL NOT NULL,
                level TEXT NOT NULL,
                is_deleted INTEGER NOT NULL DEFAULT 0,
                deleted_at TEXT
            )
            """
        )
        self.connection.commit()

    def insert(self, exercise):
        cursor = self.connection.execute(
            """
            INSERT INTO exercises (name, bpm, duration, level)
            VALUES (?, ?, ?, ?)
            """,
            (exercise.name, exercise.bpm, exercise.duration, exercise.level),
        )
        self.connection.commit()
        return cursor.lastrowid

    def soft_delete(self, exercise_id):
        cursor = self.connection.execute(
            """
            UPDATE exercises
            SET is_deleted = 1, deleted_at = ?
            WHERE id = ?
            """,
            (datetime.now().isoformat(), exercise_id),
        )
        self.connection.commit()
        return cursor.rowcount > 0

    def hard_delete(self, exercise_id):
        cursor = self.connection.execute(
            """
            DELETE FROM exercises
            WHERE id = ?
            """,
            (exercise_id,),
        )
        self.connection.commit()
        return cursor.rowcount > 0

    def restore(self, exercise_id):
        cursor = self.connection.execute(
            """
            UPDATE exercises
            SET is_deleted = 0, deleted_at = NULL
            WHERE id = ?
            """,
            (exercise_id,),
        )
        self.connection.commit()
        return cursor.rowcount > 0

    def get(self, exercise_id):
        row = self.connection.execute(
            """
            SELECT id, name, bpm, duration, level, is_deleted, deleted_at
            FROM exercises
            WHERE id = ?
            """,
            (exercise_id,),
        ).fetchone()
        if not row:
            return None
        return Exercise(
            name=row["name"],
            bpm=row["bpm"],
            duration=row["duration"],
            level=row["level"],
            is_deleted=bool(row["is_deleted"]),
            deleted_at=row["deleted_at"],
        )

    def list_active(self):
        rows = self.connection.execute(
            """
            SELECT id, name, bpm, duration, level, is_deleted, deleted_at
            FROM exercises
            WHERE is_deleted = 0
            ORDER BY level, name
            """
        ).fetchall()
        return [
            Exercise(
                name=row["name"],
                bpm=row["bpm"],
                duration=row["duration"],
                level=row["level"],
                is_deleted=False,
                deleted_at=row["deleted_at"],
            )
            for row in rows
        ]

    def list_deleted(self):
        rows = self.connection.execute(
            """
            SELECT id, name, bpm, duration, level, is_deleted, deleted_at
            FROM exercises
            WHERE is_deleted = 1
            ORDER BY deleted_at DESC
            """
        ).fetchall()
        return [
            Exercise(
                name=row["name"],
                bpm=row["bpm"],
                duration=row["duration"],
                level=row["level"],
                is_deleted=True,
                deleted_at=row["deleted_at"],
            )
            for row in rows
        ]

    def close(self):
        self.connection.close()


def demo():
    model = ExerciseModel(":memory:")
    demo.insert(Exercise("Chromatics", 90, 4.0, "beginner"))
    demo.insert(Exercise("Minor Pentatonic", 100, 3.0, "intermediate"))
    demo.soft_delete(1)
    print("Active:", [e.name for e in demo.list_active()])
    print("Deleted:", [e.name for e in demo.list_deleted()])
    demo.restore(1)
    print("Active after restore:", [e.name for e in demo.list_active()])
    demo.hard_delete(2)
    print("Active after hard delete:", [e.name for e in demo.list_active()])
    demo.close()


if __name__ == "__main__":
    demo()
