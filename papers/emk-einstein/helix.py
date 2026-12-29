"""EFE-2,6,7. Algebraic comparisons, scalar winding and fourth-order tests."""
from collections import Counter
import sympy as s
from algebra import K, R


def run():
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    def eq(group, a, b):
        check(group, s.cancel(a-b) == 0)

    # Response plane and its lossy cut.
    Z = s.diag(R, R)
    I = s.eye(4)
    Y = s.Matrix([[1, 0], [0, 1], [0, 1], [0, 0]])

    def response(y):
        g, h = y.T*y, -y.T*Z*y
        return h[0, 1], s.cancel(h.det()/g.det())

    check("iota", Z*Z == -I and Z.T == -Z)
    chi = s.Rational(1, 2)
    check("plane", response(Y) == (1, chi) and response(Y*K) == (-1, chi))
    J = s.diag(1, 1, 0, 0)
    check("lost_record", Z*J == J*Z and response(J*Y) == (1, 1))
    U = s.Matrix(2, 2, s.symbols("u:4"))
    eq("plane", response(Y*U)[1], chi)
    # R12 fixed point with a freely specified odd displacement h.
    v, r, c, h = s.symbols("v r c h")
    N = I[:, 2]*I[0, :]
    Q = s.diag(1, 1, 1, 0)
    S = s.diag(1, 1, -1, 1)
    plus, minus = I+c*h*N, I-c*h*N
    check("bilateral", N*N == s.zeros(4) and S*plus*S == minus and plus*minus == I)
    check("bilateral", (plus+minus)**2-(plus-minus)**2 == 4*I)
    b0 = r*c*c/(1-r)
    metric = Q+s.diag(b0*h*h, 0, 0, 0)
    avg = (plus.T*metric*plus+minus.T*metric*minus)/2
    check("R12", (metric-(1-r)*Q-r*avg).applyfunc(s.cancel) == s.zeros(4))
    check("R12", (plus+minus)/2 == I and metric != Q)
    # Independent marker and feedback. A flat tangent quotient can hide L.
    P = I[:3, :]
    hidden, feedback = I[:, 3]*I[0, :], I[:, 1]*I[3, :]
    check("descent", P*hidden == s.zeros(3, 4) and hidden != s.zeros(4))
    check("descent", P*feedback*hidden*P.T == s.eye(3)[:, 1]*s.eye(3)[0, :])
    check("descent", P*feedback*I[:, 3] != s.zeros(3, 1))
    # EMK-G3 and the bilateral extension, with the unwrapped sheet retained.
    def deck(n):
        return (3*n % 6, 2*s.Rational(n, 5), 2*n)
    for m in range(-3, 4):
        for n in range(-3, 4):
            a, d = deck(m), deck(n)
            check("deck", ((a[0]+d[0]) % 6, a[1]+d[1], a[2]+d[2]) == deck(m+n))
    check("blind_phase", deck(2)[0] == deck(-2)[0] == 0 and deck(2)[2] == -deck(-2)[2] == 4)
    # Product geometry, full scalar stress (including metric variation).
    A = s.Function("A")(v)
    B, p, f, kap, lam, C, kl, b, alpha = s.symbols("B p f kappa Lambda C K_L b alpha")
    g = s.diag(-B**2, 1, A**2, 1)
    inv = g.inv()
    grads = [s.Matrix([0, 0, sign*p, p/A]) for sign in (1, -1)]
    T = s.zeros(4)
    for grad in grads:
        eq("harmonic", (A*grad[3]).diff(v), 0)
        T += f**2*(grad*grad.T-g*(grad.dot(inv*grad))/2)
    rho = 2*f**2*p**2/A**2
    check("stress", (inv*T-s.diag(-rho, -rho, 0, 0)).applyfunc(s.cancel) == s.zeros(4))
    check("stress", (T.subs(p, -p)-T).applyfunc(s.cancel) == s.zeros(4))
    # Vary inverse metric first, holding both field gradients fixed.
    # Compute the volume ratio via det(I+s*g*variation)^(-1/2).
    step = s.Symbol("step")
    for i in range(4):
        for j in range(i, 4):
            change = I[:, i]*I[j, :]+I[:, j]*I[i, :]
            ratio = (I+step*g*change).det()**(-s.Rational(1, 2))
            kinetic0 = sum(q.dot((inv+step*change)*q) for q in grads)
            variation = (-ratio*f**2*kinetic0/2).diff(step).subs(step, 0)
            eq("action_variation", -2*variation, s.trace(T*change))
    # General constant slopes in (u, w). Gram isotropy is necessary.
    a1, a2, d1, d2 = s.symbols("a1 a2 d1 d2")
    M = s.Matrix([[a1, d1], [a2, d2]])
    for sign in (1, -1):
        MM = M.subs({d1: -sign*a2, d2: sign*a1})
        check("isotropic", MM.T*MM == (a1*a1+a2*a2)*s.eye(2))
    check("anisotropic_control", M.subs({a1: 1, a2: -1, d1: 0, d2: 0}).T *
          M.subs({a1: 1, a2: -1, d1: 0, d2: 0}) == s.diag(2, 0))
    ks = -A.diff(v, 2)/A
    residual = s.diag(-ks, -ks, -kl, -kl)+lam*I-kap*inv*T
    equation = -lam*A-2*kap*f*f*p*p/A
    check("full_return", residual.subs({kl: lam, A.diff(v, 2): equation})
          .applyfunc(s.cancel) == s.zeros(4))
    eq("reverse", s.solve(residual[0, 0], A.diff(v, 2))[0], equation)
    eq("reverse", s.solve(residual[2, 2], kl)[0], lam)
    energy = A.diff(v)**2+lam*(A**2-1)+2*C*s.log(A)
    eq("first_integral", energy.diff(v).subs(A.diff(v, 2), -lam*A-C/A), 0)
    # Evaluate at the symmetric seam. Compute from the ODE, not an assumed jet.
    jet = {A.diff(v, 2): b, A.diff(v): 0, A: 1, lam: -b-C}
    fourth = (-lam*A-C/A).diff(v, 2).subs(jet, simultaneous=True)
    eq("fourth_jet", fourth, b*(b+2*C))
    eq("inverse", (fourth/b-b)/2, C)
    eq("inverse", (lam+C/A**2).diff(v, 2).subs(jet, simultaneous=True), -2*b*C)
    quad = s.sqrt(1+b*v**2)
    eq("R12_control", -quad.diff(v, 2)/quad, -b/(1+b*v**2)**2)
    eq("R12_control", quad.diff(v, 4).subs(v, 0), -3*b**2)
    eq("R12_control", (-quad.diff(v, 2)/quad).diff(v, 2).subs(v, 0), 4*b**2)
    eq("difference", fourth-quad.diff(v, 4).subs(v, 0), 2*b*(2*b+C))
    # Unrestricted local response reparametrization h(v)=v+d v^3 to cubic order.
    d = s.Symbol("d")
    w4 = (1+b*(v+d*v**3)**2).diff(v, 4).subs(v, 0)
    eq("response_cubic", s.solve(w4-2*fourth-6*b*b, d)[0], (2*b+C)/12)
    eq("constant_curvature", s.cosh(c*v).diff(v, 2), c*c*s.cosh(c*v))
    # A fourth-order invariant of the metric f(R) alternative on the GR profile.
    scalar = 4*lam+2*C/A**2
    lap = (A*scalar.diff(v)).diff(v)/A
    eq("alternative_trace", (6*alpha*lap).subs(jet, simultaneous=True), -24*alpha*b*C)
    difference = -2*alpha*(scalar.diff(v, 2)-A.diff(v)*scalar.diff(v)/A)
    eq("alternative_tensor", difference.subs(jet, simultaneous=True), 8*alpha*b*C)
    # Falsifiable rational example in common reference units.
    bf, cf = chi/4, s.Rational(1, 4)
    eff = -bf-cf
    p0 = s.Rational(1, 2)
    eq("fixture", 2*s.Rational(1, 2)*p0**2, cf)
    gr4, obs4 = fourth.subs({b: bf, C: cf}), -3*bf**2
    check("fixture", (eff, gr4, obs4, gr4-obs4) ==
          (-s.Rational(3, 8), s.Rational(5, 64), -s.Rational(3, 64), s.Rational(1, 8)))
    check("fixture", (4*bf**2, -2*bf*cf) == (s.Rational(1, 16), -s.Rational(1, 16)))
    check("fixture", b0.subs({r: s.Rational(1, 3), c: p0}) == bf)
    # A finite-distance lower bound from the positive series for cosh^2.
    X = s.symbols("X")
    eq("gap", s.series(s.cosh(X)**2, X, 0, 6).removeO(), 1+X**2+X**4/3)
    eq("gap", bf**2*2**4/3, s.Rational(1, 12))
    # Nonconstant sigma-model coupling on a circle times a lifted real field.
    psi, phi = s.symbols("psi phi")
    dm = s.Function("D")(psi)
    gphi = (grads[0]-grads[1])/2
    gpsi = (grads[0]+grads[1])/2
    kinetic = gphi.dot(inv*gphi)+gpsi.dot(inv*gpsi)
    eq("sigma_matter", s.diff(dm*p, psi)*p/A**2-dm.diff(psi)*kinetic/2, 0)
    eq("sigma_matter", s.diff(dm*p/A**2, phi), 0)
    sigma_T = dm*(2*(gphi*gphi.T+gpsi*gpsi.T)-g*kinetic)
    check("sigma_matter", (sigma_T*f**2-T*dm).applyfunc(s.cancel) == s.zeros(4))
    V = 1+b*v**2
    required = (-lam*V-b/V)/(2*kap*p**2)
    eq("sigma_inverse", s.diff(s.asinh(s.sqrt(b)*v)/s.sqrt(b), v), 1/s.sqrt(V))
    eq("sigma_inverse", s.cosh(s.asinh(s.sqrt(b)*v))**2, V)
    full = s.diag(-ks, -ks, -kl, -kl)+lam*I-kap*inv*sigma_T
    check("sigma_return", full.subs({kl: lam, dm: required}).subs(A, quad).doit()
          .applyfunc(s.cancel) == s.zeros(4))
    eq("sigma_return", (required/required.subs(v, 0)).subs({v: 2, b: bf, lam: eff}),
       s.Rational(23, 12))
    eq("sigma_return", required.subs({v: 0, b: bf, lam: eff, p: p0, kap: 1}), s.Rational(1, 2))
    # Sign check for the explicit countermodel with the wrong coupling.
    eq("sigma_control", (lam+cf/V+b/V**2).subs({v: 2, b: bf, lam: eff}),
       -s.Rational(11, 72))
    # One seam-crossing
    # null probe in a flat longitudinal factor sees negative Ricci curvature.
    null = s.Matrix([1/B, 0, 0, 1])
    eq("null", null.dot(g*null), 0)
    eq("null", null.dot(g*(s.diag(b, b, 0, 0)+lam*I)*null), -b)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "example": {"b": str(bf), "C": str(cf), "Lambda": str(eff),
                        "A4_R12": str(obs4), "A4_GR_pair": str(gr4),
                        "K_second_R12": "1/16", "K_second_GR_pair": "-1/16",
                        "A4_equal_error_radius_strict": "1/16",
                        "W_gap_lower_bound_at_v2": "1/12",
                        "sigma_ratio_at_v2": "23/12"},
            "nonidentifiability": ["signed winding from stress", "C from fourth jet at b=0"]}

