import unittest

from analyzer import CONTROLS, evaluate


class AnalyzerTests(unittest.TestCase):
    def test_all_controls_pass(self):
        score, findings = evaluate({key: True for key, _, _ in CONTROLS})
        self.assertEqual(100, score)
        self.assertTrue(all(item["passed"] for item in findings))

    def test_missing_critical_control_reduces_score(self):
        data = {key: True for key, _, _ in CONTROLS}
        critical_key = next(key for key, _, severity in CONTROLS if severity == "critical")
        data[critical_key] = False
        score, findings = evaluate(data)
        self.assertLess(score, 100)
        self.assertTrue(any(not item["passed"] for item in findings))


if __name__ == "__main__":
    unittest.main()