"""Independent finite current-oscillator replay for H164.

Computes Tr_{energy E}(L_-m L_m) directly from two independent
bosonic-current occupation states and compares the exact trace
recurrence implied by the thermal Virasoro commutator.
"""

from functools import lru_cache
import sympy as sp


MAX_MODE = 7
WEIGHTS = tuple(w for r in range(1, MAX_MODE + 1) for w in (r, r))


@lru_cache(None)
def states_at(E):
    def walk(pos, left, prefix):
        if pos == len(WEIGHTS):
            if not left:
                yield tuple(prefix)
            return
        w = WEIGHTS[pos]
        for occ in range(left // w + 1):
            yield from walk(pos + 1, left - w * occ, prefix + (occ,))
    return tuple(walk(0, E, ()))


def J(mode, flavor, state):
    idx = (abs(mode) - 1) * 2 + flavor
    out = list(state)
    if mode > 0:
        if not out[idx]:
            return None, sp.S.Zero
        coeff = sp.sqrt(mode * out[idx])
        out[idx] -= 1
    elif mode < 0:
        coeff = sp.sqrt(-mode * (out[idx] + 1))
        out[idx] += 1
    else:
        return None, sp.S.Zero
    return tuple(out), coeff


def L_positive(m, state, E):
    assert m > 0
    out = {}
    for flavor in range(2):
        # L_m = sum_{r>=1} J_-r J_{m+r}
        for r in range(1, max(1, E - m + 1)):
            s1, c1 = J(m + r, flavor, state)
            if s1 is None:
                continue
            s2, c2 = J(-r, flavor, s1)
            out[s2] = out.get(s2, 0) + c1 * c2
        # + 1/2 sum_{r=1}^{m-1} J_r J_{m-r}.
        for r in range(1, m):
            s1, c1 = J(m - r, flavor, state)
            if s1 is None:
                continue
            s2, c2 = J(r, flavor, s1)
            if s2 is None:
                continue
            out[s2] = out.get(s2, 0) + sp.Rational(1, 2) * c1 * c2
    return out


def trace_lminus_lplus(m, E):
    if E < m:
        return sp.S.Zero
    return sp.simplify(sum(
        sum(sp.expand(c**2) for c in L_positive(m, s, E).values())
        for s in states_at(E)
    ))


def check():
    d = [len(states_at(E)) for E in range(7)]
    assert d == [1, 2, 5, 10, 20, 36, 65], d
    for m in (2, 3):
        central = sp.Rational(m**3 - m, 6)
        values = []
        for E in range(5):
            lhs = trace_lminus_lplus(m, E + m) - trace_lminus_lplus(m, E)
            rhs = d[E] * (2 * m * E + central)
            assert lhs == rhs, (m, E, lhs, rhs)
            values.append(trace_lminus_lplus(m, E + m))
        print(f"m={m}: central={central}, trace series={values}")
    print("Exact two-current oscillator recurrence: PASS")


if __name__ == "__main__":
    check()
