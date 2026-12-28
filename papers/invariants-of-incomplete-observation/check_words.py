"""Expand mixed, balanced words independently of the echo recurrence."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb

from invariants import witness


def phase(c, s, power):
    a, b = Q(1), Q(0)
    for _ in range(abs(power)):
        a, b = a*c-b*s, b*c+a*s
    return a, b if power >= 0 else -b


def defect_poly(left, right):
    """Coefficients in mu. Use A^2=B^2=-I and BA=-2 mu I-AB.
    In basis I,A,B,AB the last basis vector contributes -mu to the half-trace.
    """
    multiply_a = (((1, 0, 1),), ((0, 0, -1),), ((0, 1, -2), (3, 0, -1)),
                  ((2, 0, 1), (1, 1, -2)))
    multiply_b = (((2, 0, 1),), ((3, 0, 1),), ((0, 0, -1),), ((1, 0, -1),))
    terms = {(0, 0): Q(1)}
    for j, k in zip(left, right, strict=True):
        for table, (c, s) in ((multiply_a, phase(Q(3, 5), Q(4, 5), j)),
                              (multiply_b, phase(Q(5, 13), Q(12, 13), k))):
            after = defaultdict(Q)
            for (basis, deg), value in terms.items():
                after[basis, deg] += c*value
                for new, inc, factor in table[basis]:
                    after[new, deg+inc] += s*value*factor
            terms = {key: value for key, value in after.items() if value}
    result = defaultdict(Q, {0: Q(1, 2)})
    for (basis, deg), value in terms.items():
        if basis == 0:
            result[deg] -= value/2
        if basis == 3:
            result[deg+1] += value/2
    return {key: value for key, value in result.items() if value}


def sign_average(poly):
    # Equal signs at fixed K retain mu^(2j)=(1-K)^j only.
    result = defaultdict(Q)
    for i, val in poly.items():
        if i % 2 == 0:
            for j in range(i//2+1):
                result[j] += val*comb(i//2, j)*(-1)**j
    return {k: v for k, v in result.items() if v}


def integrate(poly, side):
    law, gain = side
    return gain*sum(p*sum(v*k**j for j, v in poly.items()) for k, p in law)


def run(check):
    count = 0
    # Each tuple gives exponents for one axis. Both sums are zero.
    for m in range(2, 11):
        pattern = (1,)*(m//2)+(-1,)*(m//2)
        if m % 2:
            pattern = (1, 1, -2)+pattern[1:-1]
        samples = [pattern, pattern[::-1], pattern[1:]+pattern[:1]]
        if m <= 4:
            samples = sorted(set(permutations(pattern)))
        for a, b in product(samples, repeat=2):
            check("balanced", not sum(a) and not sum(b) and len(a) == len(b) == m)
            p = defect_poly(a, b)
            check("trace_degree", max(p, default=0) <= m)
            check("commuting", sum(p.values()) == sum((-1)**i*v for i, v in p.items()) == 0)
            avg = sign_average(p)
            check("folded_degree", 0 not in avg and max(avg, default=0) <= m//2)
            for mode in ("unknown", "calibrated", "silent"):
                r = (m//2 + (2 if mode == "calibrated" else 1))//2+1
                l, h = witness(r, mode)
                check("short_balanced_"+mode, integrate(avg, l) == integrate(avg, h))
            count += 1
    # The allowed word attaining degree n really is a repeated commutator.
    t = Q(4, 5)**2*Q(12, 13)**2
    for n in range(1, 7):
        p = sign_average(defect_poly((1, -1)*n, (1, -1)*n))
        check("attainment", p[n] == (-4)**(n-1)*t**n and max(p) == n)
    return count
