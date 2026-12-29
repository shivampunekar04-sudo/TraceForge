import unittest
from traceforge import current_for_width, width_mm


class InverseTests(unittest.TestCase):
    def test_round_trip(self):
        for layer in ("external", "internal"):
            for copper in (17, 35, 70):
                for amps in (0.1, 2, 8):
                    width = width_mm(amps, 15, copper, layer)
                    self.assertAlmostEqual(current_for_width(width, 15, copper, layer), amps)

    def test_layer_ratio(self):
        self.assertAlmostEqual(current_for_width(1, 10, 35, "external"),
                               2 * current_for_width(1, 10, 35, "internal"))

    def test_bounds(self):
        for w in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                current_for_width(w, 10, 35, "external")
        with self.assertRaises(ValueError):
            current_for_width(1, 10, 35, "inner")
