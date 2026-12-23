"""RC-4. Native unit words, calibrated reconstruction and orientation controls."""
from collections import Counter
from itertools import combinations, product
import sympy as s

ONE, I, J, K = [s.eye(4)[:, j] for j in range(4)]
STAR = s.diag(1, -1, -1, -1)


def mul(a, b):
    u, v = a[1:, :], b[1:, :]
    return s.Matrix([a[0]*b[0]-u.dot(v), *(a[0]*v+b[0]*u+u.cross(v))])


def defect(*words):
    x = ONE
    for u in words:
        x = mul(x, u)
    return 2-2*x[0]


def matrix(a, b):
    return s.Matrix.hstack(ONE, a, b, mul(a, b)).T


def record(a, b, v):
    return s.Matrix([defect(w, v) for w in (ONE, a, b, mul(a, b))])


def recover(a, b, readings):
    """For calibrated unit anchors and exact real rational readings."""
    M = matrix(a, b)
    if a.dot(a) != 1 or b.dot(b) != 1 or M.det() == 0:
        raise ValueError("Need a noncommuting unit pair")
    z = STAR*M.inv()*(s.ones(4, 1)-s.Matrix(readings)/2)
    if s.cancel(z.dot(z)-1) != 0:
        raise ValueError("Inconsistent exact reports")
    return z


def volumes(x):
    return s.Matrix([x[:, list(j)].det() for j in combinations(range(x.cols), 3)])


def run():
    counts = Counter()

    def check(key, value):
        if not value:
            raise ArithmeticError((key, counts[key]))
        counts[key] += 1

    def zero(key, poly):
        check(key, s.cancel(poly) == 0)

    a, b, v = [s.Matrix(s.symbols(f"{k}0:4")) for k in "abv"]
    A, B, V = a[1:, :], b[1:, :], v[1:, :]
    cross = A.cross(B)
    delta = cross.dot(cross)
    M = matrix(a, b)
    zero("anchor", M.det()-delta)
    # Polynomial identity with norm factors before restricting to unit anchors.
    zero("anchor", mul(mul(a, b), mul(STAR*a, STAR*b))[0]-a.dot(a)*b.dot(b)+2*delta)
    check("anchor", mul(a, b)-mul(b, a) == s.Matrix([0, *list(2*cross)]))
    check("linear", (record(a, b, v)-2*(s.ones(4, 1)-M*STAR*v)).expand() == s.zeros(4, 1))
    zero("oriented", defect(a, b, v)-defect(b, a, v)-4*cross.dot(V))
    zero("oriented", 1-defect(a, b)/2-a[0]*b[0]+A.dot(B))
    zero("oriented", s.det(s.Matrix.hstack(A, B, V).T*s.Matrix.hstack(A, B, V))-cross.dot(V)**2)
    # Gauge and metric controls on a concrete four-word family.
    Q = s.Rational
    a = (3*ONE+4*I)/5
    b = J
    F = matrix(a, b)
    G = F*F.T
    zero("calibration", F.det()-Q(16, 25))
    zero("calibration", defect(a, b, STAR*a, STAR*b)-Q(64, 25))
    check("calibration", G.eigenvals() == {Q(2, 5): 2, Q(8, 5): 2})
    check("calibration", record(a, b, K) == s.Matrix([2, 2, 2, Q(18, 5)]))
    check("calibration", record(a, b, -K) == s.Matrix([2, 2, 2, Q(2, 5)]))
    basis = [a, b, K, (ONE-I+J-K)/2]
    h = (3*I+4*K)/5

    def gauge(u):
        return mul(mul(h, u), STAR*h)

    for vector in [*basis, -ONE, -K]:
        reports = record(a, b, vector)
        check("inverse", recover(a, b, reports) == vector)
        check("inverse", recover(gauge(a), gauge(b), reports) == gauge(vector))
        zero("consistency", ((s.ones(4, 1)-reports/2).T*G.inv()*(s.ones(4, 1)-reports/2))[0]-1)
    for left, right, readings in [(a, -a, s.zeros(4, 1)), (a, b, 2*s.ones(4, 1))]:
        try:
            recover(left, right, readings)
        except ValueError:
            check("reject", True)
        else:
            raise ArithmeticError("Invalid inverse accepted")
    # Exact worst-box diameter and a rational extremizer.
    Gi = G.inv()
    maximum = max(s.Matrix(z).dot(Gi*s.Matrix(z)) for z in product((-1, 1), repeat=4))
    check("noise", maximum == 10)
    eps = Q(1, 5)
    xs = [s.Matrix([7, 1, 7, 1])/10, s.ones(4, 1)/2]
    vs = [STAR*x for x in xs]
    check("noise", all(u.dot(u) == 1 for u in vs))
    reports = [record(a, b, u) for u in vs]
    center = (reports[0]+reports[1])/2
    for r in reports:
        check("noise", all(abs(z) == eps for z in r-center))
    zero("noise", (vs[0]-vs[1]).dot(vs[0]-vs[1])-eps**2*maximum)

    # Global estimates. Exact identities on rectangular and rank-deficient inputs.
    X = s.Matrix.hstack(*(w[1:, :] for w in basis))
    A = s.diag(1, 1, -1)
    for Y in (X, A*X, X[:, [1, 0, 2, 3]], s.diag(1, 0, 1)*X):
        x, y = volumes(X), volumes(Y)
        zero("volume", (X*Y.T).det()-x.dot(y))
        zero("volume", (x-y).dot(x-y)+4*x.dot(y)-(x+y).dot(x+y))
    # YM86 mirrored triples. Unit identities reduced modulo c^2+t^2=1.
    t, c = s.symbols("t c", positive=True)
    pos = [c*ONE+t*z for z in (I, J, K)]
    neg = [c*ONE+t*z for z in (I, J, -K)]
    for u, w in zip(pos, neg):
        zero("sharp", u.dot(u)-c*c-t*t)
        zero("sharp", defect(u)-defect(w))
    for i, j in combinations(range(3), 2):
        zero("sharp", defect(pos[i], pos[j])-defect(neg[i], neg[j]))
    zero("sharp", defect(*pos)-defect(*neg)-4*t**3)
    X0, Y0 = t*s.eye(3), t*A
    check("sharp", X0.T*X0 == Y0.T*Y0)
    zero("sharp", (X0-Y0).norm()**2-4*t**2)
    zero("sharp", (4*t**2)**3-16*(volumes(X0)-volumes(Y0)).norm()**2)
    # Raw-noise coefficient after normalizing by the number of words.
    m = s.symbols("m", positive=True)
    zero("bounds", m**2*9-5*m-(4*m+9*m*(m-1)))
    zero("bounds", (m**3/6-m*(m-1)*(m-2)/6)-m*(3*m-2)/6)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "anchor_commutator_defect": "64/25", "readout_determinant": str(F.det()),
            "squared_box_factor": str(maximum), "box_radius": str(eps),
            "squared_ambiguity_diameter": str(eps**2*maximum),
            "global_exponent": "1/3"}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), sort_keys=True, indent=2))
