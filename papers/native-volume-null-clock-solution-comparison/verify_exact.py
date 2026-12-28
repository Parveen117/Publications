"""Exact mass-shell, Hilbert-weight and graph-variation controls for H188."""

import sympy as sp

ell, y, t = sp.symbols("ell y t", real=True)
mu, p, x = sp.symbols("mu p x", positive=True)
k = -p
eta = mu/(4*k)
ell_of_k = k-eta
omega_of_k = -k-eta
jac = -sp.diff(ell_of_k, p)
assert sp.simplify(omega_of_k**2-ell_of_k**2-mu) == 0
assert sp.simplify((ell_of_k-omega_of_k)/2 - k) == 0
assert sp.simplify(jac - omega_of_k/p) == 0
assert sp.simplify(eta*(t-y)+k*(t+y) - (-omega_of_k*t+ell_of_k*y)) == 0
assert sp.simplify(4*p*jac**2 - 4*omega_of_k*jac) == 0

omega = sp.sqrt(ell**2 + mu)
raw_k = (ell-omega)/2
assert sp.simplify(sp.diff(raw_k,ell) + raw_k/omega) == 0
raw_jac = -omega/raw_k
assert sp.limit(raw_jac.subs(ell,x)/(4*x**2/mu), x, sp.oo) == 1
assert sp.limit(raw_jac.subs(ell,-x), x, sp.oo) == 1
for amplitude_power, kg_exponent, packet_exponent in (
        (sp.Rational(-5,4), -sp.Rational(3,2), -sp.Rational(1,2)),
        (sp.Rational(-3,4), -sp.Rational(1,2), -sp.Rational(3,2))):
    packet_weight_power = 2 if amplitude_power == -sp.Rational(5,4) else 0
    assert 1 + 2*amplitude_power == kg_exponent
    assert packet_weight_power + 2*amplitude_power == packet_exponent
print("Vacuum phase, bijective dispersion, Jacobian, KG isometry and two tail tests passed")

# Graph-defect algebra: a derivative D of translations is skew-adjoint.
# This finite example tests the cancellation, not a finite-dimensional
# representation of translation of a strictly increasing positive potential.
K = sp.Matrix([[3,1],[1,2]])
D = sp.Matrix([[0,2],[-2,0]])
I2, O = sp.eye(2), sp.zeros(2)
H = K**2
null_variation = D.row_join(I2).col_join((-H).row_join(D))
graph = I2.col_join(-sp.I*K)
test_graph = (sp.I*K).row_join(I2)
assert sp.simplify(test_graph * null_variation * graph - sp.I*(K*D - D*K)) == O
assert K*D != D*K

# Independent positive-family test. The matrix square-root derivative solves
# K X + X K = gamma W. Its integral formula has positive sign even when
# W fails to commute with H and hence cannot be differentiated as a scalar.
K = sp.diag(2,3)
W = sp.Matrix([[1,sp.Rational(1,2)],[sp.Rational(1,2),2]])
gamma = sp.Rational(2,3)
assert W.is_positive_definite and (K**2 - W - I2/3).is_positive_definite
assert K*W != W*K
z = sp.symbols("z", positive=True)
X = sp.zeros(2)
for i in range(2):
    for j in range(2):
        integrand = 2*z**2/((z**2+K[i,i]**2)*(z**2+K[j,j]**2))
        integral = sp.integrate(integrand, (z,0,sp.oo))
        X[i,j] = sp.simplify(gamma*W[i,j]*integral/sp.pi)
assert X.is_positive_definite and K*X+X*K == gamma*W
print("Weak graph-defect sign and noncommuting positive square-root derivative passed")
