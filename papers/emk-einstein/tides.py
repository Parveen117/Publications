"""IF-6. From the actual three-role orbit to a signed path and a vacuum comparison."""
from collections import Counter
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interaction import parity, K, I, X, R, WORDS
from winding import F, E
from deflection import transfer

Z = s.zeros(2)


def source(x, count):
    old = parity(x[:2, :])
    for _ in range(count):
        x = F*x
        new = parity(x[:2, :])
        yield old, new, old-new
        old = new


def circle(history):
    """Exact consistency test with unknown initial line and unknown positive gain."""
    y = s.zeros(2, 1)
    rows, rhs = [], []
    for H in history:
        if H.shape != (2, 2) or H != H.T or s.trace(H) != 0:
            raise ValueError("expected symmetric trace-free kicks")
        y = y + H[:, 0]
        rows.append(list(2*y))
        rhs.append(y.dot(y))
    if not rows:
        return 0, True, None
    A, b = s.Matrix(rows), s.Matrix(rhs)
    rank = A.rank()
    if A.row_join(b).rank() > rank:
        return rank, False, None
    return rank, True, tuple((A.T*A).inv()*A.T*b) if rank == 2 else None


def geodesic_check(check):
    # Derive Christoffel and Ricci from a GENERAL smooth symmetric profile.
    u, v, x, y = s.symbols("u v x y", real=True)
    a, b, d = [s.Function(label)(u) for label in ("a", "b", "d")]
    H = s.Matrix([[a, b], [b, d]])
    q = s.Matrix([x, y])
    potential = q.dot(H*q)
    g = s.Matrix([[potential, -1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    check("metric", g.det() == -1)
    z = [u, v, x, y]
    inv, r = g.inv(), range(4)
    gamma = {}
    for i in r:
        for j in r:
            for k in r:
                gamma[i, j, k] = s.expand(sum(inv[i, m]*(g[m, k].diff(z[j])+
                    g[m, j].diff(z[k])-g[j, k].diff(z[m])) for m in r)/2)
    check("affine", all(gamma[0, j, k] == 0 for j in r for k in r))
    vel = [1, *s.symbols("v1 x1 y1")]
    rhs = s.Matrix([-sum(gamma[i, j, k]*vel[j]*vel[k] for j in r for k in r) for i in r])
    check("path", (rhs[2:, :]-H*q).applyfunc(s.expand) == Z[:, 0])
    check("longitudinal", s.expand(rhs[1]-potential.diff(u)/2-2*s.Matrix(vel[2:]).dot(H*q)) == 0)
    for j in r:
        for k in r:
            ric = sum(gamma[i, j, k].diff(z[i])-gamma[i, j, i].diff(z[k])+
                      sum(gamma[i, m, i]*gamma[m, j, k]-gamma[i, m, k]*gamma[m, j, i]
                          for m in r) for i in r)
            check("ricci", s.expand(ric+(a+d if j == k == 0 else 0)) == 0)


def run():
    groups = Counter()

    def check(key, ok):
        if not ok:
            raise ArithmeticError((key, groups[key]))
        groups[key] += 1

    # The reflection update is forced by symmetry and splitting at the
    # same point. A rule with only primitive covariance can evade it.
    b, d = s.symbols("b d", real=True)
    Y = b*K+d*X
    check("signed_law", R*Y*R.T == -Y and K*Y*K == b*K-d*X)
    def unequal(Y):
        return Y[0, 0]*K+2*Y[0, 1]*X
    for g in WORDS:
        check("weaker_covariance", unequal(g*Y*g.T) == g*unequal(Y)*g.T)
    O = (3*I+4*R)/5
    check("weaker_covariance", unequal(O*K*O.T) != O*unequal(K)*O.T)
    def nonlinear(L, M):
        return s.trace((L-M)**2)*(L-M)
    check("no_split", nonlinear(K, -K) != nonlinear(K, X)+nonlinear(X, -K))
    for L in (K, X, -K, -X, O*K*O.T):
        for M in (K, X, -K, -X, O*X*O.T):
            Q = L+M if L != -M else R
            norm = (Q.T*Q)[0, 0]
            check("exchange", norm > 0 and Q.T*Q == norm*I and
                  Q*L*Q.T == norm*M and Q*M*Q.T == norm*L)
            check("splitting", (L-M) == (L-Y)+(Y-M))
    x = E[:, 0]
    data = list(source(x, 12))
    check("calibration", [data[0][0]]+[a[1] for a in data[:3]] ==
          [K, X, (12*K+5*X)/13, (572*K-555*X)/797])
    check("orientation", parity((F.T*x)[:2, :]) == -X)
    Hs = []
    total = Z
    paths = [Z, I]
    D = transfer(1, Z)
    t = s.symbols("t", real=True)
    polys = []
    for j, (old, new, H) in enumerate(data, start=1):
        Hs.append(H)
        check("charge", H.trace() == 0 and H.T == H and H*H == -H.det()*I)
        total += H
        check("cumulative", total == K-new and total[0, 0]**2+total[1, 0]**2 <= 4)
        check("inverse_reference",
              D*transfer(1, I-old).inv()*transfer(1, I-new) == transfer(1, H))
        check("passive", (I-new).eigenvals() == {0: 1, 2: 1})
        check("surviving_line", new**2 == I and new.det() == -1)
        prev, cur = paths[-2:]
        nxt = (2*I+H)*cur-prev
        check("symplectic", cur.T*nxt == nxt.T*cur)
        check("path_transfer", transfer(1, H)*cur.col_join(cur-prev) == nxt.col_join(nxt-cur))
        paths.append(nxt)
        if j <= 3:
            polys.append(s.expand((cur+t*(nxt-cur)).det()))
    check("inverse", circle(Hs) == (2, True, (1, 0)))
    check("inverse", circle([Hs[0]]*2) == (1, False, None))
    check("inverse", circle([K, -K]) == (1, True, None))
    check("inverse", circle([Z]) == (0, True, None))
    check("inverse", circle([H*3/7 for H in Hs]) == (2, True, (s.Rational(3, 7), 0)))
    for bad in [I, s.Matrix([[1, 2], [1, -1]]), s.eye(3)]:
        try:
            circle([bad])
        except ValueError:
            check("reject", True)
        else:
            raise ArithmeticError("invalid tidal data")
    check("positions", paths[2] == s.Matrix([[3, -1], [-1, 1]]))
    check("positions", paths[3] == s.Matrix([[21, -6], [-14, 17]])/13)
    check("orientation_flip", paths[4].det() == -s.Rational(221642, 134693))
    q1, q2, q3 = polys
    check("drift", q1 == 1+2*t-t**2 and q2 == 2-5*t**2/13)
    check("drift", s.expand(134693*q3) == 217581-103610*t-335613*t**2)
    check("root", q3.subs(t, s.Rational(1, 2)) > 0 > q3.subs(t, s.Rational(3, 4)))
    check("root", s.Poly(q3, t).count_roots(0, 1) == 1)
    check("root", all(s.Poly(p, t).count_roots(0, 1) == 0 for p in [q1, q2]))
    # Uniform finite-width preservation of the caustic bracket.
    eps = s.Rational(1, 10**6)
    pulse_error = 9*eps/(1-2*eps)+3*eps
    delta = (4+pulse_error)**3-4**3
    det_error = (128+delta)*delta
    check("smooth_width", det_error < s.Rational(3, 40))
    check("smooth_width", q3.subs(t, s.Rational(1, 2)) > s.Rational(1, 3))
    check("smooth_width", q3.subs(t, s.Rational(3, 4)) < -s.Rational(1, 3))
    # Passive chain using the very same lines.
    a, b = Z, I
    for _, N, _ in data:
        a, b = b, (3*I-N)*b-a
        check("passive_control", b.det() > 0)
    # Zero net change of the line does not erase a two-step displacement.
    H = Hs[0]
    check("signed_order", transfer(1, -H)*transfer(1, H) != D**2)
    geodesic_check(check)
    return {"checks": sum(groups.values()), "groups": dict(groups),
            "kicks": [[[str(q) for q in row] for row in H.tolist()] for H in Hs[:3]],
            "determinants": [str(a.det()) for a in paths[:5]],
            "drift_determinants": [str(p) for p in polys],
            "relative_pulse_width": str(eps), "det_error_bound": str(det_error),
            "caustic_after_third_kick": ["1/2", "3/4"]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
