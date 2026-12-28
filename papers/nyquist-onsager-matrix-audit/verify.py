#!/usr/bin/env python3
"""Selected exact finite controls for the scoped Nyquist–Onsager matrix audit."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
CERT = ROOT / "CERTIFICATE.json"
ZERO = (0, 0)
ONE = (1, 0)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def norm_sq(a):
    return a[0] ** 2 + a[1] ** 2


def matmul(a, b):
    n = len(a)
    return tuple(tuple(sum_gaussian(mul(a[i][k], b[k][j]) for k in range(n))
                       for j in range(n)) for i in range(n))


def sum_gaussian(values):
    out = ZERO
    for value in values:
        out = add(out, value)
    return out


def mat_sub(a, b):
    return tuple(tuple(sub(a[i][j], b[i][j]) for j in range(len(a)))
                 for i in range(len(a)))


def frob_sq(a):
    return sum(norm_sq(entry) for row in a for entry in row)


def cyclic_ratio_squared(z, roots):
    n = len(z)
    require(n == len(roots) and n >= 2, "cyclic dimension")
    p = tuple(tuple(z[i] if i == j else ZERO for j in range(n)) for i in range(n))
    shift = tuple(tuple(ONE if i == (j + 1) % n else ZERO for j in range(n))
                  for i in range(n))
    omega = tuple(tuple(roots[i] if i == j else ZERO for j in range(n))
                  for i in range(n))
    m = matmul(p, shift)
    comm = mat_sub(matmul(m, omega), matmul(omega, m))
    denominator = frob_sq(m)
    require(denominator > 0, "zero signal has undefined ideal ratio")
    return Q(frob_sq(comm), denominator), denominator


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a)))


def qmatmul(a, b):
    n = len(a)
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(n)), Q(0))
                       for j in range(n)) for i in range(n))


def qnorm_sq(a):
    return sum((x * x for row in a for x in row), Q(0))


def symmetric_skew(a):
    at = transpose(a)
    return (tuple(tuple((a[i][j] + at[i][j]) / 2 for j in range(len(a)))
                  for i in range(len(a))),
            tuple(tuple((a[i][j] - at[i][j]) / 2 for j in range(len(a)))
                  for i in range(len(a))))


def quadratic(a, x):
    return sum((x[i] * a[i][j] * x[j] for i in range(len(x))
                for j in range(len(x))), Q(0))


def count_gap(bandwidth: Q, window: Q, count: int):
    require(bandwidth >= 0 and window > 0 and count >= 1, "count-domain")
    required = ceil(2 * bandwidth * window) + 1
    return required, Q(max(0, required - count), required)


def certificate() -> dict:
    checks: dict[str, object] = {}
    needed, passed = count_gap(Q(2), Q(1), 10)
    _, failed = count_gap(Q(2), Q(1), 3)
    require(needed == 5 and passed == 0 and failed == Q(2, 5),
            "count threshold")
    alias = all((2 * j) % 10 == (12 * j) % 10 for j in range(10))
    require(alias, "wrong-bandwidth alias pair")
    checks["count_and_alias_control"] = {
        "bandwidth": "2", "window": "1", "required": needed,
        "count_10_gap": str(passed), "count_3_gap": str(failed),
        "distinct_tones_identical_10_samples": alias,
        "tones_hz": [2, 12], "sample_rate_hz": 10,
    }

    response = ((Q(2), Q(3)), (Q(-3), Q(1)))
    sym, skew = symmetric_skew(response)
    x = (Q(2), Q(-1))
    entropy = quadratic(response, x)
    require(entropy == quadratic(sym, x) == 9 and
            quadratic(skew, x) == 0 and qnorm_sq(skew) > 0,
            "symmetric/skew entropy split")
    indefinite = ((Q(1), Q(2)), (Q(2), Q(1)))
    require(quadratic(indefinite, (Q(1), Q(-1))) == -2,
            "symmetry alone is not positivity")
    checks["response_split"] = {
        "entropy": str(entropy), "skew_quadratic": "0",
        "symmetric_indefinite_witness": "-2",
    }

    raw = ((Q(1), Q(1)), (Q(-1), Q(1)))
    raw_s, raw_a = symmetric_skew(raw)
    ratio_sq = qnorm_sq(raw_a) / qnorm_sq(raw_s)
    g_inv = ((Q(1, 2), Q(0)), (Q(0), Q(1)))
    moved = qmatmul(transpose(g_inv), qmatmul(raw, g_inv))
    moved_s, moved_a = symmetric_skew(moved)
    moved_ratio_sq = qnorm_sq(moved_a) / qnorm_sq(moved_s)
    require(ratio_sq == 1 and moved_ratio_sq == Q(8, 17),
            "Frobenius skew ratio is frame dependent")
    require(quadratic(raw, (Q(1), Q(2))) ==
            quadratic(moved, (Q(2), Q(2))), "quadratic covariance")
    checks["frame_control"] = {
        "ideal_ratio_sq": str(ratio_sq),
        "rescaled_ratio_sq": str(moved_ratio_sq),
        "quadratic_invariant": str(quadratic(raw, (Q(1), Q(2)))),
    }

    roots4 = ((1, 0), (0, 1), (-1, 0), (0, -1))
    z_a = ((1, 0), (2, 0), (3, 0), (4, 0))
    z_b = ((1, 1), (0, 0), (2, -1), (0, 0))
    r_a, norm_a = cyclic_ratio_squared(z_a, roots4)
    r_b, norm_b = cyclic_ratio_squared(z_b, roots4)
    r2, _ = cyclic_ratio_squared(((1, 0), (3, 0)), ((1, 0), (-1, 0)))
    require(norm_a != norm_b and r_a == r_b == 2 and r2 == 4,
            "cyclic commutator sample blindness")
    checks["cyclic_commutator_obstruction"] = {
        "n4_distinct_signal_norms_sq": [norm_a, norm_b],
        "n4_both_ratio_sq": str(r_a),
        "n2_ratio_sq": str(r2), "zero_signal_ratio": "undefined",
    }

    # Vault's stated monic-degree-three example p(z)=z^3+9/10.
    # At the three cube roots of unity, z^3=1 and every sample is 19/10.
    # The polar unitary of M=(19/10)S is S, irrespective of winding.
    c = Q(9, 10)
    sample = Q(1) + c
    shift3 = tuple(tuple(Q(i == (j + 1) % 3) for j in range(3))
                   for i in range(3))
    identity3 = tuple(tuple(Q(i == j) for j in range(3))
                      for i in range(3))
    weighted = tuple(tuple(sample * shift3[i][j] for j in range(3))
                     for i in range(3))
    require(Q(0) < c < Q(1) and sample == Q(19, 10),
            "three roots of z^3+9/10 are strictly inside unit circle")
    require(qmatmul(transpose(shift3), shift3) == identity3 and
            qmatmul(qmatmul(shift3, shift3), shift3) == identity3 and
            qmatmul(transpose(weighted), weighted) ==
            tuple(tuple(sample * sample * identity3[i][j] for j in range(3))
                  for i in range(3)) and
            sum(shift3[i][i] for i in range(3)) == 0,
            "source polar unitary is a three-cycle")
    checks["vault_winding_counterexample"] = {
        "monic_polynomial": "z^3+9/10",
        "three_samples": [str(sample)] * 3,
        "matrix_is_positive_scalar_times_shift": True,
        "polar_unitary_is_shift": True,
        "shift_cubed_is_identity": True,
        "root_count_inside_by_exact_argument": 3,
        "principal_trace_log_turns_by_conjugate_eigenphases": "0",
        "other_class_same_samples": "constant 19/10 has zero roots; it is not monic degree three",
    }

    return {
        "schema": "nyquist-onsager.exact-finite-audit.v1",
        "status": "COMPUTATIONALLY_CALIBRATED",
        "claim_boundary": "finite matrix and count controls only; no physical reciprocity, signal-sensitive curvature, universal sampling or experiment certified",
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
        print("PASS_NYQUIST_ONSAGER_MATRIX_AUDIT")
    else:
        CERT.write_text(encoded, encoding="utf-8")
        print("WROTE_NYQUIST_ONSAGER_MATRIX_AUDIT")


if __name__ == "__main__":
    main()

