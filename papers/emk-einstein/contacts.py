"""IF-12. Project actual IF-10 impulses on a two-terminal experiment."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reciprocal import PLUS, MINUS, K, E, area, impulse, response, step

KAPPA = Q(27, 32)
EMITTER = Q(3, 128)
CUBIC = {1: Q(9, 32), -1: Q(9, 128)}


def block(order, sense):
    if order not in (-1, 1) or sense not in (-1, 1):
        raise ValueError("two signed marks required")
    T = PLUS if order == 1 else MINUS
    H = s.diag(K, K, K)
    return T if sense == 1 else H*T*H


def experiment(t, z, order=1, sense=1):
    x = s.Matrix([t, 0, 0, 0, 0, z])
    T = block(order, sense)
    return (T.T*impulse(x, T))[5].expand()


def raw_drop(z, order=1):
    return KAPPA*z-CUBIC[order]*z**3


def run():
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    t, z, w, d = s.symbols("t z w d", real=True)
    # Include an arbitrary common shift. These are two terminal scalar records.
    q = s.Matrix([t, w, 0, w, 0, w+z])
    for order in [1, -1]:
        for sense in [1, -1]:
            T = block(order, sense)
            old = area(q)
            new = s.expand(area(T*q))
            goal = (-(3*t**2+2*sense*t*z+6*z**2) if order == 1 else
                    (6*t**2-2*sense*t*z+3*z**2))/16
            check("area", old == t*z and s.expand(new-sense*goal) == 0)
            k = T.T*impulse(q, T)
            check("coframe", all(s.expand(a) == 0 for a in k-(T.T*response(T*q)-response(q))))
            P = experiment(t, z, order, sense)
            check("gradient", s.expand(P-((new**2-old**2)/2).diff(z)) == 0)
            check("terminals", s.expand(k[5]-P) == 0 and s.expand(k[1]+k[3]+P) == 0)
            odd = s.expand((P-P.subs(z, -z))/2)
            check("odd", s.expand(odd+KAPPA*t**2*z-CUBIC[order]*z**3) == 0)
            check("linear", s.expand(odd-odd.subs(t, 0)+KAPPA*t**2*z) == 0)
            check("one_copy", s.expand(odd.subs(t, 1)+raw_drop(z, order)) == 0)
            def diff(b):
                return P.subs(t, b)-P.subs(t, -b)
            source = s.expand((diff(2*d)-2*diff(d))/12)
            check("signed_source", s.expand(source-sense*(1 if order == 1 else -2)*EMITTER*d**3) == 0)
            for x in (0, s.Rational(1, 3), -2):
                for y in (0, 1, -3):
                    check("unprojected", P.subs({t:x, z:y}) == experiment(x, y, order, sense))
    # Native step, with the actual score/cut tie convention.
    x = s.Matrix([1, 1, 0, 0, 1, 0])
    for y in [x, E[:, 0]]:
        r, p = step(y, s.zeros(6, 1), 1, d)
        check("native_size", s.expand(r.dot(r)-y.dot(y)-2*d*(PLUS*y).dot(p)-d**2*p.dot(p)) == 0)
    for x0, change in [(x, -s.Rational(3, 8)), (E[:, 0], s.Rational(45, 512))]:
        r, _ = step(x0, s.zeros(6, 1), 1, s.Rational(1, 2))
        check("opposite_signs", r.dot(r)-x0.dot(x0) == change)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "stiffness": str(KAPPA), "source": str(EMITTER),
            "cubic": [str(CUBIC[i]) for i in (1, -1)],
            "native_size_changes": ["-3/8", "45/512"]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
