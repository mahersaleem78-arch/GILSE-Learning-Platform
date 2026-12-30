import unittest
from job_matcher import rank_jobs

class MatcherTests(unittest.TestCase):
    def test_ranking(self):
        jobs = [{"title": "Engineer"}, {"title": "Procurement engineer"}]
        result = rank_jobs(jobs, {"keywords": ["engineering", "procurement"]})
        self.assertEqual(result[0]["title"], "Procurement engineer")
        self.assertEqual(result[0]["status"], "needs_review")
    def test_empty(self):
        self.assertEqual(rank_jobs([], {"keywords": []}), [])

if __name__ == "__main__":
    unittest.main()
