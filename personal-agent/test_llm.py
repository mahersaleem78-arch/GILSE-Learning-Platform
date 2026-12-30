import unittest
from unittest.mock import patch, MagicMock
import io
from llm import chat, ModelError

class ModelTests(unittest.TestCase):
    def test_remote_rejected(self):
        for endpoint in ["https://example.com", "http://example.com", "http://127.0.0.1@evil.test"]:
            with self.assertRaises(ValueError):
                chat("hello", {}, endpoint=endpoint)

    @patch("llm.urllib.request.build_opener")
    def test_response(self, build):
        opener = MagicMock()
        build.return_value = opener
        opener.open.return_value.__enter__.return_value = io.BytesIO(b'{"message":{"content":"hello"}}')
        self.assertEqual(chat("hi", {}), "hello")

    @patch("llm.urllib.request.build_opener")
    def test_unavailable(self, build):
        build.return_value.open.side_effect = OSError("offline")
        with self.assertRaises(ModelError):
            chat("hi", {})

if __name__ == "__main__":
    unittest.main()
