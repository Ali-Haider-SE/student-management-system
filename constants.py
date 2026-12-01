"""Central place for constants shared across the application."""
from http import HTTPStatus

MIN_MARK: float = 0
MAX_MARK: float = 100

# (minimum mark, grade) pairs checked from highest to lowest.
GRADE_THRESHOLDS = (
    (85, "A"),
    (70, "B"),
    (60, "C"),
    (50, "D"),
)
FAIL_GRADE: str = "F"

JOB_DELAY_SECONDS: float = 2.0
VALID_MODES = ("sequential", "threaded", "async")

HTTP_OK = HTTPStatus.OK
HTTP_CREATED = HTTPStatus.CREATED
HTTP_BAD_REQUEST = HTTPStatus.BAD_REQUEST
HTTP_NOT_FOUND = HTTPStatus.NOT_FOUND

ERR_REQUIRED = "name and mark are required"
ERR_NAME = "name must be a non-empty string"
ERR_MARK = f"mark must be a number between {MIN_MARK} and {MAX_MARK}"
ERR_NOT_FOUND = "student not found"
ERR_MODE = "mode must be one of: " + ", ".join(VALID_MODES)
