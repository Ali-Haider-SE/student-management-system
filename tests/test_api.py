"""API tests using Flask's test client."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as app_module  # noqa: E402
from services import StudentService  # noqa: E402


class TestStudentsApi(unittest.TestCase):
    def setUp(self):
        app_module.service = StudentService()
        self.client = app_module.app.test_client()

    def test_create_and_list(self):
        r = self.client.post("/students", json={"name": "Ali", "mark": 88})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.get_json()["grade"], "A")
        self.assertEqual(len(self.client.get("/students").get_json()), 1)

    def test_invalid_mark(self):
        r = self.client.post("/students", json={"name": "Ali", "mark": 101})
        self.assertEqual(r.status_code, 400)

    def test_update_and_delete(self):
        sid = self.client.post("/students", json={"name": "Ali", "mark": 40}).get_json()["id"]
        r = self.client.put(f"/students/{sid}", json={"name": "Ali H", "mark": 72})
        self.assertEqual((r.status_code, r.get_json()["grade"]), (200, "B"))
        self.assertEqual(self.client.delete(f"/students/{sid}").status_code, 200)

    def test_missing_record(self):
        self.assertEqual(self.client.delete("/students/99").status_code, 404)
        self.assertEqual(self.client.put("/students/99", json={"name": "x", "mark": 1}).status_code, 404)

    def test_ids_are_unique(self):
        ids = {self.client.post("/students", json={"name": "A", "mark": 50}).get_json()["id"] for _ in range(3)}
        self.assertEqual(len(ids), 3)


if __name__ == "__main__":
    unittest.main()
