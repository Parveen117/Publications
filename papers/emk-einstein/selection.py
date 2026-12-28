"""Exact algebra behind the scalar selection and positive-response obstruction."""
from collections import Counter
from itertools import product, combinations_with_replacement
import sympy as s
from compass import E, ETA, bilinear, plane, pack, PAIRS


def run():
    counts = Counter()

    def check(key, value):
        if not value:
            raise ArithmeticError((key, counts[key]))
        counts[key] += 1

    def zero(key, value):
        check(key, s.simplify(value) == 0)

    # Realization of every algebraic tensor as a metric two-jet.
    e = [E[:, i] for i in range(4)]
    raw = {k: bilinear(*(e[i] for i in k)) for k in product(range(4), repeat=4)}

    def second(i, j, k, l):
        return -(raw[i, k, j, l]+raw[i, l, j, k])/3

    for a, b in PAIRS:
        for c, d in PAIRS:
            jet = (second(a, d, b, c)+second(b, c, a, d)
                   -second(a, c, b, d)-second(b, d, a, c))/2
            check("metric_jet", jet == raw[a, b, c, d])

    # Gauss signs for a spacelike graph with two freely specified normals.
    x, y, z, p, q, r = s.symbols("x y z p q r")
    ht, hs = s.Matrix([[x, y], [y, z]]), s.Matrix([[p, q], [q, r]])
    def g2(i, j, k, l):
        return sum(eps*(A[i, k]*A[j, l]+A[i, l]*A[j, k])
                   for eps, A in [(-1, ht), (1, hs)])
    graph_K = g2(0, 1, 0, 1)-(g2(0, 0, 1, 1)+g2(1, 1, 0, 0))/2
    zero("Gauss", graph_K+ht.det()-hs.det())

    # The all-curvature witness has S=x^2-y^2. Test the full matter average.
    n0 = s.sqrt(1+x*x+y*y)
    T = s.Matrix([[p, q, r, 0], [q, z, r, 0], [r, r, -2*p-z, 0], [0, 0, 0, 0]])
    mean = 0
    for i, j in product((-1, 1), repeat=2):
        n = s.Matrix([n0, i*x, j*y, 0])
        zero("witness", (n.T*ETA*n)[0]+1)
        zero("witness", (n.T*s.diag(0, 1, -1, 0)*n)[0]-(x*x-y*y))
        mean += (n.T*T*n)[0]/4
    zero("witness", mean-p-(p+z)*(x*x-y*y))
    # Finite spanning probes on each split-signature cone after diagonalization.
    for pos in (1, 2, 3):
        J = s.diag(*([1]*pos+[-1]*(4-pos)))
        def directions(start, end):
            out = [e[i] for i in range(start, end)]
            out += [(3*e[i]+4*e[j])/5 for i, j in PAIRS if start <= i < j < end]
            return out
        probes = [a+sign*b for a in directions(0, pos) for b in directions(pos, 4)
                  for sign in (-1, 1)]
        keys = list(combinations_with_replacement(range(4), 2))
        D = s.Matrix([[u[i]*u[j]*(1 if i == j else 2) for i, j in keys] for u in probes])
        check("cone", D.rank() == 9)
        check("cone", D*s.Matrix([J[i, j] for i, j in keys]) == s.zeros(len(probes), 1))

    h1, h2 = s.Rational(9, 16), s.Rational(16, 9)
    a, b, c, d, k, lam = s.symbols("a b c d k lambda")
    G = s.Matrix([[a, b], [b, c]])
    eta = s.diag(-1, 1)
    def read(Q, h, sign):
        u = s.Matrix([s.sqrt(1+h), sign*s.sqrt(h)])
        return (u.T*Q*u)[0]
    def average(Q, h):
        return (read(Q, h, 1)+read(Q, h, -1))/2
    for h in (0, h1, h2):
        zero("boost", average(G, h)-a-(a+c)*h)
        for sign in (-1, 1):
            zero("reverse", read(G+lam*eta-k*((G+lam*eta)/k), h, sign))
            zero("reverse", read(a*G+d*eta, h, sign)-a*read(G, h, sign)+d)
    ratio = h1/h2
    def gap(f):
        return f(h1)-(1-ratio)*f(0)-ratio*f(h2)
    zero("boost", gap(lambda h: average(G, h)))
    quadratic = gap(lambda h: (1+h)**2)
    zero("nonlinear_control", quadratic+s.Rational(175, 256))
    zero("nonlinear_control", gap(lambda h: (1+h)**2 +
                                    (1 if h == h1 else -1)*s.Rational(175, 512)))
    # Finite boosts and the two null screen entries at a spacelike plane.
    u, X, Y, Z = e
    for h in (h1, h2):
        sh, ch = s.sqrt(h), s.sqrt(1+h)
        plus, minus = (plane(ch*X+sign*sh*u, Y) for sign in (1, -1))
        check("rigidity", (plus+minus)/2-plane(X, Y)
              == h*(plane(X, Y)+plane(u, Y)))
        check("rigidity", plus-minus == 4*ch*sh*bilinear(u, Y, X, Y))
    adverse = pack(s.diag(-1, -1, -1, 0, 0, 0))
    for sign in (-1, 1):
        n = u+sign*X
        screen = plane(n, Y)+plane(n, Z)
        ric_nn = sum((ETA[i, i]*plane(e[i], n) for i in range(4)), s.zeros(1, 20))
        check("rigidity", screen == ric_nn)
        check("missing_convergence", (screen*adverse)[0] == -2)
    # Fermi length second difference. A quartic saturates both error contributions.
    v, step, M, eps = s.symbols("v step M eps", positive=True)
    A = 1-k*v**2/2+b*v**3+M*v**4/24
    estimate = -(A.subs(v, step)+A.subs(v, -step)+2*eps-2)/step**2
    zero("finite_probe", k-estimate-M*step**2/12-2*eps/step**2)
    zero("finite_probe", s.diff(M*step**2/12+2*eps/step**2, step).subs(
        step, (24*eps/M)**s.Rational(1, 4)))
    # Two positive channels on the same returned vector eliminate the common part.
    from compass import frames
    returned = s.Matrix([x, y, z, p])
    for frame in frames():
        n, axis = frame[:, 0], frame[:, 1]
        H = ETA+2*ETA*n*n.T*ETA
        check("paired", frame.T*H*frame == E)
        powers = [(v.T*H*v)[0] for v in [axis+returned, axis-returned]]
        zero("paired", (powers[0]-powers[1])/4-(axis.T*ETA*returned)[0])
    # Signed finite difference against both an odd mixed bias and pure even terms.
    def response(t, u):
        return k*t*u+M*(t**3*u+t*u**3)/6+b*t**2*u**2+d*t
    estimate = sum(i*j*response(i*step, j*step) for i, j in product((-1, 1), repeat=2))
    zero("paired", estimate/(4*step**2)-k-M*step**2/3)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "cone_ranks": [9, 9, 9], "quadratic_contrast": str(quadratic),
            "box_radius_to_fit_affine_averages": str(-quadratic/2)}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
