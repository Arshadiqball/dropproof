import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaveoneout

class LeaveOneOutTests(unittest.TestCase):
    def test_detects_dependence_on_top_source(self):
        def answer(sources):
            return sources[0] if sources else "none"
        result = leaveoneout.compare(["top", "other"], answer)
        self.assertTrue(result["depended"])
        self.assertEqual(result["without_top"], "other")
        self.assertEqual(result["removed"], "top")

    def test_stable_answer_does_not_depend(self):
        result = leaveoneout.compare(["top", "other"], lambda sources: "same")
        self.assertFalse(result["depended"])
        self.assertEqual(result["with_top"], result["without_top"])

    def test_empty_sources_rejected(self):
        with self.assertRaises(ValueError):
            leaveoneout.compare([], lambda sources: "x")

    def test_single_source_compares_with_empty(self):
        result = leaveoneout.compare(["only"], lambda sources: ",".join(sources))
        self.assertEqual(result["without_top"], "")
        self.assertTrue(result["depended"])

if __name__ == "__main__":
    unittest.main()
