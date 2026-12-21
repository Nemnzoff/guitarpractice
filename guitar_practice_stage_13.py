# === Stage 13: Постраничный вывод ===
# Project: GuitarPractice
from typing import List

EXERCISE_PAGE_SIZE_DEFAULT = 10
EXERCISE_PAGE_SIZE_MIN = 1
EXERCISE_PAGE_SIZE_MAX = 100

class ExercisePage:
    def __init__(self, exercises: List, page_number: int, page_size: int, total_pages: int):
        self.exercises = exercises
        self.page_number = page_number
        self.page_size = page_size
        self.total_pages = total_pages

    def has_previous(self) -> bool:
        return self.page_number > 1

    def has_next(self) -> bool:
        return self.page_number < self.total_pages

    def previous_page(self) -> int:
        return self.page_number - 1

    def next_page(self) -> int:
        return self.page_number + 1

def paginate_exercises(exercises: List, page_number: int, page_size: int) -> ExercisePage:
    if page_size < EXERCISE_PAGE_SIZE_MIN:
        raise ValueError("page_size must be at least 1")
    if page_size > EXERCISE_PAGE_SIZE_MAX:
        raise ValueError("page_size must be at most 100")
    if page_number < 1:
        raise ValueError("page_number must be at least 1")

    total_pages = (len(exercises) + page_size - 1) // page_size
    if total_pages == 0:
        total_pages = 1
    if page_number > total_pages:
        page_number = total_pages

    start_index = (page_number - 1) * page_size
    end_index = start_index + page_size
    page_exercises = exercises[start_index:end_index]

    return ExercisePage(page_exercises, page_number, page_size, total_pages)
