"""Unit tests for grade calculation.

Thresholds: A >= 85, B >= 70, C >= 60, D >= 50, F < 50 (valid marks 0-100).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services import ValidationError, calculate_grade  # noqa: E402


class TestGradeNormal(unittest.TestCase):
    def test_a(self):
        self.assertEqual(calculate_grade(92), "A")

    def test_b(self):
        self.assertEqual(calculate_grade(75), "B")

    def test_c(self):
        self.assertEqual(calculate_grade(65), "C")

    def test_d(self):
        self.assertEqual(calculate_grade(55), "D")

    def test_f(self):
        self.assertEqual(calculate_grade(30), "F")

    def test_float_mark(self):
        self.assertEqual(calculate_grade(84.9), "B")


class TestGradeBoundary(unittest.TestCase):
    def test_lower_limit(self):
        self.assertEqual(calculate_grade(0), "F")

    def test_upper_limit(self):
        self.assertEqual(calculate_grade(100), "A")

    def test_each_threshold(self):
        cases = {85: "A", 84: "B", 70: "B", 69: "C", 60: "C", 59: "D", 50: "D", 49: "F"}
        for mark, grade in cases.items():
            with self.subTest(mark=mark):
                self.assertEqual(calculate_grade(mark), grade)


class TestGradeInvalid(unittest.TestCase):
    def test_negative(self):
        with self.assertRaises(ValidationError):
            calculate_grade(-1)

    def test_above_100(self):
        with self.assertRaises(ValidationError):
            calculate_grade(100.1)

    def test_string(self):
        with self.assertRaises(ValidationError):
            calculate_grade("90")

    def test_none(self):
        with self.assertRaises(ValidationError):
            calculate_grade(None)

    def test_bool(self):
        with self.assertRaises(ValidationError):
            calculate_grade(True)

    def test_nan(self):
        with self.assertRaises(ValidationError):
            calculate_grade(float("nan"))


if __name__ == "__main__":
    unittest.main()
