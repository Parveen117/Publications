"""H253. Symbolic identities for the response model. No experimental input."""

import sys

import sympy as sp


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")

I = sp.eye(2)
Z = sp.diag(1, -1)
X = sp.Matrix([[0, 1], [1, 0]])
a = sp.Matrix([1, 0])
b = sp.Matrix([0, 1])


def check(value):
    terms = list(value) if isinstance(value, sp.MatrixBase) else [value]
    for term in terms:
        assert sp.cancel(term) == 0, term


def C(m):
    return (I+m[0]*Z+m[1]*X)/2


def vector(M):
    return sp.Matrix([sp.trace(Z*M), sp.trace(X*M)])


def comm(A, B):
    return A*B-B*A


def generator():
    x, y, u, v = sp.symbols("x y u v", real=True)
    m, n = sp.Matrix([x, y]), sp.Matrix([u, v])
    d = m.dot(n)
    dm, dn = n-d*m, m-d*n
    M, N = C(m), C(n)
    tangent = N*M+M*N-2*sp.trace(N*M)*M
    check(sp.trace(tangent))
    check(vector(tangent)-dm)
    check(comm(M, N)-(x*v-y*u)*Z*X/2)
    check(-2*m.dot(dm)+2*d*(1-m.dot(m)))
    check(4*M.det()-(1-m.dot(m)))
    check(-2*n.dot(dn)+2*d*(1-n.dot(n)))
    check(dm+dn-(1-d)*(m+n))
    check(dm-dn+(1+d)*(m-n))
    t = sp.Symbol("t", real=True)
    pure = C(sp.Matrix([1-t*t, 2*t])/(1+t*t))
    check(pure**2-pure)
    check(comm(pure, comm(pure, N)) -
          (pure*N+N*pure-2*sp.trace(N*pure)*pure))


def pulse(m, n, p, k):
    v = m.dot(n)
    return ((p+v)*n+k*(m-v*n))/(1+p*v)


def congruence():
    # Real optical transmissions (1,t), with t=exp(-s).
    t = sp.Symbol("t", positive=True)
    x, y = sp.symbols("x y", real=True)
    m = sp.Matrix([x, y])
    p, k = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    F = sp.diag(1, t)
    M = F*C(m)*F.T
    out = vector(M/sp.trace(M))
    check(p*p+k*k-1)
    check(out-pulse(m, a, p, k))
    check(-t*out.diff(t)-(a-a.dot(out)*out))
    check(1-out.dot(out)-k**2*(1-m.dot(m))/(1+p*x)**2)


def order():
    p, k, r = sp.symbols("p k r", positive=True)
    ab = pulse(r*p*a, b, p, k)
    ba = pulse(r*p*b, a, p, k)
    check((a+b).dot(ab-ba))
    check(ab-ba-p*(1-r*k)*(b-a))
    check((ab-ba).subs(r, 0)-p*(b-a))
    check(ab-p*b-r*p*k*a)
    check(ba-p*a-r*p*k*b)
    t = sp.Symbol("t", positive=True)
    diff = ((ab-ba).subs(r, 1)-p**3*(b-a)/(1+k))
    check(diff.subs({p: (1-t*t)/(1+t*t), k: 2*t/(1+t*t)}))
    check(pulse(p*a, -a, p, k))


def angles():
    t, r, h = sp.symbols("t r h", positive=True)
    p, k = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    n = sp.Matrix([1-h*h, 2*h])/(1+h*h)
    d = n.dot(a)
    zero = sp.zeros(2, 1)
    after = pulse(r*p*a, n, p, k)
    fresh = pulse(zero, n, p, k)
    measured = a.dot(after-fresh)/(r*p)
    check(measured-(k*(1-d*d)+k*k*d*d)/(1+r*p*p*d))
    R0, R45, R90 = [(pulse(r*p*a, v, p, k)-pulse(zero, v, p, k)).dot(a)/(r*p)
                    for v in (a, b, -a)]
    check(R45-k)
    check(R0-k*k/(1+r*p*p))
    check(R90-k*k/(1-r*p*p))
    check(2*R0*R90-R45**2*(R0+R90))
    check(R90-R0-r*(1-R45**2)*(R90+R0))


def held_out():
    # Synthesize every reading from the original matrix action, independent
    # of pulse() and the contrast formulas. Use unknown gain and offset.
    y, G = sp.symbols("y G", real=True)
    half = sp.Rational(1, 2)
    r = half

    def write(M, n):
        if n is None:
            return M
        F = C(n)+half*(I-C(n))
        raw = F*M*F.T
        return raw/sp.trace(raw)

    def read(first, second):
        M = write(I/2, first)
        M = write(r*M+(1-r)*I/2, second)
        return y+G*vector(M)[0]

    base = read(None, None)
    S = read(None, a)-base
    D = read(a, None)-base
    E45 = read(a, b)-read(None, b)
    check(read(None, b)-base)
    k = sp.cancel(E45/D)
    check(k-sp.Rational(4, 5))
    check(D/S-r)
    R0 = k*k/(1+(D/S)*(1-k*k))
    R90 = k*k/(1-(D/S)*(1-k*k))
    check(R0-sp.Rational(32, 59))
    check(R90-sp.Rational(32, 41))
    check(read(a, a)-(base+S+D*R0))
    check(read(None, -a)-(base-S))
    check(read(a, -a)-(base-S+D*R90))
    E0 = read(a, a)-read(None, a)
    E90 = read(a, -a)-read(None, -a)
    check(2*D*E0*E90-E45**2*(E0+E90))
    check(D*S*(E90-E0)-(D**2-E45**2)*(E0+E90))
    assert k != 1 and k != sp.cancel(R0) and k != sp.cancel(R90)


if __name__ == "__main__":
    for test in (generator, congruence, order, angles, held_out):
        test()
        print("PASS H253", test.__name__)
