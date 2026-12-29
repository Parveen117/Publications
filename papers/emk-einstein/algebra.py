"""EFE-1 and EFE-4. Exact tests in the two-factor NP-1 representation."""
from collections import Counter
from itertools import combinations, product
import sympy as s

N = range(4)
R = s.Matrix([[0, -1], [1, 0]])
K = s.diag(1, -1)
L = K*R
I = s.eye(4)
eta = s.diag(-1, 1, 1, 1)
GAMMA = tuple(s.kronecker_product(a, b) for a, b in
              [(R, s.eye(2)), (K, K), (K, L), (L, s.eye(2))])


def comm(a, b):
    return a*b-b*a


def lift(w):
    """Lift a mixed-index Lorentz algebra element to the spin representation."""
    up = w*eta
    return sum((up[a, b]*GAMMA[a]*GAMMA[b] for a, b in product(N, repeat=2)),
               s.zeros(4))/4


def project(f):
    return s.Matrix(4, 4, lambda a, b: eta[a, a] *
                    s.trace(GAMMA[a]*comm(f, GAMMA[b]))/4)


def run():
    counts = Counter()

    def test(name, ok):
        if not ok:
            raise ArithmeticError((name, counts[name]))
        counts[name] += 1

    for i, j in product(N, repeat=2):
        x, y = GAMMA[i], GAMMA[j]
        test("NP1", x*y+y*x == 2*eta[i, j]*I)
        test("trace", s.trace(x*y) == 4*eta[i, j])
    J = s.prod(GAMMA)
    test("volume", J*J == -I)
    for a, b, c, d in product(N, repeat=4):
        test("oriented_trace", s.trace(J*GAMMA[a]*GAMMA[b]*GAMMA[c]*GAMMA[d])
             == -4*s.LeviCivita(a, b, c, d))
    omega = []
    for i, j in combinations(N, 2):
        B = s.zeros(4)
        B[i, j], B[j, i] = 1, -1
        w = B*eta
        omega.append(w)
        test("spin_return", project(lift(w)) == w)
        for b in N:
            test("no_hidden_grade", comm(lift(w), GAMMA[b]) ==
                 sum((w[a, b]*GAMMA[a] for a in N), s.zeros(4)))
    for a, b in product(omega, repeat=2):
        test("bracket", comm(lift(a), lift(b)) == lift(comm(a, b)))
    # Local frame reversal and unrestricted variations.
    e = s.Matrix([[2, 1, 0, 0], [1, 2, 0, 0], [1, 0, 1, 0], [0, 1, 2, 1]])
    g = e.T*eta*e
    E = [sum((e[a, i]*GAMMA[a] for a in N), s.zeros(4)) for i in N]
    test("metric", s.Matrix(4, 4, lambda i, j: s.trace(E[i]*E[j])/4) == g)
    test("frame", s.Matrix(4, 4, lambda a, i: eta[a, a]*s.trace(GAMMA[a]*E[i])/4) == e)
    # Vector equation recovery on a full symmetric basis and a nonsolution.
    raised = [sum((g.inv()[i, j]*E[j] for j in N), s.zeros(4)) for i in N]
    for a in N:
        for b in range(a, 4):
            source = I[:, a]*I[b, :]+I[:, b]*I[a, :]
            for residual in (source, s.zeros(4), 3*g-5*source):
                balance = [sum((raised[n]*residual[n, j] for n in N), s.zeros(4))
                           for j in N]
                recovered = s.Matrix(4, 4, lambda i, j: s.trace(E[i]*balance[j])/4)
                test("residual_return", recovered == residual)
    delta = lambda p: p.T*eta*e+e.T*eta*p
    cols = [delta(I[:, i]*I[j, :]).reshape(16, 1) for i, j in product(N, repeat=2)]
    test("metric_rank", s.Matrix.hstack(*cols).rank() == 10)
    for w in omega:
        test("kernel", delta(w*e) == s.zeros(4))
    for i in N:
        for j in range(i, 4):
            h = I[:, i]*I[j, :]+I[:, j]*I[i, :]
            test("right_inverse", delta(e*g.inv()*h/2) == h)
    # General rational metric jet at a point, no choice of equation of motion.
    de = [s.Matrix(4, 4, lambda a, j: s.Rational((i+1)*(j+2)-a, 1+a+j+i))
          for i in N]
    dg = list(map(delta, de))
    conn = [g.inv()*s.Matrix(4, 4, lambda a, j:
            (dg[i][a, j]+dg[j][a, i]-dg[a][i, j])/2) for i in N]
    for i in N:
        w = (e*conn[i]-de[i])*e.inv()
        test("skew", w.T*eta+eta*w == s.zeros(4))
        test("reverse_connection", e.inv()*(de[i]+project(lift(w))*e) == conn[i])
        for j in N:
            test("torsion", conn[i][:, j] == conn[j][:, i])
    # Mixed curvature and the frame bracket subtraction on inner derivations.
    test("mixed", comm(R, K) == 2*R*K and R*K != s.zeros(2))
    for H in (K, R, K*R):
        test("frame_bracket", comm(R, comm(K, H))-comm(K, comm(R, H)) ==
             comm(2*R*K, H))
    test("false_curvature", comm(2*R*K, K) != s.zeros(2))
    # R10.1 constant-cut Bianchi identity with nonzero opposite currents.
    j = s.diag(1, 1, -1)
    a = [s.eye(3)[:, i]*s.eye(3)[(i+1) % 3, :] for i in range(3)]
    b = [comm(a[(i+1) % 3], a[(i+2) % 3]) for i in range(3)]
    def current(sign):
        split = lambda z: (z+sign*j*z*j)/2
        return sum((comm(split(x), split(y)) for x, y in zip(a, b)), s.zeros(3))
    test("bianchi", current(1) == s.diag(1, -1, 0))
    test("bianchi", current(-1) == -current(1))
    # Nine normalized null cuts, the complementary time cut and a shared bias.
    t = I[:, 0]
    space = [I[:, i] for i in range(1, 4)]
    rays = [t+sign*v for v in space for sign in (1, -1)]
    rays += [t+(3*x+4*y)/5 for x, y in combinations(space, 2)]
    def row(v):
        return [x*x for x in v]+[2*v[i]*v[j] for i, j in combinations(N, 2)]
    D = s.Matrix([row(v) for v in rays])
    test("blind", D.rank() == 9 and D*s.Matrix([-1, 1, 1, 1]+[0]*6) == s.zeros(9, 1))
    full = D.col_join(s.Matrix([row(t)]))
    test("complement", full.det() == -s.Rational(884736, 15625))
    biased = s.Matrix([row(v)+[1] for v in rays+[t, 2*rays[0]]])
    test("bias", biased.det() == s.Rational(2654208, 15625))
    test("bias", biased.inv()[-1, :] == s.Matrix([[4]+[0]*9+[-1]])/3)
    test("bias", sum(abs(x) for x in biased.inv()[0, :]) == s.Rational(8, 3))
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "cut_ranks": [9, 10, 11], "metric_rank": 10, "Lorentz_kernel": 6,
            "bias_corrected_time_gain": "8/3"}
