"""H272. Exact changes of basis, two retained records and a sign margin."""
from fractions import Fraction as Q
import json
from math import isqrt

import sympy as s
from certificate import HERE, replay, require, zero, rejects


def evidence(name):
    return json.loads((HERE/(name+".json")).read_text(encoding="utf-8"))["evidence"]


def diagonal(x):
    return s.diag(x, 1/x)


def half_trace(P, R, link):
    return (P.inv()*link.T*R*link).trace()/2


def frame(i, j, sign):
    return s.Matrix([[1, i], [j, sign+i*j]])


def links():
    x, y = s.symbols("x y", positive=True)
    P, R = diagonal(x), diagonal(y)
    for i in range(-2, 3):
        for j in range(-2, 3):
            for sign in (1, -1):
                a, b, c = frame(i, j, sign), frame(j, -i, -sign), frame(i+j, j, 1)
                T = b.inv()*a
                zero(c.inv()*b*T-c.inv()*a, "composition")
                zero(half_trace(a.T*P*a, b.T*R*b, T)-half_trace(P, R, s.eye(2)),
                     "linked comparison")
    zero(diagonal(1/x)*diagonal(x*x)*diagonal(1/x)-s.eye(2), "independent whitening")


def side():
    # x=exp((sB-sA)/2), y=exp(s*-(sA+sB)/2)
    x, y = s.symbols("x y", positive=True)
    def ch(z):
        return (z+1/z)/2
    diff = ch(x*y)-ch(x/y)
    zero(diff-(x-1/x)*(y-1/y)/2, "two cosines")
    zero(diff-ch(1/(x*y))+ch(y/x), "relabel both channels")
    zero(diff.subs(x, 1), "collapsed endpoints")


def read_side(x, middle):
    if x <= 1:
        raise ValueError("require positive endpoint separation")
    P, M, B = [diagonal(s.Rational(q)) for q in (1/x, middle, Q(1))]
    diff = half_trace(P, M, s.eye(2))-half_trace(M, B, s.eye(2))
    return s.sign(diff)


def coherent():
    rows = evidence("H270")["mirror"]
    require(rows[0]["mass_AB_fourth"] == rows[1]["mass_AB_fourth"], "endpoint mass")
    for row, expected in zip(rows, (1, -1), strict=True):
        x = Q(row["shape_ratio"])
        m2 = Q(row["bit_ratio"])/x
        middle = Q(isqrt(m2.numerator), isqrt(m2.denominator))
        require(middle**2 == m2, "exact channel")
        require(read_side(x, middle) == expected, "recovered branch")
        require(expected*Q(row["tide"]) > 0, "example tide")
        require(1-Q(row["pB"])**2 == Q(row["tide"]), "tidal formula")
    require(Q(rows[0]["mass_BC_fourth"]) < Q(rows[1]["mass_BC_fourth"]), "next ratios")


def classify(measured, eta):
    """Conditional H271 witness test at fixed spacing, v and d."""
    if type(measured) is not Q or type(eta) is not Q or eta < 0:
        raise ValueError("exact fractions and nonnegative error required")
    result = set()
    for row in evidence("H271").values():
        a, b = map(Q, row["M"])
        lo, hi = map(Q, row["normalized_tide"])
        require(a <= b and lo <= hi and lo*hi > 0, "witness interval")
        distance = max(a-measured, measured-b, 0)
        if distance+157216*eta+(b-a) < Q(3, 40)*min(abs(lo), abs(hi)):
            result.add(1 if lo > 0 else -1)
    require(len(result) <= 1, "conflicting signs")
    return next(iter(result), None)


def margins():
    require(16*17**2*34 == 157216, "trace amplification")
    require(Q(5, 2)*Q(8, 5)/(1-Q(7, 10)) == Q(40, 3), "tide stability")
    require(157216*Q(5, 10**9) == Q("0.00078608"), "amount error")
    for key, expected in (("1/2", -1), ("3/2", 1)):
        a, b = map(Q, evidence("H271")[key]["M"])
        require(a > 0, "same side")
        for value in (a, (a+b)/2, b):
            require(classify(value, Q(5, 10**9)) == expected, "resolved sign")
            require(classify(value, Q(1, 10**7)) is None, "uncertain sign")


def turning():
    c, t = s.Rational(5, 4), s.Rational(3, 4)
    A, B = s.Matrix([c, -t, 0]), s.Matrix([c, t, 0])
    metric = s.diag(1, -1, -1)
    for sign in (-1, 1):
        M = s.Matrix([c*c, c*t, sign*t])
        zero((M.T*metric*M)[0]-1, "normalized shape")
        x, y = [(point.T*metric*M)[0] for point in (A, B)]
        u, v = (x-y)/(2*t), (x+y)/(2*c)
        zero(u/v-s.Rational(3, 5), "axial correction")
        zero(v*v-u*u-1-s.Rational(9, 16), "transverse square")
        zero(s.Matrix.hstack(A, B, M).det()-sign*2*c*t*t, "oriented reading")


def controls():
    I = s.eye(2)
    M = frame(1, 0, 1)
    return [
        rejects(lambda: zero(half_trace(I, M.T*M, I)-1, "uncalibrated"),
                ArithmeticError, "ignore moving basis"),
        rejects(lambda: zero(half_trace(I, M.T*M, M)-1, "wrong map"),
                ArithmeticError, "reverse the link"),
        rejects(lambda: zero(s.Rational(15, 16)-s.Rational(3, 4), "uncorrected"),
                ArithmeticError, "apply diagonal magnitude to a turn"),
        rejects(lambda: read_side(Q(1), Q(2)), ValueError, "zero separation"),
        rejects(lambda: classify(Q(1), Q(-1)), ValueError, "negative error"),
        rejects(lambda: require(classify(Q(1), Q(0)) is not None, "ambiguous"),
                ArithmeticError, "force a sign between witnesses"),
    ]


def samples():
    return {"linked_pairs": 50, "trace_error": "5/1000000000",
            "amount_error_upper": "0.00078608",
            "signs_at_midpoints": {key: classify(sum(map(Q, row["M"]))/2, Q(5, 10**9))
                                   for key, row in evidence("H271").items()}}


if __name__ == "__main__":
    replay("H272", ("H270.md", "H270.json", "H271.md", "H271.json",
                    "H272.md", "verify_observer.py"),
           (links, side, coherent, margins, turning), controls, samples)
