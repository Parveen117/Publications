"""H255. Transport, matching histories, spin and the optional two-level readout."""

import sys

import sympy as s


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")


def check(value):
    for term in (list(value) if isinstance(value, s.MatrixBase) else [value]):
        assert s.simplify(s.expand(term)) == 0, term


I = s.eye(2)
J = s.Matrix([[0, -1], [1, 0]])
X = s.Matrix([[0, 1], [1, 0]])
Z = s.diag(1, -1)
Y = s.I*J
e1 = I[:, 0]


def transport():
    s0, c, r = s.symbols("s c r", positive=True)
    u, v = s.symbols("mu nu", real=True)
    z, B, F = s.symbols("z B F")
    m = u+s.I*v
    K = (u*J-s.I*v*X)/2
    check(K.H+K)
    check(K.trace())
    check(J*(-s.I*X)-(-s.I*X)*J-2*s.I*Z)
    # rho=r**2, r'=s0*r/2, t=c/r**2
    out = s.Matrix([-(s0*B+c*z/r**2+m*F)/2,
                    (B*s.conjugate(m)-s0*F)/2])
    check(r*out+s0*r*s.Matrix([B, F])/2-
          (K*r*s.Matrix([B, F])-c*z*e1/(2*r)))
    x, y = s.symbols("x y")
    U = s.Matrix([[x, -s.conjugate(y)], [y, s.conjugate(x)]])
    check(U.H*U-(x*s.conjugate(x)+y*s.conjugate(y))*I)


def slots():
    u, gamma = s.symbols("u gamma", real=True)
    # Verify the moment construction on two exact polynomial windows.
    # The text uses smooth interior bumps. These fixtures vanish at both ends.
    for left, right in ((0, s.S.Half), (s.S.Half, 1)):
        raw = (u-left)**4*(right-u)**4
        moment = lambda f: s.integrate(f, (u, left, right))
        h = raw/moment(raw)
        f = 2*gamma*(h+moment(u*h)*h.diff(u))
        check(moment(f)-2*gamma)
        check(moment(u*f))
        check(f.subs(u, left))
        check(f.subs(u, right))
        # Weighted potential increments agree in either slot.
        check(moment((1+u)*f)/s.sqrt(2)-s.sqrt(2)*gamma)
        check(moment(f)/s.sqrt(2)-s.sqrt(2)*gamma)
    t = 1+u
    m = s.symbols("m", real=True)
    check(-t*((1/t).diff(u)+(2/t**2+m*m)/2)+t*m*m/2)
    check(s.integrate(1/(2*t**s.Rational(3, 2)), (u, 0, 1))-(1-1/s.sqrt(2)))


def orders_and_spin():
    a = s.Symbol("a", real=True)
    c, h = s.cos(a), s.sin(a)
    U1 = c*I+h*J
    U2 = c*I-s.I*h*X
    check(U1.diff(a)-J*U1)
    check(U2.diff(a)+s.I*X*U2)
    for U, sign in ((U2*U1, 1), (U1*U2, -1)):
        check(U.H*U-I)
        check(U-(c*c*I+c*h*(J-s.I*X)-sign*s.I*h*h*Z))
        check(s.im((-U*e1)[0])-sign*h*h)
    t = s.Symbol("t", positive=True)
    r, v, g = s.symbols("r v g", real=True)
    C = s.diag(t, 1)
    G = C.T*C
    Gu = s.diag(2*t, 0)
    Gv = C.T*(g*I+(r*Z+v*X)/s.sqrt(t))*C
    # H148 curvature in the orthonormal frame.
    A, B = G.inv()*Gu, G.inv()*Gv
    curvature = -C*(A*B-B*A)*C.inv()/4
    check(curvature-v*J/(2*t**s.Rational(3, 2)))
    check(curvature[1, 0]-Gv[0, 1]/(2*t*t))
    for strength, bound in ((1, s.Rational(1, 8)), (1/s.sqrt(2), (2-s.sqrt(2))/8)):
        check((strength-1+1/s.sqrt(2))/(4*s.sqrt(2))-bound)


def native_return():
    # Two arbitrary SU(2) matrices. The two norm relations are imposed below.
    a, b, c, d, u, v, w, x = s.symbols("a b c d u v w x", real=True)
    def unit(a, b, c, d):
        return s.Matrix([[a+s.I*b, -c+s.I*d], [c+s.I*d, a-s.I*b]])
    A, B = unit(a, b, c, d), unit(u, v, w, x)
    nA, nB = a*a+b*b+c*c+d*d, u*u+v*v+w*w+x*x
    check(A.H*A-nA*I)
    check(B.H*B-nB*I)
    D, P = A-B, B.H*A
    chi = (1-P.trace()/2)/2
    check(P+P.H-P.trace()*I)
    correction = nA+nB-2
    check(D.H*D-(4*chi+correction)*I)
    check(D*D.H-(4*chi+correction)*I)
    e2 = I[:, 1]
    # The affine shifts are unrelated, but each cancels in its own comparison.
    m, n = s.symbols("m n", real=True)
    def L(eta):
        return (s.im((A*eta)[0]+s.I*m)-m-s.im((B*eta)[0]+s.I*n)+n)/(4*s.sqrt(2))
    check(8*sum(L(h)**2 for h in [e1, s.I*e1, e2, s.I*e2])-chi-correction/4)
    # exp(log(1+v) H(-1)/2) has diagonal entries (1/sqrt(t), sqrt(t)).
    t = s.Symbol("t", positive=True)
    check(s.sqrt(t)*s.diag(1/s.sqrt(t), s.sqrt(t))-s.diag(1, t))
    # Ordered pulse cell and identity reference in the common frame.
    g = s.Symbol("g", real=True)
    co, si = (1-g*g)/(1+g*g), 2*g/(1+g*g)
    R, S = co*I+si*J, co*I-s.I*si*X
    loop = S.H*R.H*S*R
    check(loop-(R*S).H*(S*R))
    check((R.H*S).trace()/2-co**2)
    check(S*R-R*S+2*s.I*si**2*Z)
    defect = (1-loop.trace()/2)/2
    check(defect-si**4)
    for U, sign in ((S*R, 1), (R*S, -1)):
        spin = s.im((-U*e1)[0])/(4*s.sqrt(2))
        check(spin-sign*si**2/(4*s.sqrt(2)))
        check(32*spin**2-defect)
    # Compare the actual two Cayley vectors with QG-R1 R7.
    dx, dy = [(2*(I-Q)*(I+Q).inv()).applyfunc(s.cancel) for Q in (R, S)]
    def gram(A, B):
        return -(A*B).trace()/2
    area2 = gram(dx, dx)*gram(dy, dy)-gram(dx, dy)**2
    check(gram(dx, dy))
    check(area2-16*s.cancel(si/(1+co))**4)
    check(s.cancel(area2*(1+co)**4/16-defect))
    check(loop.subs(g, 1)+I)
    check(area2.subs(g, 1)-16)


def binary_probe():
    # Rational parametrization of the unit circle keeps the overlap exact.
    t = s.Symbol("t", real=True)
    c, h = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    R, S = c*I+h*J, c*I-s.I*h*X
    psi = s.Matrix([1, (1+s.I)/s.sqrt(2)])/s.sqrt(2)
    check(psi.H*psi-s.eye(1))
    check((X+Y)*psi-s.sqrt(2)*psi)
    relative = (S*R).H*(R*S)
    check(relative.trace()/2-1+2*h**4)
    check((psi.H*relative*psi)[0]-1+2*h**4)
    check(relative.subs(t, 1)+I)
    check(1-2*(1/s.sqrt(2))**2)


if __name__ == "__main__":
    for test in (transport, slots, orders_and_spin, native_return, binary_probe):
        test()
        print("PASS H255", test.__name__)
