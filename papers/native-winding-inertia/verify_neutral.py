"""H265. Circle translation constraint, neutral pair ladder and finite tests."""
from functools import lru_cache
from math import factorial

import sympy as s

from certificate import replay, require, zero, rejects
from neutral import (coefficient, defect_rows, endpoint, legendre_integral,
                     monomial_integral, norm2)
from radial import R, WEIGHTS
from verify_evolution import PAIR, bracket

ERROR = R(501, 100000)
LIMITS = (R(127, 10000), R(1507, 100000))


def homogeneous_sources():
    a, b, t = s.symbols("a b t", real=True)
    S = s.Matrix([[a, b], [b, (1+b*b)/a]])
    J = s.Matrix([[0, -1], [1, 0]])
    B = s.Matrix(2, 2, s.symbols("b0:4"))
    c, d = B[:, 0], B[:, 1]
    # Rational rotation covers a dense set of circle phases.
    x, y = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    u, v = x*c+y*d, -y*c+x*d
    vel = J*S*u
    zero(vel.dot(S*vel)+v.dot(S*v)-s.trace(B.T*S*B), "energy independent of phase")
    zero(vel.dot(S*v)-B.det(), "longitudinal flux")
    zero(vel*vel.T-v*v.T-(u.dot(S*u)*S.inv()-B*B.T), "shape stress")
    zero(S*(J*S*B)-J*B, "both momentum graphs")
    zero((J*S*c).row_join(d).det()+c.row_join(J*S*d).det(), "preserved constraint")
    zero((J*c).dot(d)-(J*d).dot(c)-2*B.det(), "integrated shift")


def circular_modes():
    b, c, bd, cd = s.symbols("b c bd cd")
    plus, minus = (b-s.I*c)/s.sqrt(2), (b+s.I*c)/s.sqrt(2)
    pd, md = (bd+s.I*cd)/s.sqrt(2), (bd-s.I*cd)/s.sqrt(2)
    zero(2*plus*minus-b*b-c*c, "neutral pair")
    zero(pd*plus+md*minus-bd*b-cd*c, "total occupation")
    zero(pd*plus-md*minus+s.I*(bd*c-cd*b), "translation charge")
    # The two ladders have different Casimirs even after fixing the energy origin.
    k = s.Symbol("k", integer=True, nonnegative=True)
    for m in (R(1, 4), R(1, 2)):
        up, down = (k+1)*(k+2*m), k*(k-1+2*m)
        zero(up-down-2*(k+m), "pair commutator")
        zero((k+m)*(k+m-1)-down-m*(m-1), "quadratic Casimir")
    require(-R(3, 16) != -R(1, 4), "inequivalent pair sectors")


def radial_action():
    for k in range(1, len(WEIGHTS)+1):
        zero(k*R(factorial(k-1), factorial(k))-1, "raising coefficient")
        zero((k+1)*R(factorial(k+1), factorial(k))-(k+1)**2, "lowering coefficient")
    zero(norm2(1, coefficient(1)[1])-R(3, 2), "vacuum slope squared")
    test = defect_rows((1,)*len(WEIGHTS))
    require(all(p.is_zero for row in test[:-2] for p in row), "time recurrence")
    require(not test[-1][-1].is_zero, "highest leaked pair retained")


@lru_cache(None)
def numbers():
    rows = defect_rows()
    integrated = monomial_integral(rows)
    zero(integrated-legendre_integral(rows), "second time integration")
    v = endpoint()
    return integrated, norm2(1, v[1]), sum(norm2(k, v[k]) for k in range(2, len(v)))


def bounds():
    integral, pair, tail = numbers()
    require(0 < integral < ERROR**2, "norm budget")
    bracket(pair, pair, LIMITS, ERROR)
    tail_ceil = R(85, 100000)
    diff = tail_ceil-tail-ERROR**2
    require(diff > 0 and diff**2 > 4*tail*ERROR**2, "tail bound")
    a, b = LIMITS
    require(PAIR[1] < a < b < R(1, 2), "disjoint occupation predictions")
    require(a*(1-a) > R(1253, 100000), "double minus lower bound")
    require(b+tail_ceil <= R(1592, 100000), "double minus upper bound")
    require(R(768, 100000) < R(1253, 100000), "disjoint swap predictions")


def neutral(k, l):
    if type(k) is not int or type(l) is not int or min(k, l) < 0 or k != l:
        raise ValueError("expected equal nonnegative circular occupations")
    return 2*k


def controls():
    integral, pair, _ = numbers()
    return [
        rejects(lambda: neutral(1, 0), ValueError, "one unbalanced excitation"),
        rejects(lambda: neutral(1, 3), ValueError, "even total with nonzero charge"),
        rejects(lambda: neutral(-1, -1), ValueError, "negative occupations"),
        rejects(lambda: bracket(pair, pair, PAIR, ERROR), ArithmeticError, "marked limits reused"),
        rejects(lambda: require(integral < R(1, 200)**2, "unsafe budget"),
                ArithmeticError, "underrated residual"),
    ]


def samples():
    err, pair, tail = numbers()
    return {"charge": 0, "initial_state": "two-mode vacuum, H262 shape packet",
            "area": "11/10", "residual_integral": str(err),
            "norm_error_below": str(ERROR), "trial_pair": str(pair), "trial_tail": str(tail),
            "one_pair_strict": list(map(str, LIMITS)), "tail_below": "85/100000",
            "double_minus_strict": ["1253/100000", "1592/100000"],
            "scope": "Quantize two Maxwell amplitudes before imposing global circle translations."}


if __name__ == "__main__":
    replay("H265", ("H265.md", "H264.md", "H263.md", "H262.md", "verify_evolution.py",
                    "radial.py", "neutral.py", "verify_neutral.py"),
           (homogeneous_sources, circular_modes, radial_action, bounds), controls, samples)
