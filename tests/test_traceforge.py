import math
import unittest

from traceforge import estimate, export_csv, width_mm


class TraceForgeTests(unittest.TestCase):
    def test_reference_fixture_matches_independent_values(self):
        ext = estimate(2, 10, 35, 50, "external")
        internal = estimate(2, 10, 35, 50, "internal")
        self.assertAlmostEqual(ext.width_mm, 0.781437, places=5)
        self.assertAlmostEqual(internal.width_mm, 2.032863, places=5)
        self.assertAlmostEqual(ext.drop_mV, 63.0, delta=0.2)
        self.assertAlmostEqual(internal.drop_mV, 24.2, delta=0.2)

    def test_inverse_current_width_round_trip(self):
        for layer in ("external", "internal"):
            for current in (0.25, 1, 2, 5):
                width = width_mm(current, 10, 35, layer)
                # Reconstruct power-law current from the calculated area.
                thickness_mil = 35 / 25.4
                area = (width / 0.0254) * thickness_mil
                k = 0.048 if layer == "external" else 0.024
                recovered = k * 10**0.44 * area**0.725
                self.assertAlmostEqual(recovered, current, places=8)

    def test_length_and_current_scaling(self):
        one = estimate(2, 10, 35, 50, "external")
        two = estimate(2, 10, 35, 100, "external")
        four = estimate(4, 10, 35, 50, "external")
        self.assertAlmostEqual(two.drop_mV, 2 * one.drop_mV, places=8)
        self.assertAlmostEqual(four.loss_mW / one.loss_mW, 2 ** (2 - 1 / 0.725), places=6)

    def test_units_and_csv(self):
        result = estimate(2, 10, 35, 50, "external")
        self.assertGreater(result.resistance_mohm, 0)
        self.assertIn("width_mm", export_csv([result]).splitlines()[0])

    def test_rejects_invalid_inputs(self):
        for args in [(0, 10, 35, 50), (2, -1, 35, 50), (2, 10, 0, 50), (2, 10, 35, 0)]:
            with self.assertRaises(ValueError):
                estimate(*args, "external")
        with self.assertRaises(ValueError):
            estimate(2, 10, 35, 50, "diagonal")


if __name__ == "__main__":
    unittest.main()
