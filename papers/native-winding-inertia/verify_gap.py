"""H268. Verify the finite comparison using rounded observations and exact controls."""
import json
from functools import lru_cache

import sympy as s
from certificate import HERE, replay, require, zero, rejects
from gap_readout import estimate
from triangle import Q, box, cut_states, gram, excess, readings, log_factor
from sweep_triangle import test_case


def direction():
    x, y, p, q = s.symbols("x y p q", real=True)
    Y = s.Matrix([x, y])
    V = s.Matrix([p, q])
    flow = s.Matrix([[p, q], [q, -p]])*Y/2
    norm = Y.dot(Y)
    n = s.Matrix([x*x-y*y, 2*x*y])/norm
    zero(n.dot(n)-1, "unit direction")
    zero(2*Y.dot(flow)/norm-n.dot(V), "log projection")
    zero(n.jacobian(Y)*flow-V+n.dot(V)*n, "direction derivative")
    zero(V.dot(V)-n.dot(V)**2-(n[0]*q-n[1]*p)**2, "convexity")


def bounds():
    t, r, N, e, b, c = s.symbols("t r N e b c", positive=True)
    zero((1+t)**2-2*(1+t)+1-t*t, "geometric spacing")
    zero(s.integrate(e*(r-1)/2, (r, 1, 1+b))-e*b*b/4, "rotation error")
    lower_dot = e*(1-2*N*N*c*c-b*b/2)
    zero(lower_dot-e*b*b/2-e*(1-2*N*N*c*c-b*b), "turn factor")
    # Equality with no winding, real E=A and coherent data.
    p, A, E = s.symbols("p A E", real=True)
    flow = s.Matrix([-r*E/2, p*E, p*A])
    normal = s.Matrix([0, -1, 1])
    zero(normal.dot(flow).subs(E, A), "real channel preserved")
    zero((2*flow[0]+r*A).subs(E, A), "signed geodesic acceleration")


def factor_series():
    y = s.Symbol("y")
    coef = s.Integer(1)
    for k in range(17):
        zero(s.integrate(((y*y-1)/2)**k, (y, 0, 1))-coef, "log coefficient")
        coef = -coef*(k+1)/(2*k+3)
    require(log_factor(box(0)) == box(1), "continuous at one")


def supplied():
    return json.loads((HERE/"example_triangle.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=32)
def generate(n, e, k):
    t = Q(1, k)
    B, C = cut_states(n, e, t, 12, 18)
    I = tuple(map(box, (1, 0, 1)))
    P, S = gram(B), gram(C)
    data = dict(t=str(t), winding_bound=abs(n), ab=excess(I, P).decimals(60),
                bc=excess(P, S).decimals(60), ac=excess(I, S).decimals(60),
                log_mB_over_mA=(-B[5]).decimals(60),
                log_mC_over_mB=(B[5]-C[5]).decimals(60))
    R, F, gap = estimate(data)
    target = box(1-e*e)
    require(gap.lo <= target.lo and gap.hi >= target.hi, "known gap outside")
    raw_R, raw_F = readings(B, C, t)
    require(R.lo <= raw_R.hi and R.hi >= raw_R.lo and
            F.lo <= raw_F.hi and F.hi >= raw_F.lo, "readout disagreement")
    return data, R, F, gap


TABLE = ((4, 76591, 76593, 0, 39285), (8, 79181, 79182, 20828, 36749),
         (16, 79799, 79800, 32952, 36178), (32, 79950, 79951, 35291, 36043),
         (64, 79987, 79988, 35827, 36011), (128, 79996, 79997, 35957, 36003))


def synthetic():
    previous = None
    for k, a, b, c, d in TABLE:
        _, R, _, gap = generate(1, Q(4, 5), k)
        for z, low, high in ((R, a, b), (gap, c, d)):
            require(box(Q(low, 100000)).lo <= z.lo and z.hi <= box(Q(high, 100000)).hi,
                    "published interval")
        if previous is not None:
            require(gap.inside(previous), "nested example")
        previous = gap
    coherent = generate(1, 1, 32)[3]
    require(coherent.hi < box(Q(68, 100000)).lo, "coherent upper bound")
    require(coherent.hi < generate(1, Q(4, 5), 32)[3].lo, "distinguish preparations")


def rounded():
    data = supplied()
    original = generate(1, Q(4, 5), 32)[0]
    for key in ("ab", "bc", "ac", "log_mB_over_mA", "log_mC_over_mB"):
        a, b = map(Q, data[key])
        x, y = map(Q, original[key])
        require(a <= x <= y <= b, "outward rounding")
    gap = estimate(data)[2]
    require(gap.lo > box(Q(35, 100)).hi and gap.hi < box(Q(37, 100)).lo,
            "rounded discrimination")


def endpoints():
    for n, e, k in ((0, 1, 4), (24, 0, 96), (3, Q(3, 5), 48)):
        test_case(n, e, Q(1, k))


def controls():
    def bad(name, **changes):
        return rejects(lambda: estimate({**supplied(), **changes}), ValueError, name)
    return [
        bad("missing spacing", t="0"),
        bad("nonpositive turn factor", winding_bound=1000),
        bad("reversed trace", ab=["1/3", "1/4"]),
        bad("impossible triangle", ac=["1/4", "1/4"]),
        bad("negative response", log_mB_over_mA=["-1", "-1"]),
        bad("zero response with nonzero turn", log_mB_over_mA=["0", "0"],
            log_mC_over_mB=["0", "0"]),
        bad("unknown input", hidden_gap="9/25"),
        bad("out of series range", bc=["1", "1"]),
    ]


def samples():
    def row(values):
        return {name: value.decimals(14) for name, value in
                zip(("R", "P", "gap_squared"), values, strict=True)}
    result = {f"1/{k}": row(generate(1, Q(4, 5), k)[1:]) for k, *_ in TABLE}
    result["rounded_example"] = row(estimate(supplied()))
    result["coherent_1/32"] = row(generate(1, 1, 32)[1:])
    return result


if __name__ == "__main__":
    replay("H268", ("H267.md", "H268.md", "enclose.py", "triangle.py",
                    "sweep_triangle.py", "gap_readout.py", "example_triangle.json",
                    "verify_gap.py"), (direction, bounds, factor_series, synthetic,
                                       rounded, endpoints), controls, samples)
