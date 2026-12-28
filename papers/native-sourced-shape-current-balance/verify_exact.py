#!/usr/bin/env python3
"""Exact H194 shape-current and null-energy controls (SymPy only)."""

import sympy as sp


def tf(matrix):
    return matrix - sp.trace(matrix) * sp.eye(2) / 2


def zero_matrix(matrix):
    return all(sp.simplify(entry) == 0 for entry in matrix)


def check(G, U, V, f, k):
    """At one base event, reconstruct derivatives from H155's mixed PDE."""
    Gi = G.inv()
    rho = sp.sqrt(G.det())
    A, B = Gi * U, Gi * V
    lu, lv = sp.trace(A) / 2, sp.trace(B) / 2
    Ju, Jv = tf(A), tf(B)
    source_raw = f * k.T + k * f.T
    C = (
        -2 * (source_raw - (f.T * Gi * k)[0] * G)
        - (lu * V + lv * U) / 2
        + (U * Gi * V + V * Gi * U) / 2
    )
    du_Jv = tf(-A * B + Gi * C)
    dv_Ju = tf(-B * A + Gi * C)
    Q = -4 * rho * tf(Gi * source_raw)  # H155: kappa/e^2 = 2
    lhs = rho * (du_Jv + dv_Ju + lu * Jv + lv * Ju)
    assert zero_matrix(lhs - Q)
    assert zero_matrix(du_Jv - dv_Ju + Ju * Jv - Jv * Ju)
    eu_derivative = rho * (lv * sp.trace(Ju * Ju) / 4
                           + sp.trace(Ju * dv_Ju) / 2)
    ev_derivative = rho * (lu * sp.trace(Jv * Jv) / 4
                           + sp.trace(Jv * du_Jv) / 2)
    eu_rhs = (sp.trace(Ju * Q) - rho * lu * sp.trace(Ju * Jv)) / 4
    ev_rhs = (sp.trace(Jv * Q) - rho * lv * sp.trace(Ju * Jv)) / 4
    assert sp.simplify(eu_derivative - eu_rhs) == 0
    assert sp.simplify(ev_derivative - ev_rhs) == 0


def main():
    u1, u2, u3, v1, v2, v3, f1, f2, k1, k2 = sp.symbols(
        "u1 u2 u3 v1 v2 v3 f1 f2 k1 k2", real=True
    )
    U = sp.Matrix([[u1, u2], [u2, u3]])
    V = sp.Matrix([[v1, v2], [v2, v3]])
    f, k = sp.Matrix([f1, f2]), sp.Matrix([k1, k2])
    check(sp.eye(2), U, V, f, k)

    # A nonidentity positive G, noncommuting spatial/normal responses
    # and nonparallel Maxwell polarization; all checks stay rational.
    check(
        sp.Matrix([[2, 1], [1, 2]]),
        sp.Matrix([[1, 2], [2, -1]]),
        sp.Matrix([[3, -1], [-1, 2]]),
        sp.Matrix([2, -1]), sp.Matrix([1, 3]),
    )

    p, r = sp.symbols("p r", positive=True)
    G = sp.eye(2)
    corner_source = -4 * tf(
        G.inv() * (
            sp.Matrix([p, 0]) * sp.Matrix([[r, 0]])
            + sp.Matrix([r, 0]) * sp.Matrix([[p, 0]])
        )
    )
    K = sp.diag(1, -1)
    assert zero_matrix(corner_source + 4 * p * r * K)
    assert zero_matrix(corner_source - 2 * (-2 * p * r * K))

    # The Maxwell product in an oriented orthonormal transverse frame.
    strength = sp.symbols("strength", real=True)
    L = sp.Matrix([[0, 1], [1, 0]])
    product = (f1 + sp.I * f2) * (k1 + sp.I * k2)
    product_source = -strength * (
        sp.expand_complex(product).as_real_imag()[0] * K
        + sp.expand_complex(product).as_real_imag()[1] * L
    )
    direct_source = -strength * tf(f * k.T + k * f.T)
    assert zero_matrix(product_source - direct_source)
    assert sp.simplify(
        sp.trace(product_source * product_source) / 2
        - strength**2 * (f.T * f)[0] * (k.T * k)[0]
    ) == 0

    eta = sp.Rational(1, 4)
    for sign in (-1, 1):
        Ju = (sign * K - eta * L) / sp.sqrt(2)
        Jv = (sign * K + eta * L) / sp.sqrt(2)
        assert sp.simplify(sp.trace(Ju * Ju) / 4 - sp.Rational(17, 64)) == 0
        assert sp.simplify(sp.trace(Jv * Jv) / 4 - sp.Rational(17, 64)) == 0
        assert sp.simplify(sp.trace(Ju * Jv) - sp.Rational(15, 16)) == 0
        # The spin matrix is sign*eta/2 times the positive quarter turn.
        J = sp.Matrix([[0, -1], [1, 0]])
        assert zero_matrix(
            -(Ju * Jv - Jv * Ju) / 4 - sign * eta * J / 2
        )
    print("H194 PASS: sourced current, two null balances, polarization product, opposite-spin witness")


if __name__ == "__main__":
    main()
