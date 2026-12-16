import unittest
from analyze import summarize

class TestSummarize(unittest.TestCase):
    def test_threshold_and_success(self):
        row = {"src_ip": "192.0.2.10", "user": "lab", "action": "failed"}
        success = {**row, "action": "success"}
        self.assertEqual(summarize([row]*3 + [success]), [("192.0.2.10", "lab", 3)])
        self.assertEqual(summarize([row]*2), [])
    def test_empty(self):
        self.assertEqual(summarize([]), [])
    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            summarize([], 0)
