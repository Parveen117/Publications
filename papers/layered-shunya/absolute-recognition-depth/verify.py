"""ARD. Rational controls for count implications, separation and monic bounds."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path

if sys.version_info[:2] != (3, 12):
    raise SystemExit("Use Python 3.12 for ARD.")

T = 3 * 10**12
A = F(121, 2)**2
counts = Counter()


def check(group, ok):
    if not ok:
        raise ArithmeticError(f"{group} failed at {counts[group]+1}")
    counts[group] += 1


def deficit(g, z):
    den = g**4 + (2+2*z)*g*g + (1-z)**2
    return 4*(g*g-z)/den


def arithmetic():
    # Given the stated count envelope, 2 < e < 3 and 2*pi < 8,
    # log(V) >= log(T) > 12, log(2) < 1. No numerical logarithms.
    check("count_constants", 3**12 < T and 8**2 < T)
    check("count_constants", F(64, 16) == 4 and 2*12 > 2+20)
    check("count_constants", F(1038, 10000)+F(2573, 10000) < 1 and F(93675, 10000) < 10)
    check("weight_constants", A+F(1, 4) < T*T and 8*2**4 <= 288)
    check("spacing_constants", 4*(2+3*F(1, 4)+1) == 15 and 64-15 > 48)
    for g in (F(1), F(9, 8), F(T), F(T+64), F(2*T), F(10**30)):
        for j in range(17):
            z = F(j, 8)**2/16
            d = deficit(g, z)
            den = (1+g*g-z)**2+4*g*g*z
            check("deficit", d == 4*(g*g-z)/den)
            check("deficit", 0 <= 4/g**2-d <= 15/g**4)
            if g >= T:
                # Square the positive weight inequality to avoid square roots.
                norm_squared = (A+g*g-z)**2+4*g*g*z
                check("weight", A**2*(g*g+z)**2/norm_squared**3 >= (A/(8*g**4))**2)
    for n in range(1, 17):
        v = F(max(T, 128*(n+1)))
        check("bands", v+128*n+64 <= 2*v)
        for j in range(n+1):
            for k in range(j+1, n+1):
                left, right = v+128*j+64, v+128*k
                check("bands", right-left >= 64*(k-j))
                check("bands", 4/left**2-15/left**4-4/right**2 >= 48*(k-j)/v**3)
        check("lagrange", sum(F(1, factorial(j)*factorial(n-j)) for j in range(n+1))
              == F(2**n, factorial(n)))
        check("lagrange", (F(48, 1)/v**3)**n*F(factorial(n), 2**n)
              == factorial(n)*(F(24, 1)/v**3)**n)
    # If spacing between intervals is deleted, consecutive bands can
    # give arbitrarily close readings even at different heights.
    check("adjacent_control", deficit(F(T), F(0))-deficit(T+F(1, 10), F(0)) < F(48, T**3))


def models():
    # Synthetic nodes only. Direct monic Gram-Schmidt in the node pairing.
    for size in (5, 8, 11, 14):
        xs = [1-F(1, (j+2)**2) for j in range(size)]
        raw = [F(1, (j+2)**4) for j in range(size)]
        weights = [w/sum(raw) for w in raw]

        def dot(f, g):
            return sum(w*x*y for w, x, y in zip(weights, f, g, strict=True))

        orth, hs, alphas = [], [], []
        for n in range(size):
            p = [x**n for x in xs]
            for q, h in zip(orth, hs, strict=True):
                coefficient = dot(p, q)/h
                p = [u-coefficient*v for u, v in zip(p, q, strict=True)]
            h = dot(p, p)
            check("orthogonality", h > 0 and all(dot(p, q) == 0 for q in orth))
            alpha = dot(p, [x*y for x, y in zip(xs, p, strict=True)])/h
            if n:
                candidate = [prod(x-y for y in xs[:n]) for x in xs]
                check("monic_upper", h <= dot(candidate, candidate)
                      <= prod((1-x)**2 for x in xs[:n]))
                gap = min(y-x for x, y in zip(xs[:-1], xs[1:], strict=True))
                check("monic_lower", h >= min(weights[:n+1])*(factorial(n)*(gap/2)**n)**2)
                check("corner", h/hs[-1] <= (1-alpha)*(1-alphas[-1]))
            alphas.append(alpha)
            orth.append(p)
            hs.append(h)
        total = sum(1-x for x in xs)
        check("trace", sum(1-a for a in alphas) == total)
        check("ratio_sum", sum(3-sum(alphas[j-2:j+1]) for j in range(2, size)) <= 3*total)
        # Repeating a coordinate cannot increase the distinct-coordinate trace.
        repeated = xs + [xs[0]]
        check("collision_control", sum(1-x for x in repeated) > sum(1-x for x in set(repeated)) == total)
    for i in range(1, 15):
        for j in range(1, 15):
            u, v = F(i, 32), F(j, 32)
            check("turn_budget", u*u*v <= ((2*u+v)/3)**3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    arithmetic()
    models()
    result = {
        "scope": "exact arithmetic and synthetic finite controls only",
        "inputs": "published count envelope and SII source assumptions are analytic inputs",
        "actual_zeros_evaluated": 0,
        "band_depths": [1, 16],
        "synthetic_sizes": [5, 8, 11, 14],
        "by_group": dict(counts),
        "checks": sum(counts.values()),
    }
    data = (json.dumps(result, sort_keys=True, indent=2)+"\n").encode()
    if args.check and data != Path(__file__).with_name("CERTIFICATE.json").read_bytes():
        raise SystemExit("certificate mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
