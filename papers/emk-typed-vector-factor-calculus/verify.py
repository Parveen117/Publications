#!/usr/bin/env python3
"""Exact finite controls for typed vector transport and closed ordered products."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
CERT = ROOT / "CERTIFICATE.json"


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def matrix(rows):
    return tuple(tuple(Q(x) for x in row) for row in rows)


def add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(2)) for i in range(2))


def sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(2)) for i in range(2))


def scale(a, c):
    return tuple(tuple(c * a[i][j] for j in range(2)) for i in range(2))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))


def mul(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(2)), Q(0))
                       for j in range(2)) for i in range(2))


def inv(a):
    d = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    require(d != 0, "invertible frame")
    return scale(matrix(((a[1][1], -a[0][1]), (-a[1][0], a[0][0]))), 1 / d)


def mv(a, v):
    return tuple(sum((a[i][j] * v[j] for j in range(2)), Q(0)) for i in range(2))


def vsub(a, b):
    return tuple(a[i] - b[i] for i in range(2))


def vadd(a, b):
    return tuple(a[i] + b[i] for i in range(2))


def pairing(alpha, bridge, v):
    w = mv(bridge, v)
    return sum((alpha[i] * w[i] for i in range(2)), Q(0))


def outer(v, w):
    return tuple(tuple(v[i] * w[j] for j in range(2)) for i in range(2))


def rows(a):
    return [[str(x) for x in row] for row in a]


I = matrix(((1, 0), (0, 1)))
R = matrix(((0, -1), (1, 0)))
K = matrix(((0, 1), (1, 0)))
NEG_I = scale(I, Q(-1))


def f(u02, u12, u01):
    return sub(u02, mul(u12, u01))


def certificate() -> dict:
    checks: dict[str, object] = {}
    rk, kr = mul(R, K), mul(K, R)
    require(mul(R, R) == NEG_I and mul(K, K) == I and
            rk == scale(kr, Q(-1)), "KIR algebra")
    v, w = (Q(1), Q(2)), (Q(3), Q(-1))
    require(mv(rk, v) != mv(kr, v) and
            outer(mv(rk, v), mv(rk, w)) ==
            outer(mv(kr, v), mv(kr, w)),
            "even-rank blindness")
    require(mul(transpose(NEG_I), mul(I, NEG_I)) == I and
            mv(NEG_I, v) != v, "metric return is not carrier return")
    checks["kir_parity_and_return"] = {
        "rk": rows(rk), "kr": rows(kr),
        "even_rank_equal": True, "vector_return_under_minus_i": False,
        "metric_return_under_minus_i": True,
    }

    alpha = (Q(1), Q(2))
    m_vector = (Q(3), Q(4))
    bridge = matrix(((1, 2), (0, 1)))
    ge = matrix(((2, 0), (0, 1)))
    gm = K
    original = pairing(alpha, bridge, m_vector)
    alpha_new = mv(transpose(inv(ge)), alpha)
    vector_new = mv(gm, m_vector)
    bridge_new = mul(ge, mul(bridge, inv(gm)))
    require(original == pairing(alpha_new, bridge_new, vector_new) == 19,
            "E/M bridge and dual-frame invariance")
    checks["typed_dual_bridge"] = {
        "pairing_before": str(original),
        "pairing_after": str(pairing(alpha_new, bridge_new, vector_new)),
        "bridge_after": rows(bridge_new),
    }

    require(add(mul(transpose(R), I), mul(I, R)) == scale(I, Q(0)) and
            add(mul(transpose(K), I), mul(I, K)) == scale(K, Q(2)),
            "finite versus continuous metric")
    epsilon = matrix(((0, 1), (-1, 0)))
    u = matrix(((2, 1), (1, 1)))
    require(mul(transpose(u), mul(epsilon, u)) == epsilon,
            "det-one area preservation")
    checks["area_metric_distinction"] = {
        "area_preserved_by_det_one": True,
        "k_flow_fails_fixed_euclidean_metric": True,
    }

    tx, sx = (Q(1), Q(2)), (Q(3), Q(-1))
    ty, sy = (Q(2), Q(1)), (Q(0), Q(2))
    ut, us = mv(R, tx), mv(R, sx)
    delta_t, delta_s = vsub(ut, ty), vsub(us, sy)
    lhs = sub(outer(ut, us), outer(ty, sy))
    rhs = add(outer(delta_t, us), outer(ty, delta_s))
    require(lhs == rhs, "typed tensor product rule")
    require(sub(mul(R, K), mul(K, R)) == scale(rk, Q(2)),
            "cross-factor commutator")
    sheet_factors = ((R, 1), (inv(R), 1))
    sheet_product = I
    sheet_total = 0
    for transform, sheet_increment in sheet_factors:
        sheet_product = mul(transform, sheet_product)
        sheet_total += sheet_increment
    require(sheet_product == I and sheet_total == 2,
            "declared word returns carrier but not sheet")
    checks["ordered_product_and_cross_term"] = {
        "twisted_product_residue": rows(sub(lhs, rhs)),
        "cross_commutator": rows(sub(mul(R, K), mul(K, R))),
        "identity_product_with_nonzero_sheet": [rows(sheet_product), sheet_total],
    }

    u01, u12, u02 = R, K, I
    s0, s1, s2 = (Q(1), Q(2)), (Q(3), Q(4)), (Q(-1), Q(5))
    d01 = vsub(s1, mv(u01, s0))
    d12 = vsub(s2, mv(u12, s1))
    d02 = vsub(s2, mv(u02, s0))
    d1d0 = vadd(vsub(d12, d02), mv(u12, d01))
    curvature = f(u02, u12, u01)
    require(d1d0 == mv(curvature, s0) and curvature != scale(I, Q(0)),
            "curved exterior square")
    u23, u13, u03 = R, K, R
    bianchi = sub(add(sub(mul(f(u13, u23, u12), u01),
                           f(u03, u23, u02)),
                      f(u03, u13, u01)),
                  mul(u23, curvature))
    require(bianchi == scale(I, Q(0)), "finite Bianchi cancellation")
    g0, g1, g2 = ge, I, K
    u01_new = mul(g1, mul(u01, inv(g0)))
    u12_new = mul(g2, mul(u12, inv(g1)))
    u02_new = mul(g2, mul(u02, inv(g0)))
    require(f(u02_new, u12_new, u01_new) ==
            mul(g2, mul(curvature, inv(g0))), "curvature frame covariance")
    checks["exterior_square_and_bianchi"] = {
        "curvature": rows(curvature),
        "curved_square_value": [str(x) for x in d1d0],
        "tetrahedron_residue": rows(bianchi),
        "frame_covariance": True,
    }

    return {
        "schema": "emk-vector-factor.exact-finite-audit.v1",
        "status": "COMPUTATIONALLY_CALIBRATED",
        "claim_boundary": "selected rational carrier checks; universal written source hypotheses and physical identification not machine-certified",
        "checks": checks,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    require(sys.version_info >= (3, 12), "Python 3.12 or later required")
    encoded = json.dumps(certificate(), indent=2, sort_keys=True) + "\n"
    if args.check:
        require(CERT.read_text(encoding="utf-8") == encoded,
                "certificate differs from exact controls")
        print("PASS_EMK_TYPED_VECTOR_FACTOR_CALCULUS")
    else:
        CERT.write_text(encoded, encoding="utf-8")
        print("WROTE_EMK_TYPED_VECTOR_FACTOR_CALCULUS")


if __name__ == "__main__":
    main()

