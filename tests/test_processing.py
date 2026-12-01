"""Tests for the three execution modes (short delay keeps tests fast)."""
import os
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import processing  # noqa: E402

DELAY = 0.2


class TestProcessing(unittest.TestCase):
    def test_all_modes_return_four_jobs(self):
        for mode in processing.RUNNERS:
            with self.subTest(mode=mode):
                out = processing.process(mode, DELAY)
                self.assertEqual(out["jobs"], 4)
                self.assertEqual([r["job"] for r in out["results"]], list(processing.JOB_NAMES))

    def test_sequential_is_slower_than_concurrent(self):
        seq = processing.process("sequential", DELAY)["elapsed_seconds"]
        thr = processing.process("threaded", DELAY)["elapsed_seconds"]
        asy = processing.process("async", DELAY)["elapsed_seconds"]
        self.assertGreaterEqual(seq, 4 * DELAY * 0.95)
        self.assertLess(thr, 2 * DELAY)
        self.assertLess(asy, 2 * DELAY)


if __name__ == "__main__":
    unittest.main()
