"""EFE-16. Local seam, acceleration, tidal and inverse tests in areal coordinates."""
from collections import Counter
from functools import lru_cache
from itertools import product
import sympy as sy


def check_metric(check, zero):
    # t,z,x,y. A=e^(lambda/2)/sqrt(t), E=e^s, H=e^r, det Q=1.
    t, A, E, H = sy.symbols("t A E H", positive=True)
    c, b = (H+1/H)/2, (H-1/H)/2
    Q = sy.Matrix([[E*c, b], [b, c/E]])
    g = sy.diag(-A, A, t*Q)
    gi = sy.diag(-1/A, 1/A, sy.Matrix([[c/E, -b], [-b, E*c]])/t)
    check("Gram", (g*gi-sy.eye(4)).applyfunc(sy.cancel) == sy.zeros(4))
    J = sy.Matrix([[0, 1], [1, 0]])
    check("Gram", J*Q*J == Q.subs(E, 1/E))
    V = [Q.inv()*Q.diff(v)*v for v in (H, E)]
    for i, j in product(range(2), repeat=2):
        zero("target", sy.trace(V[i]*V[j])/2-sy.diag(1, c**2)[i, j])

    a, d, p, q, k, m = sy.symbols("r_t r_z s_t s_z l_t l_z")
    rr, rz, zz, ss, sz, ww, ll, lz, mm = sy.symbols(
        "r_tt r_tz r_zz s_tt s_tz s_zz l_tt l_tz l_zz")
    # Derive the coordinate connection before using a single field equation.
    shifts = [
        {t: 1, A: A*(k-1/t)/2, E: E*p, H: H*a, a: rr, d: rz,
         p: ss, q: sz, k: ll, m: lz},
        {t: 0, A: A*m/2, E: E*q, H: H*d, a: rz, d: zz,
         p: sz, q: ww, k: lz, m: mm},
        {}, {},
    ]

    @lru_cache(None)
    def deriv(i, expr):
        if expr == 0:
            return sy.S.Zero
        return sum((expr.diff(v)*w for v, w in shifts[i].items()
                    if v in expr.free_symbols), sy.S.Zero)

    I = range(4)

    @lru_cache(None)
    def gamma(i, j, l):
        return sy.cancel(sum(gi[i, u]*(deriv(j, g[l, u])+deriv(l, g[j, u])
                                        -deriv(u, g[j, l])) for u in I)/2)

    def ric(i, j):
        return sy.cancel(sum(
            deriv(v, gamma(v, i, j))-deriv(j, gamma(v, i, v))
            +sum(gamma(v, v, w)*gamma(w, i, j)-gamma(v, j, w)*gamma(w, i, v)
                 for w in I) for v in I))

    Ft, Fz, cross = a*a+c*c*p*p, d*d+c*c*q*q, a*d+c*c*p*q
    lt = t*(Ft+Fz)
    ln = 2*t*cross
    fields = {rr: zz-a/t+b*c*(p*p-q*q), ss: ww-p/t-2*b*(a*p-d*q)/c}
    zero("quadrature", (deriv(1, lt)-deriv(0, ln)).xreplace(fields))
    zero("quadrature", (deriv(0, lt)-deriv(1, ln)).xreplace(fields)+Ft-Fz)
    subs = {k: lt, m: ln, ll: mm-Ft+Fz, **fields}
    for i, j in product(I, repeat=2):
        zero("vacuum", ric(i, j).xreplace(subs))
    # Necessity of the two base combinations.
    zero("constraints", ric(0, 0)+ric(1, 1)-(k-lt)/(2*t))
    zero("constraints", ric(0, 1)-(m-ln)/(4*t))
    v = sy.symbols("v")
    U = [1, v, 0, 0]
    connection = [sum(gamma(i, j, l)*U[j]*U[l] for j, l in product(I, repeat=2))
                  for i in I]
    zero("acceleration", connection[1]-v*connection[0]-(1-v*v)*(m+v*(k-1/t))/4)
    for i in (2, 3):
        zero("acceleration", connection[i])

    # The transverse curvature contracted with the velocity (before division
    # by N^2), directly from R^x_{jxl}, on the polarized regular seam.
    vel = v
    seam = {H: 1, E: 1, a: 0, d: 0, rr: 0, rz: 0, zz: 0, p: -vel*q,
            k: t*(1+vel**2)*q**2, m: -2*t*vel*q**2,
            ss: -2*vel*sz-vel**2*ww-vel*(1-vel**2)*(
                1/t+t*(1-vel**2)*q**2)*q/4}
    for i in (2, 3):
        tidal = 0
        for j, l in product(range(2), repeat=2):
            mixed = -deriv(l, gamma(i, i, j))+sum(
                gamma(i, i, w)*gamma(w, l, j)-gamma(i, l, w)*gamma(w, i, j)
                for w in I)
            tidal += U[j]*U[l]*mixed
        zero("Riemann", sy.cancel(tidal).xreplace(seam)
             -(1-vel**2)*(1+t*t*(1-vel**2)*q**2)/(8*t**2))


def run():
    counts = Counter()

    def check(label, ok):
        if not ok:
            raise ArithmeticError((label, counts[label]))
        counts[label] += 1

    def zero(label, expr):
        check(label, sy.cancel(expr) == 0)

    check_metric(check, zero)
    # Dot below is d/dt along the seam, proper time has lapse N.
    t, N, C = sy.symbols("t N C", positive=True)
    v, acc, R, u, q = sy.symbols("v vdot rdot rz sz", real=True)
    d = 1-v*v
    rt, st = R-v*u, -v*q
    lt = t*(rt**2+u**2+C**2*(st**2+q**2))
    lz = 2*t*(rt*u+C**2*st*q)
    L = lt+v*lz
    zero("balance", L-t*(R**2+d*(u*u+C**2*q**2)))
    logN = (L-1/t)/4-v*acc/d
    force = (acc/d+(lz+v*(lt-1/t))/4)/N
    Wterm = (acc-v/(2*t)-v*logN)/N
    center = Wterm+t*v*R**2/(2*N)
    zero("paired", force-center-t*R*d*u/(2*N))

    # Compare the covariant expression with the proper derivative of the
    # recorded velocity, independently differentiating the lapse.
    T = sy.symbols("T", positive=True)
    V, H, Z = [sy.Function(k)(T) for k in ("V", "H", "Z")]
    lapse = sy.exp(H/4)*sy.sqrt(1-V**2)/T**sy.Rational(1, 4)
    zero("paired", ((lapse.diff(T)/lapse).subs(
        {V.diff(T): acc, H.diff(T): L, V: v, T: t}, simultaneous=True))-logN)
    W = V/(sy.sqrt(T)*Z)
    zero("paired", (sy.sqrt(T)*W.diff(T)).subs(
        {Z.diff(T): N*logN, V.diff(T): acc, Z: N, V: v, T: t},
        simultaneous=True)-Wterm)
    polar = {R: 0, u: 0, C: 1}
    g = v*d*(1/t+t*d*q**2)/4
    zero("polar", force.xreplace(polar)-(acc-g)/(N*d))
    zero("polar", force.xreplace(polar).subs(acc, g))
    zero("polar", g/(v*d)-1/(4*t)-t*d*q**2/4)
    inv = (4*acc/(v*d)-1/t)/(t*d)
    zero("inverse", inv.subs(acc, g)-q**2)
    zero("inverse", logN.xreplace(polar).subs(acc, g)-g/v+1/(2*t))
    zero("inverse", (4*(acc/v-1/(2*t))-2*(-2*v*acc/d)+1/t)-t*d*inv)
    # Jacobi length sqrt(t), acceleration in proper time.
    tide = (1/(4*t**2)+logN.xreplace(polar)/(2*t))/N**2
    E = d*(1+t**2*d*q**2)/(8*t**2*N**2)
    zero("tidal", tide.subs(acc, g)-E)
    zero("tidal", E.subs(q**2, inv)-acc/(2*t*v*N**2))
    zero("tidal", E.subs(v, 0)-(1+t**2*q**2)/(8*t**2*N**2))

    Q = sy.Rational
    snapshot = {v: Q(1, 2), t: 1, N: 1}
    moving = {**snapshot, acc: Q(1, 2)}
    q2 = inv.subs(moving)
    zero("moving", q2-Q(52, 9))
    zero("moving", E.subs(q**2, q2).subs(moving)-Q(1, 2))
    zero("moving", Wterm.subs(polar).subs(q**2, q2).subs(moving))
    # An exact non-geodesic solution s=z-log(t)/2, lambda=t^2/2+log(t)/4-z+const.
    z = sy.symbols("z")
    s = z-sy.log(t)/2
    lam = t**2/2+sy.log(t)/4-z
    zero("drifting", s.diff(t, 2)+s.diff(t)/t-s.diff(z, 2))
    zero("drifting", lam.diff(t)-t*(s.diff(t)**2+s.diff(z)**2))
    zero("drifting", lam.diff(z)-2*t*s.diff(t)*s.diff(z))
    off = force.subs(polar).subs({**snapshot, acc: -Q(1, 2), q: 1})
    zero("drifting", off+Q(85, 96))
    # Monotone endpoint test with absolute speed errors 1/32.
    def boost2(a):
        return a*a/(1-a*a)
    upper = (boost2(Q(5, 32))/boost2(Q(15, 32)))**2/4
    check("endpoint", upper < 1)
    zero("endpoint", sy.diff(sy.log(boost2(v)), v)-2/(v*d))
    # The coefficient multiplying the highest normal derivative in
    # coordinates (t, z-Z(t)) is v^2-1, for both equations.
    ftt, ftz, fzz, fz = sy.symbols("fTT fTZ fZZ fZ")
    principal = ftt-2*v*ftz+v*v*fzz-acc*fz-fzz
    zero("Cauchy", principal.diff(fzz)+d)

    # Same analytic seam data for all pairs on the half-circle.
    records = []
    for p0, q0 in [(0, 1), (Q(3, 5), Q(4, 5)), (-Q(3, 5), Q(4, 5))]:
        data = {R: 1/t, v: 0, acc: 0, u: p0, q: q0/C}
        zero("ambiguity", L.subs(data)-1/t-t)
        zero("ambiguity", lz.subs(data)-2*p0)
        zero("ambiguity", Wterm.subs(data))
        zero("ambiguity", force.subs(data)-p0/(2*N))
        zero("ambiguity", (u*u+C*C*q*q).subs(data)-1)
        records.append(str(force.subs(data).subs(N, 1)))
    # Squared radius approaches equality at a failed regularity condition.
    B2 = (L/t-R**2)/d
    radius2 = (t*R*d/(2*N))**2*B2
    zero("sharp_interval", radius2-(force-center)**2-(t*R*d*C*q/(2*N))**2)
    zero("sharp_interval", (2*N*(force-center)/(t*R*d))-u)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "moving_squared_slope": str(q2), "moving_tidal_rates": ["-1/2", "-1/2", "1"],
            "drifting_normal_acceleration": str(off), "endpoint_ratio_upper": str(upper),
            "same_tangent_data_normal_accelerations": records}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
