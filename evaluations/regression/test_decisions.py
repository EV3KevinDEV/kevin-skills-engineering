"""Independent arithmetic checks for fixtures, not a score of generated text."""
from decimal import Decimal as D
from fractions import Fraction
import unittest


class DecisionChecks(unittest.TestCase):
    def test_energy_limit(self):
        need = D("0.9") * 10
        self.assertEqual(need - 6, 3)
        self.assertEqual(D(6) / 10, D("0.6"))

    def test_clearance_endpoints(self):
        gap = min(slot - tab for slot in (D("10.10"), D("10.30"))
                  for tab in (D("9.88"), D("10.12")))
        self.assertEqual(gap, D("-0.02"))
        self.assertEqual(D("0.05") - gap, D("0.07"))

    def test_fixed_sample_no_failures(self):
        for success, alpha, n in [(99, 5, 299), (95, 10, 45)]:
            target, risk = Fraction(success, 100), Fraction(alpha, 100)
            self.assertGreater(target ** (n - 1), risk)
            self.assertLessEqual(target ** n, risk)

    def test_unincurred_prepayment(self):
        paid_incurred, prepaid, future_contract, remaining = 4000, 1000, 2000, 3000
        forecast = paid_incurred + future_contract + remaining
        self.assertEqual(forecast, 9000)
        self.assertEqual(forecast - paid_incurred - prepaid, 4000)

    def test_forecast(self):
        committed_balance = 3000 - 1000
        self.assertEqual([4000 + committed_balance + r for r in (3000, 5000)], [9000, 11000])


if __name__ == "__main__":
    unittest.main()
