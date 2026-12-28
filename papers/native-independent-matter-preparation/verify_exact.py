"""Exact controls for H217's separate-preparation obstruction and comparison."""
import sympy as sp


def check(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


alpha, beta, a1, a2, b1, b2, x1, x2, y1, y2 = sp.symbols(
    "alpha beta a1 a2 b1 b2 x1 x2 y1 y2", real=True)
I = sp.eye(2)
swap = sp.Matrix([[0, 1], [1, 0]])
A = sp.Matrix([[1, 0], [alpha, 0]])
B = sp.Matrix([[0, beta], [0, 1]])
U, V = A+A.T, B+B.T
f, k = sp.Matrix([x1,x2]), sp.Matrix([y1,y2])
stress = f*k.T + k*f.T - f.dot(k)*I
mixed_gram = -stress - (U+V)/2 + (U*V+V*U)/2
H = mixed_gram - A.T*B - B.T*A
check(H + (1-alpha*beta)*I + stress + (alpha+beta)*swap/2)
complex_product = (x1+sp.I*x2)*(y1+sp.I*y2)
check(stress[0, 0]+sp.I*stress[0, 1]-complex_product)
def target(a,b):
    return -sp.I*(a+b)/2


tab = sp.Matrix([[target(a,b) for b in (b1,b2)] for a in (a1,a2)])
check(tab.det() - (a1-a2)*(b1-b2)/4)
check((sp.Matrix([x1,x2])*sp.Matrix([[y1,y2]])).det())
s = sp.symbols("s", positive=True)
settings = tab.subs({a1:-s,a2:s,b1:-s,b2:s})
R = sp.I*s*sp.Matrix([[1,1],[-1,-1]])/2
check(R.det())
check(settings.H*settings-s**2*I)
for entry in (R-settings):
    check(entry*sp.conjugate(entry)-s**2/4)

r = sp.symbols("r", positive=True)
F = sp.Matrix([alpha/sp.sqrt(2*r),sp.sqrt(r/2)])
K = -sp.I*sp.Matrix([sp.sqrt(r/2),beta/sp.sqrt(2*r)])
check(F.dot(K)-target(alpha,beta))
Ef, Ek = (F.H*F)[0], (K.H*K)[0]
check(Ef-(alpha**2+r**2)/(2*r))
check(Ek-(beta**2+r**2)/(2*r))
m, M = sp.symbols("m M", positive=True)
ratio = Ef/alpha
for end in (m,M):
    check(ratio.subs({alpha:end,r:sp.sqrt(m*M)})-(m+M)/(2*sp.sqrt(m*M)))

# Axis constraint at arbitrary area, with summed incident strength E.
u, du, ddu, E = sp.symbols("u du ddu E", nonzero=True)
rad = 1+u
for axis, shear in [(I+u*A,alpha), (I+u*B,beta)]:
    G = axis.T*axis
    Kaxis = G.inv()*G.diff(u)*du
    check(sp.trace(Kaxis**2)/4-(1+shear**2/2)*(du/rad)**2)
    Mi = -ddu/du - shear**2*du/(2*rad)-E*rad*du
    ell_i = du/rad
    check(-(ddu/rad-ell_i**2)-Mi*ell_i-sp.trace(Kaxis**2)/4-E*du**2)

print("H217 passed: mixed Gram spread, four-setting rank, two species and optimal focusing.")
