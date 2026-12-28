"""Independent H175 all-mode controls on two-current Fock polynomials.

The input monomials have finite energy. Outputs of creation operators are
kept at every energy they reach. All numerical controls are rational.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, prod

import sympy as sp


def alpha(m):
    return F(m*m-1, 6*m)


def primitive_weight(m, E, n):
    return (n+1)*(m*m*n+2*m*E+m*m*alpha(m))


def replace(mon, remove, insert):
    result = list(mon)
    for term in remove:
        result.remove(term)
    return tuple(sorted(result+insert))


@lru_cache(None)
def current_quadratic(m, mon):
    """Sugawara mode with J_-r = z_r, J_r = r*d/dz_r, and J_0=0."""
    assert m
    result = defaultdict(F)
    counts = Counter(mon)
    for (flavor, r), count in counts.items():
        target = r-m
        if target > 0:
            key = replace(mon, [(flavor, r)], [(flavor, target)])
            result[key] += r*count
    size = abs(m)
    for flavor in (0, 1):
        for r in range(1, size):
            first, second = (flavor, r), (flavor, size-r)
            if m < 0:
                result[replace(mon, [], [first, second])] += F(1, 2)
            else:
                multiplier = counts[first]*(counts[second]-int(first == second))
                if multiplier:
                    key = replace(mon, [first, second], [])
                    result[key] += F(multiplier*r*(size-r), 2)
    return dict(result)


def mode(m, v):
    result = defaultdict(F)
    for mon, coeff in v.items():
        for key, factor in current_quadratic(m, mon).items():
            result[key] += coeff*factor
    return {k: z for k, z in result.items() if z}


def inner(v, w):
    def monomial_norm(mon):
        return prod(r**count*factorial(count)
                    for (_, r), count in Counter(mon).items())
    return sum(z*w.get(mon, 0)*monomial_norm(mon) for mon, z in v.items())


def check_currents(m):
    central = (m**3-m)//6
    vacuum = {(): F(1)}
    raised = mode(-m, vacuum)
    assert not mode(m, vacuum)
    assert inner(raised, raised) == central
    assert (not raised) == (m == 1)

    # Differential realization on nonprimitive finite-energy states, with
    # occupied modes both below and above the tested Fourier frequency.
    for mon in ((), ((0, m+1),), ((0, 1), (0, 1), (1, m+1))):
        v = {mon: F(1)}
        up_down = mode(m, mode(-m, v))
        down_up = mode(-m, mode(m, v))
        E = sum(r for _, r in mon)
        for key in set(up_down) | set(down_up) | {mon}:
            assert up_down.get(key, 0)-down_up.get(key, 0) == (
                2*m*E+central if key == mon else 0)

    # A positive-energy m=1 primitive and two other primitive choices test
    # the ladder formula independently of the vacuum branch.
    for mon in ((), ((1, 1),), ((0, 1), (1, 1))):
        E = sum(r for _, r in mon)
        v = {mon: F(1)}
        assert not mode(m, v)
        for n in range(2):
            raised = mode(-m, v)
            weight = primitive_weight(m, E, n)
            assert inner(raised, raised) == weight*inner(v, v)
            assert mode(m, raised) == {k: weight*z for k, z in v.items() if weight*z}
            v = raised


def shifted_tensor_edges(m, e, f, d):
    # Orthogonal ladder pair in unnormalized coordinates. Each input tensor
    # has squared norm i!*j!*... obtained by multiplying its raising weights.
    # Compute both signed outputs, including the one-sided endpoint and the
    # raised output above the largest input. Compare total against edge form.
    r, s = max(0, d), max(0, -d)
    inputs = (F(2), F(-1, 3), F(5, 7))
    def weights(E, final):
        norms = [F(1)]
        for k in range(final):
            norms.append(norms[-1]*primitive_weight(m, E, k))
        return norms

    nm, nq = weights(e, r+len(inputs)), weights(f, s+len(inputs))
    direct, edge = F(0), sp.S.Zero
    for mode_sign in (1, -1):
        out = defaultdict(F)
        for n, z in enumerate(inputs):
            i, j = n+r, n+s
            if mode_sign == 1:
                if i:
                    out[i-1, j] += z*primitive_weight(m, e, i-1)
                out[i, j+1] -= z
            else:
                out[i+1, j] += z
                if j:
                    out[i, j-1] -= z*primitive_weight(m, f, j-1)
        direct += sum(value**2*nm[i]*nq[j] for (i, j), value in out.items())

    x = [sp.Rational(z)*sp.sqrt(nm[n+r]*nq[n+s]) for n, z in enumerate(inputs)]
    x.append(sp.S.Zero)
    if r:
        edge += x[0]**2*primitive_weight(m, e, r-1)
    if s:
        edge += x[0]**2*primitive_weight(m, f, s-1)
    for n, (u, v) in enumerate(zip(x, x[1:])):
        a = sp.sqrt(primitive_weight(m, e, n+r))
        b = sp.sqrt(primitive_weight(m, f, n+s))
        edge += 2*a*b*(u-v)**2+(a-b)**2*(u**2+v**2)
        assert a*a*b*b >= primitive_weight(m, 0, n)**2
    assert sp.simplify(edge-direct) == 0


def scalar_checks(m, R):
    a = alpha(m)
    beta = min(a, F(1, 2))
    if not a:
        assert m == 1 and not mode(-1, {(): F(1)})
        return F(0)
    h = [F(1)]
    for n in range(2*R):
        h.append(h[-1]*F(n+beta, n+1))
    chi = [min(F(1), F(2*R-n, R)) for n in range(2*R+1)]
    x = [u*v for u, v in zip(h, chi)]
    mass = sum(z*z for z in x)
    energy = cutoff_error = excess = F(0)
    for n in range(2*R):
        dn = x[n+1]-x[n]
        energy += (n+1)*(n+a)*dn*dn
        cutoff_error += (n+1)*(n+beta)*h[n]*h[n+1]*(chi[n+1]-chi[n])**2
        excess += (a-beta)*(n+1)*dn*dn
    assert energy-beta*(1-beta)*mass == cutoff_error+excess
    assert cutoff_error > 0 and excess >= 0
    assert (excess > 0) == (m >= 4)
    return 2*m*m*energy/mass


def main():
    n, beta = sp.symbols("n beta", positive=True)
    forward = (n+1)*(n+beta)*(1-(n+beta)/(n+1))
    backward = n*(n-1+beta)*(1-n/(n-1+beta))
    assert sp.simplify(forward+backward-beta*(1-beta)) == 0
    assert sp.simplify(forward.subs(n, 0)-beta*(1-beta)) == 0
    expected = {
        1: (F(0), F(0)), 2: (F(3, 2), F(47466, 23819)),
        3: (F(40, 9), F(58729400, 6302353)), 4: (F(8), F(10244, 483)),
        5: (F(25, 2), F(52700, 1449)), 10: (F(50), F(301750, 1449)),
    }
    for m, (gap, small) in expected.items():
        check_currents(m)
        shifted_tensor_edges(m, 1, 2, 1)
        shifted_tensor_edges(m, 2, 1, -1)
        b = min(alpha(m), F(1, 2))
        assert gap == 2*m*m*b*(1-b)
        q2, q18, q64 = (scalar_checks(m, R) for R in (2, 18, 64))
        assert q2 == small
        if m > 1:
            assert gap < q64 < q18 < q2
        print(f"m={m}: pair gap={gap}; R=2 gives {q2}; larger cutoffs passed")
    print("Direct current algebra, shifted tensor sectors and exact cutoff forms: PASS")


if __name__ == "__main__":
    main()
