"""Finite tensor-spectrum controls for QG-H31's non-transfer theorem."""

import unittest

import numpy as np


class GapTransferTest(unittest.TestCase):
    def test_metric_rate_can_dominate_gapped_matter(self):
        matter_gap = 0.003
        self.assertGreater(matter_gap, 7/2675)
        matter = np.diag([0., matter_gap, 2*matter_gap])
        sx = np.array([[0., 1.], [1., 0.]])
        for rate in [0.0001, 0.0007, 0.01]:
            total = np.kron(matter, np.eye(2)) + rate*np.kron(
                np.eye(3), np.eye(2)-sx)
            eigenvalues = np.linalg.eigvalsh(total)
            self.assertAlmostEqual(eigenvalues[0], 0, places=13)
            self.assertAlmostEqual(eigenvalues[1],
                                   min(matter_gap, 2*rate), places=13)

    def test_refining_metric_rate_collapses_total_gap(self):
        matter = np.diag([0., 0.004, 0.008, 0.012])
        sx = np.array([[0., 1.], [1., 0.]])
        gaps = []
        for rate in [0.001, 0.0001, 0.00001]:
            full = np.kron(matter, np.eye(2)) + rate*np.kron(
                np.eye(4), np.eye(2)-sx)
            eigenvalues = np.linalg.eigvalsh(full)
            gaps.append(eigenvalues[1]-eigenvalues[0])
        self.assertTrue(gaps[0] > gaps[1] > gaps[2] > 0)
        self.assertAlmostEqual(gaps[-1], 0.00002, places=12)


if __name__ == "__main__":
    unittest.main()
