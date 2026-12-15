"""H259. Exact identities and independent interval checks of the three-area test."""
from fractions import Fraction as Q
import sympy as s

from certificate import replay, require, zero, rejects
from enclose import Box, ORDER, STEPS, UNIT, advance, box, log_25_24, trajectory

r = s.Symbol("r", positive=True)
u, v, f, g, n = s.symbols("u v f g n", real=True)
A, B = f*f+g*g, u*u+v*v
c, d = f*f-g*g, 2*f*g
flow = (-c/2, -d/2, -n*g+(u*f+v*g)/(2*r), n*f+(v*f-u*g)/(2*r))


def dr(expr):
    return s.diff(expr, r) + sum(s.diff(expr, z)*dz for z, dz in
                                 zip((u, v, f, g), flow, strict=True))


def strength_and_phase():
    F, D, Fp, l = s.symbols("F D Fp l", positive=True)
    lt = (Fp - D*(l+1/l)/2)/F
    lr = D*(1/l-l)/(2*F)
    zero(F*(lr-lt) - (D/l-Fp), "positive channel")
    zero(F*(-lr-lt) - (D*l-Fp), "negative channel")
    t, z = s.symbols("theta_r theta_tau")
    zero(((t-z)+(t+z))/2 - t, "opposite phase subtraction")
    require(s.solve(F*(1/l-l), l) == [1], "single-valued M and positive ratio")


def field_and_tidal_identities():
    re, im = u*c+v*d, v*c-u*d
    zero(r*dr(A)-re, "intensity derivative")
    zero(dr(B)+re, "shear exchange")
    zero(dr(im-2*n*B), "oriented constant")
    zero(dr(A+B/r)+B/r**2, "budget")
    L = (A+(B-1)/r)/4
    zero(dr(L)-(1-B)/(4*r*r), "tidal equation")
    zero(1-4*r*r*dr(L)-B, "inverse B")
    zero(4*(L+r*dr(L))-A, "inverse A")
    zero(dr(dr(B))-(A*A/2-A*B/r-2*n*im), "inverse ODE before phase substitution")
    zero(A*A*B-dr(B)**2-im**2, "local magnitude")
    w = s.Function("L")(r)
    zero(r*s.diff(4*(w+r*w.diff(r)), r)+s.diff(1-4*r*r*w.diff(r), r),
         "compatibility for arbitrary traces")
    chi, b = s.Function("chi")(r), s.Function("B")(r)
    zero(s.diff(chi*b.diff(r)-chi.diff(r)*b, r)
         - (chi*b.diff(r, 2)-chi.diff(r, 2)*b), "weak inversion boundary term")


def zero_winding_and_threshold():
    zero(dr(r*A+(1+u)**2).subs({g: 0, v: 0, n: 0}), "real first integral")
    h = s.symbols("h")
    # h=tanh(log(1+sqrt(2))-log(r)/sqrt(2))
    zero(s.sqrt(2)*(-(1-h*h)/(s.sqrt(2)*r)) + (2-2*h*h)/(2*r),
         "zero winding closed form")
    require(2 < Q(9, 4) and 7+5*s.sqrt(2) < 16, "zero crossing before area four")
    integral = s.integrate((r-4)/r**2, (r, 4, 5)) + s.integrate((6-r)/r**2, (r, 5, 6))
    zero(s.logcombine(integral-s.log(s.Rational(25, 24)), force=True), "triangle weight")
    require(sum(map(abs, (1, -2, 1))) == 4, "reading error amplification")


def interval_arithmetic():
    for left, right in [(-5, -2), (-1, 3), (2, 8)]:
        a, b = Q(left, 7), Q(right, 7)
        z = Box(box(a).lo, box(b).hi)
        w = Box(box(Q(2, 9)).lo, box(Q(5, 6)).hi)
        for x in (a, b):
            for y in (Q(2, 9), Q(5, 6)):
                for enc, exact in ((z*w, x*y), (z/w, x/y), (z+w, x+y), (z-w, x-y)):
                    lo, hi = enc.endpoints()
                    require(lo <= exact <= hi, "outward rounding")
                    l, h = map(Q, enc.decimals())
                    require(l <= lo <= hi <= h, "printed outward rounding")


def validate(nu, score):
    threshold = 3*log_25_24()/16
    require(score.hi < 0 if nu == 0 else score.lo >= threshold.hi, "classical score")


def controls():
    invalid = (0, 0, 1, 0, 1, 0)
    return [
        rejects(lambda: validate(0, box(Q(1, 100))), ArithmeticError, "wrong zero-turn sign"),
        rejects(lambda: validate(1, box(Q(1, 1000))), ArithmeticError, "positive but below bound"),
        rejects(lambda: trajectory(Q(1, 2), 1, 6), ValueError, "nonperiodic half turn"),
        rejects(lambda: advance(box(1), list(map(box, invalid)), 1, box(1), 5),
                ArithmeticError, "step without a verified tube"),
        rejects(lambda: box(1)/Box(-UNIT, UNIT), ValueError, "division across zero"),
    ]


def samples():
    out = {}
    for nu in (0, 1, -1, 2):
        t = trajectory(nu, 1, 6)
        y4, y5, y6 = [t[(area-1)*STEPS][-1] for area in (4, 5, 6)]
        score = y4 - 2*y5 + y6
        validate(nu, score)
        require(score.hi-score.lo < UNIT//10**15, "enclosure too wide")
        out[str(nu)] = {"log_ratios_at_4_5_6": [z.decimals() for z in (y4, y5, y6)],
                        "score": score.decimals()}
    require(out["1"] == out["-1"], "conjugation symmetry")
    return {"step": f"1/{STEPS}", "order": ORDER, "by_winding": out,
            "nonzero_lower_bound": (3*log_25_24()/16).decimals()}


if __name__ == "__main__":
    replay("H259", ("winding.tex", "verify_inverse.py", "enclose.py"),
           (strength_and_phase, field_and_tidal_identities,
            zero_winding_and_threshold, interval_arithmetic), controls, samples)
