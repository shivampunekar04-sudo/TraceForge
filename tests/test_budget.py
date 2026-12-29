import unittest
from budget import size


class BudgetTests(unittest.TestCase):
    def test_drop(self):
        result = size(2, 10, 35, 50, 25, "external")
        self.assertAlmostEqual(result.selected_mm, 1.970285714)
        self.assertAlmostEqual(result.loss_mw, 50)
        self.assertEqual(result.limiting, "drop")

    def test_thermal(self):
        result = size(2, 10, 35, 50, 25, "internal")
        self.assertEqual(result.limiting, "thermal")
        self.assertAlmostEqual(result.drop_mv, 24.2, places=1)

    def test_limits(self):
        for length in (5, 50, 500):
            for limit in (1, 25, 1000):
                r = size(2, 10, 35, length, limit, "external")
                self.assertGreaterEqual(r.selected_mm, r.thermal_mm)
                self.assertLessEqual(r.drop_mv, limit)
                self.assertAlmostEqual(r.drop_mv, 2 * 1.724e-8 * length * .001
                                       / (r.selected_mm * .001 * 35e-6) * 1000)

    def test_reject(self):
        for invalid in (0, -1, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                size(2, 10, 35, 50, invalid, "internal")
