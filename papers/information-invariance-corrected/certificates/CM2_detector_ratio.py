"""CM2: finite rational checks for a relational packet-intensity diagnostic.

For two positive H145 packet energies K1=c*a^2 and K2=c*b^2 on a
fixed initial slice, define eta=chi^{-1}dchi/i and choose the global
dimensionless one-form beta_rel=log(J1/J2)*eta.  Its exterior
derivative is B_rel=dlog(J1/J2) wedge eta.  Logarithms and the circle
period have written proofs in v4; this fixture records exact ratios
and logarithmic *derivatives*, without evaluating any logarithm.

The local detector field projection has a positive Doppler factor
lambda=exp(-rho).  Positive rational lambdas below test the algebra
of fixed-slice intensity ratios, not a full apparatus boost law.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def wedge(u, v):
    return u[0] * v[1] - u[1] * v[0]


def direction(q):
    """Unit direction with delta=2 arctan(q), using rational entries."""
    v = ((1 - q * q) / (1 + q * q), 2 * q / (1 + q * q))
    assert dot(v, v) == 1
    return v


def phase(u, v):
    """Phase for exact unit vectors as (real, imaginary) rationals."""
    assert dot(u, u) == dot(v, v) == 1
    return (dot(u, v), wedge(u, v))


def intensity(packet_energy, positive_scale):
    assert packet_energy > 0 and positive_scale > 0
    return positive_scale * positive_scale * packet_energy


def relative_ratio(k1, k2, scale1, scale2):
    return intensity(k1, scale1) / intensity(k2, scale2)


def dlog_ratio_da(a, scale1, scale1_prime, scale2, scale2_prime):
    """Derivative for K1=c*a^2, K2 fixed, Jj=scalej^2 Kj."""
    assert a > 0 and scale1 > 0 and scale2 > 0
    return 2 / a + 2 * scale1_prime / scale1 - 2 * scale2_prime / scale2


def dangle_dq(q):
    return 2 / (1 + q * q)


def build_result():
    a, b, c, q = Q(2), Q(3), Q(3), Q(1, 2)
    k1, k2 = c * a * a, c * b * b
    n1, n2 = (Q(1), Q(0)), direction(q)
    chi = phase(n1, n2)
    assert (k1, k2, chi) == (Q(12), Q(27), (Q(3, 5), Q(4, 5)))

    ratio = relative_ratio(k1, k2, Q(1), Q(1))
    angular_jet = dangle_dq(q)
    log_ratio_jet = dlog_ratio_da(a, Q(1), Q(0), Q(1), Q(0))
    b_rel_coefficient = log_ratio_jet * angular_jet
    assert (ratio, log_ratio_jet, angular_jet, b_rel_coefficient) == (
        Q(4, 9), Q(1), Q(8, 5), Q(8, 5))

    # A common constant local rapidity has one common positive Doppler
    # factor.  The intensity ratio, beta_rel and B_rel are unchanged.
    common_scale = Q(5, 4)
    common_j1 = intensity(k1, common_scale)
    common_j2 = intensity(k2, common_scale)
    common_ratio = common_j1 / common_j2
    common_b_jet = dlog_ratio_da(a, common_scale, Q(0), common_scale, Q(0)) * angular_jet
    assert (common_j1, common_j2, common_ratio, common_b_jet) == (
        Q(75, 4), Q(675, 16), ratio, b_rel_coefficient)

    # Independent but CONSTANT packet rapidities leave the phase and
    # B_rel unchanged, yet change J1/J2 and beta_rel by a nonzero closed
    # multiple of eta.  Their angular winding is therefore different.
    unequal_scale1, unequal_scale2 = Q(5, 4), Q(7, 3)
    unequal_ratio = relative_ratio(k1, k2, unequal_scale1, unequal_scale2)
    unequal_b_jet = dlog_ratio_da(
        a, unequal_scale1, Q(0), unequal_scale2, Q(0)) * angular_jet
    assert unequal_ratio == Q(25, 196) != ratio
    assert unequal_b_jet == b_rel_coefficient

    # An a-dependent rapidity DIFFERENCE can change B_rel.  At a=2,
    # choose local positive scale1(a)=1-(a-2)/4 and scale2(a)=1.
    # Its rapidity difference -log(scale1/scale2) has derivative 1/4
    # at this point, the same jet as the illustrative Delta rho=a/4.
    # The scale values and logarithmic derivatives here are rational.
    scale1_at_a, scale1_prime = Q(1), Q(-1, 4)
    scale2_at_a, scale2_prime = Q(1), Q(0)
    rapidity_difference_prime = (
        -scale1_prime / scale1_at_a + scale2_prime / scale2_at_a)
    varying_ratio_at_a = relative_ratio(k1, k2, scale1_at_a, scale2_at_a)
    varying_log_ratio_jet = dlog_ratio_da(
        a, scale1_at_a, scale1_prime, scale2_at_a, scale2_prime)
    varying_b_jet = varying_log_ratio_jet * angular_jet
    assert (rapidity_difference_prime, varying_ratio_at_a,
            varying_log_ratio_jet, varying_b_jet) == (
        Q(1, 4), ratio, Q(1, 2), Q(4, 5))
    assert varying_b_jet != b_rel_coefficient

    # q -> -q conjugates the signed phase; pullback of the oriented
    # two-form by that reflection reverses its sign.  Full exchange of
    # the packet labels also inverts the intensity ratio, so TWO
    # reversals preserve beta_rel and B_rel instead of changing them.
    reflected_chi = phase(n1, direction(-q))
    reversed_comparison_chi = phase(n2, n1)
    reflected_b_pullback = -log_ratio_jet * dangle_dq(-q)
    fixed_ratio_reversed_comparison_b = -b_rel_coefficient
    full_label_swap_ratio = 1 / ratio
    full_label_swap_b = -fixed_ratio_reversed_comparison_b
    assert reflected_chi == reversed_comparison_chi == (Q(3, 5), Q(-4, 5))
    assert reflected_b_pullback == fixed_ratio_reversed_comparison_b == Q(-8, 5)
    assert full_label_swap_ratio == Q(9, 4) and full_label_swap_b == b_rel_coefficient

    return {
        "certificate": "CM2",
        "scope": "finite rational initial-slice ratio and local differential fixtures; global topology proved in text",
        "a_b_c_q": [str(z) for z in (a, b, c, q)],
        "K1_K2": [str(k1), str(k2)],
        "chi12_re_im": [str(z) for z in chi],
        "ratio_J1_over_J2": str(ratio),
        "dlog_ratio_da": str(log_ratio_jet),
        "ddelta_dq": str(angular_jet),
        "B_rel_da_wedge_dq_coefficient": str(b_rel_coefficient),
        "common_positive_doppler_factor": str(common_scale),
        "common_doppler_J1_J2": [str(common_j1), str(common_j2)],
        "common_doppler_ratio": str(common_ratio),
        "common_doppler_B_coefficient": str(common_b_jet),
        "unequal_constant_positive_factors": [str(unequal_scale1), str(unequal_scale2)],
        "unequal_constant_ratio": str(unequal_ratio),
        "unequal_constant_B_coefficient": str(unequal_b_jet),
        "varying_scale1_value_derivative_at_a": [str(scale1_at_a), str(scale1_prime)],
        "varying_scale2_value_derivative_at_a": [str(scale2_at_a), str(scale2_prime)],
        "varying_rapidity_difference_derivative_at_a": str(rapidity_difference_prime),
        "varying_ratio_at_a": str(varying_ratio_at_a),
        "varying_dlog_ratio_da": str(varying_log_ratio_jet),
        "varying_B_coefficient": str(varying_b_jet),
        "reflected_q_phase_re_im": [str(z) for z in reflected_chi],
        "reversed_comparison_phase_re_im": [str(z) for z in reversed_comparison_chi],
        "reflected_q_pullback_B_coefficient": str(reflected_b_pullback),
        "fixed_ratio_reversed_comparison_B_coefficient": str(fixed_ratio_reversed_comparison_b),
        "full_label_swap_ratio": str(full_label_swap_ratio),
        "full_label_swap_B_coefficient": str(full_label_swap_b),
        "logarithm_or_exponential_numerically_evaluated": "NO",
        "physical_boost_or_global_holonomy_test": "NOT_CLAIMED",
    }


def canonical_bytes(result):
    return (json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    result = build_result()
    payload = canonical_bytes(result)
    digest = hashlib.sha256(payload).hexdigest()
    expected = (ROOT / "EXPECTED_CM2.sha256").read_text().strip()
    recorded = (ROOT / "CM2_RESULT.json").read_bytes()
    if digest != expected or payload != recorded:
        raise SystemExit("CM2 certificate or recorded result mismatch")
    print(f"CM2 PASS {digest}")


if __name__ == "__main__":
    verify()
