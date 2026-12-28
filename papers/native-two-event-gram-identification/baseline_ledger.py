"""Degree-12 rational coefficient bounds for the H214 three-reading map.

Each coefficient is a 2-by-2 matrix of polynomials in independent P,z,Q.
Fields are indexed by the ordinary Taylor powers of x and y. Matrix
entries are stored row by row, without any symbolic simplification step.
"""

from fractions import Fraction
from functools import lru_cache

from sympy.polys.domains import QQ
from sympy.polys.rings import ring


algebra, P, z, Q = ring("P,z,Q", QQ)
ZERO, ONE = algebra.zero, algebra.one
ZERO_MATRIX = (ZERO, ZERO, ZERO, ZERO)
IDENTITY = (ONE, ZERO, ZERO, ONE)
J = (P, z, z, Q)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def multiply(a, b):
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3])


def scale(a, factor):
    return tuple(x * factor for x in a)


def transpose(a):
    return a[0], a[2], a[1], a[3]


def product(left, right):
    @lru_cache(None)
    def coefficient(m, n):
        total = ZERO_MATRIX
        for i in range(m + 1):
            for j in range(n + 1):
                total = add(total, multiply(left(i, j), right(m-i, n-j)))
        return total
    return coefficient


def trace_identity(field):
    @lru_cache(None)
    def coefficient(m, n):
        value = field(m, n)
        return scale(IDENTITY, value[0] + value[3])
    return coefficient


def transposed(field):
    @lru_cache(None)
    def coefficient(m, n):
        return transpose(field(m, n))
    return coefficient


# Complete Gram and Maxwell incoming traces in area coordinates.
gram_axes = {
    (0, 0): IDENTITY,
    (1, 0): (2 * ONE, ZERO, ZERO, ZERO),
    (2, 0): (ONE, ZERO, ZERO, ZERO),
    (0, 1): (ZERO, ONE, ONE, 2 * ONE),
    (0, 2): (ZERO, ZERO, ZERO, 2 * ONE),
}


@lru_cache(None)
def gram(m, n):
    if m and n:
        return scale(mixed_gram(m-1, n-1), QQ(1, m*n))
    return gram_axes.get((m, n), ZERO_MATRIX)


@lru_cache(None)
def inverse_gram(m, n):
    if m == n == 0:
        return IDENTITY
    total = ZERO_MATRIX
    for i in range(m + 1):
        for j in range(n + 1):
            if i or j:
                total = subtract(total, multiply(gram(i, j), inverse_gram(m-i, n-j)))
    return total


@lru_cache(None)
def u(m, n):
    return scale(gram(m+1, n), m+1)


@lru_cache(None)
def v(m, n):
    return scale(gram(m, n+1), n+1)


@lru_cache(None)
def a(m, n):
    if n:
        return scale(mixed_maxwell(m, n-1), QQ(1, n))
    return (ONE, ZERO, ZERO, ZERO) if m in (0, 1) else ZERO_MATRIX


@lru_cache(None)
def b(m, n):
    if m:
        return scale(mixed_maxwell(m-1, n), QQ(1, m))
    return (ZERO, ZERO, ZERO, ONE) if n in (0, 1) else ZERO_MATRIX


def parameter(m, n):
    return J if m == n == 0 else ZERO_MATRIX


twice_lx = trace_identity(product(inverse_gram, u))
twice_ly = trace_identity(product(inverse_gram, v))
cross = product(product(a, parameter), transposed(b))
scalar = trace_identity(product(product(product(parameter, transposed(a)), inverse_gram), b))
trace_term = product(scalar, gram)
log_v = product(twice_lx, v)
log_u = product(twice_ly, u)
quadratic = product(product(u, inverse_gram), v)
log_b = product(twice_lx, b)
log_a = product(twice_ly, a)
matrix_b = product(product(u, inverse_gram), b)
matrix_a = product(product(v, inverse_gram), a)


@lru_cache(None)
def mixed_gram(m, n):
    cross_term = cross(m, n)
    matter = subtract(trace_term(m, n), add(cross_term, transpose(cross_term)))
    logs = scale(add(log_v(m, n), log_u(m, n)), QQ(1, 4))
    shape = quadratic(m, n)
    products = scale(add(shape, transpose(shape)), QQ(1, 2))
    return add(subtract(matter, logs), products)


@lru_cache(None)
def mixed_maxwell(m, n):
    logs = scale(add(log_b(m, n), log_a(m, n)), QQ(1, 4))
    matrices = scale(add(matrix_b(m, n), matrix_a(m, n)), QQ(1, 2))
    return subtract(matrices, logs)


def gradient_bound(polynomial):
    total = Fraction(0)
    for powers, coefficient in polynomial.items():
        magnitude = Fraction(abs(int(coefficient.numerator)), int(coefficient.denominator))
        total += sum(powers) * magnitude
    return total


def aggregate(total_degree, entry, k):
    return sum((k**(j-1) * gram(total_degree-j, j)[entry]
                for j in range(1, total_degree)), ZERO)


def verify_raw_table():
    h = Fraction(1, 1000)
    ratio = 64 * h
    tail = 4 * ratio**13 * (14-13*ratio) / (1-ratio)**2

    def readings(p, q):
        values = (p*p, p*q, q*q)
        def evaluate(poly):
            result = Fraction(0)
            for powers, coefficient in poly.items():
                term = Fraction(int(coefficient.numerator), int(coefficient.denominator))
                for value, power in zip(values, powers):
                    term *= value**power
                result += term
            return result
        diagonal = [sum(h**(m+n) * evaluate(gram(m, n)[index])
                        for m in range(13) for n in range(13-m))
                    for index in (0, 3)]
        return diagonal[0]+diagonal[1], diagonal[0]-diagonal[1]

    vacuum = readings(0, 0)
    for p, q, density, current in (
        (1, Fraction(-1, 2), "0.99925", "0.12518"),
        (Fraction(1, 2), -1, "0.99962", "-0.62532"),
        (1, 0, "-0.00050", "0.50046"),
        (0, 1, "0.00000", "-0.50021"),
    ):
        for raw, base, rounded in zip(readings(p, q), vacuum, (density, current)):
            assert abs(10**9 * (raw-base)-Fraction(rounded)) + 2*10**9*tail < Fraction(5, 100000)


def verify_baseline():
    verify_raw_table()
    radius = Fraction(1, 64)
    h = Fraction(1, 1000)
    cap = 12
    bound_p = bound_z = bound_q = Fraction(0)
    native_z = native_q = Fraction(0)
    single_u = single_v = Fraction(0)
    assert gram(1, 1)[0] == -ONE and gram(1, 1)[1] == ONE / 2 - z
    assert 2 * gram(2, 1)[0] == (P - 3) / 2
    assert 2 * gram(1, 2)[0] == -(3 * z + Q) / 2
    assert gram(1, 1)[0] + gram(1, 1)[3] == -2 * ONE
    assert gram(2, 1)[0] + gram(2, 1)[3] == ZERO
    assert gram(1, 2)[0] + gram(1, 2)[3] == -2 * z - 1
    for degree in range(3, cap + 1):
        first = aggregate(degree, 0, 1)
        second = aggregate(degree, 0, 2)
        off_diagonal = aggregate(degree, 1, 1)
        bound_z += h**(degree-2) * gradient_bound(off_diagonal)
        if degree >= 4:
            bound_p += 4 * h**(degree-3) * gradient_bound(2 * first - second)
            bound_q += 4 * h**(degree-3) * gradient_bound(first - second)
            density = first + aggregate(degree, 3, 1)
            native_z += h**(degree-3) * gradient_bound(density) / 2
            native_q += h**(degree-3) * gradient_bound(4 * (first - second) + 3 * density / 2)
            single_u += h**(degree-3) * gradient_bound(4 * first - 3 * density / 2)
            single_v += h**(degree-3) * gradient_bound(density)
    bound_q += 3 * bound_z
    assert bound_p < Fraction(1, 100)
    assert bound_z < Fraction(1, 500)
    assert bound_q < Fraction(1, 50)
    assert native_z < Fraction(1, 500) and native_q < Fraction(11, 1000)
    ratio = 2 * h / radius
    tail = 12 / radius**2 * ratio**(cap-1) / (1-ratio)
    assert bound_p + 12 * tail / h < Fraction(1, 8)
    assert bound_z + tail < Fraction(1, 8)
    assert bound_q + 8 * tail / h + 3 * tail < Fraction(1, 8)
    assert native_z + tail / h < Fraction(1, 8)
    assert native_q + 11 * tail / h < Fraction(1, 8)
    assert max(single_u, single_v) < Fraction(1, 250)
    assert single_u + 7 * tail / h < Fraction(1, 15)
    assert single_v + 2 * tail / h < Fraction(1, 15)


if __name__ == "__main__":
    verify_baseline()
    print("H214 exact: degree-12 rational ledger and analytic tail, h <= 1/1000.")
