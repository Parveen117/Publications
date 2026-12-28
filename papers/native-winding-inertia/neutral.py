"""Radial trial in the zero circle-momentum sector with sine and cosine modes."""
from functools import lru_cache
from math import factorial

import sympy as s

from radial import (ONE, R, T, WEIGHTS, W2, ZERO, channel_norm, get, lap,
                    radial_inner, step)


def matter(v, k):
    # Stripped channel k has k! w^k, not sqrt((2k)!) w^k.
    return ((2*k+1)*T*get(v, k) - get(v, k-1)
            - (k+1)**2*W2*get(v, k+1))


def generator(v, k):
    return matter(v, k)-R(1, 10)*lap(k, get(v, k))


@lru_cache(None)
def coefficient(j):
    if j < 0:
        return ()
    if j == 0:
        return (ONE,)
    prev, older = coefficient(j-1), coefficient(j-2)
    return tuple((-s.I/j)*(generator(prev, k) - s.I*(j-1)*get(prev, k)
                             + matter(older, k)) for k in range(j+1))


def metric_ratio(k):
    return R(factorial(k)**2, factorial(2*k))


def norm2(k, p):
    return metric_ratio(k)*channel_norm(k, p)


def endpoint(weights=WEIGHTS):
    return tuple(sum((w*step**j*get(coefficient(j), k)
                      for j, w in enumerate(weights) if j >= k), ZERO)
                 for k in range(len(weights)))


def defect_rows(weights=WEIGHTS):
    """Full residual including the last pair and highest time power."""
    v = [tuple(w*step**j*p for p in coefficient(j)) for j, w in enumerate(weights)]
    inputs = [(), *v, (), ()]
    result = []
    for j in range(len(v)+1):
        prev, here, nxt = inputs[j:j+3]
        result.append(tuple(s.I*(j+1)*get(nxt, k)+step*s.I*j*get(here, k)
                            -step*generator(here, k)-step**2*matter(prev, k)
                            for k in range(min(j+2, len(v)+1))))
    return tuple(result)


def monomial_integral(rows):
    total = s.S.Zero
    for i, row in enumerate(rows):
        for j in range(i+1):
            factor = R(1 if i == j else 2, i+j+1)
            for k, (p, q) in enumerate(zip(row, rows[j])):
                if not p.is_zero and not q.is_zero:
                    total += factor*metric_ratio(k)*radial_inner(k, p, q)
    return total


def legendre_integral(rows):
    total = s.S.Zero
    for m in range(len(rows)):
        for k in range(max(map(len, rows))):
            p = sum((R(factorial(j)**2, factorial(j-m)*factorial(j+m+1))
                     * get(rows[j], k) for j in range(m, len(rows))), ZERO)
            if not p.is_zero:
                total += (2*m+1)*norm2(k, p)
    return total
