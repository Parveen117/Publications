"""Finite Fourier Fisher form and Hellinger quadratic coefficient."""

import math
import unittest

import numpy as np


def positive_band(k):
    rho2 = (2*math.pi)**2
    n2 = np.sum(k*k, axis=-1)
    plus = k.copy()
    plus[..., 0] += 1
    p2 = np.sum(plus*plus, axis=-1)
    a, b = 1+rho2*n2, 1+rho2*p2
    fa, fb = a**-1.5, b**-1.5
    derivative = (fb-fa)/(b-a)
    delta_a = -rho2*(n2+p2+0.5)
    delta_b = 0.5*(-1.5*(fa+fb)+derivative*delta_a)
    return delta_b/np.sqrt(fa*fb)


class FisherConformalPathTest(unittest.TestCase):
    def test_lattice_fisher_sum_is_positive_and_increases(self):
        partial = []
        for n in [4, 8, 12]:
            k = np.arange(-n, n+1)
            xyz = np.stack(np.meshgrid(k, k, k, indexing="ij"), axis=-1)
            # Two symmetric bands give Tr(D^2)=2*sum |D_{k+e1,k}|^2.
            partial.append(float(np.sum(positive_band(xyz)**2)))
        self.assertTrue(0.58 < partial[0] < partial[1] < partial[2] < 0.8)

    def test_finite_hellinger_quadratic_coefficient(self):
        n = 2
        coords = [(i, j, k) for i in range(-n, n+1)
                  for j in range(-n, n+1) for k in range(-n, n+1)]
        index = {k: i for i, k in enumerate(coords)}
        matrix = np.zeros((len(coords), len(coords)))
        for k in coords:
            neighbor = (k[0]+1, k[1], k[2])
            if neighbor in index:
                value = float(positive_band(np.array(k)))
                matrix[index[k], index[neighbor]] = value
                matrix[index[neighbor], index[k]] = value
        eigen = np.linalg.eigvalsh(matrix)
        t = 0.002
        lam = 1+t*eigen
        self.assertGreater(float(np.min(lam)), 0)
        exact = -0.5*np.sum(np.log(2*np.sqrt(lam)/(1+lam)))
        predicted = t*t*np.sum(eigen*eigen)/16
        self.assertLess(abs(exact-predicted)/predicted, 0.01)


if __name__ == "__main__":
    unittest.main()
