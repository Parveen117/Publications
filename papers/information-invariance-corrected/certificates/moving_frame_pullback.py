"""MF1: exact rational controls for the conditional moving-frame theorem.

The general C1/C2 theorem is proved by pullback naturality in the v3 paper.
This certificate checks its declared affine 1+1-dimensional fixtures only.
It never identifies response curvature with spacetime Riemann curvature.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def multiply(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def vector(a, u):
    return tuple(sum(a[i][j] * u[j] for j in range(2)) for i in range(2))


def wedge(u, v):
    return u[0] * v[1] - u[1] * v[0]


def reading(curvature, a, u, s):
    return curvature * wedge(vector(a, u), vector(a, s))


def circulation_p_dv(vertices):
    """Exact integral of p dv along piecewise affine response-space edges."""
    return sum(
        (p0 + p1) * (v1 - v0) / 2
        for (p0, v0), (p1, v1) in zip(vertices, vertices[1:])
    )


def build_result():
    identity = ((Q(1), Q(0)), (Q(0), Q(1)))
    eta = ((Q(1), Q(0)), (Q(0), Q(-1)))
    boost = ((Q(5, 4), Q(-3, 4)), (Q(-3, 4), Q(5, 4)))
    boost_inverse = ((Q(5, 4), Q(3, 4)), (Q(3, 4), Q(5, 4)))
    assert multiply(boost, boost_inverse) == identity
    assert multiply(
        ((boost[0][0], boost[1][0]), (boost[0][1], boost[1][1])),
        multiply(eta, boost),
    ) == eta
    assert determinant(boost) == 1

    # omega=(2p+v)dp+(3p-v)dv has d omega=2 dp wedge dv.
    curvature = Q(3) - Q(1)
    source = ((Q(2), Q(1)), (Q(1), Q(1)))
    u, s = (Q(1), Q(0)), (Q(0), Q(1))
    source_boosted = multiply(source, boost_inverse)
    before = reading(curvature, source, u, s)
    after = reading(curvature, source_boosted, vector(boost, u), vector(boost, s))
    assert before == after == Q(2)
    assert reading(Q(0), source, u, s) == 0

    rank_one = ((Q(1), Q(2)), (Q(2), Q(4)))
    assert determinant(rank_one) == 0
    assert curvature != 0 and reading(curvature, rank_one, u, s) == 0
    assert determinant(source) != 0 and before != 0

    # A closed one-parameter traversal can still enclose a two-control area.
    loop = [(Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)),
            (Q(0), Q(1)), (Q(0), Q(0))]
    assert circulation_p_dv(loop) == Q(1)
    source_loop = [vector(source, x) for x in loop]
    boosted_loop = [vector(boost, x) for x in loop]  # the same geometric loop
    transformed_source_loop = [vector(source_boosted, x) for x in boosted_loop]
    assert transformed_source_loop == source_loop
    assert circulation_p_dv(source_loop) == circulation_p_dv(transformed_source_loop) == Q(1)
    assert circulation_p_dv([vector(rank_one, x) for x in loop]) == 0

    # Matched source/reference subtraction is covariant only when both are
    # transformed and compared on the same event-domain cell and units.
    reference = identity
    reference_boosted = multiply(reference, boost_inverse)
    relative_before = reading(curvature, source, u, s) - reading(curvature, reference, u, s)
    relative_after = (
        reading(curvature, source_boosted, vector(boost, u), vector(boost, s))
        - reading(curvature, reference_boosted, vector(boost, u), vector(boost, s))
    )
    assert relative_before == relative_after == 0
    second_source = ((Q(2), Q(0)), (Q(0), Q(1)))
    second_relative = reading(curvature, second_source, u, s) - reading(curvature, reference, u, s)
    second_relative_boosted = (
        reading(curvature, multiply(second_source, boost_inverse), vector(boost, u), vector(boost, s))
        - reading(curvature, reference_boosted, vector(boost, u), vector(boost, s))
    )
    assert second_relative == second_relative_boosted == Q(2)

    return {
        "certificate": "MF1",
        "scope": "exact rational affine controls; general pullback theorem has a written proof",
        "boost_beta": "3/5",
        "boost_gamma": "5/4",
        "boost_det": str(determinant(boost)),
        "curvature_dp_wedge_dv": str(curvature),
        "rank_two_reading_before_after": [str(before), str(after)],
        "rank_one_reading_with_nonzero_curvature": "0",
        "unit_square_one_path_circulation": "1",
        "same_geometric_loop_source_circulation_before_after": ["1", "1"],
        "matched_relative_reading": "0",
        "nonzero_relative_reading_before_after": [str(second_relative), str(second_relative_boosted)],
        "physical_boost_equivariance": "NOT_TESTED",
        "gravitational_identification": "NOT_CLAIMED",
    }


def canonical_bytes(result):
    return (json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    result = build_result()
    payload = canonical_bytes(result)
    digest = hashlib.sha256(payload).hexdigest()
    expected = (ROOT / "EXPECTED_MF1.sha256").read_text().strip()
    recorded = (ROOT / "MF1_RESULT.json").read_bytes()
    if digest != expected or payload != recorded:
        raise SystemExit("MF1 certificate or recorded result mismatch")
    print(f"MF1 PASS {digest}")


if __name__ == "__main__":
    verify()
