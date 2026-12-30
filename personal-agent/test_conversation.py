import tempfile
import unittest
from pathlib import Path
from conversation import load, save, respond

class ConversationTests(unittest.TestCase):
    def test_memory_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "memory.json"
            data = load(p)
            _, changed = respond("/remember style=مختصر", data)
            self.assertTrue(changed)
            save(p, data)
            restored = load(p)
            self.assertEqual(restored["facts"]["style"], "مختصر")
            self.assertTrue(respond("/forget style", restored)[1])
            self.assertNotIn("style", restored["facts"])
    def test_invalid_and_feedback(self):
        data = {"facts": {}, "feedback": []}
        self.assertFalse(respond("/remember invalid", data)[1])
        self.assertTrue(respond("/feedback ask first", data)[1])
        self.assertEqual(data["feedback"], ["ask first"])
        self.assertFalse(respond("hello", data)[1])
    def test_recall_and_question(self):
        data = {"facts": {"location": "Syria"}, "feedback": []}
        answer, changed = respond("/recall syria", data)
        self.assertIn("location", answer)
        self.assertFalse(changed)
        self.assertIn("وظيفة", respond("/question", data)[0])
    def test_corrupt_memory(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "memory.json"
            p.write_text("bad", encoding="utf-8")
            with self.assertRaises(ValueError):
                load(p)
            self.assertEqual(p.read_text(), "bad")

if __name__ == "__main__":
    unittest.main()
