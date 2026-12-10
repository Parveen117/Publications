"""Exact H235 controls for the marked helical spatial loop and its readouts."""

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    for entry in entries:
        assert sp.simplify(sp.trigsimp(entry)) == 0, entry


r = sp.symbols("r", positive=True)
k = sp.symbols("k", nonzero=True, integer=True)
eta, hbar, coupling = sp.symbols("eta hbar kappa", positive=True)
u = sp.symbols("u", real=True)
J = sp.Matrix([[0, -1], [1, 0]])
D = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
S = sp.diag(sp.exp(r), sp.exp(-r))
# The shape angle phi is twice the rotation of the principal eigenline.
Sr = S.diff(r)
Sphi = (J*S - S*J)/2
Mr, Mphi = S.inv()*Sr, S.inv()*Sphi
J_metric = sp.Matrix([[0, -sp.exp(-r)], [sp.exp(r), 0]])
curvature = -(Mr*Mphi - Mphi*Mr)/4
check_zero((curvature - sp.sinh(r)*J_metric/2).applyfunc(lambda a: a.rewrite(sp.exp)))
speed2 = sp.trace((2*k*Mphi)**2)/2
check_zero((speed2 - 4*k**2*sp.sinh(r)**2).rewrite(sp.exp))
check_zero(J.T*S.inv()*J - S)

theta = -2*sp.pi*k*(sp.cosh(r) - 1)
check_zero(theta.diff(r) + 2*sp.pi*k*sp.sinh(r))
assert theta.subs(r, 0) == 0
assert sp.exp(-2*sp.pi*sp.I*(sp.Rational(5, 4)-1)) == -sp.I
assert sp.exp(-2*sp.pi*sp.I*(2-1)) == 1

W = sp.exp(sp.I*theta)
Wc = sp.exp(-sp.I*theta)
f = sp.Function("f")(r)
V = sp.Function("V")(r)


def B(value):
    return -eta**2*(value.diff(r, 2) + sp.coth(r)*value.diff(r))/2 + V*value


# Directly expand the symmetric double commutator. All first
# derivatives and all radial multiplication potentials cancel.
double = Wc*B(W*f) + W*B(Wc*f) - 2*B(f)
check_zero(double - eta**2*theta.diff(r)**2*f)
Vhel = sp.exp(2*u)*k**2*sp.sinh(r)**2/(2*coupling**2)
check_zero((eta**2*theta.diff(r)**2).subs(eta, hbar/(2*sp.pi))
           - 2*coupling**2*hbar**2*sp.exp(-2*u)*Vhel)
check_zero(sp.diff(W, r).subs(r, 0))

angle, chi = sp.symbols("angle chi", real=True)


def rot(x):
    return sp.Matrix([[sp.cos(x), -sp.sin(x)], [sp.sin(x), sp.cos(x)]])


Q = rot(angle)*D*rot(angle).T
c = sp.Matrix([sp.cos(chi), sp.sin(chi)])
check_zero((c.T*Q*c)[0] - sp.cos(2*(chi-angle)))
check_zero((c.T*J*Q*c)[0] - sp.sin(2*(chi-angle)))
check_zero(J*Q - (J*Q).T)
check_zero(rot(sp.pi)*Q*rot(sp.pi).T - Q)
check_zero(rot(sp.pi)*c + c)

# In basis |2,0>, |1,1>, |0,2> of the co-rotated two-particle fiber.
relative_cos = sp.diag(2, 0, -2)
relative_sin = sp.sqrt(2)*sp.Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
for sign in (1, -1):
    state = sp.Matrix([sp.Rational(1, 2), sign/sp.sqrt(2), sp.Rational(1, 2)])
    check_zero(state.dot(state)-1)
    check_zero(relative_sin*state - sign*2*state)
    check_zero(state.dot(relative_cos*state))
# Every scalar geometric Fourier weight is even under a half turn.
# D=0 therefore requires even matter angular weight, hence even N.
for N in range(10):
    momenta = range(-N, N+1, 2)
    for ell in momenta:
        assert (ell % 2 == 0) == (N % 2 == 0)
        assert any(2*m + ell == 0 for m in range(-N, N+1)) == (N % 2 == 0)

print("H235 exact: spatial curvature sign, winding and clock energy response,")
print("relative polarization, even two-particle analyzers and odd gate pass.")
