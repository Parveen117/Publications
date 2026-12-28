"""NTR-1: exact pair-local rest-turn and translation-label controls.

The 2x2 matrices are R36's selected leading paired representation.
The real rest turn is a *formal added generator*; the translation label
belongs to the original massless leading equation.  Equal frequencies
do not identify their source histories or physical particle masses.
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

    def __add__(self, other):
        z = g(other)
        return Gaussian(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.re, -self.im)

    def __sub__(self, other):
        return self + -g(other)

    def __rsub__(self, other):
        return g(other) - self

    def __mul__(self, other):
        z = g(other)
        return Gaussian(self.re * z.re - self.im * z.im,
                        self.re * z.im + self.im * z.re)

    __rmul__ = __mul__

    def conj(self):
        return Gaussian(self.re, -self.im)

    def abs_squared(self):
        return self.re * self.re + self.im * self.im


def g(value):
    if isinstance(value, Gaussian):
        return value
    if isinstance(value, (int, Q)):
        return Gaussian(Q(value))
    raise TypeError(value)


I = Gaussian(Q(0), Q(1))
ZERO = Gaussian()


def mat(rows):
    return tuple(tuple(g(x) for x in row) for row in rows)


def madd(a, b):
    return mat(tuple(tuple(x + y for x, y in zip(row_a, row_b))
                     for row_a, row_b in zip(a, b)))


def mscale(z, a):
    return mat(tuple(tuple(g(z) * x for x in row) for row in a))


def mm(a, b):
    return mat(tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), ZERO)
                           for j in range(len(b[0]))) for i in range(len(a))))


def dagger(a):
    return mat(tuple(tuple(a[j][i].conj() for j in range(len(a)))
                     for i in range(len(a[0]))))


def mv(a, v):
    return tuple(sum((a[i][k] * v[k] for k in range(len(v))), ZERO)
                 for i in range(len(a)))


def exact_rank(rows):
    a = [[Q(x) for x in row] for row in rows]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((j for j in range(rank, len(a)) if a[j][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        factor = a[rank][col]
        a[rank] = [x / factor for x in a[rank]]
        for j in range(len(a)):
            if j == rank:
                continue
            factor = a[j][col]
            a[j] = [x - factor * y for x, y in zip(a[j], a[rank])]
        rank += 1
    return rank


def read(v):
    a, b = v
    ra, rb = a.abs_squared(), b.abs_squared()
    c = a.conj() * b
    return {"rho": ra + rb, "s": ra - rb, "t": 2 * c.re,
            "w": 2 * c.im, "real_deficit": 4 * (ra * rb - c.re * c.re),
            "complex_deficit": 4 * (ra * rb - c.abs_squared())}


def output():
    one, z = mat(((1, 0), (0, 1))), mat(((0, 0), (0, 0)))
    h, k = mat(((1, 0), (0, -1))), mat(((0, 1), (1, 0)))
    j = mm(k, h)
    assert j == mat(((0, -1), (1, 0)))
    assert dagger(h) == h and dagger(k) == k and dagger(j) == mscale(-1, j)
    assert mm(h, h) == mm(k, k) == one and mm(j, j) == mscale(-1, one)
    assert madd(mm(h, k), mm(k, h)) == z
    assert madd(mm(h, j), mm(j, h)) == z
    assert madd(mm(k, j), mm(j, k)) == z

    # Pair-local uniqueness: all R in Mat_2(R) with {R,H}={R,K}=0
    # form a one-dimensional space spanned by J.  There are three
    # independent exact linear constraints on four real entries.
    real_basis = (mat(((1, 0), (0, 0))), mat(((0, 1), (0, 0))),
                  mat(((0, 0), (1, 0))), mat(((0, 0), (0, 1))))
    response = []
    for gate in (h, k):
        products = [madd(mm(r, gate), mm(gate, r)) for r in real_basis]
        for row in range(2):
            for col in range(2):
                response.append([p[row][col].re for p in products])
    assert exact_rank(response) == 3
    kernel_j = [Q(0), Q(-1), Q(1), Q(0)]
    assert all(sum((a * x for a, x in zip(row, kernel_j)), Q(0)) == 0
               for row in response)

    # REST_TURN convention: G=i A(k)+g J is anti-dagger.  Here
    # k=(7/5,1/5), A(k)=4H/5+3K/5, A^2=I, g=3/4.
    a_k = madd(mscale(Q(4, 5), h), mscale(Q(3, 5), k))
    rest = Q(3, 4)
    generator = madd(mscale(I, a_k), mscale(rest, j))
    hermitian = mscale(-I, generator)  # A(k)-i g J
    assert mm(a_k, a_k) == one
    assert madd(mm(a_k, j), mm(j, a_k)) == z
    assert dagger(generator) == mscale(-1, generator)
    assert dagger(hermitian) == hermitian
    assert mm(generator, generator) == mscale(Q(-25, 16), one)
    assert mm(hermitian, hermitian) == mscale(Q(25, 16), one)

    # Pure formal rest turn e^{tau J} at cos tau=3/5, sin tau=4/5.
    # The separate translation label q_v=1 evolves by e^{i tau K}.
    # Both have frequency 1 and the same channel intensities, but the
    # full signed current distinguishes their phase quadratures.
    initial = (g(1), g(0))
    cosine, sine = Q(3, 5), Q(4, 5)
    turn_evolution = madd(mscale(cosine, one), mscale(sine, j))
    shift_evolution = madd(mscale(cosine, one), mscale(I * sine, k))
    assert mm(dagger(turn_evolution), turn_evolution) == one
    assert mm(dagger(shift_evolution), shift_evolution) == one
    after_turn, after_shift = mv(turn_evolution, initial), mv(shift_evolution, initial)
    assert after_turn == (g(Q(3, 5)), g(Q(4, 5)))
    assert after_shift == (g(Q(3, 5)), Gaussian(Q(0), Q(4, 5)))
    turn_read, shift_read = read(after_turn), read(after_shift)
    assert turn_read == {"rho": Q(1), "s": Q(-7, 25), "t": Q(24, 25),
                         "w": Q(0), "real_deficit": Q(0), "complex_deficit": Q(0)}
    assert shift_read == {"rho": Q(1), "s": Q(-7, 25), "t": Q(0),
                          "w": Q(24, 25), "real_deficit": Q(576, 625),
                          "complex_deficit": Q(0)}

    return {
        "certificate": "NTR1",
        "scope": "pair-local real 2x2 matrix theorem and selected leading complex adapter; no exact finite-Z or physical mass",
        "pair_local_constraint_rank": 3,
        "pair_local_kernel_generator": "J=KH",
        "real_pair_local_rest_generator_anti_dagger": True,
        "rest_turn_convention": "G=i A(k)+g J, D=-i G=A(k)-i g J",
        "selected_kx_ky_g": ["7/5", "1/5", "3/4"],
        "selected_G_squared": "-25/16 I",
        "selected_D_squared": "25/16 I",
        "formal_rest_turn_frequency": "1",
        "transverse_translation_label_qv": "1",
        "formal_turn_reading_rho_s_t_w": list(map(str, (turn_read["rho"], turn_read["s"], turn_read["t"], turn_read["w"]))),
        "translation_reading_rho_s_t_w": list(map(str, (shift_read["rho"], shift_read["s"], shift_read["t"], shift_read["w"]))),
        "formal_turn_real_complex_deficits": list(map(str, (turn_read["real_deficit"], turn_read["complex_deficit"]))),
        "translation_real_complex_deficits": list(map(str, (shift_read["real_deficit"], shift_read["complex_deficit"]))),
        "rest_turn_constructed_from_R35_Z": False,
        "physical_inertial_mass_identified": False,
    }


def canonical(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


def verify():
    payload = canonical(output())
    digest = hashlib.sha256(payload).hexdigest()
    if sys.argv[1:] == ["--record"]:
        (ROOT / "NTR1_RESULT.json").write_bytes(payload)
        (ROOT / "EXPECTED_NTR1.sha256").write_text(digest + "\n")
    else:
        assert not sys.argv[1:], "usage: NTR1_rest_turn.py [--record]"
        if (ROOT / "EXPECTED_NTR1.sha256").read_text().strip() != digest:
            raise SystemExit("NTR1 digest mismatch")
        if (ROOT / "NTR1_RESULT.json").read_bytes() != payload:
            raise SystemExit("NTR1 result mismatch")
    print(f"NTR1 PASS {digest}")


if __name__ == "__main__":
    verify()
