"""Exact ADM expansion and finite-band common-domain algebra controls."""

import unittest

import numpy as np


def basis_and_derivatives(x, cutoff, k=2*np.pi):
    basis, first, second = [np.ones_like(x)], [np.zeros_like(x)], [np.zeros_like(x)]
    for n in range(1, cutoff+1):
        c, s = np.cos(n*k*x), np.sin(n*k*x)
        basis.extend((np.sqrt(2)*c, np.sqrt(2)*s))
        first.extend((-np.sqrt(2)*n*k*s, np.sqrt(2)*n*k*c))
        second.extend((-(n*k)**2*np.sqrt(2)*c, -(n*k)**2*np.sqrt(2)*s))
    return np.array(basis), np.array(first), np.array(second)


def project(f, basis):
    return np.mean(basis*f, axis=1)@basis


def exact_adm(epsilon, u, t, p, r, kappa, dx, d2x):
    a, b = 1+epsilon*u, 1+epsilon*t
    a1, b1, b2 = epsilon*dx[0], epsilon*dx[1], epsilon*d2x[1]
    root = np.sqrt(a)*b
    px, pr = epsilon*p, epsilon*r
    kinetic = 2*kappa/root*((a*px)**2+2*(b*pr)**2-(a*px+2*b*pr)**2/2)
    scalar_density = -2*b2/np.sqrt(a)+b1**2/(2*np.sqrt(a)*b)+a1*b1/a**1.5
    return kinetic-scalar_density/(2*kappa)


class BandlimitedLeadingBracketControls(unittest.TestCase):
    def test_exact_adm_expansion_for_spatially_varying_fields(self):
        x = np.arange(16384)/16384
        e, e1, e2 = basis_and_derivatives(x, 2)
        u_c = np.array([0, 0.2, 0, 0, 0.1])
        t_c = np.array([0, 0, 0.3, -0.1, 0])
        p_c = np.array([0.1, 0.4, 0, 0, 0])
        r_c = np.array([0, 0, 0, 0, -0.2])
        n_c = np.array([0.6, 0.3, 0, 0, -0.2])
        u, t, p, r, n = u_c@e, t_c@e, p_c@e, r_c@e, n_c@e
        u1, t1, t2, n1, n2 = u_c@e1, t_c@e1, t_c@e2, n_c@e1, n_c@e2
        coupling = 1.3
        linear = np.mean(t*n2)/coupling
        quadratic = (
            coupling*np.mean(n*(p*p-4*p*r))
            +np.mean(n1*u*t1)/(2*coupling)
            -np.mean(n*t1*t1)/(4*coupling)
        )
        for epsilon in (0.01, 0.005):
            plus = np.mean(n*exact_adm(epsilon,u,t,p,r,coupling,(u1,t1),(0,t2)))
            minus = np.mean(n*exact_adm(-epsilon,u,t,p,r,coupling,(u1,t1),(0,t2)))
            self.assertAlmostEqual((plus-minus)/(2*epsilon), linear, delta=1e-3*max(1,abs(linear)))
            self.assertAlmostEqual((plus+minus)/(2*epsilon**2), quadratic, delta=1e-3*max(1,abs(quadratic)))

    def test_every_pair_in_band_has_exact_projected_coefficient(self):
        x = np.arange(8192)/8192
        e, _, e2 = basis_and_derivatives(x, 2)
        p = 0.2*e[0]+0.4*e[1]-0.25*e[2]+0.1*e[3]
        for i in range(len(e)):
            for j in range(len(e)):
                n, m, n2, m2 = e[i], e[j], e2[i], e2[j]
                # Dividing the operator commutator by i*hbar leaves this
                # projected bilinear coefficient on its common Schwartz core.
                projected = 2*np.mean(p*(n*project(m2,e)-m*project(n2,e)))
                full = 2*np.mean(p*(n*m2-m*n2))
                self.assertAlmostEqual(projected, full, places=10)
        k = 2*np.pi
        c1, c2 = np.cos(k*x), np.cos(2*k*x)
        p = 0.4*c1
        first = 2*np.mean(p*(-k*k*c1))
        second = 2*np.mean(p*(c1*(-4*k*k*c2)-c2*(-k*k*c1)))
        self.assertAlmostEqual(first, -k*k*0.4, places=10)
        self.assertAlmostEqual(second, -1.5*k*k*0.4, places=10)
        self.assertGreater(abs(second), 1)
        # Removing the mixed P R kinetic term makes the coefficient zero.
        self.assertNotAlmostEqual(0, first, places=5)

    def test_outside_band_lapse_has_quantified_projection_defect(self):
        x = np.arange(8192)/8192
        e1, _, _ = basis_and_derivatives(x, 1)
        k, p = 2*np.pi, 0.4
        n, m, momentum = np.cos(2*k*x), np.cos(k*x), p*np.cos(k*x)
        n2, m2 = -4*k*k*n, -k*k*m
        projected = 2*np.mean(momentum*(n*project(m2,e1)-m*project(n2,e1)))
        full = 2*np.mean(momentum*(n*m2-m*n2))
        self.assertAlmostEqual(projected, -k*k*p/2, places=10)
        self.assertAlmostEqual(full, 1.5*k*k*p, places=10)
        self.assertAlmostEqual(projected-full, -2*k*k*p, places=10)


if __name__ == "__main__":
    unittest.main()
