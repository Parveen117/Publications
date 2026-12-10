"""Exact controls for H222's classical brackets, kinetic bound and canonical chart."""

import sympy as sp


def zero(matrix):
    return matrix.applyfunc(sp.simplify) == sp.zeros(*matrix.shape)


x = sp.symbols("x", real=True)
N, M, f, s = [sp.Function(name)(x) for name in ("N", "M", "f", "s")]
lie = lambda a, b: a * sp.diff(b, x) - b * sp.diff(a, x)
assert sp.simplify(lie(f*N, f*M) - f**2*lie(N, M)) == 0

# Coefficients (D,C), in H170's spatial orientation, multiplying [N,M].
def bracket(left, right):
    d, c = left
    e, k = right
    return (d*e + c*k, d*k + c*e)


half = sp.Rational(1, 2)
plus, minus = (half, half), (half, -half)
assert bracket(plus, plus) == plus
assert bracket(minus, minus) == minus
assert bracket(plus, minus) == (0, 0)

# Symmetric positive determinant-one roots with unequal, nonaligned eigendirections.
E = sp.Matrix([[2, 1], [1, 1]])
F = sp.Matrix([[2, -1], [-1, 1]])
S, St = E**2, F**2
assert E.det() == F.det() == 1 and S*St != St*S
A, At, e = sp.symbols("A Atilde e", positive=True)
I = sp.eye(2)
eta = sp.zeros(2).row_join(I).col_join(I.row_join(sp.zeros(2)))


def energy(longitudinal, shape):
    return sp.diag(e**2*shape, shape.inv()/e**2) / sp.sqrt(longitudinal)


B, Bt = energy(A, S), energy(At, St)
R = F.inv()*E
T = sp.diag(R, R.inv().T)
assert zero(T.T*eta*T - eta)
assert sp.simplify(B.det() - A**-2) == 0
assert zero((eta*B)**2 - sp.eye(4)/A)
assert zero(T.T*Bt*T - sp.sqrt(A/At)*B)
assert zero(sp.sqrt(At)*T.T*Bt*T - sp.sqrt(A)*B)

# Recover the potential term by comparing densities including the exact derivative.
b = sp.Matrix([sp.Function(name)(x) for name in ("b1", "b2")])
p = sp.Matrix([sp.Function(name)(x) for name in ("p1", "p2")])
K = sp.diag(1, -1)
root = sp.diag(sp.exp(s), sp.exp(-s))
gamma = sp.diff(s,x)*K
assert zero(root.inv()*root.diff(x) - gamma)
a, pi = e*root*b, root.inv().T*p/e
covariant = b.diff(x) + gamma*b
assert sp.simplify(pi.dot(a.diff(x)) - p.dot(covariant)) == 0
assert sp.simplify(e**2*pi.dot(root**2*pi) - p.dot(p)) == 0
assert sp.simplify(a.diff(x).dot(root**-2*a.diff(x))/e**2 - covariant.dot(covariant)) == 0
potential = N*gamma**2 - (N*gamma).diff(x)
difference = N*(covariant.dot(covariant) - b.diff(x).dot(b.diff(x))) - b.dot(potential*b)
assert sp.simplify(difference - sp.diff(N*b.dot(gamma*b), x)) == 0

# h_m bracket: pair the variational derivatives after integration by parts.
def cov_d(vec):
    return vec.diff(x) + gamma*vec


integrand = N*covariant.dot(cov_d(M*p)) - M*covariant.dot(cov_d(N*p))
assert sp.simplify(integrand - lie(N, M)*p.dot(covariant)) == 0
print("PASS: densitized classical coefficients, sharp kinetic congruence and inhomogeneous energy/shift")
