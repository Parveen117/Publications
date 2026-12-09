#!/usr/bin/env python3
"""Exact SymPy checks for H197's homogeneous electric-axis inverse."""

import sympy as sp


def exact_zero(expr):
    return sp.simplify(sp.trigsimp(expr)) == 0


def main():
    th = sp.symbols("theta", real=True)
    c, s = sp.cos(th), sp.sin(th)
    I = sp.eye(2)
    K = sp.diag(1, -1)
    L = sp.Matrix([[0, 1], [1, 0]])
    J = sp.Matrix([[0, -1], [1, 0]])
    R = sp.diag(1, -1)
    P = I + (c * K + s * L) / 4
    pi = sp.Matrix([sp.sqrt(sp.Rational(11, 2)), 0])
    assert all(exact_zero(x) for x in
               R * P * R - (I + (c * K - s * L) / 4))
    assert R * pi == pi
    T = sp.trace(P)
    U = sp.trace(P * P)
    kin = sp.simplify(9 + U - (3 + T)**2 / 2)
    hG = 2 * kin
    hEM = (pi.T * pi)[0] / 2
    assert exact_zero(kin + sp.Rational(11, 8))
    assert exact_zero(hG + hEM)

    Vn = -6 * I + c * K + s * L
    # S_F = -2 pi^T G pi/(A rho^2); at G=A=rho=1.
    S_F = -2 * (pi.T * pi)[0]
    assert S_F == -11
    rate_gpi = (pi.T * Vn * pi)[0] / (pi.T * pi)[0]
    q = rate_gpi - 2 - 2 * (-6)
    assert exact_zero(q - (4 + c))

    e = sp.Matrix([1, 0])
    # w is a constant coordinate direction times a scalar. Normalizing
    # with the evolving metric gives de/dtau=-(Vn_11/2)e; adding the
    # Levi-Civita connection Vn e/2 leaves the transverse rotation.
    cov_e = (Vn * e - Vn[0, 0] * e) / 2
    b = (J * e).dot(cov_e)
    assert exact_zero(b - s / 2)
    assert exact_zero((q - 4)**2 + 4*b**2 - 1)
    assert exact_zero((q.subs(th, -th) - q))
    assert exact_zero((b.subs(th, -th) + b))

    # Check that the full homogeneous H170 kinetic and electric
    # polynomials are reflection invariant at a nonidentity metric.
    G = sp.Matrix([[2, 1], [1, 3]])
    P0 = sp.Matrix([[sp.Rational(1, 2), sp.Rational(2, 3)],
                    [sp.Rational(2, 3), sp.Rational(3, 2)]])
    pi0 = sp.Matrix([2, 1])
    def homogeneous_energy(Gx, Px, pix):
        tr = sp.trace(Gx * Px)
        grav = 9 + sp.trace((Gx * Px)**2) - (3 + tr)**2 / 2
        elec = (pix.T * Gx * pix)[0]
        return grav, elec
    before = homogeneous_energy(G, P0, pi0)
    after = homogeneous_energy(R * G * R, R * P0 * R, R * pi0)
    assert all(exact_zero(x - y) for x, y in zip(before, after))

    # In the chosen conformal-null chart, the chain rule makes the
    # two derivatives of every homogeneous potential identical.
    un, vn = sp.symbols("un vn", real=True)
    tau = (un + vn) / sp.sqrt(2)
    an = sp.Matrix([sp.Function("a1")(tau), sp.Function("a2")(tau)])
    assert all(sp.simplify(x) == 0 for x in an.diff(un) - an.diff(vn))
    print("H197 PASS: constrained circle, reflection, scalar rate, oriented-axis jet, inverse")


if __name__ == "__main__":
    main()
