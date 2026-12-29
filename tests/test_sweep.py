import unittest
from sweep import compare


class SweepTests(unittest.TestCase):
    def test_grid(self):
        rows = list(compare(2, 10, 50, 25, .05))
        self.assertEqual(len(rows), 6)
        self.assertEqual([r.routed_mm for r in rows[2:4]], [2, 2.05])
        for r in rows:
            self.assertTrue(r.minimum_mm <= r.routed_mm < r.minimum_mm + .05)
            self.assertLessEqual(r.routed_drop_mv, 25)
            self.assertAlmostEqual(r.routed_loss_mw, 2 * r.routed_drop_mv)
        self.assertAlmostEqual(rows[2].minimum_mm, 2 * rows[4].minimum_mm)

    def test_custom_copper(self):
        rows = list(compare(1, 15, 100, 30, .1, [18]))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0].copper_um, 18)

    def test_invalid_pitch(self):
        for pitch in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                list(compare(2, 10, 50, 25, pitch))
