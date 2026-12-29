"""EFE-15. Polarized vacuum, characteristic transport and compatibility controls."""
from collections import Counter
import sys
from pathlib import Path

import sympy as s

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from geometry import clean, eta, metric_check


def run():
    counts = Counter()

    def check(name, truth):
        if not truth:
            raise ArithmeticError((name, counts[name]))
        counts[name] += 1

    def zero(name, value):
        check(name, s.cancel(value) == 0)

    t = s.Symbol("t", positive=True)
    x, y, z = s.symbols("x y z", real=True)
    P, L = [s.Function(j)(t, z) for j in ("P", "L")]
    a = s.exp(L/4)*t**(-s.Rational(1, 4))
    e = s.diag(a, a, s.sqrt(t)*s.exp(P/2), s.sqrt(t)*s.exp(-P/2))
    g = e.T*eta*e
    # EFE-5 computes both coordinate curvature and the NP-1 spin return.
    G, R, _ = metric_check([t, z, x, y], g, e, check)
    ric = clean(G+R*g/2)
    pt, pz = P.diff(t), P.diff(z)
    D = pt.diff(t)+pt/t-pz.diff(z)
    f, h = t*(pt**2+pz**2), 2*t*pt*pz
    for i in range(4):
        for j in range(4):
            if i != j and max(i, j) > 1:
                zero("mixed", ric[i, j])
    for sign in (-1, 1):
        n = s.Matrix([1, sign, 0, 0])
        zero("null", (n.T*g*n)[0])
        zero("null", 2*t*(n.T*ric*n)[0]-(L.diff(t)+sign*L.diff(z)-t*(pt+sign*pz)**2))
    zero("orbit", 2*a**2*ric[2, 2]/g[2, 2]-D)
    zero("orbit", 2*a**2*ric[3, 3]/g[3, 3]+D)
    reduced = (ric[0, 0]-ric[1, 1]).xreplace({L.diff(t, 2): f.diff(t), L.diff(z, 2): h.diff(z)})
    zero("orbit", reduced+t*pt*D)
    zero("closure", f.diff(z)-h.diff(t)+2*t*pz*D)
    zero("closure", D.diff(z)-(pz.diff(t, 2)+pz.diff(t)/t-pz.diff(z, 2)))
    # Local energy divergence for Q=P_z. Its flux cancels over the period.
    Q = pz
    energy = (Q.diff(t)**2+Q.diff(z)**2)/2
    flux = Q.diff(z)*Q.diff(t)
    zero("energy", energy.diff(t)-flux.diff(z)+Q.diff(t)**2/t-Q.diff(t)*D.diff(z))
    zero("energy", (t**2*energy).diff(t)-t**2*flux.diff(z)-t*Q.diff(z)**2-t**2*Q.diff(t)*D.diff(z))

    def controls(field, lam):
        return tuple(s.expand(v.subs({P: field, L: lam}).doit()) for v in
                     (L.diff(t)-f, L.diff(z)-h, D))

    b, c, u, eps = s.symbols("b c u eps", real=True)
    for value in controls(b*s.log(t)+c, b**2*s.log(t)+u):
        zero("homogeneous", value)
    check("homogeneous_failure", controls(t, t**2/2) == (0, 0, 1/t))
    dt, dz, wave = controls(t+eps*s.sin(z), t**2/2+2*eps*t*s.sin(z))
    zero("small_defects", dt-2*eps*s.sin(z)+eps**2*t*s.cos(z)**2)
    zero("small_defects", dz)
    zero("small_defects", wave-1/t-eps*s.sin(z))
    # The nonpolarized wave-map target admits constant-speed circles.
    # Half-plane coordinates V=e^{-P}, U=Q_gowdy. Use rational parametrization.
    w = s.Symbol("w")
    cosine, sine = (1-w**2)/(1+w**2), 2*w/(1+w**2)
    def angular(value):
        return s.cancel((1+w**2)*s.diff(value, w)/2)
    U, V = 3*sine/(5+3*cosine), 4/(5+3*cosine)
    ptheta = -angular(V)/V
    speed2 = (angular(U)**2+angular(V)**2)/V**2
    zero("second_polarization", speed2-s.Rational(9, 16))
    residual = -angular(ptheta)+angular(U)**2/V**2
    zero("second_polarization", residual.subs(w, 0)-s.Rational(15, 16))

    # Compatibility and the converse cost test for arbitrary incoming slopes.
    m, n, d = s.symbols("m n d")
    cross = d-(m+n)/(2*t)
    zero("characteristics", m**2+2*t*m*cross-n**2-2*t*n*cross-2*t*(m-n)*d)
    plus, minus = s.Function("F")(t, m), s.Function("H")(t, n)
    curl = plus.diff(t)-minus.diff(t)-(m+n)*(plus.diff(m)-minus.diff(n))/(2*t)
    zero("cost", 2*t*curl.diff(m, n)+plus.diff(m, 2)-minus.diff(n, 2))
    k = s.Function("k")(t)
    test = curl.subs({plus: k*m**2, minus: k*n**2}).doit()
    zero("cost", test-(k.diff(t)-k/t)*(m*m-n*n))
    zero("cost", test.subs(k, c*t).doit())

    r, v, t0 = s.symbols("r v t0", nonnegative=True)
    T, Z = t0+r+v, r-v
    # An inhomogeneous exact local profile with both characteristic signals.
    p = b*s.log(T)+c*Z
    lam = b**2*s.log(T)+c**2*T**2/2+2*b*c*Z
    for var in (r, v):
        zero("diamond", lam.diff(var)-T*p.diff(var)**2)
    zero("diamond", p.diff(r, v)+(p.diff(r)+p.diff(v))/(2*T))
    # The positive majorant solves both absolute Volterra inequalities.
    for var in (r, v):
        zero("majorant", s.sqrt(T).diff(var)-s.sqrt(T)/(2*T))
    for value in controls(c*z, c**2*t**2/2):
        zero("sharp", value)
    zero("sharp", ((c+eps)**2-c**2)*(T*T-t0*t0)/2-eps*(2*c+eps)*(T*T-t0*t0)/2)
    zero("sharp", (eps*Z).diff(r)-eps)
    zero("sharp", (eps*Z).diff(v)+eps)

    # Wronskian and inverse transfer for a prescribed positive Jacobi solution.
    X, J = [s.Function(j)(u) for j in ("X", "J")]
    profile = X.diff(u, 2)/X
    Y = X*J
    sub = {J.diff(u): X**(-2), J.diff(u, 2): -2*X.diff(u)/X**3}
    zero("Jacobi", (Y.diff(u, 2)-profile*Y).xreplace(sub))
    transfer = s.Matrix([[X, Y], [X.diff(u), Y.diff(u)]]).xreplace(sub)
    zero("Jacobi", transfer.det()-1)
    check("Jacobi", clean(transfer.adjugate()*transfer) == s.eye(2))
    test_wave = 1+s.exp(-1/u)
    zero("Jacobi", test_wave.diff(u, 2)-s.exp(-1/u)*(1-2*u)/u**4)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "homogeneous_counterexample": "P=t, lambda=t^2/2, D=1/t",
            "unpolarized_counterexample_at_zero": str(residual.subs(w, 0)),
            "transfer_determinant": "1",
            "scope": "Exact local identities. Global uniqueness and error bounds use written proofs."}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
