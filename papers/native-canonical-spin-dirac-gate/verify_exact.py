"""Exact symbolic checks for QG-H174's canonical spin and loop gates."""

import sympy as sp

A, kappa, Pi, n, j = sp.symbols("A kappa Pi n j", positive=True)
g11, g12, g22, p11, p12, p22 = sp.symbols(
    "g11 g12 g22 p11 p12 p22", real=True
)
v11, v12, v22 = sp.symbols("v11 v12 v22", real=True)
G = sp.Matrix([[g11, g12], [g12, g22]])
P = sp.Matrix([[p11, p12], [p12, p22]])
Gx = sp.Matrix([[v11, v12], [v12, v22]])
rho = sp.sqrt(G.det())
traceP = sp.trace(G*P)
traceP2 = sp.trace((G*P)**2)
kin = 2*kappa*(A**2*Pi**2+traceP2
               -(A*Pi+traceP)**2/2)/(sp.sqrt(A)*rho)

# Off-diagonal canonical component has symplectic weight two.
Gdot_from_h = sp.Matrix([
    [sp.diff(kin, p11), sp.diff(kin, p12)/2],
    [sp.diff(kin, p12)/2, sp.diff(kin, p22)],
])
Gdot = 4*kappa*(G*P*G-(A*Pi+traceP)*G/2)/(sp.sqrt(A)*rho)
assert all(sp.simplify(v) == 0 for v in Gdot_from_h-Gdot)

C1 = G.inv()*Gdot
Sx = G.inv()*Gx
Rtx = -(C1*Sx-Sx*C1)/4
assert all(sp.simplify(v) == 0 for v in Rtx.T*G+G*Rtx)

# Under x'=chi(x), the scalar C1 and area-normalized spin survive,
# while the coordinate curvature density has inverse-Jacobian weight.
An = A/j**2
Pin = P/j
Piin = j*Pi
rhon = rho
Tn = sp.trace(G*Pin)
C1n = 4*kappa*(Pin*G-(An*Piin+Tn)*sp.eye(2)/2)/(
    sp.sqrt(An)*rhon
)
assert all(sp.simplify(v) == 0 for v in C1n-C1)
Rnew = -(C1n*(Sx/j)-(Sx/j)*C1n)/4
assert all(sp.simplify(v) == 0 for v in Rnew-Rtx/j)
assert all(sp.simplify(v) == 0 for v in Rnew/sp.sqrt(An)-Rtx/sp.sqrt(A))

# H170's two exactly constrained branches give ±2κβ σ'(x) at every x,
# not only where G=I; metric conjugation converts to the frame J.
s, ds, beta = sp.symbols("s ds beta", real=True)
L = sp.Matrix([[0, 1], [1, 0]])
Kd = sp.diag(1, -1)
J = sp.Matrix([[0, -1], [1, 0]])
Ge = sp.Matrix([[sp.cosh(s), sp.sinh(s)],
                [sp.sinh(s), sp.cosh(s)]])
Gi2 = sp.Matrix([[sp.cosh(s/2), -sp.sinh(s/2)],
                 [-sp.sinh(s/2), sp.cosh(s/2)]])
Ghalf = sp.Matrix([[sp.cosh(s/2), sp.sinh(s/2)],
                   [sp.sinh(s/2), sp.cosh(s/2)]])
assert sp.simplify(Ge.det()-1) == 0
for sign in (1, -1):
    Pe = Gi2*(sp.eye(2)+sign*beta*Kd)*Gi2
    te = sp.simplify(sp.trace(Ge*Pe))
    ue = sp.simplify(sp.trace((Ge*Pe)**2))
    assert te == 2
    assert sp.simplify(ue-2*(1+beta**2)) == 0
    assert sp.simplify(sp.trace(Pe*(ds*Ge*L))) == 0  # D_x=0
    # κ variable; A=rho=1, Π=3, N=1.
    Ce = 4*kappa*(Pe*Ge-(3+te)*sp.eye(2)/2)
    Se = ds*L
    Re = -(Ce*Se-Se*Ce)/4
    frameR = Ghalf*Re*Gi2
    assert all(sp.simplify(v) == 0
               for v in frameR-sign*2*kappa*beta*ds*J)
    f = -sp.trace(J*frameR)/2
    assert sp.simplify(f-sign*2*kappa*beta*ds) == 0
    E = 3-4*beta**2-ds**2/4
    hG = 2*kappa*(9+ue-(3+te)**2/2)+ds**2/(4*kappa)
    # H170's exact constrained pair is specialized to κ=1.
    assert sp.simplify((hG+E).subs(kappa, 1)) == 0
assert 3-4*sp.Rational(1,4)**2-sp.Rational(1,4)**2/4 == sp.Rational(175,64)

x, xi, N, hat, ax = sp.symbols("x xi N hat ax", cls=sp.Function)
xx = sp.symbols("xx", real=True)
xif, nf, hf, af = xi(xx), N(xx), hat(xx), ax(xx)
f1 = sp.sqrt(af)*hf
delta_sqrtA = sp.diff(xif*sp.sqrt(af), xx)
delta_f1 = sp.simplify(delta_sqrtA*hf+sp.sqrt(af)*xif*sp.diff(hf,xx))
assert sp.simplify(delta_f1-sp.diff(xif*f1, xx)) == 0
delta_fixed_N = nf*delta_f1
assert sp.simplify(delta_fixed_N
                   -(sp.diff(xif*nf*f1, xx)-xif*sp.diff(nf,xx)*f1)) == 0

tau, x0, width = sp.symbols("tau x0 width", real=True)
for sign in (1, -1):
    fbranch = sign*sp.cos(xx)/8
    assert sp.diff(fbranch, xx).subs(xx, sp.pi/2) == -sign*sp.Rational(1, 8)
    theta = -sign*tau*(sp.sin(x0+width)-sp.sin(x0))/8
    assert sp.diff(theta, x0).subs({x0: 0, width: sp.pi/2}) == sign*tau/8

# Cartan's formula on an arbitrary base two-form F=f(t,x)dt∧dx:
# for X=ξ(t,x)∂x, i_X F=−ξ f dt and d(i_X F)=∂x(ξ f)dt∧dx.
tt = sp.symbols("tt")
fn = sp.Function("f")(tt, xx)
xit = sp.Function("xi")(tt, xx)
lie = xit*sp.diff(fn, xx)+fn*sp.diff(xit, xx)
boundary_density = sp.diff(xit*fn, xx)
assert sp.simplify(lie-boundary_density) == 0

print("H174 canonical spin, spatial weights, ±Dirac witness, loop boundary: passed")
