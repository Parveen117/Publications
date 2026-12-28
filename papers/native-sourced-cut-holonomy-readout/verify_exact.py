"""Exact H159 jets, loop signs, trace readings and one-cut return.

Requires Python 3.12 and SymPy 1.14. The upstream H155 verifier
checks Einstein–Maxwell field equations and the analytic Goursat jet.
"""

import sympy as s


def equal(a, b):
    return all(s.simplify(x) == 0 for x in a - b)


u, v, c, lam, h, U, V = s.symbols(
    "u v c lam h U V", real=True
)
I = s.eye(2)
J = s.Matrix([[0, -1], [1, 0]])
Kd = s.diag(1, -1)
Ld = s.Matrix([[0, 1], [1, 0]])

# The H155 trace-free Taylor jets through total degree three.
G = I - 2*c*u*v*Kd - c*lam*u*u*v*Ld
assert s.simplify(G[0, 1] + c*lam*u*u*v) == 0
A = G[0, 0]
B = G[0, 1]
detG = s.factor(G.det())
wu = s.diff(B, u)/ (2*s.sqrt(detG)) - B*s.diff(A, u)/(2*A*s.sqrt(detG))
wv = s.diff(B, v)/ (2*s.sqrt(detG)) - B*s.diff(A, v)/(2*A*s.sqrt(detG))

def coeff(expr, n):
    scaled = expr.subs({u: h*U, v: h*V}, simultaneous=True)
    return s.simplify(s.series(scaled, h, 0, n+1).removeO().coeff(h, n))


assert s.simplify(coeff(wu, 2) + c*lam*U*V) == 0
assert s.simplify(coeff(wv, 2) + c*lam*U*U/2) == 0
curv = s.diff(wv, u) - s.diff(wu, v)
assert s.simplify(coeff(curv, 3) + c*c*lam*U*U*V) == 0
flux = s.integrate(-c*c*lam*u*u*v, (v, h, 2*h), (u, h, 2*h))
theta = -flux
assert s.simplify(theta - s.Rational(7, 2)*c*c*lam*h**5) == 0
print("H155 shape jet, Gram–Schmidt curvature and loop sign: passed")

# Integrate the leading exact one-form along two chronological arcs.
wu2 = -c*lam*u*v
wv2 = -c*lam*u*u/2
arcA = s.integrate(wu2.subs(v, h), (u, h, 2*h)) \
       + s.integrate(wv2.subs(u, 2*h), (v, h, 2*h))
arcB = s.integrate(wu2.subs(v, 2*h), (u, 2*h, h)) \
       + s.integrate(wv2.subs(u, h), (v, 2*h, h))
betaA = -arcA/2
betaB = -arcB/2
assert s.simplify(betaA - s.Rational(7, 4)*c*lam*h**3) == 0
assert s.simplify(betaB + s.Rational(7, 4)*c*lam*h**3) == 0

# H151's real two-by-two Clifford carrier and trace coordinates.
R = J
K = Ld
P = (I+K)/2
Q = I-P
angle = s.symbols("angle", real=True)
Rotor = lambda x: s.cos(x)*I + s.sin(x)*R
T = s.simplify(Rotor(angle/2)*K*Rotor(-angle/2))
X = s.simplify(s.trace(K*T)/2)
Y = s.simplify(s.trace(R*K*T)/2)
assert s.trigsimp(X - s.cos(angle)) == 0
assert s.trigsimp(Y - s.sin(angle)) == 0
assert s.simplify(s.series(s.cos(theta), h, 0, 11).removeO()
                  - 1 + s.Rational(49, 8)*c**4*lam**2*h**10) == 0
assert s.simplify(s.series(s.sin(theta), h, 0, 6).removeO()
                  - s.Rational(7, 2)*c*c*lam*h**5) == 0

defect = s.simplify(P*Rotor(betaB)*Q*Rotor(betaA)*P)
assert equal(defect, -s.sin(betaB)*s.sin(betaA)*P)
leading = s.Rational(49, 16)*c*c*lam*lam*h**6*P
assert equal(defect.applyfunc(lambda x: s.series(x, h, 0, 7).removeO()),
             leading)
assert equal(defect.subs(lam, 0), s.zeros(2))
flat_beta = s.symbols("flat_beta", real=True)
flat_defect = P*Rotor(flat_beta)*Q*Rotor(-flat_beta)*P
assert equal(s.trigsimp(flat_defect), s.sin(flat_beta)**2*P)
assert equal((-Rotor(angle/2))*K*(-Rotor(-angle/2)), T)
print("Spin half-angle, even/odd traces, one-cut return and flat control: passed")
