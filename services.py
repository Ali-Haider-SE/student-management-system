"""Business logic for student records (no Flask code in this module)."""
from typing import Any, Dict, List, Optional

from constants import (ERR_MARK, ERR_NAME, ERR_REQUIRED, FAIL_GRADE,
                       GRADE_THRESHOLDS, MAX_MARK, MIN_MARK)


class ValidationError(ValueError):
    """Raised when student input is invalid."""


def calculate_grade(mark: float) -> str:
    """Return the letter grade for a mark.

    Thresholds: A >= 85, B >= 70, C >= 60, D >= 50, otherwise F.
    Raises ValidationError if the mark is not a number in 0-100.
    """
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValidationError(ERR_MARK)
    if mark != mark or not MIN_MARK <= mark <= MAX_MARK:  # NaN or out of range
        raise ValidationError(ERR_MARK)
    for minimum, grade in GRADE_THRESHOLDS:
        if mark >= minimum:
            return grade
    return FAIL_GRADE


def validate_student(data: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """Validate and normalise a student payload; return clean name/mark."""
    if not isinstance(data, dict) or "name" not in data or "mark" not in data:
        raise ValidationError(ERR_REQUIRED)
    name = data["name"]
    if not isinstance(name, str) or not name.strip():
        raise ValidationError(ERR_NAME)
    calculate_grade(data["mark"])  # raises ValidationError when invalid
    return {"name": name.strip(), "mark": data["mark"]}


class StudentService:
    """In-memory storage and CRUD operations for student records."""

    def __init__(self) -> None:
        self._students: Dict[int, Dict[str, Any]] = {}
        self._next_id: int = 1

    def list_students(self) -> List[Dict[str, Any]]:
        return list(self._students.values())

    def create(self, data: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        clean = validate_student(data)
        record = {"id": self._next_id, **clean, "grade": calculate_grade(clean["mark"])}
        self._students[self._next_id] = record
        self._next_id += 1
        return record

    def update(self, student_id: int, data: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        if student_id not in self._students:
            return None
        clean = validate_student(data)
        record = self._students[student_id]
        record.update(clean, grade=calculate_grade(clean["mark"]))
        return record

    def delete(self, student_id: int) -> bool:
        return self._students.pop(student_id, None) is not None
