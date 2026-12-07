"""Finite noncommuting matter-register perturbation witness for QG-H32."""

import unittest

import numpy as np


class BoundedBridgeTest(unittest.TestCase):
    def test_gap_lower_bound_and_unique_ground(self):
        delta0 = 7/2675
        matter_gap = 0.003
        self.assertGreater(matter_gap, delta0)
        matter = np.diag([0., matter_gap, 2*matter_gap])
        plaquette_average = np.array([[0.2, 0.3, 0.],
                                      [0.3, -0.1, 0.2],
                                      [0., 0.2, 0.1]])
        self.assertLessEqual(np.linalg.norm(plaquette_average, ord=2), 1)
        self.assertGreater(np.linalg.norm(matter@plaquette_average
                                          -plaquette_average@matter), 0)
        sx = np.array([[0., 1.], [1., 0.]])
        sz = np.diag([1., -1.])
        omega = delta0/2
        for eps in [0., delta0/16, delta0/8]:
            total = (np.kron(matter, np.eye(2))
                     +omega*np.kron(np.eye(3), np.eye(2)-sx)
                     +eps*np.kron(plaquette_average, sz))
            eigenvalues = np.linalg.eigvalsh(total)
            gap = eigenvalues[1]-eigenvalues[0]
            self.assertGreaterEqual(gap+1e-13, delta0-2*abs(eps))
            self.assertGreaterEqual(gap+1e-13, 3*delta0/4)

    def test_average_of_bounded_plaquettes_stays_bounded(self):
        values = np.array([-1., -0.2, 0.4, 1.])
        self.assertLessEqual(abs(float(np.mean(values))), 1)
        self.assertEqual(float(np.mean(np.ones(100))), 1)


if __name__ == "__main__":
    unittest.main()
