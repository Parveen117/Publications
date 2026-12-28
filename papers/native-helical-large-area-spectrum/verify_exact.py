"""Finite symbolic checks of H239, without diagonalization or spectral fitting."""

import sympy as sp


def zero(expr):
    assert sp.simplify(sp.expand_trig(expr)) == 0, expr


r, R, eta, nu, rho, delta, n = sp.symbols("r R eta nu rho delta n", positive=True)
m = sp.symbols("m", integer=True)
# Removing the first derivative by the positive square root of the measure
# density gives p'/2+p²/4; add the angular multiplication in each geometry.
p_h = sp.coth(r)
p_e = 1/r
eff_h = sp.diff(p_h, r)/2+p_h**2/4 + m**2/sp.sinh(r)**2
eff_e = sp.diff(p_e, r)/2+p_e**2/4 + m**2/r**2
corr = sp.Rational(1,4)+(m**2-sp.Rational(1,4))*(sp.sinh(r)**-2-r**-2)
zero(eff_h-eff_e-corr)
zero(sp.limit(sp.sinh(r)**-2-r**-2,r,0)+sp.Rational(1,3))
x = sp.symbols("x", nonnegative=True)
square = delta*rho**2*nu**2*x**2/2-rho*eta*nu*n*x/2+eta**2*n**2/(8*delta)
zero(square-(2*delta*rho*nu*x-eta*n)**2/(8*delta))

# Polynomial-Gaussian radial modes of the tangent oscillator at eta=nu=1.
for weight in range(4):
    for degree in range(3):
        f = R**weight*sp.assoc_laguerre(degree, weight, R**2)*sp.exp(-R**2/2)
        h_f = -(sp.diff(f,R,2)+sp.diff(f,R)/R-weight**2*f/R**2)/2 + R**2*f/2
        zero(h_f-(2*degree+weight+1)*f)

# The lowest physical weight is unique for each even n; degeneracies from
# both angular signs are retained in the higher levels.
for num in range(0, 9, 2):
    levels = [sp.Rational(num+3,2)+2*d+sp.Rational(abs(ell),2)
              for ell in range(-num,num+1,2) for d in range(5)]
    assert levels.count(min(levels)) == 1
    assert min(levels) == sp.Rational(num+3,2)

k, kap, t = sp.symbols("k kap t", positive=True, real=True)
y = sp.symbols("y", positive=True)
rate = k/(eta*kap)
for orient in (-1,1):
    characteristic = 1/(1+sp.I*sp.pi*t*orient*eta*kap)
    for power in range(6):
        moment = sp.integrate((-sp.pi*orient*k*y)**power*rate*sp.exp(-rate*y),
                              (y,0,sp.oo))
        zero(moment-sp.factorial(power)*(-sp.pi*orient*eta*kap)**power)
        zero(sp.diff(characteristic,t,power).subs(t,0)-sp.I**power*moment)
zero(sp.limit(rho*(sp.cosh(R/sp.sqrt(rho))-1),rho,sp.oo)-R**2/2)
# Outgoing logarithmic phase: in the equal circular occupation, the two
# transfers have squared matrix elements j(j+1) each, where n=2j.
j, h, lam = sp.symbols("j h lam", real=True, nonzero=True)
zero(2*j*(j+1)-(2*j)*(2*j+2)/2)
v2mean = eta**2/6 + eta*nu*(n+1)/4*(eta/nu) + nu**2/6*2*(eta/nu)**2
v1g1 = -eta*nu/4*(eta/nu)*n*(n+2)/2
zero(h*(v2mean+v1g1)-lam/2-(h*eta**2*(6-n**2)/8-lam/2))
zero(sp.limit(corr,r,0)-(1-m**2)/3)

# Full order-1/rho residual on the vacuum example eta=nu=h=1, lam=-1.
# Strip the common Gaussian: Hosc-E0 acts by the radial polynomial operator.
poly2 = -R**4/24 + (-sp.Rational(7,24)-sp.I/4)*R**2 + sp.Rational(3,8)+sp.I/4
res2 = -(sp.diff(poly2,R,2)+sp.diff(poly2,R)/R)/2+R*sp.diff(poly2,R)
v2poly = sp.Rational(1,6)+R**2/4+R**4/6
dil = -sp.I*(1-R**2)/2
zero(res2+v2poly+dil+sp.Rational(1,2)-sp.Rational(5,4))
zero(sp.integrate(2*R*sp.exp(-R**2)*poly2,(R,0,sp.oo)))
print("H239 passed: spectrum, signed angle, outgoing logarithmic phase and residual.")
