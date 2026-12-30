import unittest
from retrieval import retrieve

class RetrievalTests(unittest.TestCase):
    def test_arabic_normalization(self):
        self.assertEqual(retrieve("إدارة", {"ادارة": "projects"}), [("ادارة", "projects")])

    def test_rank_and_limit(self):
        self.assertEqual(retrieve("jobs", {"jobs": "work", "other": "jobs"}, 1), [("jobs", "work")])

    def test_empty(self):
        self.assertEqual(retrieve("", {"a": "b"}), [])
        self.assertEqual(retrieve("a", {"a": "b"}, 0), [])

if __name__ == "__main__":
    unittest.main()
