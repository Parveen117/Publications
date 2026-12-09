#!/usr/bin/env python3
"""Exact finite controls for RRP-1--3; no claim of universal or RH verification."""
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

    return {
        "schema": "rrp.exact-finite-contract.v1",
        "status": "COMPUTATIONALLY_CALIBRATED",
        "claim_boundary": "finite rational fixtures and rejection controls only; universal written proofs and RH not certified",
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

