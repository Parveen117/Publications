"""Exact spacelike cut protocols. Eventwise only. SymPy 1.14."""
from functools import reduce
from itertools import combinations, combinations_with_replacement
from math import gcd, lcm
import sympy as s

ETA = s.diag(-1, 1, 1, 1)
E = s.eye(4)
PLANES = list(combinations(range(1, 4), 2))
PAIRS = list(combinations(range(4), 2))
KEYS = [k for k in combinations_with_replacement(range(6), 2) if k != (2, 3)]
# First frame is identity. Remaining frames act by R(a) B R(b) on columns.
ROTATIONS = (
    ((2, 2, 0, 0), (2, -1, 1, -1)),
    ((1, 2, 2, 0), (0, 0, -1, 2)),
    ((2, 2, 1, -1), (1, 1, -1, 0)),
    ((0, 0, 2, -2), (0, -1, 2, 0)),
    ((2, 1, -1, 2), (0, 1, 1, -1)),
    ((0, -1, 0, 2), (0, -2, 1, -2)),
    ((1, 2, 2, 1), (2, -1, 0, 1)),
    ((1, -1, 2, -2), (1, 0, 0, -1)),
    ((2, 1, -1, -1), (0, 2, -1, 1)),
)


def rotation(q):
    a, b, c, d = q
    R = s.Matrix([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)],
                  [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)],
                  [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])
    return s.diag(1, R / sum(t*t for t in q))


def frames():
    B = E.copy()
    B[:2, :2] = s.Matrix([[5, 4], [4, 5]])/3
    return [E] + [rotation(a)*B*rotation(b) for a, b in ROTATIONS]


def wedge(x, y):
    return s.Matrix([x[i]*y[j]-x[j]*y[i] for i, j in PAIRS])


def bilinear(x, y, z, w):
    """Row for R(x,y,z,w), with H[2,3] eliminated by Bianchi."""
    u, v = wedge(x, y), wedge(z, w)
    def coeff(i, j):
        return u[i]*v[j]+(u[j]*v[i] if i != j else 0)
    row = s.Matrix([[coeff(i, j) for i, j in KEYS]])
    row[KEYS.index((1, 4))] += coeff(2, 3)
    row[KEYS.index((0, 5))] -= coeff(2, 3)
    return row


def plane(x, y):
    return bilinear(x, y, x, y)


def design(F):
    return s.Matrix.vstack(*(plane(f[:, i], f[:, j]) for f in F for i, j in PLANES))


def pack(H):
    if H != H.T or H[0, 5]-H[1, 4]+H[2, 3] != 0:
        raise ValueError("Requires algebraic curvature")
    return s.Matrix([H[i, j] for i, j in KEYS])


def contraction():
    e = [E[:, i] for i in range(4)]
    ric = {(i, j): sum((ETA[k, k]*bilinear(e[k], e[i], e[k], e[j])
                        for k in range(4)), s.zeros(1, 20))
           for i, j in combinations_with_replacement(range(4), 2)}
    scalar = sum((ETA[i, i]*ric[i, i] for i in range(4)), s.zeros(1, 20))
    return ric, scalar


def primitive(vector):
    scale = lcm(*(int(t.q) for t in vector))
    entries = [int(t*scale) for t in vector]
    return s.Matrix(entries)/reduce(gcd, entries)


def protocol(M):
    """n+1 raw readings, n unknowns. The last reading is initially redundant."""
    n = M.cols
    if M.rows != n+1:
        raise ValueError("Needs one check")
    A = M[:n, :]
    inverse = A.inv(method="DM")
    L = inverse.row_join(s.zeros(n, 1))
    c = primitive((-M[n, :]*L+s.eye(n+1)[n, :]).T)
    return L, c, A.det(method="domain-ge")


def minimax(L, c, functional, eps):
    """Best linear weights and a sharpness witness for independent box bounds."""
    if len(eps) != c.rows or any(t < 0 for t in eps) or not all(c):
        raise ValueError("Use nonnegative exact bounds and full parity support")
    a = (functional*L).T
    breaks = sorted((-a[i]/ci, eps[i]*abs(ci)) for i, ci in enumerate(c))
    total = sum(w for _, w in breaks)
    acc = 0
    for t, mass in breaks:
        acc += mass
        if 2*acc >= total:
            break
    weights = a+t*c
    radius = sum(abs(w)*e for w, e in zip(weights, eps))
    z = s.Matrix([s.sign(w)*e for w, e in zip(weights, eps)])
    capacity = sum(abs(ci)*e for ci, w, e in zip(c, weights, eps) if w == 0)
    if capacity:
        alpha = -c.dot(z)/capacity
        for i, w in enumerate(weights):
            if w == 0:
                z[i] = alpha*s.sign(c[i])*eps[i]
    return weights, radius, z


def recover(M, L, c, readings):
    """Exact inverse with one optional known erasure, rejecting inconsistent data."""
    values = list(readings)
    if len(values) != M.rows or values.count(None) > 1:
        raise ValueError("Wrong dimension or multiple missing readings")
    if None in values:
        i = values.index(None)
        values[i] = 0
        values[i] = -c.dot(s.Matrix(values))/c[i]
    y = s.Matrix(values)
    if c.dot(y) != 0:
        raise ValueError("Inconsistent curvature data")
    return L*y


def run():
    from collections import Counter
    from algebra import lift, project, comm, GAMMA
    counts = Counter()

    def check(group, ok):
        if not ok:
            raise ArithmeticError((group, counts[group]))
        counts[group] += 1

    F = frames()
    M = design(F)
    U = s.kronecker_product(s.eye(10), s.ones(3, 1))
    J = pack(s.diag(-1, -1, -1, 1, 1, 1))
    check("constant", M*J == s.ones(30, 1))
    ric, scalar = contraction()
    check("constant", (scalar*J)[0] == 12)
    sym = list(ric)
    G = s.Matrix.vstack(*(ric[i, j]-ETA[i, j]*scalar/2 for i, j in sym))
    S = s.Matrix.vstack(*(ric[i, j]-ETA[i, j]*scalar/4 for i, j in sym))
    check("trace", S.rank() == 9 and S*J == s.zeros(10, 1))
    check("trace", G.rank() == 10 and G*J == s.Matrix([-3*ETA[i, j] for i, j in sym]))
    V = s.Matrix([[f[i, 0]*f[j, 0]*(1 if i == j else 2) for i, j in sym] for f in F])
    for k, f in enumerate(F):
        check("Lorentz", f.T*ETA*f == ETA and f.det() == 1 and f[0, 0] > 0)
        check("sum", (V*G)[k, :] == (U.T*M)[k, :])
    check("sum", V.det() != 0 and V.inv()*U.T*M == G)
    check("sum", V[:9, :].rank() == 9)
    contrasts = s.kronecker_product(s.eye(10), s.Matrix([[-1, 1, 0], [-1, 0, 1]]))*M
    check("contrast", contrasts[:19, 1:].det(method="domain-ge") != 0 and contrasts*J == s.zeros(20, 1))
    # A nonzero Ricci-flat algebraic type N example. l is a null covector.
    ell = E[:, 0]-E[:, 3]
    u, v = wedge(ell, E[:, 1]), wedge(ell, E[:, 2])
    wave = pack(u*u.T-v*v.T)
    check("vacuum", G*wave == s.zeros(10, 1))
    check("vacuum", U.T*M*wave == s.zeros(10, 1) and contrasts*wave != s.zeros(20, 1))
    check("vacuum", (M*wave)[:3, :] == s.Matrix([0, 1, -1]))
    # R10/NP-1 trace evaluated independently on a mixed, off-shell tensor.
    h = s.Matrix([(-1)**i*(i+1) for i in range(20)])
    H = s.zeros(6)
    for value, (i, j) in zip(h, KEYS):
        H[i, j] = H[j, i] = value
    H[2, 3] = H[3, 2] = H[1, 4]-H[0, 5]
    spin = []
    for k in range(6):
        lower = s.zeros(4)
        for i, (a, b) in enumerate(PAIRS):
            lower[a, b], lower[b, a] = H[i, k], -H[i, k]
        omega = lift(ETA*lower)
        check("NP1", project(omega) == ETA*lower)
        spin.append(omega)

    def gamma(x):
        return sum((x[i]*GAMMA[i] for i in range(4)), s.zeros(4))

    for f in F:
        for i, j in PLANES:
            x, y = f[:, i], f[:, j]
            field = sum((t*z for t, z in zip(wedge(x, y), spin)), s.zeros(4))
            reading = s.trace(gamma(x)*comm(field, gamma(y)))/4
            check("NP1", reading == (plane(x, y)*h)[0])

    results = {}
    for name, A in [("absolute", M[:21, :]), ("offset", M[:, 1:].row_join(U))]:
        L, c, determinant = protocol(A)
        n = A.cols
        I = s.eye(n)
        check(name, determinant != 0 and L*A == I)
        check(name, all(c) and c.T*A == s.zeros(1, n))
        for i in range(A.rows):
            # Every one-erasure inverse as an identity on the full parameter space.
            fill = s.eye(n+1)
            fill[i, :] = fill[i, :]-c.T/c[i]
            check(name+"_erase", fill[:, i] == s.zeros(n+1, 1) and L*fill*A == I)
            sample = list(A*s.ones(n, 1))
            sample[i] = None
            check(name+"_erase", recover(A, L, c, sample) == s.ones(n, 1))
        try:
            recover(A, L, c, s.eye(n+1)[:, 0])
        except ValueError:
            check(name+"_reject", True)
        else:
            raise ArithmeticError("Missed single error")

        if name == "offset":
            offset = s.Matrix([i*i-7 for i in range(10)])
            y = M*h+U*offset
            recovered = recover(A, L, c, y)
            h0 = s.Matrix([0]).col_join(recovered[:19, :])
            check(name, h0 == h+h[0]*J and recovered[19:, :] == offset-s.ones(10, 1)*h[0])
            check(name, S*h0 == S*h)
            check(name, h0+J*((M*h)[7]-(M*h0)[7]) == h)
        else:
            check(name, recover(A, L, c, A*wave) == wave)
        # Tight noise radii, with actual extremizers in the measurement image.
        radii = []
        for i in range(n):
            for eps in ([1]*A.rows, [s.Rational(j % 5, 7) for j in range(A.rows)]):
                w, radius, z = minimax(L, c, I[i, :], eps)
                check(name+"_dual", w.T*A == I[i, :])
                check(name+"_box", all(abs(t) <= e for t, e in zip(z, eps)))
                check(name+"_attain", A*L*z == z and (L*z)[i] == radius)
                if eps[0] == 1:
                    radii.append(radius)
        results[name] = {
            "rows": A.rows, "rank": n, "det_first_square": str(determinant),
            "integer_parity": list(map(int, c)),
            "unit_box_radii": list(map(str, radii)),
            "max_coordinate_radius": str(max(radii)),
        }
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "protocols": results, "sum_contraction_determinant": str(V.det()),
            "planes_per_frame": [list(p) for p in PLANES]}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
