"""Exact finite controls for the sharp H172 two-mode gluing defect.

The tensor operators below act on actual two-current Fock monomials.
Only the inputs have finite support. All raised output levels are kept.
Run with Python and SymPy.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, prod

import sympy as sp


VACUUM = ()


def add(v, w, scale=1):
    out = defaultdict(F, v)
    for key, value in w.items():
        out[key] += scale * value
    return {key: value for key, value in out.items() if value}


@lru_cache(None)
def monomial_norm2(mon):
    # J_-r is multiplication by z_(flavor,r), J_r = r d/dz_(flavor,r).
    return prod(r**count * factorial(count)
                for (_, r), count in Counter(mon).items())


def norm2(v):
    return sum(value**2 * prod(monomial_norm2(mon) for mon in key)
               for key, value in v.items())


def replace(mon, remove, insert):
    out = list(mon)
    for token in remove:
        out.remove(token)
    return tuple(sorted(out + list(insert)))


@lru_cache(None)
def mode_on_monomial(m, mon):
    assert m in (2, -2)
    out = defaultdict(F)
    for (flavor, r), count in Counter(mon).items():
        target = r - m
        if target > 0:
            other = replace(mon, [(flavor, r)], [(flavor, target)])
            out[other] += r * count
    for flavor in (0, 1):
        pair = [(flavor, 1)] * 2
        if m == -2:
            out[replace(mon, [], pair)] += F(1, 2)
        else:
            count = mon.count((flavor, 1))
            if count >= 2:
                out[replace(mon, pair, [])] += F(count * (count - 1), 2)
    return dict(out)


def mode(v, m, factor=0):
    out = defaultdict(F)
    for key, value in v.items():
        for mon, coeff in mode_on_monomial(m, key[factor]).items():
            out[key[:factor] + (mon,) + key[factor+1:]] += value * coeff
    return {key: value for key, value in out.items() if value}


def gluing(v, m, factor=0):
    return add(mode(v, m, factor), mode(v, -m, factor+1), -1)


def tensor(*vectors):
    return {sum((key for key, _ in entry), ()): prod(v for _, v in entry)
            for entry in product(*(v.items() for v in vectors))}


def a2(E, n):
    return (n+1) * (4*E + 4*n + 1)


def ladder(prim, length):
    E = sum(r for _, r in prim)
    v = {(prim,): F(1)}
    assert not mode(v, 2)
    levels = [v]
    for n in range(length):
        raised = mode(levels[-1], -2)
        assert norm2(raised) == a2(E, n) * norm2(levels[-1])
        assert not add(mode(raised, 2), levels[-1], -a2(E, n))
        levels.append(raised)
    return levels


def diagonal_check(mprim, aprim, offset):
    em, ea = (sum(r for _, r in mon) for mon in (mprim, aprim))
    i0, j0 = max(0, offset), max(0, -offset)
    coeffs = [F(1), F(-2, 3), F(3, 5)]
    ml = ladder(mprim, i0+len(coeffs)-1)
    al = ladder(aprim, j0+len(coeffs)-1)
    v, x = {}, []
    for n, coeff in enumerate(coeffs):
        m, a = ml[n+i0], al[n+j0]
        v = add(v, tensor(m, a), coeff)
        x.append(sp.Rational(coeff) * sp.sqrt(norm2(m)*norm2(a)))
    x.append(sp.S.Zero)

    # Both Fourier signs are tested separately, including the left endpoint.
    lower = a2(em, i0-1)*x[0]**2 if i0 else 0
    upper = a2(ea, j0-1)*x[0]**2 if j0 else 0
    edge_energy = lower + upper
    for n, (now, nxt) in enumerate(zip(x, x[1:])):
        a = sp.sqrt(a2(em, n+i0))
        b = sp.sqrt(a2(ea, n+j0))
        lower += (a*nxt-b*now)**2
        upper += (a*now-b*nxt)**2
        edge_energy += 2*a*b*(nxt-now)**2 + (a-b)**2*(now**2+nxt**2)
        assert (a*b)**2 >= a2(0, n)**2
    sm, spm = gluing(v, 2), gluing(v, -2)
    assert sp.simplify(lower-norm2(sm)) == 0
    assert sp.simplify(upper-norm2(spm)) == 0
    assert sp.simplify(edge_energy-norm2(sm)-norm2(spm)) == 0
    # S_-2 creates a matter excitation above the largest occupied input
    # level. S_2 creates an auxiliary excitation beyond its input levels.
    energy = lambda k, i: sum(r for _, r in k[i])
    assert max(energy(k, 0) for k in spm) == max(energy(k, 0) for k in v)+2
    assert max(energy(k, 1) for k in sm) == max(energy(k, 1) for k in v)+2


def cutoff_quotient(R):
    h = [F(1)]
    for n in range(2*R):
        h.append(h[-1] * F(4*n+1, 4*n+4))
    chi = [min(F(1), F(2*R-n, R)) for n in range(2*R+1)]
    x = [w*z for w, z in zip(h, chi)]
    energy = sum(2*a2(0, n)*(x[n+1]-x[n])**2 for n in range(2*R))
    mass = sum(z*z for z in x)
    dissipation = sum(2*a2(0, n)*h[n]*h[n+1]*(chi[n+1]-chi[n])**2
                      for n in range(2*R))
    assert energy - F(3, 2)*mass == dissipation > 0
    return energy/mass


def full_tensor_check():
    ground = {(VACUUM,): F(1)}
    raised = mode(ground, -2)
    v = add(tensor(ground, ground, ground, ground),
            tensor(raised, ground, raised, ground), F(2, 3))
    full = 0
    for m in (2, -2):
        u, w = gluing(v, m, 0), gluing(v, -m, 2)
        H, D = add(u, w), add(u, w, -1)
        assert norm2(H) != norm2(D)  # Nonzero interference on this state.
        assert norm2(H)+norm2(D) == 2*(norm2(u)+norm2(w))
        full += norm2(H)+norm2(D)
    assert full >= 6*norm2(v)

    # Product of identical R=1 cutoffs along the minimizing diagonal.
    # Each constituent has both signed defects of equal magnitude, and
    # different chirality outputs are orthogonal on this product.
    cut = add(tensor(ground, ground), tensor(raised, raised), F(1, 4))
    product_cut = tensor(cut, cut)
    expected = cutoff_quotient(1)*norm2(product_cut)
    for m in (2, -2):
        left = gluing(product_cut, m, 0)
        right = gluing(product_cut, -m, 2)
        assert norm2(add(left, right)) == norm2(add(left, right, -1)) == expected


if __name__ == "__main__":
    vacuum, one, mixed = VACUUM, ((0, 1),), ((0, 1), (1, 1))
    for mp, ap, d in ((vacuum, vacuum, 0), (one, mixed, 1),
                      (mixed, vacuum, -1), (mixed, one, 0)):
        diagonal_check(mp, ap, d)
    full_tensor_check()
    print("Current-mode tensor actions, signed diagonals, cutoff escape and H/D: PASS")

    n = sp.symbols("n", positive=True, integer=True)
    hup = (4*n+1)/(4*n+4)
    hdown = 4*n/(4*n-3)
    assert sp.simplify(a2(0, n)*(1-hup)+a2(0, n-1)*(1-hdown)) == sp.Rational(3, 4)
    assert a2(0, 0)*(1-F(1, 4)) == F(3, 4)
    q2, q8, q32 = (cutoff_quotient(R) for R in (2, 8, 32))
    assert q2 == F(47466, 23819)
    assert F(1732, 1000) < q8 < F(1733, 1000)
    assert F(1613, 1000) < q32 < F(1614, 1000)
    print("Ground-state identity and exact Rayleigh controls: PASS")
    print("R=2: 47466/23819; R=8: (1.732,1.733); R=32: (1.613,1.614)")
