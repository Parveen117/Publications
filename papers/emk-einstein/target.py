"""EFE-8. Target-space kinetic postulate and its two-distance test."""
from collections import Counter

import sympy as s


def run():
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    def eq(group, left, right):
        check(group, s.cancel(left - right) == 0)

    Q = s.Rational
    # R13 balanced binary meter, Cayley coordinate t/4.
    t = s.symbols("t")
    z = t / 4
    ca, sa = (1-z**2)/(1+z**2), 2*z/(1+z**2)
    probabilities = [(ca+sign*sa)**2/2 for sign in (-1, 1)]
    eq("meter", sum(probabilities), 1)
    scores = []
    for sign, prob in zip((-1, 1), probabilities):
        eq("meter", prob.subs(t, 0), Q(1, 2))
        eq("meter", prob.diff(t).subs(t, 0), Q(sign, 2))
        scores.append((prob.diff(t)**2/prob).subs(t, 0))
    eq("meter", sum(scores), 1)

    r, V, c = s.symbols("r V c")
    I = s.eye(4)
    N = I[:, 2] * I[0, :]
    base = s.diag(1, 1, 1, 0)
    tp, tm = I+c*V*N, I-c*V*N
    b_tag = r*c**2/(1-r)
    M = base + s.diag(b_tag*V**2, 0, 0, 0)
    tagged = (tp.T*M*tp+tm.T*M*tm)/2
    check("tagged", (M-(1-r)*base-r*tagged).applyfunc(s.cancel) == s.zeros(4))
    average = (tp+tm)/2
    check("erased", average.T*base*average == base)
    check("erased", (tp.T*base*tp+tm.T*base*tm)/2-base == s.diag(c**2*V**2, 0, 0, 0))
    eq("matched", b_tag.subs(c**2, 1-r), r)
    eq("matched", b_tag.subs({r: Q(1, 3), c: Q(1, 2)}), Q(1, 8))
    eq("matched", b_tag.subs(c**2, Q(7, 8)).subs(r, Q(1, 8)), Q(1, 8))
    check("matched", Q(1, 2)**2 != 1-Q(1, 3))

    # Transfer the target metric before imposing any spacetime equation.
    U, psi, q, p0, norm = s.symbols("U psi q p0 zeta", positive=True)
    target = s.Matrix([U/p0, s.sinh(q*psi/p0)/q])
    jac = target.jacobian([U, psi])
    h = s.diag(1+q**2*target[1]**2, 1)
    cost = norm*jac.T*h*jac
    D0 = norm/p0**2
    expected = D0*s.cosh(q*psi/p0)**2
    check("target", (cost-expected*s.eye(2)).applyfunc(s.trigsimp) == s.zeros(2))
    eq("target", expected.diff(psi, 2).subs(psi, 0)/(2*D0), q**2/p0**2)
    eq("erased", expected.subs(q, 0), D0)
    eq("calibration", expected.subs({q: 2*q, p0: 2*p0, norm: 4*norm}, simultaneous=True), expected)
    check("calibration", s.diff((1+psi**2)*expected-expected, psi, 2).subs(psi, 0) == 2*D0)

    # Independent inverse-metric variation at fixed field gradients.
    v, p, B, kap, lam = s.symbols("v p B kappa Lambda")
    A = s.Function("A")(v)
    w = s.Function("w")(v)
    g = s.diag(-B**2, 1, A**2, 1)
    inv = g.inv()
    X = s.diag(0, 0, p**2, p**2/A**2)
    stress = -2*expected*p**2/A**2*s.diag(-B**2, 1, 0, 0)
    # L(t)/volume(0) uses sqrt(det(inv(0))/det(inv(t))).
    for i in range(4):
        for j in range(i, 4):
            delta = s.zeros(4)
            delta[i, j] = delta[j, i] = 1
            tilted = inv+t*delta
            ratio = s.sqrt(inv.det()/tilted.det())
            density = -expected*ratio*(tilted*X).trace()
            eq("stress_variation", -2*density.diff(t).subs(t, 0), (stress*delta).trace())
    D = expected.subs(psi, p*w)
    eq("phase_equation", s.diff(D*p/A**2, U), 0)
    eq("lift_equation", (D*p).diff(v).subs(w.diff(v), 1/A)/A,
       expected.diff(psi).subs(psi, p*w)*p**2/A**2)
    eq("unwound", (2*kap*p**2*D).subs(p, 0), 0)

    # q²=b_T, alpha²=a. Differentiate using w'=1/A.
    C, alpha, b = s.symbols("C alpha b")
    F = s.cosh(alpha*w)**2
    eq("coupled", (C*F).subs({C: 2*kap*p**2*D0, alpha: q*p/p0}), 2*kap*p**2*D)
    jet = {A: 1, A.diff(v): 0, A.diff(v, 2): b,
           w: 0, w.diff(v): 1, w.diff(v, 2): 0, lam: -b-C}

    def seam(z):
        return s.cancel(z.subs(jet, simultaneous=True))

    eq("seam", seam(-lam*A-C*F/A), b)
    fourth = seam((-lam*A-C*F/A).diff(v, 2))
    ks2 = seam((lam+C*F/A**2).diff(v, 2))
    eq("curvature_jet", ks2, 2*C*(alpha**2-b))
    eq("curvature_jet", fourth, b**2-ks2)
    eq("inverse", b+ks2/(2*C), alpha**2)
    eq("matched", fourth.subs(alpha**2, b), b**2)
    eq("erased", fourth.subs(alpha, 0), b*(b+2*C))
    eq("wrong_jet_control", fourth.subs(alpha**2, b+2*b**2/C), -3*b**2)

    # Exact normal-coordinate computation behind the comparison proof.
    x = s.symbols("x", real=True)
    y0 = s.log(s.cosh(x))
    eq("comparison", s.trigsimp(y0.diff(x, 2)-s.cosh(x)**(-2)), 0)
    forcing = s.cosh(x)**2-s.cosh(x)**(-2)
    eq("comparison", forcing.diff(x, 2).subs(x, 0), 4)
    eq("comparison", -2*C*b**2*forcing.diff(x, 2).subs(x, 0), -8*C*b**2)
    eq("comparison", s.trigsimp((s.sinh(x)*s.cosh(x)-x).diff(x)-2*s.sinh(x)**2), 0)
    # Proposed fixed quadratic spacetime metric. Derive the required ratio.
    S, d, Z = s.symbols("S d Z")
    required = s.solve(-b/(1+S)**2-(-b-C+C*Z/(1+S)), Z)[0]
    H = s.cancel((required-1)/S)
    eq("two_distance", H, 1+b/C+(b/C)/(1+S))
    eq("two_distance", H.diff(S), -(b/C)/(1+S)**2)
    eq("two_distance", s.trigsimp(s.cosh(d*x)**2-1-s.sinh(d*x)**2), 0)
    eq("two_distance", s.trigsimp(s.diff(s.log(s.sinh(d*x)**2/s.sinh(x)**2), x)
                                  -2*(d/s.tanh(d*x)-1/s.tanh(x))), 0)

    # Fixed period, coupling and cosmological term. Doubling winding must
    # change the physical curvature even if the target is held fixed.
    bf = Q(1, 8)
    cf = Q(1, 4)
    p1 = Q(1, 2)
    lf = -bf-cf
    eq("winding", 2*Q(1, 2)*p1**2, cf)
    doubled = (bf*(2*p1/p1)**2, 4*cf, -lf-4*cf)
    check("winding", doubled == (Q(1, 2), 1, -Q(5, 8)))
    eq("winding", (alpha**2-b).subs({alpha**2: doubled[0], b: doubled[2]}), Q(9, 8))
    check("fixture", (bf*(bf+2*cf), bf**2, -3*bf**2) == (Q(5, 64), Q(1, 64), -Q(3, 64)))
    s1, s2 = bf*2**2, bf*4**2
    h = H.subs({b: bf, C: cf})
    z1, z2 = [s.cancel(1+v0*h.subs(S, v0)) for v0 in (s1, s2)]
    check("fixture", (z1, z2) == (Q(23, 12), Q(13, 3)))
    check("fixture", (1+s1, 1+s2) == (Q(3, 2), 3))
    gap = h.subs(S, s1)-h.subs(S, s2)
    radius = gap/(2*(1/s1+1/s2))
    eq("error", gap, Q(1, 6))
    eq("error", radius, Q(1, 30))
    eq("error", (z1-(1+s1))/2, Q(5, 24))
    check("error", 2*Q(1, 31)*(1/s1+1/s2) < gap)
    check("error", not 2*radius*(1/s1+1/s2) < gap)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "matched_target": {"b": str(bf), "C": str(cf), "Lambda": str(lf),
                               "fourth_metric_jet_A": str(bf**2),
                               "b_after_doubling_winding": str(doubled[2])},
            "kinetic_ratios_on_prescribed_profile": {
                "v": [2, 4], "target": [str(1+s1), str(1+s2)],
                "required": [str(z1), str(z2)],
                "two_distance_strict_sufficient_error_radius": str(radius)}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
