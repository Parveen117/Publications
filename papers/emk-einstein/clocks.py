"""EFE-16D. Complementary clock cuts and counterexamples at finite spacing."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys

import sympy as s

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from compass import frames, plane, bilinear, E, ETA, pack


def clock_matrix():
    rows = []
    F = frames()
    for j in (0, 1, 2, 5, 6):
        f = F[j]
        axes = [f[:, i] for i in (1, 2, 3)]
        axes.append((3*axes[0]+4*axes[1])/5)
        rows.extend(plane(f[:, 0], axis) for axis in axes)
    return s.Matrix.vstack(*rows)


def run():
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    def zero(group, x):
        check(group, s.cancel(x) == 0)

    # Jacobi fields on the spacelike normal geodesic, in a parallel frame.
    h, a, b, c, p, q, r, k = s.symbols("h a b c p q r K")
    J = E[:, 0]+h*s.Matrix([a, 0, b, c])+h**2*s.Matrix([k, 0, p, q])/2
    sq = -(J.T*ETA*J)[0]
    zero("jet", sq.subs(h, 0)-1)
    zero("jet", sq.diff(h).subs(h, 0)/2-a)
    zero("jet", sq.diff(h, 2).subs(h, 0)/2-a**2-k+b**2+c**2)
    L = 1+a*h+(k-b*b-c*c)*h*h/2
    check("jet", s.series(sq-L*L, h, 0, 3).removeO().expand() == 0)
    # Central differences and sharp separate error budgets for scalar readings.
    M3, M4, eps = s.symbols("M3 M4 eps", positive=True)
    f = 1+a*h+k*h*h/2+M3*h**3/6+M4*h**4/24
    zero("sampling", (f-f.subs(h, -h)+2*eps)/(2*h)-a-M3*h**2/6-eps/h)
    zero("sampling", (f+f.subs(h, -h)-2+2*eps)/h**2-k-M4*h**2/12-2*eps/h**2)

    # All four observer directions, in a basis, leave two disjoint-pair entries.
    indices = range(4)
    B = s.Matrix.vstack(*(bilinear(E[:, i], E[:, j], E[:, i], E[:, l])
                         for i in indices for j, l in combinations_with_replacement(indices, 2)))
    check("lower_bound", B.rank() == 18)
    check("lower_bound", len(B.nullspace()) == 2)
    A = clock_matrix()
    inv = A.inv(method="DM")
    check("five", inv*A == s.eye(20) and A*inv == s.eye(20))
    det = A.det(method="domain-ge")
    check("five", det != 0)
    H = pack(s.diag(-1, -1, -1, 1, 1, 1))
    check("five", A*H == -s.ones(20, 1))
    for j, f in enumerate(frames()):
        if j in (0, 1, 2, 5, 6):
            axis = (3*f[:, 1]+4*f[:, 2])/5
            check("five", (f[:, 0].T*ETA*axis)[0] == 0 and (axis.T*ETA*axis)[0] == 1)
            D = s.Matrix([p, q, r])
            check("five", (s.Matrix([3, 4, 0]).T*D)[0]/5 == (3*p+4*q)/5)
    norms = []
    for i in range(20):
        weights = inv[i, :]
        z = weights.applyfunc(s.sign).T
        norms.append(sum(map(abs, weights)))
        check("noise", (inv*z)[i] == norms[-1] and A*(inv*z) == z)
    check("noise", s.Rational(26513, 1000) < max(norms) < s.Rational(26514, 1000))

    # Brinkmann metric. Coordinate order u,v,x,y. Verify the connection
    # and Ricci from an arbitrary time-independent H(x,y).
    u, v, x, y, l = s.symbols("u v x y l", real=True)
    X = (u, v, x, y)
    H = s.Function("H")(x, y)
    g = s.Matrix([[H, -1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    gi = g.inv()
    def conn(i, j, m):
        return sum(gi[i, k]*(g[k, j].diff(X[m])+g[k, m].diff(X[j])
                             -g[j, m].diff(X[k])) for k in indices)/2
    gamma = {(i, j, m): conn(i, j, m) for i in indices for j in indices for m in indices}
    nz = {key: z for key, z in gamma.items() if z != 0}
    expected = {}
    for i in (2, 3):
        expected[i, 0, 0] = expected[1, 0, i] = expected[1, i, 0] = -H.diff(X[i])/2
    check("wave", nz == expected)
    for i in indices:
        for j in indices:
            ric = sum(gamma[m, i, j].diff(X[m])-gamma[m, i, m].diff(X[j])
                      +sum(gamma[m, m, k]*gamma[k, i, j]-gamma[m, j, k]*gamma[k, i, m]
                           for k in indices) for m in indices)
            zero("wave", ric+((H.diff(x, 2)+H.diff(y, 2))/2 if i == j == 0 else 0))
    mu = s.symbols("mu")
    integ = s.Function("I")(l)
    hx = integ.diff(l)
    ju = 1+mu*l
    jv = (1-mu*l)/2+mu*integ
    zero("Fermi", hx*ju.diff(l)-jv.diff(l)-mu/2)
    zero("Fermi", (jv.diff(l)-hx.diff(l)*ju/2).subs(
        {hx.diff(l): -2*mu, hx: 0, l: 0}, simultaneous=True)-mu/2)
    zero("Fermi", (2*ju*jv-hx*ju**2).xreplace({integ: 0, hx: 0})-1+mu**2*l**2)
    rev = s.diag(-1, -1, 1, 1)
    check("reflection", rev.T*g*rev == g)
    for U in [s.Matrix([1, s.Rational(sign, 2), 0, 0]) for sign in (-1, 1)]:
        check("reflection", rev*U == -U)

    # One genuinely complex oblique reading plus a real one, at different radii.
    z = s.symbols("z")
    c0 = s.Rational(3, 5)+s.I*s.Rational(4, 5)
    targets = [(1, 1), (c0, s.Rational(1, 2))]
    primitive = -a*z**2*s.prod((1-(z/(rho*dirn))**2)**2 for dirn, rho in targets)
    wave = s.expand(primitive.diff(z).subs(z, x+s.I*y))
    poly = s.expand(wave).coeff(a, 1).as_real_imag()[0]*a
    zero("alias", poly.diff(x, 2)+poly.diff(y, 2))
    zero("alias", poly.diff(x).subs({x: 0, y: 0})+2*a)
    zero("alias", poly.diff(y).subs({x: 0, y: 0}))
    check("alias", poly.diff(x, 2) != 0)
    for direction, rho in targets:
        cc, ss = s.re(direction), s.im(direction)
        ray = s.expand(poly.subs({x: l*cc, y: l*ss}))
        for sign in (-1, 1):
            point = sign*rho
            zero("alias", ray.subs(l, point))
            zero("alias", s.integrate(ray, (l, 0, point)))
    cubic = x**3-3*x*y**2
    zero("cubic", cubic.diff(x, 2)+cubic.diff(y, 2))
    zero("cubic", cubic.diff(x).subs({x: 0, y: 0}))
    zero("cubic", cubic.subs({x: h, y: 0})-cubic.subs({x: -h, y: 0})-2*h**3)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "det": str(det), "frames_one_based": [1, 2, 3, 6, 7],
            "max_coordinate_radius": str(max(norms)), "coordinate_radii": list(map(str, norms))}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
