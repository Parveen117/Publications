"""Exact finite controls for H230; analytic tail/energy conclusions are proved in text."""

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(sp.expand_complex(x)) == 0 for x in entries), value


n, T, q, k = sp.symbols("n T q k", positive=True)
g00, g01, g10 = sp.symbols("g00 g01 g10", real=True)
G = sp.Matrix([[g00, g01], [g10, -g00]])
A = (G-G.T)/2
B = (G+G.T)/2
I = sp.eye(2)
zero = sp.zeros(2)
# Real canonical dynamics in the scaled quadratures (sqrt(n)b,p/sqrt(n)).
real_generator = (-G).row_join(n*T*I).col_join((-n*T*I).row_join(G.T))
complex_change = I.row_join(sp.I*I).col_join(I.row_join(-sp.I*I))
complex_generator = complex_change*real_generator*complex_change.inv()
expected = (-sp.I*n*T*I-A).row_join(-B).col_join((-B).row_join(sp.I*n*T*I-A))
check_zero(complex_generator-expected)
canonical = zero.row_join(I).col_join((-I).row_join(zero))
check_zero(real_generator*canonical+canonical*real_generator.T)
check_zero(B.T-B)

# Exact constant-rate evolution. c,s represent cos(lambda dt),sin(lambda dt)/lambda.
rate, omega, c, s = sp.symbols("g omega c s", real=True)
Jd = sp.diag(1, -1)
M = (-sp.I*omega*I).row_join(-rate*Jd).col_join((-rate*Jd).row_join(sp.I*omega*I))
check_zero(M*M-(rate**2-omega**2)*sp.eye(4))
alpha = (c-sp.I*omega*s)*I
beta = -rate*s*Jd
check_zero(alpha*alpha.H-beta*beta.H-(c**2+(omega**2-rate**2)*s**2)*I)
check_zero(2*sp.trace(beta.H*beta)-4*rate**2*s**2)

# Exact mixed complex frame/squeeze: alpha and beta have no common real diagonal basis.
rot = sp.Matrix([[sp.Rational(3,5), -sp.Rational(4,5)],
                 [sp.Rational(4,5), sp.Rational(3,5)]])
u = rot*sp.diag(1,sp.I)
v = sp.diag(sp.I, 1)
ch = sp.diag(sp.Rational(5,4), sp.Rational(5,3))
sh = sp.diag(sp.Rational(3,4), sp.Rational(4,3))
alpha = u*ch*v
beta = u*sh*v.conjugate()
check_zero(alpha*alpha.H-beta*beta.H-I)
check_zero(alpha*beta.T-beta*alpha.T)
check_zero(alpha.H*alpha-beta.T*beta.conjugate()-I)
x = -alpha.conjugate().inv()*beta.conjugate()
check_zero(alpha+beta*x-alpha.H.inv())
assert alpha*beta != beta*alpha
check_zero((I+beta*beta.H).det()-(ch.det())**2)

# Marked one-particle vector: vacuum production plus stimulated contribution.
f = sp.Matrix([sp.Rational(3,5), 4*sp.I/5])
one_particle_excess = (f.H*(alpha.H*alpha-I)*f)[0] + (
    f.T*beta.H*beta*f.conjugate())[0]
check_zero(one_particle_excess-2*(beta*f.conjugate()).norm()**2)

# In the Cholesky half-plane frame O' = -J chi'/(2v) O.
vroot, chi, vrate, chirate = sp.symbols("vroot chi vrate chirate", real=True,
                                         nonzero=True)
E = sp.Matrix([[1/vroot,0],[chi/vroot,vroot]])
gamma = E.inv()*(E.diff(vroot)*vrate+E.diff(chi)*chirate)
J = sp.Matrix([[0,-1],[1,0]])
check_zero((gamma-gamma.T)/2 - chirate*J/(2*vroot**2))
print("H230 passed: moving-frame signs, exact ramp, projection, occupations and spin.")
