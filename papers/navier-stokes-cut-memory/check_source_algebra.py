#!/usr/bin/env python3
"""Exact changed-claim checks for NS-7, NS-8, NS-11 and NS-21.

Fourier characters are exp(2*pi*i*k.x). We set pi=1 **only while
extracting the rational coefficient of the appropriate pi power**:
one B contributes pi, M' contributes pi**4, and the order-r
nonlinear jet contributes pi**r. No time integration occurs.
"""

from __future__ import annotations

import sys
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb

if sys.version_info[:2] != (3, 12):
    raise RuntimeError("Run the changed-claim check with Python 3.12")


@dataclass(frozen=True)
class G:
    re: Q = Q(0)
    im: Q = Q(0)

    def __add__(self, other: object) -> G:
        other = as_g(other)
        return G(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self) -> G:
        return G(-self.re, -self.im)

    def __sub__(self, other: object) -> G:
        return self + -as_g(other)

    def __mul__(self, other: object) -> G:
        other = as_g(other)
        return G(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    __rmul__ = __mul__

    def __truediv__(self, denominator: int) -> G:
        return G(self.re / denominator, self.im / denominator)

    def conjugate(self) -> G:
        return G(self.re, -self.im)


def as_g(value: object) -> G:
    if isinstance(value, G):
        return value
    if isinstance(value, (int, Q)):
        return G(Q(value))
    raise TypeError(f"not a Gaussian rational: {type(value)}")


I = G(Q(0), Q(1))
ZERO = G()
ZERO_VEC = (ZERO, ZERO, ZERO)
Vector = tuple[G, G, G]
Wave = dict[tuple[int, int, int], Vector]


def add_vec(a: Vector, b: Vector) -> Vector:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale_vec(c: G | int | Q, a: Vector) -> Vector:
    return tuple(as_g(c) * x for x in a)  # type: ignore[return-value]


def dot(a: tuple[object, object, object], b: tuple[object, object, object]) -> G:
    return sum((as_g(x) * as_g(y) for x, y in zip(a, b)), ZERO)


def k_add(p: tuple[int, int, int], q: tuple[int, int, int]) -> tuple[int, int, int]:
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2])


def norm2(k: tuple[int, int, int]) -> int:
    return k[0] ** 2 + k[1] ** 2 + k[2] ** 2


def add_wave(out: Wave, k: tuple[int, int, int], a: Vector) -> None:
    out[k] = add_vec(out.get(k, ZERO_VEC), a)


def cosine(out: Wave, k: tuple[int, int, int], a: tuple[int, int, int], amp: int) -> None:
    if amp == 0:
        return
    coefficient = tuple(G(Q(amp * x, 2)) for x in a)
    for sign in (-1, 1):
        add_wave(out, tuple(sign * x for x in k), coefficient)


def b(v: Wave, w: Wave) -> Wave:
    """Full Leray convection B(v,w), with pi normalized to one."""
    out: Wave = {}
    for p, a in v.items():
        for q, c in w.items():
            k = k_add(p, q)
            n = norm2(k)
            if not n:  # mean convection is identically zero
                continue
            raw = scale_vec(2 * I * dot(a, k), c)
            longitudinal = dot(k, raw) / n
            projected = tuple(raw[j] - k[j] * longitudinal for j in range(3))
            add_wave(out, k, projected)  # type: ignore[arg-type]
    return out


def derivative_jets(u0: Wave, order: int, nu: Q = Q(0)) -> list[Wave]:
    jets = [u0]
    for r in range(order):
        nxt: Wave = {}
        for k, value in jets[r].items():
            add_wave(nxt, k, scale_vec(-4 * nu * norm2(k), value))
        for j in range(r + 1):
            for k, value in b(jets[j], jets[r - j]).items():
                add_wave(nxt, k, scale_vec(-comb(r, j), value))
        jets.append(nxt)
    return jets


def source_prime(u0: Wave, nu: Q = Q(0)) -> G:
    b0 = b(u0, u0)
    udot: Wave = {}
    for k, a in u0.items():
        add_wave(udot, k, scale_vec(-4 * nu * norm2(k), a))
    for k, a in b0.items():
        add_wave(udot, k, scale_vec(-1, a))
    cross1, cross2 = b(udot, u0), b(u0, udot)
    first = sum(
        (norm2(k) * dot(tuple(x.conjugate() for x in a), b0.get(k, ZERO_VEC))
         for k, a in udot.items()),
        ZERO,
    )
    second = sum(
        (norm2(k) * dot(tuple(x.conjugate() for x in a),
                        add_vec(cross1.get(k, ZERO_VEC), cross2.get(k, ZERO_VEC)))
         for k, a in u0.items()),
        ZERO,
    )
    return -4 * (first + second)


def quartet(sign: int, amps: tuple[int, int, int, int] = (1, 1, 1, 1)) -> Wave:
    out: Wave = {}
    ks = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, -1, -1))
    pols = ((0, 1, 0), (0, 0, 1), (0, 1, 0), (1, -1, 0))
    for j, (k, a) in enumerate(zip(ks, pols)):
        cosine(out, k, a, amps[j] * (sign if j == 3 else 1))
    return out


def delayed(m: int) -> Wave:
    out: Wave = {}
    cosine(out, (m, 1, 0), (1, -m, 0), 1)
    cosine(out, (m * m + 1, m, 0), (0, 0, 1), 1)
    cosine(out, (0, 0, 2), (1, 0, 0), 1)
    return out


def signed_equal_shell(normal_sign: int) -> Wave:
    """NS-11/21 matched equal-shell data with opposite source response."""
    out: Wave = {}
    cosine(out, (1, 2, 0), (-2, 1, 1), 1)
    cosine(out, (-2, -1, 0), (1, -2, normal_sign), 1)
    return out


def main() -> None:
    pair_coefficients = (Q(4), Q(0), Q(4, 3), Q(0), Q(44, 3), Q(8))
    pairs = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    for pair, expected in zip(pairs, pair_coefficients):
        amps = tuple(1 if j in pair else 0 for j in range(4))
        assert source_prime(quartet(1, amps)) == G(expected)
    A, B, C, D = (2, 3, 5, 7)
    pair_sum = (4 * A * A * B * B + Q(4, 3) * A * A * D * D
                + Q(44, 3) * B * B * D * D + 8 * C * C * D * D)
    for sign in (-1, 1):
        assert source_prime(quartet(sign, (A, B, C, D))) == G(
            pair_sum + 4 * sign * A * B * C * D)
    for nu in (Q(0), Q(1, 5)):
        plus, minus = quartet(1), quartet(-1)
        assert source_prime(plus, nu) == G(Q(32))
        assert source_prime(minus, nu) == G(Q(24))
        jp, jm = derivative_jets(plus, 2, nu), derivative_jets(minus, 2, nu)
        for r in (0, 1):
            assert all(jp[r].get(k, ZERO_VEC) == jm[r].get(k, ZERO_VEC)
                       for k in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        assert add_vec(jp[2][(1, 0, 0)], scale_vec(-1, jm[2][(1, 0, 0)])) == (
            ZERO, ZERO, G(Q(-1)))
        assert add_vec(jp[2][(0, 1, 0)], scale_vec(-1, jm[2][(0, 1, 0)])) == (
            G(Q(-2)), ZERO, G(Q(-1)))
        for m, expected in ((2, G(Q(-1, 2))), (3, G(Q(0), Q(1, 2)))):
            jets = derivative_jets(delayed(m), m, nu)
            assert all(j.get((1, 0, 0), ZERO_VEC) == ZERO_VEC for j in jets[:m])
            assert jets[m][(1, 0, 0)][2] == expected

    unit_shell: Wave = {}
    cosine(unit_shell, (1, 0, 0), (0, 1, 0), 1)
    cosine(unit_shell, (0, 1, 0), (0, 0, 1), 1)
    assert source_prime(unit_shell, Q(0)) == G(Q(4))
    assert source_prime(unit_shell, Q(1, 5)) == G(Q(4))
    for nu in (Q(0), Q(1, 5)):
        assert source_prime(signed_equal_shell(-1), nu) == G(Q(-216))
        assert source_prime(signed_equal_shell(+1), nu) == G(Q(936))
    print("PASS: exact NS-7 quartet/low jet, NS-8 M=2,3, NS-11/21 signed shells")


if __name__ == "__main__":
    main()
