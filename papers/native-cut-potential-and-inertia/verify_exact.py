"""H247. Symbolic checks for 'What fixes the motion of two cuts?'

Requires Python 3.12 and SymPy. No network calls, physical data, numerical
quadrature, time fitting, or cut-off Hamiltonian diagonalization.
"""

from collections import defaultdict

import sympy as sp

if not __debug__:
    raise RuntimeError("Run with assertions enabled, without python -O.")

R = sp.Rational
half = R(1, 2)
one = sp.Integer(1)
d, h, k, lam, kap, eta = sp.symbols('d h k lam kappa eta', real=True)
u, v = sp.symbols('u v', real=True)
C, W = sp.cos(d), sp.sin(d)


def check(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    for x in entries:
        y = sp.simplify(sp.trigsimp(x, method='fu'))
        assert y == 0, (x, y)


def order_and_contrast():
    I = sp.eye(2)
    Z, X = sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
    J = Z * X
    # Rotate the first direction to zero. Reversal is a separate protocol.
    Ha, Hb = Z, C*Z + W*X
    check(Hb**2 - I)
    check(Ha*Hb - C*I - W*J)
    diff = Ha*Hb - Hb*Ha
    check(diff - 2*W*J)
    check(diff.H*diff - 4*W**2*I)
    loop = (Ha*Hb)**2 - I
    check(loop.H*loop - diff.H*diff)
    Pa, Pb = (I+Ha)/2, (I+Hb)/2
    erased = Pa*Pb*Pa + (I-Pa)*Pb*(I-Pa)
    witness = sp.trace((I+X)/2*(Pb-erased))
    check(2*witness-W)
    check(32*kap*C*witness-2*sp.diff(4*kap*W**2,d))
    check(2*sp.trace(Pa*Pb)-1-C)
    check(16*witness**2-4*W**2)
    check(10-4*C**2-6-4*W**2)
    check((Pb-Pa)**2-sp.sin(d/2)**2*I)
    print("PASS 1  Ordered products, loop, CC2 contrast, CID-D2 cost and CT-2 chord")


def static_and_dynamics():
    a, b = sp.symbols('a b', real=True)
    f, g = sp.Function('f'), sp.Function('g')
    # Coefficient of da wedge db for f(b-a) da + g(b-a) db
    check(sp.diff(g(b-a), a)-sp.diff(f(b-a), b)
          +(sp.diff(f(d)+g(d), d)).subs(d, b-a))
    D = 4*W**2
    U, Q = kap*D, kap*D**2/4
    for cost in (U, Q):
        V = cost.subs(d, b-a)
        wa, wb = -sp.diff(V, a), -sp.diff(V, b)
        check(wa+wb)
        check(sp.diff(wb, a)-sp.diff(wa, b))
    force = sp.diff(U, d)
    check(force-8*kap*W*C)
    check((sp.diff(Q,d)/force).simplify()-2*W**2)
    check(2*force.subs(d, sp.pi/4)-8*kap)
    check(2*force.subs(d, sp.pi/2))
    check(Q.subs(d,sp.pi/4)-kap)
    check(U.subs(d,sp.pi/4)-2*kap)
    check((Q.subs(d,0)+Q.subs(d,sp.pi/2))/2-2*kap)
    F = sp.Function('F')
    z = sp.symbols('z', real=True)
    # Direct sum of the two extreme settings with weights 1-z/4 and z/4.
    check((1-z/4)*F(0)+z*F(4)/4-(F(0)+(F(4)-F(0))*z/4))
    T = (u**2+v**2+2*lam*u*v)/4
    mass = sp.hessian(T,(u,v))
    acc = 2*force/(1-lam)
    check(mass*sp.Matrix([acc,-acc])-sp.Matrix([force,-force]))
    check((u-v)*(-force)+sp.diff(T,u)*acc-sp.diff(T,v)*acc)
    print("PASS 2  Response closure, two potentials, pooled settings and reciprocal acceleration")


def cost(r, s):
    return r+s-r*s/2


def dbl(x):
    return 4*x*(1-x)


def finite_increment():
    r, s = sp.symbols('r s', real=True)
    z = cost(r,s)
    eps = cost(dbl(r),dbl(s))-dbl(z)
    check(eps-r*s*(2+4*(r+s)-7*r*s))
    check(2+4*(r+s)-7*r*s-(2+r*s+4*r*(1-s)+4*s*(1-r)))
    check(sp.sin(h)**2-dbl(sp.sin(h/2)**2))
    # Hessian on two independent axes, hence no mixed quadratic term.
    D = cost(sp.sin(h/2)**2, sp.sin(k/2)**2)
    check(sp.hessian(D,(h,k)).subs({h:0,k:0})-sp.eye(2)/2)
    x, y = sp.symbols('x y', real=True)
    check(cost(x,y)-x-y+x*y/2)
    # An exact rational non-axis pulse and a simple double-angle check.
    check(eps.subs({r:half,s:half})-R(17,16))
    # Smooth nonadditive counterexample on the two held axes.
    t = sp.symbols('t', real=True)
    r0, s0 = 3*t/4, (t/4)/(1-3*t/8)
    check(cost(r0,s0)-t)
    f = 2*sp.asin(sp.sqrt(3)*sp.sin(h/2)/2)
    g = 2*sp.asin(sp.sin(h/2)/(2*sp.sqrt(1-3*sp.sin(h/2)**2/8)))
    df, dg = [sp.diff(F,h).subs(h,0) for F in (f,g)]
    M = sp.Matrix([[df,df],[dg,-dg]])
    check(M.T*M-sp.Matrix([[1,half],[half,1]]))
    assert sp.simplify(M.det()) != 0
    print("PASS 3  Doubling identity, quadratic metric, mixed finite term and nonlinear counterexample")


def directional_bound():
    theta = sp.symbols('theta', real=True)
    pair = sp.sin(2*theta)**2+sp.sin(2*theta+2*d)**2
    check(pair-1+sp.cos(2*d)*sp.cos(4*theta+2*d))
    check(pair.subs(d,sp.pi/4)-1)
    check((sp.sin(h/2)**4/2).subs(h,sp.pi/2)-R(1,8))
    # At the H199 marked event, incoming strengths are nonzero.
    A, B = sp.symbols('A B', real=True, nonzero=True)
    m = sp.Matrix([A,0])
    n = sp.Matrix([B,B])
    norm2 = m.dot(m)*n.dot(n)
    w = sp.Matrix.hstack(m,n).det()
    spin, Kt = m.dot(n)/2, -2*w
    check((2*spin)**2+Kt**2/4-norm2)
    check((2*spin)**2/norm2-half)
    check(Kt**2/norm2-2)
    check(16*spin**2/Kt**2-1)
    print("PASS 4  Rotated direction identity and the H199/H205 normalized separation")


def inertia_readout():
    G = sp.Matrix([[1,lam],[lam,1]])
    B = G.inv()
    plus = sp.Matrix([1,1])
    minus = sp.Matrix([1,-1])
    gp = (plus.T*B*plus)[0]*eta**2
    gm = (minus.T*B*minus)[0]*eta**2
    check(gp-2*eta**2/(1+lam))
    check(gm-2*eta**2/(1-lam))
    excess = (gp+gm)/(4*eta**2)-1
    check(excess-lam**2/(1-lam**2))
    check(excess-lam**2-lam**4/(1-lam**2))
    check((gm-gp)/(gm+gp)-lam)
    check((1+gm/gp)/2 - 1/(1-lam))
    check(excess.subs(lam,sp.sqrt(2)/2)-1)
    check((1+excess)*4*(1-lam**2)-4)
    check((gm/gp).subs(lam,-sp.sqrt(2)/2)-3+2*sp.sqrt(2))
    check((gm/gp).subs(lam,sp.sqrt(2)/2)-3-2*sp.sqrt(2))
    print("PASS 5  Divergence-form inertia, exact positive excess and constant cross term")


def action_on_modes(state, V, Bp, Bm):
    # Exact action of p^T G^{-1} p + V. Each dictionary stores Fourier
    # coefficients at exp(i*k*(b-a)). Bp and Bm are the eigenvalues of
    # G^{-1} on (1,1) and (1,-1). They may also be independent controls.
    out = defaultdict(lambda: sp.Integer(0))
    for (n,m), amp in state.items():
        for j in set(V)|set(Bp)|set(Bm):
            r,s = n-j,m+j
            kinetic = eta**2*((r+s)*(n+m)*Bp.get(j,0)
                              +(r-s)*(n-m)*Bm.get(j,0))/2
            out[r,s] += amp*(kinetic+V.get(j,0))
    return dict(out)


def inner(left,right):
    return sp.simplify(sum(sp.conjugate(x)*right.get(k,0) for k,x in left.items()))


def quantum_projection():
    c0, c2, c4, z = sp.symbols('c0 c2 c4 z', real=True)
    base = {(0,0):one}
    high = {(2,-2):one}
    mix = {(0,0):1/sp.sqrt(2),(2,-2):1/sp.sqrt(2)}
    # Off-diagonal kinetic Fourier coefficient z tests cancellation.
    Bp, Bm = {0:one}, {0:one,2:z,-2:z}
    for a0,a2,a4,expected in [
            (c0,c2,c4,c4**2/2),
            (2*kap,-2*kap,0,0),
            (3*kap/2,-2*kap,kap/2,kap**2/8)]:
        V = {0:a0,2:a2*half,-2:a2*half,4:a4*half,-4:a4*half}
        def H(psi):
            return action_on_modes(psi,V,Bp,Bm)
        def E(psi):
            return inner(psi,H(psi))
        C2 = E(mix)-(E(base)+E(high))/2
        variance = inner(H(base),H(base))-E(base)**2
        check(C2-a2/2)
        check(variance-2*C2**2-expected)
    print("PASS 6  Exact zero-mode projection with nonconstant kinetic coefficients")


def phase_controls():
    for V0,V2,V4 in [(2*kap,-2*kap,0),(3*kap/2,-2*kap,kap/2)]:
        V = {0:V0,2:V2*half,-2:V2*half,4:V4*half,-4:V4*half}
        for n in (1,2):
            for sign in (1,-1):
                psi = {(n,-n):1/sp.sqrt(2),(-n,n):-sign*sp.I/sp.sqrt(2)}
                hp = action_on_modes(psi,V,{0:1/(1+lam)},{0:1/(1-lam)})
                pa = {q:eta*q[0]*amp for q,amp in psi.items()}
                rate = sp.I*(inner(hp,pa)-inner(pa,hp))/eta
                check(rate+n*sign*(V2 if n==1 else V4))
                if n==1:
                    check(rate-2*kap*sign)
    print("PASS 7  First harmonic blindness and second harmonic discrimination")


if __name__ == '__main__':
    order_and_contrast()
    static_and_dynamics()
    finite_increment()
    directional_bound()
    inertia_readout()
    quantum_projection()
    phase_controls()
