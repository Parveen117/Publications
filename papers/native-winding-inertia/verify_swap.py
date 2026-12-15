"""H264. Diagonal counterexample, local exchange signs, and exact count tails."""
from math import comb

import sympy as s

from certificate import replay, require, zero, rejects
from radial import R, trial, WEIGHTS, channel_norm
from swap_readout import BUDGET, MINUS_MIN, MISMATCH_MAX, PAIRS, decide
from verify_evolution import ETA, PAIR, projections, bracket

I = s.eye(2)
kron = s.kronecker_product
e0, e1 = I[:, 0], I[:, 1]
ordered = [(x, y, z, w) for x in range(2) for y in range(2)
           for z in range(2) for w in range(2)]


def swap(i, j):
    mat = s.zeros(16)
    for column, labels in enumerate(ordered):
        other = list(labels)
        other[i], other[j] = other[j], other[i]
        mat[ordered.index(tuple(other)), column] = 1
    return mat


A, B = swap(0, 2), swap(1, 3)
both = s.eye(16)
projectors = [(both+i*A)*(both+j*B)/4 for i, j in ((1, 1), (1, -1), (-1, 1), (-1, -1))]


def outer(ket):
    return ket*ket.H


def scores(state):
    return tuple(s.simplify(s.trace(p*state)) for p in projectors)


def diagonal():
    x = s.Matrix([[0, 1], [1, 0]])
    z = s.diag(1, -1)
    prod = outer(kron(e0, e0))
    mix = (prod+outer(kron(e1, e1)))/2
    bell = outer((kron(e0, e0)+kron(e1, e1))/s.sqrt(2))
    for rho, xx, mm in ((prod, 0, 0), (mix, 0, R(1, 8)), (bell, 1, R(1, 4))):
        zero(s.trace(rho*kron(z, z))-1, "computational matching")
        zero(s.trace(rho*kron(x, x))-xx, "diagonal matching")
        zero(scores(kron(rho, rho))[3]-mm, "double antisymmetry")
    require(scores(kron(mix, mix)) == (R(5, 8), R(1, 8), R(1, 8), R(1, 8)),
            "separable null reaches conditional one third")
    # The two-axis condition is sufficient and has blind spots.
    ax, az, bx, bz = s.symbols("ax az bx bz", real=True)
    zero((ax**2+az**2)*(bx**2+bz**2)-(ax*bx+az*bz)**2
         -(ax*bz-az*bx)**2, "two-axis product bound")
    complex_pair = outer((kron(e0, e0)+s.I*kron(e1, e1))/s.sqrt(2))
    zero(s.trace(complex_pair*(kron(x, x)+kron(z, z)))-1, "phase blind spot")
    require(scores(kron(complex_pair, complex_pair))[3] == R(1, 4), "phase control")
    plus = (e0+e1)/s.sqrt(2)
    zero(s.trace(outer(kron(plus, plus))*kron(x, x))-1, "diagonal product control")


def exchange():
    zero(A*B-B*A, "commuting swaps")
    zero(sum(projectors, s.zeros(16))-both, "exhaustion")
    for p in projectors:
        zero(p*p-p, "projector")
    # Check the overlap and partial-overlap identities for arbitrary matrix entries.
    r, t = [s.Matrix(4, 4, s.symbols(f"{name}0:16")) for name in ("r", "t")]
    def reduce_a(m):
        return s.Matrix(2, 2, lambda i, j: sum(m[2*i+k, 2*j+k] for k in (0, 1)))
    def reduce_b(m):
        return s.Matrix(2, 2, lambda i, j: sum(m[2*k+i, 2*k+j] for k in (0, 1)))
    for op, left, right in [(A, reduce_a(r), reduce_a(t)),
                             (B, reduce_b(r), reduce_b(t)), (A*B, r, t)]:
        zero(s.trace(op*kron(r, t))-s.trace(left*right), "swap trace")


def relative_phase():
    # a|00>+b|11>, second packet rotated by relative phase phi
    a, b, phi = s.symbols("a b phi", real=True)
    left = a*kron(e0, e0)+b*kron(e1, e1)
    right = a*kron(e0, e0)+b*(s.cos(phi)+s.I*s.sin(phi))*kron(e1, e1)
    pair = kron(left, right)
    for index, sign in ((1, -1), (2, -1), (3, 1)):
        val = (pair.H*projectors[index]*pair)[0]
        zero(s.trigsimp(val-a*a*b*b*(1+sign*s.cos(phi))/2), "relative phase")
    local = s.Matrix(2, 2, s.symbols("u0:4"))
    zero(A*kron(local, I, local, I)-kron(local, I, local, I)*A, "same shape frame")
    zero(B*kron(I, local, I, local)-kron(I, local, I, local)*B, "same matter frame")
    # Product of local singlets across copies. Separable across the two labs.
    fake = s.zeros(16, 1)
    for i, (x, y, z, w) in enumerate(ordered):
        if x != z and y != w:
            fake[i] = R((-1)**(x+y), 2)
    require(scores(outer(fake)) == (0, 0, 0, 1), "correlated-copy trap")


def marked_bounds():
    p, _, _ = projections()
    bracket(p, p, PAIR)
    v = trial(WEIGHTS)
    tail = sum(channel_norm(k, v[k]) for k in range(2, len(v)))
    upper = R(29, 100000)
    gap = upper - tail - ETA**2
    require(gap > 0 and gap**2 > 4*tail*ETA**2, "tail amplitude")
    lo, hi = PAIR
    require(hi < R(1, 2) and lo*(1-lo) > R(664, 100000), "marked lower")
    require(hi+upper <= R(768, 100000), "marked upper")


def count_bounds():
    # Conditioning on the total number of non-++ outcomes gives a binomial tail.
    a, b = MINUS_MIN-BUDGET, MISMATCH_MAX+BUDGET
    require(a > 0 and b >= 0 and MISMATCH_MAX >= BUDGET, "decision geometry")
    m = a+b
    bad_null = R(sum(comb(m, j)*2**j for j in range(b+1)), 3**m)
    require(bad_null < R(61, 10**6), "separable rejection bound")
    # A common conservative lower bound on P(--) for both packets.
    p = R(664, 100000)
    m = MINUS_MIN+BUDGET
    num, den = map(int, p.as_numer_denom())
    miss_num = sum(comb(PAIRS, k)*num**k*(den-num)**(PAIRS-k) for k in range(m))
    require(miss_num*10**6 < 50*den**PAIRS, "packet rejection bound")
    require(decide(6125, 1, 1, 17, 2).startswith("reject separable"), "inclusion edge")
    require(decide(6125, 2, 1, 16, 2).startswith("reject specified"), "opposite edge")


def controls():
    return [
        rejects(lambda: decide(6000, 0, 0, 17, 0), ValueError, "missing outcomes"),
        rejects(lambda: decide(6128, -1, 0, 17, 0), ValueError, "negative counts"),
        rejects(lambda: decide(6127, 0, 0, 17, 3), ValueError, "unsupported error budget"),
        rejects(lambda: decide(6127.0, 0, 0, 17, 0), ValueError, "noninteger input"),
        rejects(lambda: require(decide(6124, 1, 2, 17, 0).startswith("reject separable"),
                                "mismatches"), ArithmeticError, "ignoring mismatches"),
    ]


def samples():
    return {"marked_double_minus_strict": ["664/100000", "768/100000"],
            "conditional_separable_ceiling": "1/3",
            "pair_count": PAIRS, "required_double_minus": MINUS_MIN,
            "max_mismatches": MISMATCH_MAX, "max_relabels": BUDGET,
            "false_separable_rejection_below": "61/1000000",
            "false_packet_rejection_below": "50/1000000",
            "scope": "Trusted local swap signs, independent pairs and the H264 error model"}


if __name__ == "__main__":
    replay("H264", ("H264.md", "H263.md", "H263.json", "radial.py", "verify_evolution.py",
                    "verify_swap.py", "swap_readout.py"),
           (diagonal, exchange, relative_phase, marked_bounds, count_bounds), controls, samples)
