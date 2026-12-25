import unittest
from model import fit, predict, risk_level, evaluate, FEATURES


class ModelTests(unittest.TestCase):
    def test_training_and_predictions(self):
        rows = [dict(zip(FEATURES, [40+i*5, 25+i*6, 30+i*5, 2+i*.5, 30+i*5]),
                     final_score=30+i*5) for i in range(10)]
        model = fit(rows, epochs=100)
        low, high = predict(model, rows[0]), predict(model, rows[-1])
        self.assertLess(low[0], high[0])
        self.assertGreater(low[1], high[1])
        self.assertTrue(0 <= high[1] <= 1)
        self.assertEqual(evaluate(model, rows)["n"], 10)

    def test_thresholds(self):
        self.assertEqual([risk_level(p) for p in [0, .3, .6]], ["Low", "Medium", "High"])


if __name__ == "__main__":
    unittest.main()
