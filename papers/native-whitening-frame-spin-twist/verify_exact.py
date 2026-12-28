"""Exact H225 checks for the signed spin twist and rotating-frame stiffness."""
import sympy as sp


def zero(m):
    return m.applyfunc(sp.simplify) == sp.zeros(*m.shape)


chi, u, w = sp.symbols("chi chi_rate v_rate", real=True)
v = sp.symbols("v", positive=True)
E = sp.Matrix([[1, 0], [chi, v]]) / sp.sqrt(v)
S = sp.Matrix([[1, chi], [chi, chi**2+v**2]])/v
J = sp.Matrix([[0, -1], [1, 0]])
rate = lambda matrix: u*matrix.diff(chi) + w*matrix.diff(v)
assert zero(E*E.T - S)
gamma0 = sp.simplify(E.inv()*rate(E))
assert zero((gamma0-gamma0.T)/2 - (u/(2*v))*J)
assert sp.simplify(-sp.diff(1/(2*v),v) - 1/(2*v**2)) == 0
sym = (gamma0+gamma0.T)/2
shape_speed_sq = sp.trace((S.inv()*rate(S))**2)/2
assert zero(sym**2-shape_speed_sq*sp.eye(2)/4)

q = sp.symbols("q", positive=True)  # q=exp(2s)
k, kappa, lam = sp.symbols("k kappa lam", real=True)
D = sp.diag(sp.sqrt(q), 1/sp.sqrt(q))
C = kappa*D.inv()*J*D
c2, c4, s4 = (q+1/q)/2, (q**2+q**-2)/2, (q**2-q**-2)/2
assert zero((C-C.T)/2-kappa*c2*J)
P = sp.I*k*sp.eye(2)+C
B = sp.simplify(P.H*P)
assert zero(B.H-B)
assert sp.factor(B.det() - (k**2-kappa**2)**2) == 0
mid = k**2+kappa**2*c4
spread = kappa**4*s4**2 + 4*k**2*kappa**2*c2**2
assert sp.factor((B-lam*sp.eye(2)).det() - ((lam-mid)**2-spread)) == 0
assert sp.simplify(c2.subs(q,2)-1) == sp.Rational(1,4)
assert sp.simplify(c2.subs(q,3+2*sp.sqrt(2))-1) == 2
assert sp.simplify(P.det().subs(k,kappa)) == 0
# One turn at constant speed. L times integrated trace U equals 2π² sinh²(2s).
theta = sp.pi*(c2-1)
cost = 2*sp.pi**2*((q-1/q)/2)**2
assert sp.factor(cost - 2*theta**2 - 4*sp.pi*theta) == 0
print("PASS: shape connection, half-area sign, speed, rotating-family twist and spectrum")
