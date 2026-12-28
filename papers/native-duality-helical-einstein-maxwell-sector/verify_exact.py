"""H241. Exact synchronized helical Maxwell field and sourced metric response."""

import sympy as sp


def zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(sp.expand_complex(v).expand()) == 0 for v in entries), value


def comm(a, b):
    return a*b - b*a


def gram(w):
    return (w*w.H).applyfunc(sp.re)


def real_columns(w):
    return sp.Matrix.vstack(w.applyfunc(sp.re), w.applyfunc(sp.im))


def dtheta(theta, coord):
    return theta.jacobian(coord).T - theta.jacobian(coord)


I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
u = sp.Matrix(sp.symbols("u1:3", real=True))
v = sp.Matrix(sp.symbols("v1:3", real=True))
w = u + sp.I*v
coordinates = sp.Matrix.vstack(u, v)
e, a = sp.symbols("e a", positive=True)
b, n, k = sp.symbols("b n k", real=True)
S = sp.Matrix([[a, b], [b, (1+b*b)/a]])
Q = k*I-sp.I*n*J
D = sp.I*n*I+k*J
zero(Q-Q.H)
zero(Q.det() - (k*k-n*n))
zero(-J*D-Q)
zero(Q*J-D)
zero(J.T*S.inv()*J-S)
U = -sp.I*e*Q.inv()*w
zero(-J*D*U/e + sp.I*w)  # Real parts on the circle give the magnetic field.
speed, shift = sp.symbols("speed shift", real=True)
wdot = sp.I*speed*Q*S*w + shift*D*w
zero(-sp.I*e*Q.inv()*wdot-speed*e*S*w-shift*D*U)
zero(wdot+sp.I*speed*J*D*S*w-shift*D*w)
zero((wdot.H*J*w + w.H*J*wdot)[0]/(2*sp.I)-speed*k*(w.H*comm(J,S)*w)[0]/2)
zero((wdot.H*Q.inv()*w + w.H*Q.inv()*wdot)[0])

M = gram(w)
energy = (w.H*S*w)[0].expand(complex=True).simplify()/2
momentum = ((w.H*J*w)[0]/(2*sp.I)).expand(complex=True).simplify()
zero(M-u*u.T-v*v.T)
zero(energy-sp.trace(S*M)/2)
zero(momentum-(u.T*J*v)[0])
# cos and sin in the internal duality phase remain arbitrary modulo c^2+s^2=1.
c, s = sp.symbols("c s", real=True)
E, Bm = c*u - s*v, s*u + c*v
zero(E*E.T + Bm*Bm.T - (c*c+s*s)*M)
zero((E.T*J*Bm)[0] - (c*c+s*s)*momentum)

for winding in (1, 3):
    q = Q.subs({k: 2, n: winding})
    body_d = D.subs({k: 2, n: winding})
    assert set(q.eigenvals()) == {2-winding, 2+winding}
    assert all(m != 0 for m in {winding-2, winding+2})
    # Nonconstant Fourier modes integrate to zero. The constant coefficient of
    # the product of real Fourier amplitudes is the exact canonical one-form.
    field_u = -sp.I*e*q.inv()*w
    z = sp.symbols("z", positive=True)
    circ_pi = (z*w+z**-1*w.conjugate())/(2*e)
    circ_a = (z*field_u+z**-1*field_u.conjugate())/2
    canon = sp.Matrix([(circ_pi.T*circ_a.diff(x))[0].expand().coeff(z, 0)
                       for x in coordinates])
    theta = sp.Matrix([sp.im((w.H*q.inv()*w.diff(x))[0])/2
                       for x in coordinates])
    zero(theta-canon)
    omega = dtheta(theta, coordinates)
    zero(omega.det() - 1/q.det()**2)
    grad_h = sp.Matrix([energy.diff(x) for x in coordinates])
    grad_d = sp.Matrix([momentum.diff(x) for x in coordinates])
    zero(omega*real_columns(sp.I*q*S*w)-grad_h)
    zero(omega*real_columns(body_d*w)-grad_d)

# Differentiate the unreduced symmetric gravitational density at diagonal data.
A, g1, g2 = sp.symbols("A g1 g2", positive=True)
g12, p1, p2, p12, pi = sp.symbols("g12 p1 p2 p12 pi", real=True)
g = sp.Matrix([[g1, g12], [g12, g2]])
p = sp.Matrix([[p1, p12], [p12, p2]])
rho = sp.sqrt(g.det())
B = A*pi
T = sp.trace(g*p)
F = B**2 + sp.trace((g*p)**2) - (B+T)**2/2
grav_kin = 2*F/rho
curvature = rho*((sp.trace(g)/rho)**2-4)  # k=2 and kappa=1
h_m = sp.trace(g*M)/(2*rho)
h = (grav_kin+curvature+h_m)/sp.sqrt(A)
clock_kin = sp.trace((g*p)**2)-T**2/2
assert sp.simplify(rho*sp.sqrt(A)*h/2 - (
    B**2/2-B*T+clock_kin+rho*(curvature+h_m)/2)) == 0
ell, c1, c2 = sp.symbols("ell c1 c2", real=True)
v1, v2 = c1*sp.exp(ell), c2*sp.exp(2*ell)
zero((v1+v2).diff(ell)-v1-2*v2)

# Off-diagonal variations have multiplicity two in tr(P dg).
gdot12 = h.diff(p12)/2
pdot12 = -h.diff(g12)/2
# For arbitrary diagonal geometry and momentum gdot12=0; pdot12 is
# proportional to M12. These identities control all omitted diagonal rates.
diag = {g12: 0, p12: 0}
assert sp.simplify(gdot12.subs(diag)) == 0
assert sp.simplify(pdot12.subs(diag)+M[0, 1]/(2*sp.sqrt(A*g1*g2))) == 0
root_inv = sp.diag(1/sp.sqrt(2), sp.sqrt(2))
s0 = sp.diag(2, sp.Rational(1, 2))
w0 = sp.Matrix([1, 0])
for sign in (-1, 1):
    P = root_inv*(sp.Rational(9, 8)*I + sign*K/4)*root_inv
    init = {A: 1, pi: 1, g1: 2, g2: sp.Rational(1, 2),
            g12: 0, p1: P[0, 0], p2: P[1, 1], p12: 0,
            u[0]: 1, u[1]: 0, v[0]: 0, v[1]: 0}
    zero(grav_kin.subs(init) + sp.Rational(13, 4))
    zero(curvature.subs(init) - sp.Rational(9, 4))
    zero(h_m.subs(init) - 1)
    zero(h.subs(init))
    zero(sp.trace(2*P*comm(J, s0)) + momentum.subs(init))
    gdot = sp.Matrix([[h.diff(p1), gdot12], [gdot12, h.diff(p2)]])
    vt = root_inv * gdot.subs(init) * root_inv
    vx = root_inv * 2*comm(J, s0) * root_inv
    zero(vt+2*I-sign*K)
    zero(vx-3*L)
    zero(-comm(vt, vx)/4-sign*sp.Rational(3, 2)*J)
    zero(pdot12.subs(init))
    for winding in (1, 3):
        wdot0 = sp.I*Q.subs({k: 2, n: winding})*s0*w0
        mdot0 = (wdot0*w0.H + w0*wdot0.H).applyfunc(sp.re)
        zero(wdot0 - sp.Matrix([4*sp.I, 2*winding]))
        zero(mdot0 - 2*winding*L)
        clock_rate = sp.trace(s0.inv()*gdot.subs(init))/2
        ds = gdot.subs(init) - clock_rate*s0
        m0 = w0*w0.H
        zero(sp.trace(comm(J, s0)*m0))
        # k=2 and speed=1. Since d_m' vanishes, its clock second
        # derivative is its coordinate second derivative divided by ell'^2.
        d2 = sp.trace(comm(J, ds)*m0 + comm(J, s0)*mdot0)
        zero(d2-6*winding)
        zero(clock_rate+2)
        zero(-d2/clock_rate**2+sp.Rational(3,2)*winding)
        # g'12=P'12=0 and g'12 is identically zero on the diagonal.
        # Hence g''12=0. Taking one more derivative, only P''12 can
        # contribute, since the Hessian in diagonal directions vanishes.
        pdot2 = (sp.Matrix([pdot12.diff(x) for x in coordinates]).subs(init).T
                 * real_columns(wdot0))[0]
        zero(pdot2 + winding)
        zero(gdot12.diff(p12).subs(init)*pdot2+4*winding)

# Rigidity: full body stress fixes a rank-one Hermitian Gram, hence a phase.
zero(w*w.H - (M-sp.I*momentum*J))
zero((J*S)**2+I)
zero(sp.trace((S.inv()*comm(J, S))**2)-2*(sp.trace(S)**2-4))
for eps in (-1, 1):
    bnull = -eps*J*S*u
    wnull = u+sp.I*bnull
    zero(J*S*wnull-sp.I*eps*wnull)
    zero((u.T*J*bnull)[0]-eps*(wnull.H*S*wnull)[0]/2)
    zero(sp.I*S*wnull-eps*J*wnull)
    # Rotating an eigenline rotates its real complex structure by conjugation.
    zero(J*comm(J, S)-comm(J, J*S))
# Direct contraction recovers the signed gravitational momentum. Real
# coefficients remain arbitrary, including the instantaneous area derivative.
rr, kap, vel = sp.symbols("rr kap vel", positive=True)
Btrace, rhodot = sp.symbols("Btrace rhodot", real=True)
gbody = rr*S
comm_g = comm(J, gbody)
test = gbody.inv()*comm_g*gbody.inv()
body_velocity = 2*kap*vel/rr*(2*gbody*p*gbody-Btrace*gbody)
zero(sp.trace(test*body_velocity)-4*kap*vel/rr*sp.trace(p*comm_g))
for eps in (-1, 1):
    null_velocity = rhodot*S+rr*eps*vel*k*comm(J, S)
    zero(k*rr*sp.trace(test*null_velocity)/(4*kap*vel)
         -eps*rr*k*k*(sp.trace(S)**2-4)/(2*kap))

print("H241 exact: periodic field lift, stress, symplectic form and both flows;")
print("signed null rigidity, spin, marked cubic and relational clock responses pass.")
