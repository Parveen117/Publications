"""H269. Oriented and reflection-blind comparisons in the H268 preparation."""
from functools import lru_cache

import sympy as s
from certificate import replay, zero, require, rejects
from triangle import Q, Box, UNIT, box, cut_states, gram, excess, readings, sqrt_box
from sweep_triangle import factor


def candidates(t, N, R, S):
    """Necessary outer test. R and S are interval readings, not source fields."""
    if type(t) is not Q or type(N) is not int or t <= 0 or N < 0:
        raise ValueError("invalid comparison")
    b = 2*t+t*t
    f = factor(N, t)
    j = 1-3*(b+t)/4
    if b > 1 or N*b > 1 or f <= 0 or j <= 0 or R.lo < 0 or R.lo > UNIT:
        raise ValueError("outside short comparison")
    a = 1-(N*N+Q(1, 2))*b*b/6
    sinc = 1-N*N*b*b/6
    low, high = a*a*sinc*j, j+(b+t)**2
    eps = b**4/16
    beta = (2*eps+eps**2)*3*(b+t)/(2*b*b)
    squared = Box((R*R).lo, min(UNIT, ((R*R)/box(f*f)).hi))
    result = []
    for n in range(-N, N+1):
        if n == 0:
            possible = box(0)
        else:
            lo, hi = sorted((n*low, n*high))
            possible = squared*Box(box(lo-beta).lo, box(hi+beta).hi)
        if possible.hi >= S.lo and possible.lo <= S.hi:
            result.append(n)
    return result


def oscillator():
    x, nu, A = s.symbols("x nu A", real=True)
    y = s.Function("y")(x)
    phase = s.exp(s.I*nu*x)
    p = phase*y
    expr = p.diff(x, 2)-2*s.I*nu*p.diff(x)+A*p/(2*(1+x))
    zero(expr/phase-y.diff(x, 2)-(nu**2+A/(2*(1+x)))*y, "phase removal")
    z, M = s.symbols("z M")
    zero(s.integrate((x-z)*M*z, (z, 0, x))-M*x**3/6, "first lobe")


def moments():
    x, z, t, b = s.symbols("x z t b", positive=True)
    def mean(expr):
        return s.integrate(expr, (z, t, b), (x, 0, t))/(t*t*b*b*(b-t)/6)
    zero(mean(x*z*(z-x))-1, "normalization")
    zero(mean(x*z*(z-x)*(x+z))-3*(b+t)/4, "first moment")
    zero(mean(x*z)-3*(b+t)/(2*b*b), "projection error")
    for residual in (1-(1-x-z)*(1+x)*(1+z),
                     (1-x-z+(x+z)**2)*(1+x)*(1+z)-1):
        require(all(v >= 0 for v in s.Poly(residual, x, z).coeffs()), "reciprocal")


def handedness():
    a, b, c, d = s.symbols("a b c d")
    U = s.Matrix([[a, b], [c, d]])
    I = s.eye(2)
    H = [I, s.diag(1, -1), s.Matrix([[0, 1], [1, 0]])]
    action = s.Matrix(3, 3, lambda i, j: s.trace(H[i]*U.T*H[j]*U)/2)
    zero(action.det()-U.det()**3, "orientation under congruence")
    J = s.diag(1, -1)
    zero(J*(a*H[1]+b*H[2])*J-(a*H[1]-b*H[2]), "conjugation")
    zero(action.subs({a: 1, b: 0, c: 0, d: -1})-s.diag(1, 1, -1), "reflection")


@lru_cache(maxsize=20)
def measure(n, e=Q(4, 5), t=Q(1, 64)):
    B, C = cut_states(n, e, t, 12, 18)
    P, V = gram(B), gram(C)
    I = tuple(map(box, (1, 0, 1)))
    unsigned = (excess(I, P), excess(P, V), excess(I, V), -B[5], B[5]-C[5])
    det = ((P[0]-P[2])*V[1]-(V[0]-V[2])*P[1])/2
    b = 2*t+t*t
    S = 24*det/box(t*t*b*b*(b-t))
    R, _ = readings(B, C, t)
    return R, S, det, unsigned


def paired():
    t = Q(1, 64)
    R, S, area, blind = measure(3)
    other_R, other_S, other_area, other_blind = measure(-3)
    for a, b in zip((*blind, R, S, area), (*other_blind, other_R, -other_S, -other_area),
                    strict=True):
        require((a-b).lo <= 0 <= (a-b).hi, "reflected readings")
    require(box(Q(185093, 100000)).hi < S.lo <= S.hi < box(Q(185095, 100000)).lo,
            "normalized size")
    require(box(Q(295, 10**12)).hi < area.lo <= area.hi < box(Q(297, 10**12)).lo,
            "raw size")
    require(candidates(t, 5, R, S) == [3], "positive orientation")
    require(candidates(t, 5, other_R, other_S) == [-3], "negative orientation")
    x = blind[0]
    require((3*area/(2*sqrt_box(x*(2+x)))).lo > 0, "fourth reference")


def integer_range():
    t = Q(1, 64)
    for n in range(-5, 6):
        R, S, *_ = measure(n)
        require(candidates(t, 5, R, S) == [n], f"integer {n}")
    R, S, *_ = measure(2, 0)
    require(candidates(t, 5, R, S) == list(range(-5, 6)), "stationary ambiguity")


def controls():
    t = Q(1, 64)
    R, S, *_ = measure(3)
    uncertain = Box(-S.hi, S.hi)
    return [
        rejects(lambda: candidates(Q(1, 2), 5, R, S), ValueError, "wide step"),
        rejects(lambda: candidates(t, -1, R, S), ValueError, "negative bound"),
        rejects(lambda: candidates(t, 5, -R, S), ValueError, "negative norm"),
        rejects(lambda: require(3 in candidates(t, 5, R, -S), "flip"),
                ArithmeticError, "wrong orientation"),
        rejects(lambda: require(len(candidates(t, 5, R, uncertain)) == 1, "noise"),
                ArithmeticError, "unresolved side treated as unique"),
        rejects(lambda: require(candidates(t, 2, R, S), "calibration"),
                ArithmeticError, "true integer omitted"),
    ]


def samples():
    rows = {}
    for n in range(-5, 6):
        R, S, area, _ = measure(n)
        rows[str(n)] = {"turn": R.decimals(14), "signed": S.decimals(14),
                        "determinant": area.decimals(22),
                        "survivors": candidates(Q(1, 64), 5, R, S)}
    return rows


if __name__ == "__main__":
    replay("H269", ("H267.md", "H268.md", "H269.md", "enclose.py", "triangle.py",
                    "sweep_triangle.py", "verify_side.py"),
           (oscillator, moments, handedness, paired, integer_range), controls, samples)
