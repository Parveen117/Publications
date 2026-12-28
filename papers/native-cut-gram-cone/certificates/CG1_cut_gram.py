"""CG1: exact cut-Gram algebra and transport counterexamples.

Selected Gaussian-rational evaluations of the R36 paired leading generator.
They do not identify information counts with measured energy, momentum or mass.
The exact finite-Z nonconservation statement in THEOREM.md uses a written
first-jet argument, not this leading-flow certificate.
"""

from __future__ import annotations

import hashlib
import json
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Gaussian:
    re: Q = Q(0)
    im: Q = Q(0)

    def __add__(self, other: object) -> Gaussian:
        z = g(other)
        return Gaussian(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __neg__(self) -> Gaussian:
        return Gaussian(-self.re, -self.im)

    def __sub__(self, other: object) -> Gaussian:
        return self + -g(other)

    def __rsub__(self, other: object) -> Gaussian:
        return g(other) - self

    def __mul__(self, other: object) -> Gaussian:
        z = g(other)
        return Gaussian(self.re * z.re - self.im * z.im,
                        self.re * z.im + self.im * z.re)

    __rmul__ = __mul__

    def conj(self) -> Gaussian:
        return Gaussian(self.re, -self.im)

    def abs_squared(self) -> Q:
        return self.re * self.re + self.im * self.im


def g(value: object) -> Gaussian:
    if isinstance(value, Gaussian):
        return value
    if isinstance(value, (int, Q)):
        return Gaussian(Q(value))
    raise TypeError(f"not a Gaussian rational: {value!r}")


I = Gaussian(Q(0), Q(1))
ZERO = Gaussian()
Vector = tuple[Gaussian, ...]


def vector(*components: object) -> Vector:
    return tuple(g(x) for x in components)


def add(a: Vector, b: Vector) -> Vector:
    assert len(a) == len(b)
    return tuple(x + y for x, y in zip(a, b))


def scale(z: object, a: Vector) -> Vector:
    return tuple(g(z) * x for x in a)


def inner(a: Vector, b: Vector) -> Gaussian:
    assert len(a) == len(b)
    return sum((x.conj() * y for x, y in zip(a, b)), ZERO)


def gram(a: Vector, b: Vector) -> dict[str, Q | Gaussian]:
    ra = inner(a, a)
    rb = inner(b, b)
    assert ra.im == rb.im == 0
    c = inner(a, b)
    rho = ra.re + rb.re
    s = ra.re - rb.re
    t = 2 * c.re
    w = 2 * c.im
    jx = (s + t) / 2
    jy = (s - t) / 2
    real_deficit = 4 * (ra.re * rb.re - c.re * c.re)
    complex_deficit = 4 * (ra.re * rb.re - c.abs_squared())
    assert real_deficit == rho * rho - 2 * (jx * jx + jy * jy)
    assert real_deficit == rho * rho - s * s - t * t
    assert complex_deficit == rho * rho - s * s - t * t - w * w
    assert real_deficit - complex_deficit == w * w
    assert real_deficit >= 0 and complex_deficit >= 0
    return {"ra": ra.re, "rb": rb.re, "c": c, "rho": rho,
            "s": s, "t": t, "w": w, "jx": jx, "jy": jy,
            "real_deficit": real_deficit,
            "complex_deficit": complex_deficit}


def qm(rows: tuple[tuple[int | Q, ...], ...]) -> tuple[tuple[Q, ...], ...]:
    return tuple(tuple(Q(x) for x in row) for row in rows)


def qadd(a, b):
    return qm(tuple(tuple(x + y for x, y in zip(row_a, row_b))
                    for row_a, row_b in zip(a, b)))


def qscale(z, a):
    return qm(tuple(tuple(Q(z) * x for x in row) for row in a))


def qmul(a, b):
    return qm(tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
                          for j in range(len(b[0]))) for i in range(len(a))))


def leading_mode(a: Vector, b: Vector) -> tuple[Vector, Vector]:
    """R36.18 at k=(7/5,1/5), cos time=3/5, sin time=4/5.

    A=(4/5)H_o+(3/5)K_o, A^2=I.  The time is arctan(4/3),
    but the source coefficient evaluation is Gaussian rational.
    """
    assert len(a) == len(b)
    ap = add(scale(Q(3, 5) + I * Q(16, 25), a),
             scale(I * Q(12, 25), b))
    bp = add(scale(I * Q(12, 25), a),
             scale(Q(3, 5) - I * Q(16, 25), b))
    assert gram(ap, bp)["rho"] == gram(a, b)["rho"]
    return ap, bp


def output() -> dict[str, object]:
    e1, e2, z = vector(1, 0), vector(0, 1), vector(0, 0)
    s, t, cosine, sine = Q(4, 5), Q(3, 5), Q(3, 5), Q(4, 5)
    # The R36.18 generator for k=(7/5,1/5) is [[s,t],[t,-s]].
    assert s * s + t * t == 1 and cosine * cosine + sine * sine == 1
    assert s * t + t * (-s) == 0

    # R36's paired H,K,J representation has a 2+1 Clifford symbol.
    # Multiplying the paired equation by J gives Gamma=(J,JH,JK)
    # = (J,K,-H) in (time, u, v) coordinates.
    identity = qm(((1, 0), (0, 1)))
    null = qm(((0, 0), (0, 0)))
    h_matrix = qm(((1, 0), (0, -1)))
    k_matrix = qm(((0, 1), (1, 0)))
    j_matrix = qmul(k_matrix, h_matrix)
    gamma_v = qscale(-1, h_matrix)
    assert j_matrix == qm(((0, -1), (1, 0)))
    assert qmul(j_matrix, h_matrix) == k_matrix
    assert qmul(j_matrix, k_matrix) == gamma_v
    ax_matrix = qscale(Q(1, 2), qadd(h_matrix, k_matrix))
    ay_matrix = qscale(Q(1, 2), qadd(h_matrix, qscale(-1, k_matrix)))
    assert qmul(h_matrix, h_matrix) == qmul(k_matrix, k_matrix) == identity
    assert qmul(j_matrix, j_matrix) == qscale(-1, identity)
    assert all(qadd(qmul(a, b), qmul(b, a)) == null for a, b in
               ((gamma_v, k_matrix), (j_matrix, gamma_v),
                (j_matrix, k_matrix), (ax_matrix, ay_matrix)))
    assert qmul(ax_matrix, ax_matrix) == qmul(ay_matrix, ay_matrix) == qscale(Q(1, 2), identity)

    # A real spin lift of a 2+1 boost: S^-1 Gamma^mu S =
    # Lambda^mu_nu Gamma^nu for Gamma=(J,K,-H). This is a Clifford
    # symbol identity, not covariance of the exact finite R35 transport.
    spin = qm(((2, 0), (0, Q(1, 2))))
    spin_inverse = qm(((Q(1, 2), 0), (0, 2)))
    assert qmul(spin_inverse, spin) == identity
    ch, sh = Q(17, 8), Q(15, 8)
    assert qmul(qmul(spin_inverse, j_matrix), spin) == qadd(qscale(ch, j_matrix), qscale(sh, k_matrix))
    assert qmul(qmul(spin_inverse, k_matrix), spin) == qadd(qscale(sh, j_matrix), qscale(ch, k_matrix))
    assert qmul(qmul(spin_inverse, gamma_v), spin) == gamma_v
    assert ch * ch - sh * sh == 1
    # Independent rational covector check, then the basis identities
    # above prove the same intertwining for every covector.
    p0, p1, p2 = Q(3), Q(1), Q(2)
    symbol = qadd(qadd(qscale(p0, j_matrix), qscale(p1, k_matrix)), qscale(p2, gamma_v))
    boosted_symbol = qadd(qadd(qscale(ch * p0 + sh * p1, j_matrix),
                               qscale(sh * p0 + ch * p1, k_matrix)),
                          qscale(p2, gamma_v))
    assert qmul(qmul(spin_inverse, symbol), spin) == boosted_symbol

    # Native current cone: aligned is null with nonzero count flow;
    # orthogonal equal norm is current-zero and interior.
    aligned, orthogonal = gram(e1, e1), gram(e1, e2)
    assert aligned["rho"] == 2 and aligned["real_deficit"] == 0
    assert (aligned["jx"], aligned["jy"]) == (1, -1)
    assert orthogonal["rho"] == 2 and orthogonal["real_deficit"] == 4
    assert (orthogonal["jx"], orthogonal["jy"]) == (0, 0)

    # An SL(2,R) determinant-one *algebraic pair mixing*, not an
    # established moving-observer transformation: (a,b)->(2a,b/2).
    first = gram(e1, add(e1, e2))
    boosted = gram(scale(2, e1), scale(Q(1, 2), add(e1, e2)))
    assert (first["rho"], first["s"], first["t"],
            first["real_deficit"]) == (3, -1, 2, 4)
    assert (boosted["rho"], boosted["s"], boosted["t"],
            boosted["real_deficit"]) == (Q(9, 2), Q(7, 2), 2, 4)
    cosh_eta, sinh_eta = Q(17, 8), Q(15, 8)
    assert boosted["rho"] == cosh_eta * first["rho"] + sinh_eta * first["s"]
    assert boosted["s"] == sinh_eta * first["rho"] + cosh_eta * first["s"]
    assert cosh_eta**2 - sinh_eta**2 == 1

    # A genuine selected leading phase mode, not a merely proposed
    # 2x2 unitary.  The real R36 cone deficit is not conserved.
    single_before = gram(e1, z)
    single_a, single_b = leading_mode(e1, z)
    single_after = gram(single_a, single_b)
    assert single_a == vector(Gaussian(Q(3, 5), Q(16, 25)), 0)
    assert single_b == vector(Gaussian(Q(0), Q(12, 25)), 0)
    assert single_after["ra"] == Q(481, 625)
    assert single_after["rb"] == Q(144, 625)
    assert single_after["c"] == Gaussian(Q(192, 625), Q(180, 625))
    assert (single_before["real_deficit"], single_after["real_deficit"]) == (
        0, Q(5184, 15625))
    assert single_before["complex_deficit"] == single_after["complex_deficit"] == 0
    assert (single_after["jx"], single_after["jy"]) == (
        Q(721, 1250), Q(-47, 1250))

    # Two admitted finite leading modes, evaluated at spatial origin:
    # stationary (e1,0) + moving (0,e2).  The imaginary component
    # completes the cone but its determinant is not locally conserved.
    moving_a, moving_b = leading_mode(z, e2)
    total_a, total_b = add(e1, moving_a), moving_b
    two_before, two_after = gram(e1, e2), gram(total_a, total_b)
    assert total_a == vector(1, Gaussian(Q(0), Q(12, 25)))
    assert total_b == vector(0, Gaussian(Q(3, 5), Q(-16, 25)))
    assert two_before["rho"] == two_after["rho"] == 2
    assert two_before["complex_deficit"] == 4
    assert two_after["complex_deficit"] == Q(1924, 625)
    assert two_before["real_deficit"] == 4
    assert two_after["real_deficit"] == Q(53284, 15625)

    return {
        "certificate": "CG1",
        "scope": "R36.18 selected leading phase modes and algebraic pair mixing; no measured mass or exact finite-Z replay",
        "aligned_rho_current_real_deficit": ["2", "(1,-1)", "0"],
        "orthogonal_rho_current_real_deficit": ["2", "(0,0)", "4"],
        "rational_pair_mixing_det_S": "1",
        "formal_boost_cosh_sinh": [str(cosh_eta), str(sinh_eta)],
        "paired_clifford_signature": ["-1", "+1", "+1"],
        "paired_clifford_gamma_order": ["J=KH", "K=JH", "-H=JK"],
        "paired_Ax_Ay_square": "I/2",
        "spin_boost_conjugation_exact": True,
        "spin_boost_covector_input": ["3", "1", "2"],
        "spin_boost_covector_output": [str(ch * p0 + sh * p1), str(sh * p0 + ch * p1), str(p2)],
        "formal_boost_before_rho_s_t_real_deficit": list(map(str, (first["rho"], first["s"], first["t"], first["real_deficit"]))),
        "formal_boost_after_rho_s_t_real_deficit": list(map(str, (boosted["rho"], boosted["s"], boosted["t"], boosted["real_deficit"]))),
        "single_mode_k": ["7/5", "1/5"],
        "single_mode_time": "arctan(4/3)",
        "single_mode_before_real_complex_deficits": [str(single_before["real_deficit"]), str(single_before["complex_deficit"])],
        "single_mode_after_rho_jx_jy": list(map(str, (single_after["rho"], single_after["jx"], single_after["jy"]))),
        "single_mode_after_real_complex_deficits": [str(single_after["real_deficit"]), str(single_after["complex_deficit"])],
        "two_mode_origin_initial_final_rho": [str(two_before["rho"]), str(two_after["rho"])],
        "two_mode_origin_initial_final_real_deficit": [str(two_before["real_deficit"]), str(two_after["real_deficit"])],
        "two_mode_origin_initial_final_complex_deficit": [str(two_before["complex_deficit"]), str(two_after["complex_deficit"])],
        "physical_mass_identified": False,
        "full_transport_lorentz_covariance_proved": False,
    }


def canonical_bytes(data: dict[str, object]) -> bytes:
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify() -> None:
    payload = canonical_bytes(output())
    digest = hashlib.sha256(payload).hexdigest()
    if sys.argv[1:] == ["--record"]:
        (ROOT / "CG1_RESULT.json").write_bytes(payload)
        (ROOT / "EXPECTED_CG1.sha256").write_text(digest + "\n")
    else:
        assert not sys.argv[1:], "usage: CG1_cut_gram.py [--record]"
        if (ROOT / "EXPECTED_CG1.sha256").read_text().strip() != digest:
            raise SystemExit("CG1 pin mismatch")
        if (ROOT / "CG1_RESULT.json").read_bytes() != payload:
            raise SystemExit("CG1 result mismatch")
    print(f"CG1 PASS {digest}")


if __name__ == "__main__":
    verify()
