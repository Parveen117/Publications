"""Finite vertex-block arithmetic and spin-half cross-form controls."""

import math
import unittest

import numpy as np


def periodic_add(vertex, direction, side):
    out = list(vertex)
    out[direction] = (out[direction]+1) % side
    return tuple(out)


def lower_bound(minimum, maximum, theta):
    ratio = maximum/minimum
    if theta*ratio >= 1/26400:
        return None
    alpha = .5+13200*theta*ratio
    return minimum*math.log((1+1/alpha)/2)/110


class BlockGapTest(unittest.TestCase):
    def test_three_link_cross_form_is_elliptic(self):
        pauli = [np.array([[0., 1.], [1., 0.]]),
                 np.array([[0., -1j], [1j, 0.]]),
                 np.diag([1., -1.])]
        c = np.array([[1.4, .2, -.1], [.2, 1.1, .15], [-.1, .15, 1.6]])
        minimum = np.linalg.eigvalsh(c)[0]
        identity = np.eye(2)
        generators = [[None]*3 for _ in range(3)]
        for i in range(3):
            for a in range(3):
                factors = [identity]*3
                factors[i] = pauli[a]/2
                generators[i][a] = np.kron(np.kron(factors[0], factors[1]), factors[2])
        block = np.zeros((8, 8), dtype=complex)
        for i in range(3):
            for j in range(3):
                for a in range(3):
                    block += c[i, j]*generators[i][a]@generators[j][a]
        self.assertGreaterEqual(np.linalg.eigvalsh(block)[0]+1e-12,
                                minimum*9/4)

    def test_rooted_plaquette_block_incidence(self):
        side = 4
        vertices = [(x, y, z) for x in range(side)
                    for y in range(side) for z in range(side)]
        supports = {v: {v, *(periodic_add(v, i, side) for i in range(3))}
                    for v in vertices}
        self.assertTrue(all(len(support) == 4 for support in supports.values()))
        self.assertTrue(all(sum(v in support for support in supports.values()) == 4
                            for v in vertices))

    def test_explicit_coarse_heat_floor_and_gate(self):
        q = math.exp(-.5)
        trace_bound = ((1+q)/(1-q)**3)**3
        self.assertLess(trace_bound, 45**3)
        self.assertLess((45**3-1)*math.exp(-15), 1/20)
        self.assertGreater(lower_bound(.8, 1.5, 1e-5), 0.)
        self.assertIsNone(lower_bound(.8, 1.5, 1/1000))


if __name__ == "__main__":
    unittest.main()
