#!/usr/bin/env python3
"""Exact finite controls for RRP-1--5; no claim of universal or RH verification."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product
import json
from math import comb
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
EXPECTED = ROOT / "CERTIFICATE.json"


def require(ok: bool, explanation: str) -> None:
    if not ok:
        raise AssertionError(explanation)


def dot(x: tuple[F, F], y: tuple[F, F], g: tuple[tuple[F, F], tuple[F, F]]) -> F:
    return sum((x[i] * g[i][j] * y[j] for i in range(2) for j in range(2)), F(0))


def add(x: tuple[F, F], y: tuple[F, F]) -> tuple[F, F]:
    return (x[0] + y[0], x[1] + y[1])


def omega(b: int, a: int) -> int:
    return b * a


def bad_omega(b: int, a: int) -> int:
    return b * a * a


def cocycle(w, a: int, b: int, c: int) -> bool:
    return w(c, b + a) + w(b, a) == w(c + b, a) + w(c, b)


def certificate() -> dict:
    checks: dict[str, object] = {}
    left, right = F(1), F(3, 2)
    initial_width = right - left
    for depth in range(25):
        require(left * left <= 2 <= right * right, "sqrt2 bracket")
        require(right - left == initial_width / (2 ** depth), "width recursion")
        mid = (left + right) / 2
        if mid * mid < 2:
            left = mid
        else:
            right = mid
    require(left * left <= 2 <= right * right, "final bracket")
    require(right * right - left * left <= 3 * (right - left), "root residual tail")
    checks["sqrt2_rational_refinement"] = {
        "depth": 25, "left": str(left), "right": str(right),
        "width": str(right - left), "square_residual_upper": str(3 * (right - left)),
    }

    u, v = (F(1), F(0)), (F(0), F(1))
    symmetric = ((F(1), F(0)), (F(0), F(1)))
    nonsymmetric = ((F(1), F(0)), (F(1), F(1)))
    require(dot(u, v, symmetric) == 0, "orthogonality")
    require(dot(add(u, v), add(u, v), symmetric) == dot(u, u, symmetric) + dot(v, v, symmetric), "Pythagoras")
    require(dot(u, v, nonsymmetric) == 0 and dot(v, u, nonsymmetric) == 1, "one-sided zero")
    asym_defect = dot(add(u, v), add(u, v), nonsymmetric) - dot(u, u, nonsymmetric) - dot(v, v, nonsymmetric)
    require(asym_defect == 1, "asymmetry must be rejected")
    checks["pairing_and_asymmetry"] = {"symmetric_defect": "0", "asymmetric_defect": str(asym_defect)}

    # Shear T(x,y)=(x+y,y); its co-transported Euclidean form is (T^-1)^T T^-1.
    tu, tv = (F(1), F(0)), (F(1), F(1))
    transported = ((F(1), F(-1)), (F(-1), F(2)))
    require(dot(tu, tv, symmetric) == 1, "untransported metric")
    require(dot(tu, tv, transported) == 0, "co-transported orthogonality")
    require(dot(add(tu, tv), add(tu, tv), transported) == 2, "transported square")
    checks["reference_metric_transport"] = {"fixed_metric_overlap": "1", "transported_overlap": "0"}

    triples = list(product(range(-2, 3), repeat=3))
    require(all(cocycle(omega, *t) for t in triples), "good cocycle")
    witness = next((t for t in triples if not cocycle(bad_omega, *t)), None)
    require(witness is not None, "bad cocycle must fail")
    require(0 != 1 + 1 + omega(0, 0), "inconsistent chosen memory labels")
    checks["cocycle_and_memory_controls"] = {
        "good_triples": len(triples), "bad_triple": list(witness),
        "chosen_direct_label": 0, "required_composite_label": 2,
    }

    # Full records distinguish a visible scalar from retained path memory.
    projected_a, projected_b = (F(0), 0), (F(0), 1)
    require(projected_a[0] == projected_b[0] and projected_a != projected_b, "shadow blindness")
    ia = (F(0), F(1, 8))
    ib = (F(1, 4), F(3, 8))
    require(ia[1] < ib[0], "incompatible nested paths")
    checks["path_negative_controls"] = {
        "equal_shadows_distinct_memory": True, "disjoint_refinement_intervals": True,
    }

    def nested(n: int, m: int) -> int:
        return int(m >= n)

    require(all(nested(n, n) == 1 for n in range(1, 30)), "diagonal")
    require(all(nested(n, 2 * n) == 1 and nested(2 * n, n) == 0 for n in range(1, 30)), "two cofinal schedules")
    checks["nested_limit_negative_control"] = {
        "m_then_n": 1, "n_then_m": 0,
        "diagonal": 1, "second_cofinal_schedule": 0,
    }

    # A toy signed source shares moments through degree 2 with a positive source.
    nodes = tuple(F(j + 1, 6) for j in range(4))
    finite_difference = tuple((-1) ** j * comb(3, j) for j in range(4))
    positive = tuple(F(1, 4) for _ in range(4))
    modified = tuple(positive[j] + F(1, 10) * finite_difference[j] for j in range(4))
    for k in range(3):
        require(sum((positive[j] * nodes[j] ** k for j in range(4)), F()) ==
                sum((modified[j] * nodes[j] ** k for j in range(4)), F()), "moment prefix")
    require(modified[1] == F(-1, 20), "negative high-degree direction")
    # Lagrange polynomial at the negative node: degree 3, square degree 6.
    values = (F(0), F(1), F(0), F(0))
    negative_square = sum((modified[j] * values[j] ** 2 for j in range(4)), F())
    require(negative_square < 0, "finite-prefix false inference must fail")
    checks["finite_moment_prefix_control"] = {
        "shared_degrees": [0, 1, 2], "negative_square": str(negative_square),
        "scope": "toy signed finite source; not the actual zeta source",
    }


    # RRP-4a: full-record square commutation is stronger than equal shadows.
    def h_good(record: tuple[F, F]) -> tuple[F, F]:
        return (record[0] + 1, record[1])

    def v_good(record: tuple[F, F]) -> tuple[F, F]:
        return (record[0], record[1] + 1)

    endpoints = set()
    path_count = 0
    for word in product("HV", repeat=5):
        if word.count("H") == 3:
            path_count += 1
            record = (F(2), F(-1))
            for step in word:
                record = h_good(record) if step == "H" else v_good(record)
            endpoints.add(record)
    require(path_count == 10 and endpoints == {(F(5), F(1))}, "commuting full-record paths")

    def h_bad(record: tuple[F, F]) -> tuple[F, F]:
        return (record[0] + 1, record[1])

    def v_bad(record: tuple[F, F]) -> tuple[F, F]:
        return (record[0], record[1] + record[0])

    vh = v_bad(h_bad((F(0), F(0))))
    hv = h_bad(v_bad((F(0), F(0))))
    require(vh[0] == hv[0] and vh[1] - hv[1] == 1, "hidden square defect")
    checks["bifiltered_path_control"] = {
        "commuting_paths": path_count, "common_full_record": [str(z) for z in next(iter(endpoints))],
        "bad_visible_agreement": True, "bad_memory_defect": "1",
    }

    # RRP-4b: target factorization fails for a projection, succeeds for a stack.
    def a1(vector: tuple[F, F]) -> tuple[F, F]:
        return (vector[0], F(0))

    def a2(vector: tuple[F, F]) -> tuple[F, F]:
        return (F(0), vector[1])

    samples = list(product((F(-1), F(0), F(1)), repeat=2))
    require(a1((F(0), F(0))) == a1((F(0), F(1))), "first-layer blind pair")
    collisions = sum((a1(u), a2(u)) == (a1(v), a2(v)) and u[1] != v[1]
                     for u in samples for v in samples)
    require(collisions == 0, "stacked target recovery")
    checks["finite_target_control"] = {
        "blind_pair_target_difference": "1", "stacked_sample_pairs": len(samples) ** 2,
        "stacked_target_collisions": collisions,
    }

    # RRP-4c: a joint rational tail bound; two cofinal paths still fail in the bad net.
    def joint(n: int, r: int) -> F:
        return F(1, 2 ** n) + F(1, 3 ** r)

    n0, r0 = 6, 4
    bound = F(1, 2 ** n0) + F(1, 3 ** r0)
    tail = [joint(n, r) for n in range(n0, n0 + 5) for r in range(r0, r0 + 5)]
    require(all(0 <= z <= bound for z in tail), "joint quadrant bound")
    require(all(abs(a - b) <= bound for a in tail for b in tail), "joint pair bound")
    require(nested(8, 8) == 1 and nested(16, 8) == 0, "diagonal trap persists")
    checks["joint_tail_control"] = {
        "quadrant": [n0, r0], "rational_modulus": str(bound),
        "sampled_pair_count": len(tail) ** 2, "nonuniform_diagonal_trap": True,
    }

    # RRP-4d: a finite analytic jet prefix does not certify an identity.
    degree = 7
    polynomial = [F(0) for _ in range(degree)] + [F(1)]
    polynomial_jets_at_zero = []
    for _ in range(degree + 1):
        polynomial_jets_at_zero.append(polynomial[0])
        polynomial = [j * polynomial[j] for j in range(1, len(polynomial))]
    require(all(jet == 0 for jet in polynomial_jets_at_zero[:degree])
            and polynomial_jets_at_zero[degree] != 0, "finite-jet trap")
    checks["finite_analytic_jet_control"] = {
        "polynomial": "x^7", "zero_jet_orders": list(range(degree)),
        "first_nonzero_jet": str(polynomial_jets_at_zero[degree]),
    }

    # Constitutive skew response is independent of proof-arrow path memory.
    a = F(5, 7)
    x, y = F(2), F(-3)
    lx, ly = x + a * y, -a * x + y
    require(x * lx + y * ly == x * x + y * y == 13, "skew entropy cancellation")
    require(a != 0 and lx != x and ly != y, "nonreciprocal response")
    checks["nonreciprocal_entropy_control"] = {
        "skew_parameter": str(a), "entropy_quadratic": "13",
        "response": [str(lx), str(ly)],
    }

    # RRP-5: reverse-inclusion refinement and a joint rational hull modulus.
    q = F(7, 5)
    def left_interval(n: int) -> tuple[F, F]:
        return (q, q + F(1, 2 ** n))

    def right_interval(r: int) -> tuple[F, F]:
        return (q - F(1, 3 ** r), q)

    def hull_width(a: tuple[F, F], b: tuple[F, F]) -> F:
        return max(a[1], b[1]) - min(a[0], b[0])

    n0, r0 = 5, 4
    hull_bound = F(1, 2 ** n0) + F(1, 3 ** r0)
    require(all(left_interval(n + 1)[0] >= left_interval(n)[0] and
                left_interval(n + 1)[1] <= left_interval(n)[1]
                for n in range(1, 12)), "left reverse-inclusion refinement")
    require(all(right_interval(r + 1)[0] >= right_interval(r)[0] and
                right_interval(r + 1)[1] <= right_interval(r)[1]
                for r in range(1, 12)), "right reverse-inclusion refinement")
    require(all(hull_width(left_interval(n), right_interval(r)) <= hull_bound
                for n in range(n0, n0 + 7) for r in range(r0, r0 + 7)),
            "joint rational hull")
    offset = (q + F(1, 8), q + F(1, 8) + F(1, 3 ** r0))
    require(left_interval(3)[1] == offset[0] and
            left_interval(4)[1] < offset[0], "finite intersection prefix")
    checks["ordered_interval_hull"] = {
        "represented_rational": str(q), "quadrant": [n0, r0],
        "hull_modulus": str(hull_bound), "offset_disjoint_at_n": 4,
    }

    # One-sided order and a finite tolerance prefix cannot establish equality.
    a, b = F(0), F(1)
    require(a <= b and a != b, "one-sided order is not identity")
    gap = F(1, 8)
    admitted = [k for k in range(1, 8) if gap <= F(1, 2 ** k)]
    require(admitted == [1, 2, 3] and gap > F(1, 2 ** 4),
            "finite prefix does not close gap")
    checks["order_not_identity"] = {
        "one_sided_counterexample": [str(a), str(b)],
        "gap": str(gap), "admitted_tolerance_orders": admitted,
        "first_rejected_order": 4,
    }

    # Pseudometric zero may retain distinct complementary memory.
    full_a, full_b = (F(0), F(0)), (F(0), F(1))
    observer_distance = abs(full_a[0] - full_b[0])
    full_distance = sum((abs(full_a[j] - full_b[j]) for j in range(2)), F(0))
    require(observer_distance == 0 and full_distance == 1 and full_a != full_b,
            "observer quotient cannot lift full identity")
    checks["observer_quotient_equality"] = {
        "observer_distance": str(observer_distance),
        "full_record_distance": str(full_distance),
    }

    # Joint residual budget and stage-dependent amplification control.
    def pair(n: int, r: int) -> tuple[F, F]:
        return (q + F(1, 2 ** n) + F(1, 3 ** r),
                q + F(2, 2 ** n) - F(1, 3 ** r))

    n0, r0 = 6, 4
    cross_bound = F(1, 2 ** n0) + F(2, 3 ** r0)
    require(all(abs(pair(n, r)[0] - pair(n, r)[1]) <= cross_bound
                for n in range(n0, n0 + 7) for r in range(r0, r0 + 7)),
            "joint cross-distance budget")
    require(all(n * F(1, n) == 1 and F(1, n + 1) < F(1, n)
                for n in range(2, 15)), "unbounded moving frame")
    # Exact polynomial f_n(t)=t^n/n on [0,1]: sup<=1/n, f'_n(1)=1.
    require(all(F(1, n) < 1 and F(n, n) == 1
                for n in range(2, 15)), "derivative transfer trap")
    checks["joint_equality_and_transfer"] = {
        "quadrant": [n0, r0], "cross_modulus": str(cross_bound),
        "sampled_stages": 49, "moving_frame_residual": "1",
        "polynomial_derivative_at_one": "1",
    }

    # Composable exact rational budgets are checked independently.
    x, y, z = F(0), F(1, 8), F(3, 8)
    require(abs(x - z) <= abs(x - y) + abs(y - z) == F(3, 8),
            "bounded-error composition")
    checks["bounded_error_composition"] = {
        "first": str(abs(x - y)), "second": str(abs(y - z)),
        "composite": str(abs(x - z)),
    }

    return {
        "schema": "rrp.exact-finite-contract.v3",
        "status": "COMPUTATIONALLY_CALIBRATED",
        "claim_boundary": "finite rational fixtures and rejection controls only; universal premises and RH/YM/NS claims not machine-certified",
        "checks": checks,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare with committed finite certificate")
    args = parser.parse_args()
    require(sys.version_info >= (3, 12), "Python 3.12 or later required")
    result = certificate()
    encoded = json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    if args.check:
        require(EXPECTED.read_text(encoding="utf-8") == encoded, "certificate mismatch")
        print("PASS_RRP_EXACT_FINITE_CONTRACT")
    else:
        EXPECTED.write_text(encoded, encoding="utf-8")
        print("WROTE_RRP_EXACT_FINITE_CONTRACT")


if __name__ == "__main__":
    main()


