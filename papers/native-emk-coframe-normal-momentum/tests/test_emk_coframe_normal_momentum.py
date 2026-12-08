"""Frame-covariant finite coframe identity and signed ADM witness."""

import unittest

import numpy as np


class EMKCoframeNormalMomentumControls(unittest.TestCase):
    def test_exact_finite_metric_change_and_independent_frame_covariance(self):
        h = np.diag([-1.0, 1.0, 1.0, 1.0])
        old = np.eye(4)[:, 1:]
        angle = 0.37
        u = np.eye(4)
        u[2:4, 2:4] = [[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]]
        increment = np.array([[0.0, 0.0, 0.0], [0.03, 0.02, -0.01], [0.02, -0.04, 0.01], [0.01, 0.02, 0.05]])
        new = u@old+increment
        delta_q = new.T@h@new-old.T@h@old
        exact = (u@old).T@h@increment+increment.T@h@(u@old)+increment.T@h@increment
        self.assertLess(np.max(abs(delta_q-exact)), 1e-14)
        self.assertGreater(np.max(abs(delta_q-(exact-increment.T@h@increment))), 1e-4)

        g_old = np.diag([1.2, 0.8, 1.1, 1.3])
        g_new = np.array([[1.0, 0.0, 0.0, 0.0], [0.0, 1.1, 0.1, 0.0], [0.0, 0.0, 0.9, 0.2], [0.0, 0.0, 0.0, 1.2]])
        old_f, new_f = g_old@old, g_new@new
        h_old_f = np.linalg.inv(g_old).T@h@np.linalg.inv(g_old)
        h_new_f = np.linalg.inv(g_new).T@h@np.linalg.inv(g_new)
        u_f = g_new@u@np.linalg.inv(g_old)
        increment_f = new_f-u_f@old_f
        frame_delta = new_f.T@h_new_f@new_f-old_f.T@h_old_f@old_f
        frame_exact = (
            (u_f@old_f).T@h_new_f@increment_f
            +increment_f.T@h_new_f@(u_f@old_f)
            +increment_f.T@h_new_f@increment_f
        )
        self.assertLess(np.max(abs(frame_delta-delta_q)), 1e-14)
        self.assertLess(np.max(abs(frame_exact-exact)), 1e-14)

    def test_opposite_normal_rates_same_initial_metric_opposite_bracket(self):
        coupling, k, lapse, epsilon, delta, t_rate = 1.3, 4*np.pi, 1.2, 0.02, 0.08, 0.7
        h = np.diag([-1.0, 1.0, 1.0, 1.0])
        initial_coframe = np.diag([lapse, 1.0, 1.0, 1.0])
        spacetime_metric = initial_coframe.T@h@initial_coframe
        self.assertAlmostEqual(np.sqrt(-spacetime_metric[0, 0]), lapse)
        self.assertTrue(np.array_equal(spacetime_metric[1:, 0], np.zeros(3)))
        x = np.arange(8192)/8192
        c = np.cos(k*x)
        initial = np.ones_like(x)
        brackets = []
        for sign in (1, -1):
            rate = sign*t_rate
            new_coframe = np.sqrt(1+epsilon*delta*rate*c)
            e = new_coframe-1
            delta_metric = 2*e+e*e
            self.assertLess(np.max(abs(delta_metric-epsilon*delta*rate*c)), 1e-14)
            self.assertAlmostEqual(np.mean(new_coframe**2), 1, places=14)
            self.assertTrue(np.array_equal(initial, np.ones_like(x)))
            p = -rate/(2*coupling*lapse)
            bracket = -k*k*p
            # H59 at q=I: 2 integral pi^xx c'' / epsilon.
            direct = 2*np.mean((p*c)*(-k*k*c))
            self.assertAlmostEqual(direct, bracket, places=12)
            brackets.append(bracket)
        self.assertAlmostEqual(brackets[0], -brackets[1], places=12)
        self.assertGreater(abs(brackets[0]), 1)

    def test_relative_native_return_is_odd_while_even_response_agrees(self):
        rotation = np.array([[0.0, -1.0], [1.0, 0.0]])
        cut = np.array([[0.0, 1.0], [1.0, 0.0]])
        first, second = cut@rotation, rotation@cut
        self.assertTrue(np.array_equal(second, -first))
        self.assertTrue(np.array_equal(np.linalg.inv(first)@second, -np.eye(2)))
        v = np.array([0.7, -0.2])
        self.assertTrue(np.array_equal(second@v, -(first@v)))
        self.assertLess(np.max(abs(np.outer(first@v, first@v)-np.outer(second@v, second@v))), 1e-14)
        y1, y2 = first@np.eye(2), second@np.eye(2)
        for y in (y1, y2):
            g = y.T@y
            a = -y.T@rotation@y
            self.assertAlmostEqual(np.linalg.det(a)/np.linalg.det(g), 1, places=14)


if __name__ == "__main__":
    unittest.main()
