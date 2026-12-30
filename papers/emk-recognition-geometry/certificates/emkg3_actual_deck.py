"""Read-only correction to EMK-G3 T2. Run with Python 3, redirect stdout if needed."""

import hashlib
import importlib.util
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
REVISION = "7761e93a2a2ba2e588d2a4438a1de3b2963ee294"
SOURCE = "emkg3_helical_sheet_memory.py"
PIN = {
    SOURCE: "0a627fc63eb9b00b79871fdb0f4c39abdb0b9373c714a458badc6cb9dee9bb65",
    "emkg2_global_quotient_holonomy.py":
        "22110bf90e40ab838759fe34f12048417043404b8f8e04ccfa93704bca97fd1c",
    "EMKG3_RESULT.json":
        "b9439313f184de6696547394c96b4b510691b99729a0ce01f9d4749a154481f7",
    "EXPECTED_EMKG3.sha256":
        "de933075638dac49f1559a3ad29e4d4f3f47af816d9c582453f6f9a1e5b72123",
    "../tests/test_emkg3.py":
        "7e17d8801b6d0d3bf2c45331091c9d75e17863b6b23cc9ccd428e95513b56f11",
}


def check(actual, expected, label):
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")


def verify_files(root=HERE):
    for name, digest in PIN.items():
        check(hashlib.sha256((root / name).read_bytes()).hexdigest(), digest, name)


def load_frozen():
    verify_files()
    spec = importlib.util.spec_from_file_location("g3_frozen", HERE / SOURCE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


g = load_frozen()
PITCH = (g.P_PHI, g.P_SIGMA, F(g.Q) / g.L)
WINDS = (-10**12 - 1, *range(-6, 7), 10**12 + 1)


def compensated(point, pitch=PITCH):
    """Phase class, support and rational sheet coordinate on a deck orbit."""
    u, _, (phi, sigma, k) = point
    a, b, c = pitch
    return ((phi + a*u) % g.KMOD, sigma + b*u, k + c*u)


def canonical(point):
    """Integer sheet label is read on the half-open strip, including negative u."""
    return g.deck(point, -(point[0] // g.L))


def circuit(point, n):
    """Advance the base alone, then identify the endpoint over the starting u."""
    u, v, f = point
    return g.deck((u + n*g.L, v, f), -n)


def check_deck(point, n):
    u, v, (phi, sigma, k) = point
    image = g.deck(point, n)
    # Independent literal oracle for the specified pin, including the fibre sign.
    check(image, (u + 5*n, v, ((phi - 3*n) % 6, sigma - F(2*n, 5), k - 2*n)),
          "T1 action")
    check(g.deck(image, -n), point, "inverse")
    check(g.deck(image, 3), g.deck(point, n + 3), "composition")
    check(compensated(image), compensated(point), "plus pitch")
    r, w, fibre = canonical(point)
    check(0 <= r < 5, True, "half-open strip")
    check(canonical(image), (r, w, fibre), "orbit representative")
    a, b, c = compensated(point)
    check((w, fibre), (v, ((a - F(3, 5)*r) % 6, b - F(2, 25)*r, c - F(2, 5)*r)),
          "reconstruction")
    check(type(fibre[2]) is int, True, "integer sheet")
    # Frozen T2 is correct under its own simultaneous positive shift.
    old = g.compensated(u, phi, sigma)
    check(g.compensated(u + 5*n, phi + 3*n, sigma + F(2*n, 5)), old,
          "historical positive shift")
    t, _, (p, s, _) = image
    new = g.compensated(t, p, s)
    check(new[1] - old[1], F(-4*n, 5), "minus scale")
    check((new[0] - old[0]) % 6, 0, "phase alias")
    # Unwrap before applying T2. The deck stores a class, not this real lift.
    lifted = g.compensated(t, phi - 3*n, s)
    check(lifted[0] - old[0], -6*n, "lifted minus phase")


def check_phase_control():
    # Change alpha only for this control. Use the source's parameterized rho.
    f = (5, F(0), 0)
    p = (F(0), F(0), f)
    d = (g.L, F(0), g.rho_power(f, -1, alpha=2))
    pitch = (F(2, 5), *PITCH[1:])
    check(compensated(d, pitch), compensated(p, pitch), "control plus phase")
    check((d[2][0] - pitch[0]*g.L - f[0]) % 6, 2, "control minus phase")


def check_holonomy(n):
    u, v = F(-2, 7), F(1, 3)
    end = u + n*g.L
    periods = []
    for pitch in PITCH[:2]:
        a = g.bp({(0, 0): pitch})
        check(g.abelian_curvature(a, {}), {}, "flat curvature")
        check(g.loop_holonomy(a, {}, u, end, v, v+1), 0, "flat rectangle")
        periods.append(g.bp_int_du(a, u, end, v))
    check(periods, [3*n, F(2*n, 5)], "signed periods")
    warp = g.g2.A_rational(F(3))
    # Direct seam integral of A'(v) du, in addition to G2's boundary walk.
    check(g.g2.peval(g.g2.pderiv(warp), F(0)) * (end-u), 0, "LC seam")
    check(g.g2.holonomy_boundary(warp, u, end, F(0), F(0)), 0, "G2 boundary")
    return periods


def check_circuit(point, n, periods):
    u, v, (phi, sigma, k) = point
    target = circuit(point, n)
    check(target, (u, v, ((phi + 3*n) % 6, sigma + F(2*n, 5), k + 2*n)),
          "signed circuit")
    check(target[2], g.rho_power(point[2], n), "monodromy")
    check(circuit(target, -n), point, "reverse circuit")
    p, s, j = target[2]
    check(((p - phi) % 6, s - sigma), (periods[0] % 6, periods[1]),
          "holonomy and transition")
    check(j - k, 2*n, "sheet advance")
    check(p == phi, n % 2 == 0, "visible endpoint")
    check(g.visible_returns(g.ALPHA, n), p == phi, "visible return")
    check(target == point, n == 0, "full endpoint")
    check(g.lifted_returns(g.ALPHA, g.BETA, g.Q, n), target == point, "full return")
    residue = ((p - phi) % 6, s - sigma, j - k, F(0))
    admitted = {"sheet": True}
    check(g.classify_return(residue, residue, admitted),
          "memory_bearing_return" if n else "exact_return", "matched ledger")
    if n:
        missing = (residue[0], residue[1], 0, F(0))
        check(g.classify_return(residue, missing, admitted), "open_obstruction",
              "missing sheet ledger")
    return residue[:3]


def payload(data):
    return (json.dumps(data, indent=2, sort_keys=True, default=str) + "\n").encode()


def build_certificate():
    if not __debug__:
        raise RuntimeError("Frozen assertions require Python without -O")
    verify_files()
    check(payload(g.build_certificate()), (HERE / "EMKG3_RESULT.json").read_bytes(),
          "historical replay")
    check((g.L, g.KMOD, g.ALPHA, g.BETA, g.Q), (5, 6, 3, F(2, 5), 2), "pin")
    check(PITCH, (F(3, 5), F(2, 25), F(2, 5)), "pitches")
    check_phase_control()
    origin = (F(0), F(0), (0, F(0), 0))
    u, _, (phi, sigma, _) = g.deck(origin, 1)
    delta = g.compensated(u, phi, sigma)[1] - g.compensated(0, 0, 0)[1]
    check(delta, F(-4, 5), "T2 mismatch")
    fibres = (*g.FIBRES, (F(5, 4), F(-2, 7), -3))
    us = tuple(map(F, (-5, -1, 0, F(1, 3), F(34, 7), 5, F(36, 7))))
    points = list(product(us, (F(0), F(-3, 4)), fibres))
    witnesses = {}
    for n in WINDS:
        periods = check_holonomy(n)
        for point in points:
            check_deck(point, n)
            check_circuit(point, n, periods)
        if abs(n) <= 2:
            witnesses[str(n)] = {
                "deck_fibre_from_zero": g.deck(origin, n)[2],
                "return_from_zero": check_circuit(origin, n, periods),
                "unwrapped_periods": periods,
            }
    verify_files()
    return {
        "capsule": "EMK-G3 actual T1 deck / T2 correction",
        "revision": REVISION, "frozen_sha256": PIN, "frozen_replay": "byte-identical",
        "pitches": PITCH, "minus_scale_one_step": delta,
        "winding_samples": WINDS, "points": len(points),
        "point_winding_pairs": len(points)*len(WINDS),
        "witnesses": witnesses, "verdict": "PASS",
    }


if __name__ == "__main__":
    print(payload(build_certificate()).decode(), end="")
