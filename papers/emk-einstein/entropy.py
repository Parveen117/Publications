"""IF-5. Exact finite bridges, reversal weights, hidden channels and TVSP control."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from winding import A, B, F, E, decode


def weight(steps, rows):
    j, p = 0, Q(1)
    for d in steps:
        p *= rows[j][d+1]
        j = (j+d) % 4
    return p


def ratio(rows):
    out = Q(1)
    for row in rows:
        out *= row[2]/row[0]
    return out


def bridge(n, rows):
    if type(n) is not int or n < 0 or len(rows) != 4:
        raise ValueError("require a nonnegative length and four rows")
    if any(len(row) != 3 or sum(row) != 1 or min(row) < 0 or
           not (row[0] and row[2]) or
           any(isinstance(a, (float, bool)) or not isinstance(a, (int, Q)) for a in row)
           for row in rows):
        raise ValueError("require normalized exact rows with both directions")
    law = {}
    for w in product((-1, 0, 1), repeat=n):
        if sum(w) % 4 == 0:
            p = weight(w, rows)
            if p:
                law[w] = p
    total = sum(law.values())
    if not total:
        raise ValueError("no return at this length")
    return {w: p/total for w, p in law.items()}


def reverse(w):
    return tuple(-d for d in reversed(w))


def run():
    groups = Counter()

    def test(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    fair = [(Q(1, 3),)*3]*4
    biased = [(Q(1, 3), 0, Q(2, 3))]*4
    nonuniform = [(Q(1, i+3), Q(1, i+3), Q(i+1, i+3)) for i in range(4)]
    for rows, n in [(fair, 4), (biased, 4), (biased, 8), (nonuniform, 6)]:
        law = bridge(n, rows)
        wind = defaultdict(Q)
        for w, p in law.items():
            k = sum(w)//4
            wind[k] += p
            test("path_ratio", p/law[reverse(w)] == ratio(rows)**k)
            test("involution", reverse(reverse(w)) == w)
        test("total", sum(wind.values()) == 1)
        test("exponential", sum(p/ratio(rows)**k for k, p in wind.items()) == 1)
        test("count_sufficiency", all(p/wind[-k] == ratio(rows)**k for k, p in wind.items()))
        test("sign", (ratio(rows)-1)*sum(k*p for k, p in wind.items()) >= 0)
        if rows == biased and n == 4:
            test("biased", dict(wind) == {-1: Q(1, 41), 0: Q(24, 41), 1: Q(16, 41)})
            test("bits", ratio(rows) == 2**4 and sum(4*k*p for k,p in wind.items()) == Q(60, 41))
    # Matrix products along the 7 -> 11 bridge, independent of angle decoding.
    gates = [A, B, A, B]
    states = Counter()
    for w in bridge(4, fair):
        j, H = 0, E
        for d in w:
            if d == 1:
                H = gates[j]*H
            elif d == -1:
                H = gates[(j-1) % 4].T*H
            j = (j+d) % 4
        k = sum(w)//4
        test("physical_record", j == 0 and H == F**k and decode(E[:, 0], H[:, 0]) == k)
        states[k] += 1
    test("counts", states == Counter({0: 19, 1: 1, -1: 1}))
    # One split edge. All probabilities below include the choice of edge.
    f = [Q(3, 8), Q(1, 8)]
    b = f[::-1]
    test("hidden", sum(f) == sum(b) == Q(1, 2))
    test("hidden", [f[j]/b[j] for j in range(2)] == [3, Q(1, 3)])
    test("hidden", (f[0]*b[1])/(f[1]*b[0]) == 9)
    # First-law control from the repository's TF-2 calibration.
    S, V, u, v = s.symbols("S V u v", real=True)
    U = 5*S**2/4-3*S*V/2+7*V**2/4-10*V
    T, P = U.diff(S), -U.diff(V)
    test("equilibrium", T.diff(V) == -P.diff(S) and s.hessian(U, (S, V)).det() == s.Rational(13, 2))
    test("equilibrium", T.subs({S: 1, V: 1}) == 1 and P.subs({S: 1, V: 1}) == 8)
    test("equilibrium", s.expand(U.subs({S: 1+u, V: 1})-U.subs({S: 1, V: 1})-u-5*u*u/4) == 0)
    test("equilibrium", s.expand((u+5*u*u/4).subs(u, s.Rational(1, 5))) == s.Rational(1, 4))
    test("equilibrium", s.expand((u+5*u*u/4).subs(u, s.Rational(2, 5))) == s.Rational(3, 5))
    for n, rows in [(3, biased), (1, []), (4, [(0, 0, 1)]*4), (2, [(.5, 0, .5)]*4)]:
        try:
            bridge(n, rows)
        except ValueError:
            test("domain", True)
        else:
            raise ArithmeticError(rows)
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "fair_counts": {str(k): v for k, v in states.items()},
            "biased_forward_to_reverse": str(ratio(biased)),
            "biased_mean_log2_ratio": "60/41", "hidden_zero_turn_ratio": "9"}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
