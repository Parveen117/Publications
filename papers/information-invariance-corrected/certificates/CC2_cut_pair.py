"""CC2: exact rational qubit controls for a complementary-cut witness.

The general spectral maximum, erasure theorem, and catalogue kernel
criterion are proved in CROSS_CUT_COST.md. This is a finite audit of
their declared rational instances, not a physical apparatus test.
"""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ZERO = Q(0)
ONE = Q(1)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), ZERO)


def rotate(a, cos, sin):
    return (cos * a[0] - sin * a[1], sin * a[0] + cos * a[1])


def prob_plus(bloch, analyzer):
    """Probability of + for equatorial binary effect (I+n_x X+n_y Y)/2."""
    assert dot(analyzer, analyzer) == ONE
    assert dot(bloch, bloch) <= ONE
    return (ONE + dot(bloch[:2], analyzer)) / 2


def pinched_z(bloch):
    return (ZERO, ZERO, bloch[2])


def contrast(bloch, analyzer):
    return prob_plus(bloch, analyzer) - prob_plus(pinched_z(bloch), analyzer)


def result():
    x = (ONE, ZERO)
    y = (ZERO, ONE)
    plus_x = (ONE, ZERO, ZERO)
    minus_x = (-ONE, ZERO, ZERO)
    plus_y = (ZERO, ONE, ZERO)
    minus_y = (ZERO, -ONE, ZERO)
    assert pinched_z(plus_x) == pinched_z(minus_x) == (ZERO, ZERO, ZERO)
    assert pinched_z(plus_y) == pinched_z(minus_y) == (ZERO, ZERO, ZERO)
    # Two distinct target names in one first-cut fibre require 1 exact bit.
    assert len({"+", "-"}) == 2
    assert (prob_plus(plus_x, x), prob_plus(minus_x, x)) == (ONE, ZERO)
    assert (contrast(plus_x, x), contrast(minus_x, x)) == (Q(1, 2), Q(-1, 2))
    assert prob_plus(pinched_z(plus_x), x) == Q(1, 2)
    # Fixed X is blind to a full one-bit Y-only target pair.
    assert (prob_plus(plus_y, x), prob_plus(minus_y, x)) == (Q(1, 2), Q(1, 2))
    assert (prob_plus(plus_y, y), prob_plus(minus_y, y)) == (ONE, ZERO)

    rx, ry = Q(3, 5), Q(4, 5)
    state = (rx, ry, ZERO)  # Pure: 9/25+16/25=1.
    optimal = (rx, ry)
    assert dot(optimal, optimal) == ONE
    assert (contrast(state, x), contrast(state, y),
            contrast(state, optimal)) == (Q(3, 10), Q(2, 5), Q(1, 2))
    # In the Z basis rho_01=(rx-i ry)/2; its modulus squared is 1/4.
    hidden_complex_re_im = (rx / 2, -ry / 2)
    assert dot(hidden_complex_re_im, hidden_complex_re_im) == Q(1, 4)
    # M=(rx X+ry Y)/2 has eigenvalues +/-1/2, trace norm 1.
    assert contrast(state, optimal) == Q(1, 2)

    eps = Q(1, 1000)
    tiny_plus = (eps, ZERO, ZERO)
    tiny_minus = (-eps, ZERO, ZERO)
    assert pinched_z(tiny_plus) == pinched_z(tiny_minus)
    assert contrast(tiny_plus, x) == Q(1, 2000)
    assert prob_plus(tiny_plus, x) - prob_plus(tiny_minus, x) == eps
    # Common unitary observer rotation acts as a common SO(2) on
    # this equatorial Bloch section; a state-only rotation is not it.
    cosine, sine = Q(3, 5), Q(4, 5)
    state_rot = rotate(state[:2], cosine, sine)
    analyzer_rot = rotate(x, cosine, sine)
    assert dot(state_rot, analyzer_rot) == dot(state[:2], x)
    assert dot(state_rot, state_rot) == dot(state[:2], state[:2])
    # The two analyzer rows have rank 2 on the hidden (X,Y) plane.
    assert x[0] * y[1] - x[1] * y[0] == ONE

    return {
        "certificate": "CC2",
        "scope": "selected exact rational qubit cross-cut contrasts; not a general proof or physical apparatus",
        "x_target_repair_labels_bits": [2, 1],
        "x_pair_intact_plus_probabilities": ["1", "0"],
        "x_pair_first_erased_plus_probability": "1/2",
        "x_pair_intact_minus_erased_contrasts": ["1/2", "-1/2"],
        "y_pair_fixed_x_plus_probabilities": ["1/2", "1/2"],
        "y_pair_y_plus_probabilities": ["1", "0"],
        "mixed_phase_bloch_xy": [str(rx), str(ry)],
        "mixed_phase_x_y_optimal_contrasts": ["3/10", "2/5", "1/2"],
        "mixed_phase_hidden_rho01_re_im": [str(q) for q in hidden_complex_re_im],
        "mixed_phase_hidden_trace_distance": "1/2",
        "small_nonzero_phase_exact_repair_bits": 1,
        "small_phase_intact_minus_erased_contrast": "1/2000",
        "common_observer_rotation_contrast_invariant": True,
        "fixed_x_y_catalogue_rank": 2,
        "post_erasure_same_system_recovery": "IMPOSSIBLE_FOR_EQUAL_PINCHED_INPUTS",
        "universal_positive_curvature_or_action_claim": "NONE",
    }


def canonical_bytes(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    payload = canonical_bytes(result())
    digest = hashlib.sha256(payload).hexdigest()
    if sys.argv[1:] == ["--record"]:
        (ROOT / "CC2_RESULT.json").write_bytes(payload)
        (ROOT / "EXPECTED_CC2.sha256").write_text(digest + "\n")
    else:
        assert not sys.argv[1:], "usage: CC2_cut_pair.py [--record]"
        if (ROOT / "EXPECTED_CC2.sha256").read_text().strip() != digest:
            raise SystemExit("CC2 pin mismatch")
        if (ROOT / "CC2_RESULT.json").read_bytes() != payload:
            raise SystemExit("CC2 result mismatch")
    print(f"CC2 PASS {digest}")


if __name__ == "__main__":
    verify()
