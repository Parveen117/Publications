"""EFE-2/4/5. Coordinate, spin and contracted computations on a smooth patch."""
from collections import Counter
from itertools import combinations, product
import sympy as s
from algebra import N, eta, comm, lift, project


def clean(x):
    return x.applyfunc(s.cancel) if isinstance(x, s.MatrixBase) else s.cancel(x)


def metric_check(x, g, e, check):
    """Compute the full tangent curvature, then return through EMK coefficients."""
    check("coframe", clean(e.T*eta*e-g) == s.zeros(4))
    inv, ei = g.inv(), e.inv()
    dg = [g.diff(t) for t in x]
    con = [clean(inv*s.Matrix(4, 4, lambda l, j:
           (dg[i][l, j]+dg[j][l, i]-dg[l][i, j])/2)) for i in N]
    B = [clean((e*con[i]-e.diff(x[i]))*ei) for i in N]
    for i in N:
        check("metric_compatibility", clean(B[i].T*eta+eta*B[i]) == s.zeros(4))
    om = list(map(lift, B))
    cur = {}
    ric = s.zeros(4)
    for i, j in combinations(N, 2):
        a = clean(con[j].diff(x[i])-con[i].diff(x[j])+comm(con[i], con[j]))
        f = clean(om[j].diff(x[i])-om[i].diff(x[j])+comm(om[i], om[j]))
        back = clean(ei*project(f)*e)
        check("spin_return", clean(back-a) == s.zeros(4))
        cur[i, j] = a
        ric[:, j] += back[i, :].T
        ric[:, i] -= back[j, :].T
    ric = clean(ric)
    scalar = clean(s.trace(inv*ric))
    G = clean(ric-g*scalar/2)
    mixed = clean(inv*G)
    for j in N:
        div = sum(mixed[i, j].diff(x[i])+comm(con[i], mixed)[i, j] for i in N)
        check("contracted_bianchi", clean(div) == 0)
    return G, scalar, cur


def run():
    counts = Counter()

    def check(name, valid):
        if not valid:
            raise ArithmeticError((name, counts[name]))
        counts[name] += 1

    t, z, u, v, x, y, r, k, Lambda, kappa = s.symbols("t z u v x y r k Lambda kappa")
    A, B = s.Function("A")(v), s.Function("B")(z)
    g = s.diag(-B**2, 1, A**2, 1)
    G, scalar, _ = metric_check([t, z, u, v], g, s.diag(B, 1, A, 1), check)
    kl, ks = -B.diff(z, 2)/B, -A.diff(v, 2)/A
    check("product", clean(G-g*s.diag(-ks, -ks, -kl, -kl)) == s.zeros(4))
    check("product", clean(scalar-2*(kl+ks)) == 0)
    check("product", clean((G+Lambda*g).subs({A.diff(v, 2): -Lambda*A,
                                            B.diff(z, 2): -Lambda*B})) == s.zeros(4))
    # Independent areal-gauge reduction, retaining arbitrary F(r).
    lapse = s.Function("F")(r)
    w = 1-x*x
    g = s.diag(-lapse, 1/lapse, r*r/w, r*r*w)
    e = s.diag(s.sqrt(lapse), 1/s.sqrt(lapse), r/s.sqrt(w), r*s.sqrt(w))
    G, _, _ = metric_check([t, r, x, y], g, e, check)
    radial = (r*lapse.diff(r)+lapse-1)/r**2
    angular = lapse.diff(r, 2)/2+lapse.diff(r)/r
    check("areal", clean(g.inv()*G-s.diag(radial, radial, angular, angular)) == s.zeros(4))
    mass = s.Symbol("mass")
    check("areal", clean(G.subs(lapse, 1-2*mass/r).doit()) == s.zeros(4))
    check("areal", clean((r*(1-lapse)/2).diff(r)+r*r*radial/2) == 0)
    # FLRW with arbitrary spatial curvature. Stereographic coordinates.
    a = s.Function("a")(t)
    f = 1+k*(x*x+y*y+z*z)/4
    e = s.diag(1, a/f, a/f, a/f)
    g = e*eta*e
    G, _, _ = metric_check([t, x, y, z], g, e, check)
    H = a.diff(t)/a
    rho = (3*(H**2+k/a**2)-Lambda)/kappa
    p = (Lambda-2*a.diff(t, 2)/a-H**2-k/a**2)/kappa
    check("friedmann", clean(G+Lambda*g-kappa*g*s.diag(-rho, p, p, p)) == s.zeros(4))
    check("continuity", clean(rho.diff(t)+3*H*(rho+p)) == 0)
    check("reverse", clean(g[1, 1].diff(t)/(2*g[1, 1])-H) == 0)
    check("reverse", clean((-g[1, 1].diff(x, 2)/g[1, 1]).subs({x: 0, y: 0, z: 0})-k) == 0)
    check("static_control", clean((p*kappa).subs({a.diff(t, 2): 0, a.diff(t): 0, a: 1,
                                                  Lambda: 3, k: 1})) == 2)
    # Exact Brinkmann waves, including an independently varied traceful term.
    P, X, D = [s.Function(j)(u) for j in ("P", "X", "D")]
    wave = P*(x*x-y*y)+2*X*x*y+D*(x*x+y*y)
    g = s.Matrix([[wave, -1, 0, 0], [-1, 0, 0, 0],
                  [0, 0, 1, 0], [0, 0, 0, 1]])
    # e^0=(du+dv-H du/2)/sqrt(2), e^1=(-du+dv-H du/2)/sqrt(2).
    e = s.eye(4)
    e[:2, :2] = s.Matrix([[1-wave/2, 1], [-1-wave/2, 1]])/s.sqrt(2)
    G, scalar, cur = metric_check([u, v, x, y], g, e, check)
    check("wave", G == s.diag(-2*D, 0, 0, 0) and scalar == 0)
    tidal = s.Matrix(2, 2, lambda i, j: -cur[0, j+2][i+2, 0])
    check("wave", tidal == -s.Matrix([[P+D, X], [X, D-P]]))
    check("reverse", (tidal[1, 1]-tidal[0, 0])/2 == P and -tidal[0, 1] == X)
    check("trace_control", G.subs(D, 1)[0, 0] == -2 and G.subs(D, 0) == s.zeros(4))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "product": "G^a_b=diag(-K_S,-K_S,-K_L,-K_L)",
            "FLRW": "arbitrary a(t), k, Lambda",
            "wave": "arbitrary P(u), X(u), D(u), G_uu=-2D, R=0"}

