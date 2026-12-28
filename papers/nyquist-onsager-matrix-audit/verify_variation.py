#!/usr/bin/env python3
"""Exact finite controls for the typed shift variation companion paper.

All complex arithmetic is pairs of Fractions; no floating point or third-party
package is involved. This checks examples, not a continuum or physical claim.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from verify import cyclic_ratio_squared  # Reuse the N3 operator, unchanged.

CERT = Path(__file__).with_name("VARIATION_CERTIFICATE.json")


def c(a=0, b=0):
    return (Q(a), Q(b))


O, I = c(), c(1)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def matrix_product(a, b):
    n = len(a)
    return tuple(tuple(sum_c(mul(a[i][k], b[k][j]) for k in range(n))
                       for j in range(n)) for i in range(n))


def sum_c(values):
    out = O
    for value in values:
        out = add(out, value)
    return out


def matrix_score(z):
    """Compute the actual [PS,S] entries, independently of edge differences."""
    n = len(z)
    assert n >= 2 and any(norm(v) > 0 for v in z)
    shift = tuple(tuple(I if i == (j + 1) % n else O for j in range(n))
                  for i in range(n))
    diag = tuple(tuple(z[i] if i == j else O for j in range(n))
                 for i in range(n))
    m = matrix_product(diag, shift)
    ms = matrix_product(m, shift)
    sm = matrix_product(shift, m)
    numerator = sum(norm(sub(ms[i][j], sm[i][j]))
                    for i in range(n) for j in range(n))
    denominator = sum(norm(v) for row in m for v in row)
    return Q(numerator, denominator)


def energy(z):
    return sum((norm(sub(z[(k + 1) % len(z)], z[k])) for k in range(len(z))), Q())


def score(z):
    e = sum((norm(v) for v in z), Q())
    assert e > 0, "the unregularized zero-signal ratio is undefined"
    return energy(z) / e


def correlation(z, lag):
    return sum_c(mul(conj(z[k]), z[(k + lag) % len(z)])
                 for k in range(len(z)))


def quadratures(z):
    n = len(z)
    intensities = tuple(norm(v) for v in z)
    d0 = tuple(norm(sub(z[(k + 1) % n], z[k])) for k in range(n))
    di = tuple(norm(sub(z[(k + 1) % n], mul(c(0, 1), z[k])))
               for k in range(n))
    inferred = tuple(((intensities[k] + intensities[(k + 1) % n] - d0[k]) / 2,
                      (intensities[k] + intensities[(k + 1) % n] - di[k]) / 2)
                     for k in range(n))
    return intensities, d0, di, inferred


def transported_score(z, u, h):
    n = len(z)
    top = sum((h[(k + 1) % n] * norm(sub(z[(k + 1) % n], mul(u[k], z[k])))
               for k in range(n)), Q())
    bottom = sum((h[k] * norm(z[k]) for k in range(n)), Q())
    return top / bottom


def shifted_phase_equivalent(x, y):
    n = len(x)
    for s in range(n):
        for j in range(n):
            if x[(j - s) % n] != O:
                source, target = x[(j - s) % n], y[j]
                factor = mul(target, conj(source))
                denominator = norm(source)
                if norm(factor) == denominator**2 and all(
                    mul(factor, x[(k - s) % n]) ==
                    (denominator * y[k][0], denominator * y[k][1])
                    for k in range(n)
                ):
                    return True
                break
    return False


def periodic_polynomial_grid(n):
    return tuple(c(Q(k, n) ** 2 * (1 - Q(k, n)) ** 2) for k in range(n))


def exact_half_turn_tone(n, m):
    """Exact samples of exp(2 pi i m k/n) when only +/-1 occur."""
    assert (2 * m) % n == 0
    return tuple(c((-1) ** (2 * m * k // n)) for k in range(n))


def certificate():
    roots4 = (c(1), c(0, 1), c(-1), c(0, -1))
    constant = (I,) * 4
    alternate = (I, c(-1), I, c(-1))
    impulse = (I, O, O, O)
    trio = (constant, alternate, impulse)
    new = [matrix_score(z) for z in trio]
    old = [cyclic_ratio_squared(z, roots4)[0] for z in trio]
    assert new == [0, 4, 2] and old == [2, 2, 2]
    assert all(matrix_score(z) == score(z) for z in trio)
    assert score((I, I, O, O)) == 1
    assert score((I, c(-1), O, O)) == 3

    # Exact unitary n=4 DFT with roots 1, -i, -1, i.
    dft_roots = (I, c(0, -1), c(-1), c(0, 1))
    sample = (I, c(0, 1), c(2), O)
    hat = tuple(tuple(Q(1, 2) * a for a in
                       sum_c(mul(sample[k], dft_roots[(m * k) % 4])
                             for k in range(4))) for m in range(4))
    weights = (0, 2, 4, 2)
    spectral = sum((weights[m] * norm(hat[m]) for m in range(4)), Q())
    assert spectral == energy(sample)
    assert sum((norm(a) for a in hat), Q()) == sum((norm(a) for a in sample), Q())
    c1 = correlation(sample, 1)
    assert score(sample) == 2 - Q(2) * c1[0] / correlation(sample, 0)[0]

    plus = (I, c(0, 1), c(-1), c(0, -1))
    minus = (I, c(0, -1), c(-1), c(0, 1))
    assert score(plus) == score(minus) == 2
    assert correlation(plus, 1) == c(0, 4)
    assert correlation(minus, 1) == c(0, -4)

    # A nontrivial all-lag collision with different indexed intensities.
    x = sample
    y = (I, O, c(2), c(0, -1))
    lags_x = tuple(correlation(x, l) for l in range(4))
    assert lags_x == tuple(correlation(y, l) for l in range(4))
    assert lags_x == (c(6), c(0, -1), c(4), c(0, 1))
    assert not shifted_phase_equivalent(x, y)
    assert quadratures(x)[0] != quadratures(y)[0]

    intensity, d0, di, inferred = quadratures(plus)
    assert all(inferred[k] == mul(conj(plus[k]), plus[(k + 1) % 4])
               for k in range(4))
    recovered = [I]
    for g in inferred[:3]:
        assert norm(recovered[-1]) == 1
        recovered.append(mul(recovered[-1], g))
    assert tuple(recovered) == plus
    disconnected_a = (I, O, I, O)
    disconnected_b = (I, O, c(0, 1), O)
    assert quadratures(disconnected_a) == quadratures(disconnected_b)
    assert mul(conj(disconnected_a[0]), disconnected_a[2]) != mul(
        conj(disconnected_b[0]), disconnected_b[2])

    signs = (I, c(-1), I, c(-1))
    assert transported_score(constant, (I,) * 4, (Q(1),) * 4) == 0
    assert score(signs) == 4
    assert transported_score(signs, (c(-1),) * 4, (Q(1),) * 4) == 0
    unequal = (Q(2), Q(1), Q(3), Q(1))
    moved = tuple(c(unequal[k] * alternate[k][0]) for k in range(4))
    edges = tuple(c(unequal[(k + 1) % 4] / unequal[k]) for k in range(4))
    metrics = tuple(1 / (a * a) for a in unequal)
    assert transported_score(alternate, (I,) * 4, (Q(1),) * 4) == 4
    assert transported_score(moved, edges, metrics) == 4
    assert transported_score(constant, (c(-1),) * 4, (Q(1),) * 4) == 4

    # A frequency m aliases iff these exact sampled phases agree.
    assert exact_half_turn_tone(4, 4) == constant
    assert exact_half_turn_tone(8, 4) == (I, c(-1)) * 4
    assert all(exact_half_turn_tone(n, 8) == (I,) * n for n in (4, 8))
    assert score(exact_half_turn_tone(4, 4)) == 0
    assert score(exact_half_turn_tone(8, 4)) == 4
    assert score(exact_half_turn_tone(8, 8)) == 0
    polynomial = [Q(n * n) * score(periodic_polynomial_grid(n)) for n in (4, 8, 16)]
    assert polynomial[0] == Q(2080, 209) and all(
        polynomial[i] < polynomial[i + 1] < 12 for i in range(2))
    ramp = [score(tuple(c(Q(k, n)) for k in range(n))) for n in (4, 8)]
    assert ramp == [Q(6, 7), Q(2, 5)]

    seam = (I, I, c(-1), c(-1))
    edge_energies = tuple(norm(sub(seam[(k + 1) % 4], seam[k])) for k in range(4))
    assert edge_energies == (0, 4, 0, 4) and score(seam) == 2
    response = {}
    for t in (-1, 0, 1):
        z = (I, c(-t), I, c(-t))
        assert score(z) == Q(2 * (1 + t) ** 2, 1 + t * t)
        response[str(t)] = {"entropy": "1", "variation_sq": str(score(z))}

    for operation in (score, matrix_score):
        try:
            operation((O,) * 4)
        except AssertionError:
            pass
        else:
            raise AssertionError("zero signal must be rejected by the exact ratio")

    return {
        "schema": "nyquist-onsager.signal-variation.exact-finite.v1",
        "status": "COMPUTATIONALLY_CALIBRATED",
        "claim_boundary": "selected exact sample/matrix controls; no continuum-limit execution, noise stability, alias detection, Onsager reciprocity or physical curvature certified",
        "checks": {
            "shift_vs_root_diagonal": {"constant_alternating_impulse_new_sq": [str(v) for v in new],
                                       "same_old_sq": [str(v) for v in old],
                                       "relative_phase_new_sq": ["1", "3"],
                                       "four_point_spectral_energy": str(spectral)},
            "phase_and_reconstruction": {"phase_orientations_signed_lag": ["1", "-1"],
                                         "homometric_all_lags": [[str(a), str(b)] for a, b in lags_x],
                                         "homometric_not_shift_phase_equivalent": True,
                                         "connected_packet_recovers_samples": True,
                                         "disconnected_packet_phase_ambiguous": True,
                                         "star_edge_distinguishes": True},
            "frames_and_transport": {"naive_local_rephase_sq": "4",
                                     "transported_local_rephase_sq": "0",
                                     "nonunitary_metric_transport_sq": "4",
                                     "trivial_holonomy_nonzero_energy_sq": "4"},
            "sampling": {"n4_m4_alias_constant_sq": "0",
                         "n8_m4_resolves_sq": "4",
                         "n4_n8_m8_still_alias_constant": True,
                         "periodic_polynomial_n_squared_scaled_sq": [str(v) for v in polynomial],
                         "periodic_polynomial_limit_by_written_proof": "12",
                         "nonperiodic_ramp_cyclic_n4_n8_sq": [str(v) for v in ramp]},
            "conditional_response_and_split": {"L_t_controls": response,
                                               "four_edge_energies": [str(v) for v in edge_energies],
                                               "internal_sum": "0", "two_seam_edges_sum": "8"},
            "zero_signal_score": "undefined",
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    assert sys.version_info >= (3, 12), "Python 3.12 or newer required"
    encoded = json.dumps(certificate(), indent=2, sort_keys=True) + "\n"
    if args.check:
        assert CERT.read_text(encoding="utf-8") == encoded, "variation certificate differs"
        print("PASS_NYQUIST_SIGNAL_VARIATION")
    else:
        CERT.write_text(encoded, encoding="utf-8")
        print("WROTE_NYQUIST_SIGNAL_VARIATION")


if __name__ == "__main__":
    main()
