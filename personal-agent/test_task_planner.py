import unittest
from unittest.mock import patch
from task_planner import plan, execute_step

class PlannerTests(unittest.TestCase):
    @patch("task_planner.chat")
    def test_plan(self, chat):
        chat.return_value = '{"steps":[{"kind":"draft","detail":"Write a CV"}]}'
        task = plan("CV", {})
        self.assertEqual(task["status"], "awaiting_approval")
        with self.assertRaises(PermissionError):
            execute_step(task, 0, {})
        chat.return_value = "Draft text"
        self.assertEqual(execute_step(task, 0, {}, approved=True), "Draft text")

    @patch("task_planner.chat")
    def test_invalid(self, chat):
        chat.return_value = '{"steps":[{"kind":"shell","detail":"run"}]}'
        with self.assertRaises(ValueError):
            plan("test", {})

    def test_research_not_connected(self):
        with self.assertRaises(RuntimeError):
            execute_step({"steps":[{"kind":"research","detail":"search"}]}, 0, {}, True)

if __name__ == "__main__":
    unittest.main()
