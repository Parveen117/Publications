"""Exact H227 rotating-frame, circular-channel and finite-readout controls."""

import sympy as sp


n, omega, kappa, rate, time = sp.symbols("n omega kappa rate time", real=True)
u = sp.symbols("u", positive=True)   # u = exp(2*s)
I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
L = sp.Matrix([[0, 1], [1, 0]])
cs = (u + 1/u)/2
sn = (u - 1/u)/2
root = sp.diag(sp.sqrt(u), 1/sp.sqrt(u))
C = root.inv() * J * root
assert (C-cs*J-sn*L).applyfunc(sp.simplify).is_zero_matrix
assert sp.simplify(cs**2-sn**2) == 1
# Independent full canonical flow in ordered variables (Q1,Q2,P1,P2).
flow = (-omega*C).row_join(n*I).col_join((-n*I).row_join(omega*C.T))
sympl = sp.zeros(2).row_join(I).col_join((-I).row_join(sp.zeros(2)))
assert (flow.T*sympl + sympl*flow).is_zero_matrix
for sign in (1, -1):
    eps = sp.Matrix([1, -sp.I*sign])/sp.sqrt(2)
    assert J*eps == sp.I*sign*eps and L*eps.conjugate() == sp.I*sign*eps
    coeff = eps.H.row_join(sp.I*eps.H)
    k, b = n+sign*omega*cs, sign*omega*sn
    expected = -sp.I*k*coeff - sp.I*b*coeff.conjugate()
    assert (coeff*flow - expected).applyfunc(sp.simplify).is_zero_matrix
    system = sp.Matrix([[-sp.I*k, -sp.I*b], [sp.I*b, sp.I*k]])
    freq2 = n**2+omega**2+2*sign*n*omega*cs
    assert (system**2 + freq2*I).applyfunc(sp.simplify).is_zero_matrix
assert sp.factor(n**2+omega**2-2*n*omega*cs - (omega-n*u)*(omega-n/u)) == 0

# Check the exact propagator against the differential equation with an
# arbitrary stable symbolic frequency. Replace w² by k²-b² at the end.
w = sp.symbols("w", positive=True)
system = sp.Matrix([[-sp.I*kappa, -sp.I*rate], [sp.I*rate, sp.I*kappa]])
propagator = sp.cos(w*time)*I + sp.sin(w*time)*system/w
residual = (propagator.diff(time)-system*propagator) * w
assert residual.applyfunc(lambda z: sp.factor(z).subs(kappa**2, w**2+rate**2).simplify()).is_zero_matrix
assert propagator.subs(time,0) == I

# Projected squeezed-vacuum survival follows from the even-level ratios.
j = sp.symbols("j", integer=True, nonnegative=True)
weight = sp.factorial(2*j) / (4**j*sp.factorial(j)**2)
assert sp.simplify(weight.subs(j,j+1)/weight - (2*j+1)/(2*j+2)) == 0
x = sp.symbols("x", real=True)
series = sp.series((1-x)**(-sp.Rational(1,2)),x,0,12).removeO()
for index in range(12):
    assert series.coeff(x,index) == weight.subs(j,index)

for m, c, target in (
    (2*sp.sqrt(3), sp.sqrt(3), (5,1)),
    (sp.sqrt(30)/2, sp.sqrt(30)/4, (4,1)),
    (sp.Integer(2), sp.Rational(19,16), (sp.sqrt(39)/2,sp.Rational(1,2))),
):
    d = sp.sqrt(c**2-1)
    assert (m-c-d).is_positive or bool(m>c+d)
    fplus, fminus = [sp.sqrt(sp.simplify(m**2+1+2*sign*m*c)) for sign in (1,-1)]
    assert (fplus,fminus)==target
    if fminus == 1:
        # The endpoint rotation is minus identity in both channels.
        lab = [-sp.cos(sp.pi*f) for f in (fplus, fminus)]
        assert lab == ([1,1] if fplus==5 else [-1,1])
        assert all(sp.sin(sp.pi*f) == 0 for f in (fplus,fminus))
    else:
        beta2 = sp.simplify((d*sp.sin(sp.pi*fminus)/fminus)**2)
        assert beta2 == sp.Rational(105,64)
        assert sp.sqrt(1+beta2)==sp.Rational(13,8)

# Derive the radius and positive orientation of the H187 hyperbolic loop in
# matrix coordinates, instead of assuming that a Euclidean angle is a spin.
r, phi = sp.symbols("r phi", real=True)
K = sp.diag(1,-1)
S = sp.cosh(r)*I + sp.sinh(r)*(sp.cos(phi)*K+sp.sin(phi)*L)
Ginv = sp.cosh(r)*I - sp.sinh(r)*(sp.cos(phi)*K+sp.sin(phi)*L)
vr, vp = [(Ginv*S.diff(v)).subs(phi,0) for v in (r,phi)]
assert sp.simplify(sp.trace(vr*vr)/2)==1
assert sp.simplify(sp.trace(vr*vp))==0
assert sp.simplify(sp.trace(vp*vp)/2 - sp.sinh(r)**2)==0
assert K*L-L*K == -2*J
print("H227 exact canonical evolution, doublet leakage, finite echoes and shape-area checks pass.")
