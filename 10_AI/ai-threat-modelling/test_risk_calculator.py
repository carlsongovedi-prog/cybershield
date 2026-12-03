import unittest

from risk_calculator import (
    calculate_score,
    classify_priority,
    load_risks,
)


class RiskCalculatorTests(unittest.TestCase):

    def test_normal_risk_calculation(self):
        self.assertEqual(calculate_score(3, 3), 9)

    def test_priority_boundaries(self):
        cases = {
            1: "Low",
            4: "Low",
            5: "Medium",
            9: "Medium",
            10: "High",
            15: "High",
            16: "Critical",
            25: "Critical",
        }

        for score, expected in cases.items():
            with self.subTest(score=score):
                self.assertEqual(
                    classify_priority(score),
                    expected
                )

    def test_invalid_impact_rejected(self):
        for impact in [0, 6, -1, 2.5, True]:
            with self.subTest(impact=impact):
                with self.assertRaises(ValueError):
                    calculate_score(impact, 3)

    def test_invalid_likelihood_rejected(self):
        for likelihood in [0, 6, -1, 2.5, True]:
            with self.subTest(likelihood=likelihood):
                with self.assertRaises(ValueError):
                    calculate_score(3, likelihood)

    def test_invalid_risk_score_rejected(self):
        for score in [0, 26, -1, 2.5, True]:
            with self.subTest(score=score):
                with self.assertRaises(ValueError):
                    classify_priority(score)

    def test_eight_unique_threats_loaded(self):
        risks = load_risks()

        self.assertEqual(len(risks), 8)

        ids = [risk["Threat_ID"] for risk in risks]

        self.assertEqual(len(ids), len(set(ids)))

    def test_all_recorded_scores_are_correct(self):
        risks = load_risks()

        for risk in risks:
            with self.subTest(threat=risk["Threat_ID"]):
                self.assertEqual(
                    risk["Score_Status"],
                    "MATCH"
                )

    def test_all_priority_labels_are_correct(self):
        risks = load_risks()

        for risk in risks:
            with self.subTest(threat=risk["Threat_ID"]):
                self.assertEqual(
                    risk["Priority_Status"],
                    "MATCH"
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
