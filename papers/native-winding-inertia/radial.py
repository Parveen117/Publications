"""Exact radial polynomial trial curves for the H262 vacuum packet."""
from math import factorial
from functools import lru_cache

import sympy as s

z = s.Symbol("z", real=True)
R = s.Rational
step = R(1, 10)


def poly(expr):
    return s.Poly(expr, z, domain=s.QQ_I)


ZERO = poly(0)
ONE = poly(1)
T = poly(1+z)
W2 = T*T - ONE


def get(state, k):
    return state[k] if 0 <= k < len(state) else ZERO


def lap(k, p):
    # Strip exp(-z) w^k exp(-i sigma k phi) sqrt((2k)!) in channel N=2k.
    return (W2*(p.diff().diff()-2*p.diff()+p)
            + 2*(k+1)*T*(p.diff()-p) + k*(k+1)*p)


def matter(state, k):
    return (R(4*k+1, 2)*T*get(state, k) - R(1, 2)*get(state, k-1)
            - (2*k+1)*(k+1)*W2*get(state, k+1))


def generator(state, k):
    return matter(state, k) - R(1, 10)*lap(k, get(state, k))


@lru_cache(None)
def coeff(j):
    if j < 0:
        return ()
    if not j:
        return (ONE,)
    # i(1+x) d/dx = G_1 + x M. No truncation in the recurrence.
    prev, older = coeff(j-1), coeff(j-2)
    return tuple((-s.I/j)*(generator(prev, k) + matter(older, k)
                          - s.I*(j-1)*get(prev, k)) for k in range(j+1))


def trial(weights, x=step):
    degree = len(weights)-1
    return tuple(sum((get(coeff(j), k)*weights[j]*x**j for j in range(k, degree+1)), ZERO)
                 for k in range(degree+1))


def mean(p):
    return sum(c*R(factorial(j), 2**j) for (j,), c in p.terms())


def channel_norm(k, p):
    star = poly(s.conjugate(p.as_expr()))
    return factorial(2*k)*mean(W2**k*star*p)


def bell_probability(state):
    # Shape 1 is w exp(-i sigma phi) times the radial vacuum divided by sqrt(3/2).
    overlap = mean(state[0]) - s.I*2/s.sqrt(3)*mean(W2*state[1])
    return s.expand(overlap*s.conjugate(overlap)/2)

# Rational trial weights. The certificate checks their defect from scratch.
WEIGHTS = tuple(R(j, 1000) for j in (1000, 997, 973, 909, 750, 566, 315, 175, 48, 19))


def residual(weights=WEIGHTS):
    # Coefficients in y=x/step of i(1+step*y)d/dy - step*(G_1+step*y*M).
    degree = len(weights)-1
    vectors = [tuple(weights[j]*step**j*p for p in coeff(j)) for j in range(degree+1)]
    out = []
    for j in range(degree+2):
        above = vectors[j+1] if j < degree else ()
        here = vectors[j] if j <= degree else ()
        below = vectors[j-1] if j else ()
        out.append(tuple(s.I*(j+1)*get(above, k)+s.I*j*step*get(here, k)
                         - step*generator(here, k)-step**2*matter(below, k)
                         for k in range(j+2)))
    return tuple(out)


def radial_inner(k, p, q):
    # Real part of <p,q> with angular and oscillator orthogonality.
    q = W2**k*q
    total = s.S.Zero
    for (i,), a in p.terms():
        ar, ai = a.as_real_imag()
        for (j,), b in q.terms():
            br, bi = b.as_real_imag()
            total += (ar*br+ai*bi)*R(factorial(i+j), 2**(i+j))
    return factorial(2*k)*total


def integrated_defect(res):
    value = s.S.Zero
    for i, row in enumerate(res):
        for j in range(i+1):
            other = res[j]
            inner = sum(radial_inner(k, p, q)
                        for k, (p, q) in enumerate(zip(row, other))
                        if not p.is_zero and not q.is_zero)
            value += (1 if i == j else 2)*inner/(1+i+j)
    return value
