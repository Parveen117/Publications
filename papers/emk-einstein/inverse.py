"""EFE-9A and EFE-10. Exact checks of two-winding data and a blind interaction."""
from collections import Counter
import sympy as s


def run():
    tally = Counter()

    def check(group, value):
        if not value:
            raise ArithmeticError((group, tally[group]))
        tally[group] += 1

    def same(group, a, b):
        check(group, s.cancel(a-b) == 0)

    Q = s.Rational
    k, d, H, q, x = s.symbols("kappa d H q x", positive=True)
    t, v, p, L, offset = s.symbols("t v p D2 offset", real=True)
    # t denotes a field value. Differentiate the proposed inverse itself.
    w = s.cosh(s.sqrt(x)*t)**2
    D = (d+x/(2*k))*w-x/(2*k*w)
    second = 2*d*x+2*x**2/k
    same("profile", D.subs(t, 0), d)
    same("profile", D.diff(t, 2).subs(t, 0), second)
    same("profile", -q*(x+2*k*d)+2*k*q*D/w, -x*q/w**2)
    same("profile", s.diff(second, x), 2*d+4*x/k)
    same("profile", D-d, d*(w-1)+x*((w-1)+(1-1/w))/(2*k))
    # Field coordinate satisfies dt/dv=p/A so d²log(A)/dt²=A A''/p².
    A = s.Function("A")(v)
    dt = lambda z: A*s.diff(z, v)/p
    same("field_transport", dt(dt(s.log(A))), A*A.diff(v, 2)/p**2)
    same("field_transport", dt(dt(s.log(A))).subs(
        A.diff(v, 2), H*A-2*k*p**2*D/A), H*A**2/p**2-2*k*D)
    # Differentiate the general matter ODE at the seam without fitting B.
    Y = s.Function("psi")(v)
    V = s.Function("V")(Y)
    rhs = H*A-2*k*q*V/A
    b = H-2*k*q*d
    data = {A: 1, A.diff(v): 0, A.diff(v, 2): b, Y.diff(v): p, Y.diff(v, 2): 0,
            V: d, V.diff(Y): 0, V.diff(Y, 2): L}
    a4 = s.expand(rhs.diff(v, 2).xreplace(data)).subs(p**2, q)
    same("seam_jet", a4, b*(2*H-b)-2*k*q**2*L)
    same("seam_jet", a4+3*b**2, 2*k*q**2*(second.subs(x, b/q)-L))
    same("seam_jet", s.sqrt(1+b*v*v).diff(v, 4).subs(v, 0), -3*b**2)
    # m=1,2 on a common period 8 pi. Reversals and period changes.
    q1, q2 = Q(1, 16), Q(1, 4)
    pars = {d: Q(1, 2), H: Q(3, 8), k: 1}
    b1, b2 = [b.subs(pars).subs(q, qi) for qi in (q1, q2)]
    x1, x2 = b1/q1, b2/q2
    check("two_windings", (b1, b2, x1, x2) == (Q(5, 16), Q(1, 8), 5, Q(1, 2)))
    L1, L2 = [second.subs(pars).subs(x, xi) for xi in (x1, x2)]
    check("two_windings", (L1, L2) == (55, 1))
    for m, qi in [(1, q1), (2, q2)]:
        for sign in (-1, 1):
            same("sign", (2*s.pi*sign*m/(8*s.pi))**2, qi)
    same("same_pitch_control", (2*s.pi*2/(16*s.pi))**2, q1)
    same("rescaled_H_control", b.subs({H: 4*H, q: 4*q})/(4*q), b/q)
    # A known common field origin shift preserves derivatives at the new seam.
    shifted = D.subs(t, t-offset)
    same("field_origin", shifted.diff(t, 2).subs(t, offset), second)
    moved = shifted.subs({t: 0, offset: s.log(2), x: 1, k: 1, d: Q(1, 2)})
    same("field_origin", moved.rewrite(s.exp), Q(497, 400))
    # The minimax lower bound is attained by a single positive quadratic D.
    opt = (q1**2*L1+q2**2*L2)/(q1**2+q2**2)
    gap = 2*q1**2*q2**2*(L1-L2)/(q1**2+q2**2)
    check("minimax", (opt, gap) == (Q(71, 17), Q(27, 68)))
    for qi, expected, own in [(q1, gap, L1), (q2, -gap, L2)]:
        mismatch = (a4+3*b**2).subs(pars).subs(q, qi)
        same("minimax", mismatch.subs(L, opt), expected)
        same("individual_fit", mismatch.subs(L, own), 0)
    for sign in (-1, 1):
        other = max(abs(2*qw**2*(target-opt-sign*Q(1, 100)))
                    for qw, target in ((q1, L1), (q2, L2)))
        check("shifted_fit", other > gap)
    # Two integrations with zero initial data. Check the R12 antiderivative.
    S = s.Symbol("S", positive=True)
    I = S**2/4+(s.cosh(2*s.sqrt(x)*S)-1)/(8*x)
    same("integral", I.subs(S, 0), 0)
    same("integral", I.diff(S).subs(S, 0), 0)
    check("integral", s.trigsimp(I.diff(S, 2)-w.subs(t, S)) == 0)
    same("integral", s.integrate((S-t)*t**2, (t, 0, S)), S**4/12)
    exact = s.log(s.cosh(s.sqrt(x)*S))-(x+2*k*d)*I
    check("integral", s.trigsimp(exact.diff(S, 2)+2*k*D.subs(t, S)) == 0)
    same("integral", exact.subs(S, 0), 0)
    same("integral", exact.diff(S).subs(S, 0), 0)
    bound = (pars[d]*(x1-x2)+(x1*x1-x2*x2)/2)/6
    same("finite_gap", bound, Q(39, 16))
    err = (2+pars[H]*(1/q1+1/q2)/2)/16
    check("finite_gap", err == Q(23, 64) and 2*err < bound)
    # Covariant action. Vary both gradients and a completely general symmetric
    # inverse metric before restricting to equal orthonormal spatial gradients.
    a, lam, h = s.symbols("a lambda h", real=True)
    metric = s.diag(-1, 1, 1, 1)
    U, V = a*s.eye(4)[:, 2], a*s.eye(4)[:, 3]
    Hm = s.Matrix(4, 4, lambda i, j: s.Symbol(f"h{min(i,j)}{max(i,j)}"))
    du = s.Matrix(s.symbols("du0:4"))
    dv = s.Matrix(s.symbols("dv0:4"))

    def norm(z, m):
        return z.dot(m*z)

    def delta(u, v_, m):
        return lam*(norm(u, m)-norm(v_, m))**2/2

    term = delta(U+h*du, V+h*dv, metric+h*Hm)
    same("first_variation", term.subs(h, 0), 0)
    same("first_variation", term.diff(h).subs(h, 0), 0)
    same("unequal_norm_control", delta(2*U, V, metric), 9*lam*a**4/2)
    # Substitute a plane-wave derivative, then differentiate with respect to
    # the two amplitudes to obtain the 2x2 principal matrix.
    om, kz, ku, kv, r, s1 = s.symbols("omega kz ku kv r s1", real=True)
    wave = s.Matrix([-om, kz, ku, kv])
    f1, f2 = U+h*r*wave, V+h*s1*wave
    lag = -d*(norm(f1, metric)+norm(f2, metric))+delta(f1, f2, metric)
    quadratic = s.expand(lag).coeff(h, 2)
    sym = -s.hessian(quadratic, (r, s1))/2
    K = norm(wave, metric)
    vec = s.Matrix([ku, -kv])
    target = d*K*s.eye(2)-2*lam*a**2*vec*vec.T
    check("symbol", (sym-target).applyfunc(s.expand) == s.zeros(2))
    same("symbol", sym.det(), d*K*(d*K-2*lam*a**2*(ku**2+kv**2)))
    check("symbol", (sym.subs({ku: 0, kv: 0})-s.eye(2)*d*(kz**2-om**2)).applyfunc(s.expand) == s.zeros(2))
    check("symbol", sym.subs(a, -a) == sym)
    speed2 = 1-2*lam*a**2/d
    for val, expected in [(0, 1), (Q(7, 16), Q(9, 16)), (-1, 2), (1, 0), (2, -1)]:
        point = {a: Q(1, 2), d: Q(1, 2), lam: val}
        same("speed", speed2.subs(point), expected)
        same("speed_inverse", (d*(1-expected)/(2*a**2)).subs(point), val)
    same("positive_margin", (d-4*lam*a**2).subs(
        {d: Q(1, 2), a: Q(1, 2), lam: Q(7, 16)}), Q(1, 16))
    same("tilted_ray", sym.det().subs({d: Q(1, 2), a: Q(1, 2), lam: Q(7, 16),
                                       ku: 3, kv: 4, kz: 2, om: Q(17, 4)}), 0)
    return {"checks": sum(tally.values()), "groups": dict(tally),
            "required_D2": [str(L1), str(L2)], "optimal_common_D2": str(opt),
            "minimax_fourth_gap": str(gap), "interval_lower_coefficient": str(bound),
            "interval_error_example": str(err), "speed_squared_pair": ["1", "9/16"]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
