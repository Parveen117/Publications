"""EFE-14. Product-free curvature contrast, action scale and a paired impulse."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

import sympy as s

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from compass import E, ETA, contraction, pack, plane

Q = s.Rational


def interval(B0, Bp, Bm, sh, epsilon):
    """Allowed C from three aggregate reports, requiring zero flux."""
    if sh <= 0 or epsilon < 0:
        raise ValueError("Need positive boost magnitude and nonnegative error")
    if abs(Bp-Bm) > 8*epsilon:
        return None
    return ((max(Bp, Bm)-B0-8*epsilon)/sh**2,
            (min(Bp, Bm)-B0+8*epsilon)/sh**2)


def run():
    counts = Counter()

    def check(name, ok):
        if not ok:
            raise ArithmeticError((name, counts[name]))
        counts[name] += 1

    def zero(name, expr):
        check(name, s.simplify(expr) == 0)

    n, x, y, z = [E[:, i] for i in range(4)]
    ric, _ = contraction()
    ch, sh = s.symbols("ch sh", positive=True)

    def triad(v):
        return s.Matrix.vstack(plane(v, y), plane(v, z), plane(y, z))

    def contrast(m):
        return s.Matrix([[1, 1, -2]])*m

    rest, plus, minus = (triad(v) for v in (x, ch*x+sh*n, ch*x-sh*n))
    B0, Bp, Bm = map(contrast, [rest, plus, minus])
    even = Bp+Bm-2*B0-2*sh**2*(ric[0, 0]+ric[1, 1])
    odd = Bp-Bm-4*sh*ch*ric[0, 1]
    check("all_curvatures", even.applyfunc(lambda t: s.expand(t).subs(ch**2, 1+sh**2)) == s.zeros(1, 20))
    check("all_curvatures", odd.applyfunc(s.expand) == s.zeros(1, 20))
    check("offset", contrast(s.ones(3, 1)) == s.zeros(1, 1))
    # A product has H_03,03 = -K_L and H_12,12 = K_S.
    kl, ks = s.symbols("KL KS")
    prod = pack(s.diag(0, 0, -kl, ks, 0, 0))
    data = plus*prod
    zero("product", (data[0]-data[2])/ch**2+(data[1]-data[2])/sh**2-ks+kl)
    d, p, k, t = s.symbols("d p k scale", positive=True)
    lam, delta, X, Y = s.symbols("lambda delta X Y")
    # Vary the inverse metric on a null dyad. Its volume change vanishes.
    inv = ETA+t*(n+x)*(n+x).T
    check("stress", s.expand(inv.det()) == -1)
    L = -d*(X+Y)+lam*(X-Y)**2/2
    varied = L.subs({X: p**2*inv[1, 1], Y: p**2*inv[2, 2]})
    zero("stress", -2*varied.diff(t).subs(t, 0)-2*d*p**2)
    tilt = ETA+t*(n*x.T+x*n.T)
    off = s.sqrt(-tilt.det())*L.subs({X: p**2*tilt[1, 1], Y: p**2*tilt[2, 2]})
    zero("stress", off.diff(t).subs(t, 0))
    R, cosm = s.symbols("R Lambda")
    def total(k0, d0, lam0):
        return (R-2*cosm)/(2*k0)+L.subs({d: d0, lam: lam0})
    zero("scaling", total(k/t, d*t, lam*t)-t*total(k, d, lam))
    zero("scaling", 2*(k/t)*(t*d)*p**2-2*k*d*p**2)
    zero("scaling", (t*lam)/(t*d)-lam/d)
    # Differentiate the matter density BEFORE evaluating the two velocities.
    a, b = s.symbols("a b", positive=True)
    F = s.Function("F")
    jump = -d*(2*p**2-a**2-b**2)+F(b**2-a**2)
    Ja, Jb = [jump.diff(rate) for rate in (a, b)]
    Ra, Rb = Ja/a, Jb/b
    h = a**2-b**2
    zero("inverse", (Ra+Rb)/4-d)
    zero("inverse", (Rb-Ra)/4-F(delta).diff(delta).subs(delta, -h))
    zero("inverse", 2*(2*k*d*p**2)/((Ra+Rb)*p**2)-k)
    QL = L.subs({X: p**2-a**2, Y: p**2-b**2})
    j1, j2 = QL.diff(a), QL.diff(b)
    zero("inverse", (j1/a-j2/b)/(4*h)-lam)
    zero("inverse", j1.subs(b, a)-2*d*a)
    zero("scaling", j1.subs({d: t*d, lam: t*lam})-t*j1)
    zero("scaling", j2.subs({d: t*d, lam: t*lam})-t*j2)
    M, H, eta = s.symbols("M H eta", positive=True)
    hidden = delta**2/2+delta**3/(3*H)
    zero("blind", hidden.subs(delta, 0))
    zero("blind", hidden.diff(delta).subs(delta, 0))
    zero("blind", hidden.diff(delta).subs(delta, -H))
    zero("blind", hidden.diff(delta, 2).subs(delta, 0)-1)
    zero("blind", M*H*hidden.diff(delta, 3)/2-M)
    bound = eta/(2*H)+M*H/2
    zero("bias", bound.diff(H).subs(H, s.sqrt(eta/M)))
    zero("bias", bound.subs(H, s.sqrt(eta/M))-s.sqrt(eta*M))
    # Opposite cubic and report errors attain the full interval at one report.
    for sign in (-1, 1):
        Ftest = (lam+sign*bound)*delta**2/2+sign*M*delta**3/6
        f1 = Ftest.diff(delta).subs(delta, -H)
        zero("bias", 2*(d-f1)-sign*eta-2*(d+lam*H))
        zero("bias", 2*(d+f1)+sign*eta-2*(d-lam*H))

    values = {kl: -Q(3, 8), ks: -Q(1, 8), sh: Q(4, 3), ch: Q(5, 3)}
    u = values[sh]
    obs = [contrast((m*prod).subs(values)+offset*s.ones(3, 1))[0]
           for m, offset in zip((rest, plus, minus), (7, -2, Q(1, 2)))]
    check("sample", obs == [-Q(1, 8), Q(23, 72), Q(23, 72)])
    e = Q(1, 900)
    C = interval(*obs, u, e)
    check("sample", C == (Q(49, 200), Q(51, 200)))
    check("flux", interval(0, 8*e, 0, u, e) is not None)
    check("flux", interval(0, 9*e, 0, u, e) is None)
    # All nine raw error corners, with independent extremes in each triple.
    extrema = []
    for signs in product([-1, 1], repeat=9):
        db = [signs[i]+signs[i+1]-2*signs[i+2] for i in (0, 3, 6)]
        extrema.append(Q(db[1]+db[2]-2*db[0], 2)*e/u**2)
    check("box", (min(extrema), max(extrema)) == (-Q(1, 200), Q(1, 200)))
    fixture = {p: Q(1, 2), d: Q(1, 2), lam: Q(7, 16), a: Q(1, 2), b: Q(1, 4)}
    J = [j.subs(fixture) for j in (j1, j2)]
    check("sample", J == [Q(149, 256), Q(107, 512)])
    ra, rb = J[0]/fixture[a], J[1]/fixture[b]
    check("sample", (ra+rb)/4 == fixture[d])
    check("sample", (ra-rb)/(4*h.subs(fixture)) == fixture[lam])
    check("sample", (1-2*lam*p**2/d).subs(fixture) == Q(9, 16))
    rad = Q(1, 128)
    K = (2*C[0]/((ra+rb+2*rad)*fixture[p]**2),
         2*C[1]/((ra+rb-2*rad)*fixture[p]**2))
    check("sample", K == (Q(3136, 3225), Q(3264, 3175)))
    zero("sample", bound.subs({eta: rad, M: Q(2, 9), H: h.subs(fixture)})-Q(1, 24))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "synthetic_kappa": list(map(str, K)), "impulses": list(map(str, J)),
            "lambda_radius": "1/24", "raw_corners": len(extrema)}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
