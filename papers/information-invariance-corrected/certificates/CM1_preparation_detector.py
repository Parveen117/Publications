"""CM1: exact rational controls for a prepared two-packet observer example.

H145 supplies the exact same-metric packet family; the v4 paper supplies
the general control-space arguments.  This certificate checks one rational
local fixture only.  Its selected beta=K_1 d(delta) is a control diagnostic,
not thermodynamic accessibility, SO(2) transport curvature, or Riemann.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def unit_direction(q):
    """Rational unit vector at delta(q)=2 arctan(q)."""
    denominator = 1 + q * q
    direction = ((1 - q * q) / denominator, 2 * q / denominator)
    assert dot(direction, direction) == 1
    return direction


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def wedge(u, v):
    return u[0] * v[1] - u[1] * v[0]


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def scale(s, v):
    return (s * v[0], s * v[1])


def pair_phase(u, v, norm_u, norm_v):
    """Exact (real, imaginary) signed normalized dot/wedge phase."""
    assert norm_u > 0 and norm_v > 0
    assert dot(u, u) == norm_u * norm_u
    assert dot(v, v) == norm_v * norm_v
    return (dot(u, v) / (norm_u * norm_v),
            wedge(u, v) / (norm_u * norm_v))


def energy(a, c):
    return c * a * a


def control_coefficient(a, c, q):
    """Coefficient of dK_1 wedge d(delta) in the (a,q) chart."""
    d_energy_da = 2 * c * a
    d_angle_dq = 2 / (1 + q * q)
    return d_energy_da * d_angle_dq


def response_reading(omega_pv, determinant):
    """The calibrated response pullback coefficient Omega_pv det(DX)."""
    return omega_pv * determinant


def rectangle_circulation(k_low, k_high, delta_low, delta_high):
    """Exact integral of selected beta=K_1 d(delta) on a local rectangle."""
    return (k_high - k_low) * (delta_high - delta_low)


def metric_thermo_event_leading_determinant(p, f, f_prime, p_prime, kappa, c):
    """Coefficient of t in det D(v_x,v_perp) for H93's (t,x) chart.

    H93.14 has v_x,t=c(kappa*p-f/p), v_perp,t=-2c*kappa*p
    at t=0, while both v values are spatially constant there.  Thus
    v_,x=t*partial_x(v_,t)|_0+O(t^2).  This is a jet control, not an
    exact finite-time evaluation or a metric reconstruction theorem.
    """
    vx_t = c * (kappa * p - f / p)
    vperp_t = -2 * c * kappa * p
    dx_vx_t = c * (kappa * p_prime - f_prime / p + f * p_prime / (p * p))
    dx_vperp_t = -2 * c * kappa * p_prime
    direct = determinant(((vx_t, dx_vx_t), (vperp_t, dx_vperp_t)))
    simplified = 2 * c * c * kappa * (2 * f * p_prime / p - f_prime)
    assert direct == simplified
    return direct, (vx_t, vperp_t, dx_vx_t, dx_vperp_t)


def build_result():
    a, c, q = Q(2), Q(3), Q(1, 2)
    n1, n2 = (Q(1), Q(0)), unit_direction(q)
    b = Q(3)
    v1, v2 = scale(a, n1), scale(b, n2)
    chi = pair_phase(v1, v2, a, b)
    assert chi == (Q(3, 5), Q(4, 5))
    assert chi[0] * chi[0] + chi[1] * chi[1] == 1

    k1 = energy(a, c)
    d_k_da = 2 * c * a
    d_delta_dq = 2 / (1 + q * q)
    calibrated_jacobian = ((d_k_da, Q(0)), (Q(0), d_delta_dq))
    det_dq = determinant(calibrated_jacobian)
    assert (k1, d_k_da, d_delta_dq, det_dq) == (
        Q(12), Q(12), Q(8, 5), Q(96, 5))
    assert det_dq == control_coefficient(a, c, q)
    assert det_dq != 0  # rank two for (K_1, delta) on this local patch

    # Metric input is f=sum(phi_j'^2)/e^2, independent of q for the
    # separated H145 packets.  At fixed a, q and -q have the same f.
    negative_q_phase = pair_phase(v1, scale(b, unit_direction(-q)), a, b)
    assert negative_q_phase == (Q(3, 5), Q(-4, 5))
    assert energy(a, c) == k1
    assert control_coefficient(a, c, -q) == det_dq

    # A positive longitudinal Doppler factor scales both transverse
    # vectors; positive independent rescalings obey the same algebraic
    # cancellation.  This does not certify a physical apparatus boost.
    common_doppler = Q(5, 4)
    boosted_phase = pair_phase(
        scale(common_doppler, v1), scale(common_doppler, v2),
        common_doppler * a, common_doppler * b)
    independently_scaled_phase = pair_phase(
        scale(Q(5, 4), v1), scale(Q(7, 3), v2),
        Q(5, 4) * a, Q(7, 3) * b)
    assert boosted_phase == independently_scaled_phase == chi

    # Reversing comparison order conjugates chi while the selected energy
    # channel K_1 stays fixed.  Reflection q -> -q pulls the two-form
    # back with a minus sign even though its coefficient at -q is positive.
    swapped_phase = pair_phase(v2, v1, b, a)
    reflected_form_coefficient = -control_coefficient(a, c, -q)
    swapped_angle_coefficient = -det_dq
    assert swapped_phase == (chi[0], -chi[1])
    assert reflected_form_coefficient == swapped_angle_coefficient == Q(-96, 5)

    # Local response X=(p,v)=(K_1,delta) is an explicitly chosen calibration.
    # With omega=p dv, Omega=dp wedge dv.  With omega=d(p^2+v^2),
    # Omega=0 regardless of the rank-two prepared source.
    curved_response = response_reading(Q(1), det_dq)
    flat_response = response_reading(Q(0), det_dq)
    metric_only_jacobian = ((d_k_da, Q(0)), (2 * d_k_da, Q(0)))
    metric_only = response_reading(Q(1), determinant(metric_only_jacobian))
    assert curved_response == Q(96, 5)
    assert flat_response == metric_only == 0

    # H137.3's algebraic source curvature representative is positive:
    # R_UU=kappa_g |alpha_U|^2/(e^2 Q_metric), with alpha_U=a*n2.
    kappa_g, e_squared, metric_q = Q(3), Q(1), Q(2)
    alpha_u = scale(a, n2)
    ricci_uu = kappa_g * dot(alpha_u, alpha_u) / (e_squared * metric_q)
    assert ricci_uu == Q(6) > 0 and flat_response == 0

    # Counterexample to a blanket "metric-only means rank one on events":
    # H93's TWO metric-derived thermo coordinates can have rank two on
    # the event (t,x) chart even though both remain blind to the angle
    # in the distinct two-control preparation chart (a,delta).
    p, f, f_prime, p_prime = Q(2), Q(1), Q(0), Q(-1, 2)
    assert p_prime == -f / 2
    metric_c = Q(54, 5)
    metric_event_leading, metric_event_jets = metric_thermo_event_leading_determinant(
        p, f, f_prime, p_prime, Q(1), metric_c)
    assert metric_event_jets == (Q(81, 5), Q(-216, 5), Q(-27, 4), Q(54, 5))
    assert metric_event_leading == Q(-2916, 25) != 0

    # Exact rational integral on an unwrapped local angular rectangle.
    # The circle-wide angle has no single-valued real coordinate.
    loop = rectangle_circulation(energy(Q(2), c), energy(Q(3), c), Q(0), Q(1, 2))
    reverse_loop = rectangle_circulation(energy(Q(3), c), energy(Q(2), c), Q(0), Q(1, 2))
    fixed_amplitude = rectangle_circulation(k1, k1, Q(0), Q(1, 2))
    fixed_angle = rectangle_circulation(k1, energy(Q(3), c), Q(0), Q(0))
    assert (loop, reverse_loop, fixed_amplitude, fixed_angle) == (
        Q(15, 2), Q(-15, 2), Q(0), Q(0))

    return {
        "certificate": "CM1",
        "scope": "exact rational prepared-family fixture; conditional local response calibration",
        "amplitude_a": str(a),
        "packet_energy_coefficient_c": str(c),
        "stereographic_angle_q": str(q),
        "packet_energy_K1": str(k1),
        "phase_chi12_re_im": [str(z) for z in chi],
        "phase_at_negative_q_re_im": [str(z) for z in negative_q_phase],
        "dK1_da": str(d_k_da),
        "ddelta_dq": str(d_delta_dq),
        "rank_two_dK1_wedge_ddelta_da_dq": str(det_dq),
        "phase_after_positive_common_doppler_re_im": [str(z) for z in boosted_phase],
        "phase_after_positive_independent_scaling_re_im": [str(z) for z in independently_scaled_phase],
        "swapped_packet_phase_re_im": [str(z) for z in swapped_phase],
        "orientation_reversed_two_form_coefficient": str(swapped_angle_coefficient),
        "q_reflection_pullback_two_form_coefficient": str(reflected_form_coefficient),
        "calibrated_nonzero_response_pullback": str(curved_response),
        "flat_response_pullback": str(flat_response),
        "metric_only_nonzero_response_pullback": str(metric_only),
        "selected_positive_ricci_UU": str(ricci_uu),
        "metric_thermo_event_fixture_P_f_fprime_Pprime_kappa_C": [
            str(z) for z in (p, f, f_prime, p_prime, Q(1), metric_c)],
        "metric_thermo_event_first_rate_spatial_rate_jets": [
            str(z) for z in metric_event_jets],
        "metric_thermo_event_jacobian_leading_t_coefficient": str(metric_event_leading),
        "metric_thermo_preparation_angle_derivative": "0",
        "local_rectangle_beta_circulation": str(loop),
        "orientation_reversed_rectangle_circulation": str(reverse_loop),
        "fixed_amplitude_rectangle_circulation": str(fixed_amplitude),
        "fixed_angle_rectangle_circulation": str(fixed_angle),
        "physical_boost_equivariance": "NOT_TESTED",
        "thermodynamic_or_gravitational_identification": "NOT_CLAIMED",
    }


def canonical_bytes(result):
    return (json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    result = build_result()
    payload = canonical_bytes(result)
    digest = hashlib.sha256(payload).hexdigest()
    expected = (ROOT / "EXPECTED_CM1.sha256").read_text().strip()
    recorded = (ROOT / "CM1_RESULT.json").read_bytes()
    if digest != expected or payload != recorded:
        raise SystemExit("CM1 certificate or recorded result mismatch")
    print(f"CM1 PASS {digest}")


if __name__ == "__main__":
    verify()
