
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from neonsignal.risk import evaluate_token_risk


class TestRiskEvaluation(unittest.TestCase):

    def test_low_risk(self):
        result = evaluate_token_risk(
            50000, 20, False, False
        )
        self.assertEqual(result["risk_level"], "LOW")

    def test_low_liquidity(self):
        result = evaluate_token_risk(
            5000, 20, False, False
        )
        self.assertEqual(result["risk_level"], "MODERATE")

    def test_high_risk(self):
        result = evaluate_token_risk(
            5000, 70, True, True
        )
        self.assertEqual(result["risk_level"], "HIGH")

    def test_trading_disabled(self):
        result = evaluate_token_risk(
            50000, 20, False, False
        )
        self.assertFalse(
            result["automated_trade_allowed"]
        )

    def test_invalid_liquidity(self):
        with self.assertRaises(ValueError):
            evaluate_token_risk(-100, 20, False, False)

    def test_invalid_holder_percentage(self):
        with self.assertRaises(ValueError):
            evaluate_token_risk(50000, 120, False, False)


if __name__ == "__main__":
    unittest.main()
