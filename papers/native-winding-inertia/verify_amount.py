"""H271. Exact contraction constants and validated finite witnesses."""
from functools import lru_cache

import sympy as s
from certificate import replay, zero, require, rejects
from enclose import UNIT, Q, Box, advance, box

CASES = ((Q(1, 2), "1.023134202410640", "1.895147568430203"),
         (Q(3, 2), "1.038361749698261", "1.864071533510742"))


def field():
    p, A, E, r = s.symbols("p A E r")
    flow = s.Matrix([-E/2, p*E/r, p*A/r])
    def dr(f):
        return f.diff(r)+sum(f.diff(x)*v for x, v in zip((p, A, E), flow, strict=True))
    zero(dr(A**2-E**2), "invariant")
    zero(dr(A+p*p/r)+p*p/r**2, "energy envelope")
    zero(dr(r*A+p*p)-A, "integrated mass")
    zero(dr(A+E)-(A+E)*p/r, "channel transport")
    rates = flow.jacobian((p, A, E))
    for i in range(3):
        row = sum(rates[i, j] for j in range(3)).subs({p: Q(5, 4), A: 4, E: 4, r: 1})
        require(abs(row) <= 6, "absolute row bound, fixed signs")


def constants():
    dh = Q(1, 16)
    require(Q(12, 5)+Q(11, 10)**2 < 4, "initial envelope")
    require(1-2*dh == Q(7, 8) and Q(11, 10)+2*dh < Q(5, 4), "slope range")
    require(Q(5, 4)*4*dh == Q(5, 16), "increment")
    flow_factor = 1/(1-6*dh)
    J = (1+dh)*dh/2
    upper_p = 1+dh/4+J*(Q(3, 2)+Q(5, 16))/2
    require(upper_p < Q(11, 10), "first coordinate")
    require(3-Q(11, 10)**2-4*J > Q(8, 5), "second coordinate")
    cp = J*flow_factor/2
    ca = 2*Q(11, 10)*cp+J*flow_factor
    ce = dh+(1+dh)*6*dh*flow_factor
    require(cp <= ca < Q(1, 8) and ce == Q(7, 10), "contraction")
    require(1/(1-ce) == Q(10, 3), "residual factor")
    require((1+dh)*(Q(1, 2)+Q(5, 16)) < 1 < Q(3, 2), "opposite signs")


def weights():
    h, u = s.symbols("h u", positive=True)
    for i in range(6):
        f = u**i
        area = s.integrate(2*u/h*f, (u, 0, h/2))
        area += s.integrate((2-2*u/h)*f, (u, h/2, h))
        shape = -u**(i+2)/(2*(i+1)*(i+2))
        mid = shape.subs(u, h/2)-shape.subs(u, h)/2
        zero(16*mid/h**2-2*area/h, "midpoint")
        zero(s.integrate((h-u)*f, (u, 0, h))/h+
             s.integrate(u*f, (u, 0, h))/h-s.integrate(f, (u, 0, h)), "endpoint")


def log_near_one(x):
    z = (x-1)/(x+1)
    if not 0 <= z.lo <= z.hi <= UNIT//4:
        raise ValueError("positive near-one ratio required")
    series = box(0)
    term = z
    for k in range(32):
        series += 2*term/(2*k+1)
        term = term*z*z
    tail = 2*term/(65*(box(1)-z*z))
    return series+Box(0, tail.hi)


def max_abs(value):
    return Q(max(abs(value.lo), abs(value.hi)), UNIT)


@lru_cache(maxsize=2)
def witness(e, P, S):
    p, A = Q(P), Q(S)
    require(1 <= p <= Q(11, 10) and Q(8, 5) <= A <= Q(12, 5), "candidate box")
    q = Q(34, 33)
    require(1 < q*q <= Q(17, 16), "receiver area")
    h = 2*log_near_one(box(q))
    state = tuple(map(box, (p, 0, e, 0, A, 0)))
    displacements = []
    for left in (Q(1), q):
        step = left*(q-1)/6
        for i in range(6):
            state = advance(box(left+i*step), state, 0, box(step), 18)
        displacements.append(log_near_one((state[4]+state[2])/box(A+e)))
    mid, full = displacements
    # Difference of trial readings and targets yields the unclipped residual.
    rp = full/h-1-h/4
    proposed = box(p)-rp
    ra = 1+4*state[5]/h-3+proposed*proposed-box(p*p)
    residual = max(max_abs(rp), max_abs(ra))
    require(residual < Q(1, 10**12), "endpoint residual")
    # Fixed E0 contraction <=1/8. Enlarge the trial trajectory to contain
    # the unique exact endpoint match, then apply the positive tent average.
    radius = Q(8, 5)*Q(8, 7)*residual
    pad = box(radius).hi
    pB = state[0]+Box(-pad, pad)
    tide = box(1)-pB*pB
    M = 16*(mid-full/2)/(h*h)
    mpad = box(Q(17, 16)*radius).hi
    M = M+Box(-mpad, mpad)
    return tide, M, residual


def matched():
    (a, x, _), (b, y, _) = [witness(*case) for case in CASES]
    require(a.hi < 0 < b.lo, "tidal sign")
    require(0 < x.lo <= x.hi < y.lo, "same side, different amounts")
    require(a.lo > -12*UNIT//1000 and a.hi < -11*UNIT//1000, "negative reading")
    require(b.lo > 19*UNIT//1000 and b.hi < 20*UNIT//1000, "positive reading")


def controls():
    (a, x, _), (b, y, _) = [witness(*case) for case in CASES]
    return [
        rejects(lambda: log_near_one(box(2)), ValueError, "wide log series"),
        rejects(lambda: log_near_one(box(Q(1, 2))), ValueError, "wrong log sign"),
        rejects(lambda: require(x.hi >= y.lo, "overlap"), ArithmeticError, "same amount"),
        rejects(lambda: require(a.hi*b.lo >= 0, "sign"), ArithmeticError, "same tide"),
        rejects(lambda: witness(Q(1, 2), "1", "2"), ArithmeticError, "unmatched endpoints"),
    ]


def samples():
    result = {}
    for case in CASES:
        tide, M, residual = witness(*case)
        result[str(case[0])] = {"normalized_tide": tide.decimals(12),
                                "M": M.decimals(12), "trial_residual_upper": str(residual)}
    return result


if __name__ == "__main__":
    replay("H271", ("H267.md", "H270.md", "H271.md", "enclose.py", "verify_amount.py"),
           (field, constants, weights, matched), controls, samples)
