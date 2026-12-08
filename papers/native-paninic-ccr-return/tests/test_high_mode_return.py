"""Independent spectral check of the fibrewise high-mode commutator symbol."""

import unittest

import numpy as np


SIZE = 4096
X = np.arange(SIZE) / SIZE
F = np.fft.fftfreq(SIZE, d=1 / SIZE)
K = 2 * np.pi


def dx(a):
    return np.fft.ifft(1j * K * F * np.fft.fft(a)).real


def cutoff(a, j):
    z = np.fft.fft(a)
    z[abs(F) > j] = 0
    return np.fft.ifft(z).real


class HighModeReturn(unittest.TestCase):
    def test_all_pair_normal_bundle_return_matches_adm_defect(self):
        j = 3
        rng = np.random.default_rng(720)

        def field():
            coeff = rng.normal(size=(j, 2))
            return sum(
                coeff[n - 1, 0] * np.cos(n * K * X)
                + coeff[n - 1, 1] * np.sin(n * K * X)
                for n in range(1, j + 1)
            )

        u, t, p, r = (field() for _ in range(4))
        lapses = (np.ones(SIZE), np.cos(K * X), np.sin(2 * K * X), np.cos(3 * K * X))

        def gradients(n):
            # Kappa_g=1; tuple is (delta_u H2, delta_t H2, delta_P H2, delta_R H2).
            a = dx(n) * dx(t)
            b = n * (2 * p - 4 * r)
            c = dx(n * dx(t)) - dx(dx(n) * u)
            d = n * p
            return (a / 2, c / 2, b, -4 * d), (a, b, c, d)

        def high(a):
            return cutoff(a, 2 * j) - cutoff(a, j)

        nonzero = 0
        for n in lapses:
            for m in lapses:
                gn, (an, bn, cn, dn) = gradients(n)
                gm, (am, bm, cm, dm) = gradients(m)
                un, tn, pn, rn = map(high, gn)
                um, tm, pm, rm = map(high, gm)
                # This is [L_N^perp,L_M^perp]/(i*hbar) from the canonical CCR.
                returned = np.mean(un * pm - um * pn + (tn * rm - tm * rn) / 2)
                if abs(returned) > 1e-6:
                    nonzero += 1
                projected_h2 = np.mean(
                    (cutoff(an, j) * cutoff(bm, j) - cutoff(am, j) * cutoff(bn, j)) / 2
                    - cutoff(cn, j) * cutoff(dm, j)
                    + cutoff(cm, j) * cutoff(dn, j)
                )
                v = n * dx(m) - m * dx(n)
                h13 = np.mean(dx(v) * u * p)
                full_adm = np.mean(v * (-p * dx(u) + 2 * r * dx(t)))
                self.assertAlmostEqual(projected_h2 + h13 + returned, full_adm, places=8)
        self.assertGreater(nonzero, 0)


if __name__ == "__main__":
    unittest.main()
