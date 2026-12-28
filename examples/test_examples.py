import random
import unittest

import point_in_time as pit
import weights


class Examples(unittest.TestCase):
    def test_restatement_is_not_visible_before_it_was_published(self):
        connection = pit.build()
        self.assertIsNone(pit.as_of(connection, "SYN", "2025Q4", "2026-01-31"))
        self.assertEqual(pit.as_of(connection, "SYN", "2025Q4", "2026-03-01"), 100.0)
        self.assertEqual(pit.as_of(connection, "SYN", "2025Q4", "2026-06-01"), 92.0)

    def test_known_weights_are_recovered_from_synthetic_returns(self):
        random.seed(7)
        assets = [[random.gauss(0, 0.01) for _ in range(120)] for _ in range(3)]
        true = [0.5, 0.3, 0.2]
        fund = [sum(w * a[t] for w, a in zip(true, assets)) for t in range(120)]
        for found, expected in zip(weights.estimate(assets, fund), true):
            self.assertAlmostEqual(found, expected, places=2)


if __name__ == "__main__":
    unittest.main()
