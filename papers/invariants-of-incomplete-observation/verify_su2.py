"""Exact checks for rotation-loop dispersion. Python 3.12 and SymPy 1.14.
Run with python verify_su2.py. Prints JSON to standard output.
Examples are ideal mathematical predictions. No detector data are embedded.
"""
import json
import sympy as s

Q, I, root = s.Rational, s.I, s.sqrt
X = s.Matrix([[0, 1], [1, 0]])
Z = s.diag(1, -1)
ID = s.eye(2)
checks = 0


def equal(a, b):
    global checks
    if s.simplify(s.expand(a - b)) != 0:
        raise AssertionError(f"{a} != {b}")
    checks += 1


def exact_matrices(k, a, b):
    """a=sin(alpha)^2, b=sin(beta)^2, k=sin(axis angle)^2.
    Choose first-quadrant representatives for these independent test cases.
    """
    A = -I*Z
    B = -I*(root(1-k)*Z + root(k)*X)
    u, v = root(1-a)*ID + root(a)*A, root(1-b)*ID + root(b)*B
    return u, v


def loop(u, v):
    return (v.H*u.H*v*u).applyfunc(s.simplify)


def defect(matrix):
    return s.simplify((2-s.trace(matrix))/4)


def response(k, a, b):
    """Compute the first three full-loop powers and two different leg repeats."""
    u, v = exact_matrices(k, a, b)
    h = loop(u, v)
    equal(h.det(), 1)
    equal((h.H*h-ID).norm()**2, 0)
    f = [defect(h**n) for n in [1, 2, 3]]
    x = k*a*b
    for actual, expected in zip(f, [x, 4*x*(1-x), x*(3-4*x)**2]):
        equal(actual, expected)
    return f + [defect(loop(u*u, v)), defect(loop(u, v*v))]


def readout(components, a, b, gain, offset):
    """Positive incoherent mixture, fixed component during each repeated word."""
    equal(sum(p for p, _ in components), 1)
    rows = [(p, response(k, a, b)) for p, k in components]
    return [offset + gain*sum(p*row[j] for p, row in rows) for j in range(5)]


def ratio(raw, blank):
    f1, f2, f3 = (s.sympify(x)-blank for x in raw[:3])
    den = 4*f1-f2
    if den == 0:
        raise ValueError("blind setting")
    return s.cancel((f1*f3-(f2-f1)**2)/den**2)


def effective_axis(raw, blank):
    f1, f2, _, fu, fv = [s.sympify(y)-blank for y in raw]
    if f1*(4*f1-fu)*(4*f1-fv) == 0:
        raise ValueError("blind setting")
    return s.cancel(4*f1*(4*f1-f2)/((4*f1-fu)*(4*f1-fv)))


def symbolic():
    g, t, m, n, p = s.symbols("g t M1 M2 M3", positive=True)
    f1 = g*t*m
    f2 = 4*g*(t*m-t**2*n)
    f3 = g*(9*t*m-24*t**2*n+16*t**3*p)
    equal(ratio([f1, f2, f3], 0), m*p/n**2-1)
    equal(f1*f3-(f2-f1)**2, 16*g**2*t**4*(m*p-n**2))
    a, b = s.symbols("a b", positive=True)
    readings = [z.subs(t, a*b) for z in [f1, f2, f3, 4*f1*(1-a), 4*f1*(1-b)]]
    equal(effective_axis(readings, 0), n/m)
    u, v, w = s.symbols("u v w", real=True)
    moments = [w*u**j + (1-w)*v**j for j in (1, 2, 3)]
    equal(moments[0]*moments[2]-moments[1]**2, w*(1-w)*u*v*(u-v)**2)
    # In SU(2), z=trace(H)/2. Cayley-Hamilton gives z2 and z3.
    x = s.symbols("x", real=True)
    z = 1-2*x
    equal((1-(2*z**2-1))/2, 4*x*(1-x))
    equal((1-(4*z**3-3*z))/2, x*(3-4*x)**2)



def moments(readings):
    """Convert blank-subtracted repeated-loop intensities into scaled moments."""
    return [sum((-1)**(j+1)*s.binomial(2*k, k-j)*readings[j-1]
                for j in range(1, k+1))/s.Integer(4)**(k-1)
            for k in range(1, len(readings)+1)]


def hankel(mu, r):
    if len(mu) < 2*r-1:
        raise ValueError("insufficient repetitions")
    return s.Matrix(r, r, lambda i, j: mu[i+j])


def rank_tests():
    x = s.symbols("x")
    powers = [(1-s.chebyshevt(j, 1-2*x))/2 for j in range(1, 10)]
    for k, entry in enumerate(moments(powers), 1):
        equal(entry, x**k)
    axes = [Q(1, 4), Q(1, 2), Q(3, 4), s.Integer(1)]
    table = []
    for count in range(1, 5):
        for t, gain in [(Q(1, 4), 128), (Q(3, 16), 32)]:
            active = axes[:count]
            obs = [gain*sum(word.subs(x, t*axis) for axis in active)/count for word in powers]
            mu = moments(obs)
            ranks = []
            for r in range(1, 6):
                m = hankel(mu, r)
                ranks.append(m.rank())
                equal(m.rank(), min(count, r))
                equal(1 if m.det() > 0 else 0, int(count >= r))
            table.append(dict(visible=count, t=str(t), ranks=ranks))
    equal(16*91-38**2, 12)
    e = Q(1, 25)
    equal((16-e)*(91-e)-(38+2*e)**2, Q(1022, 625))
    return table


def main():
    symbolic()
    ranks = rank_tests()
    mix = [(Q(1, 2), Q(1, 4)), (Q(1, 2), Q(3, 4))]
    one = [(1, Q(5, 8))]
    table = []
    for a, b, g, offset in [(Q(1, 2), Q(1, 2), 128, 7),
                             (Q(1, 4), Q(3, 4), 32, -5),
                             (Q(9, 25), Q(25, 169), 701, Q(3, 8)),
                             (1, Q(1, 2), 55, 0)]:
        m = readout(mix, a, b, g, offset)
        r = readout(one, a, b, g*Q(4, 5), offset)
        for j in (0, 1, 3, 4):
            equal(m[j], r[j])
        equal(ratio(m, offset), Q(3, 25))
        equal(ratio(r, offset), 0)
        equal(effective_axis(r, offset), Q(5, 8))
        equal(effective_axis(m, offset), Q(5, 8))
        if g == 128:
            for arr, exp in [(m, [16, 54, 91]), (r, [16, 54, Q(361, 4)])]:
                for j, value in enumerate(exp):
                    equal(arr[j]-offset, value)
        table.append(dict(a=str(a), b=str(b), gain=str(g), offset=str(offset),
                          mixed=[str(v-offset) for v in m[:3]],
                          single=[str(v-offset) for v in r[:3]],
                          mixed_D=str(ratio(m, offset)), single_D=str(ratio(r, offset))))
    invisible = [(Q(1, 2), 0), (Q(1, 2), Q(3, 4))]
    equal(ratio(readout(invisible, Q(1, 2), Q(1, 2), 16, 0), 0), 0)
    for k, a in [(0, Q(1, 2)), (Q(1, 2), 0)]:
        blank = readout([(1, k)], a, Q(1, 2), 4, 9)
        try:
            ratio(blank, 9)
        except ValueError:
            pass
        else:
            raise AssertionError("blind setting was accepted")
    # A drift in just the third reading can imitate loss of homogeneity.
    equal(ratio([16, 54, Q(361, 4)+Q(3, 4)], 0), Q(3, 25))
    print(json.dumps(dict(status="PASS", exact_equalities=checks, blind_rejections=2,
                          scope="ideal SU(2), synthetic data only", settings=table, rank_checks=ranks), indent=2))


if __name__ == "__main__":
    main()
