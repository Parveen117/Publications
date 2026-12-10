"""Finite exact algebraic controls for H232's rotor and polarized doublet."""

import sympy as sp


# Construct Pᵀ C Q in the original Cartesian oscillator ladder basis.
# Starting on the first excitation reaches at most three total quanta in
# one angular action, so levels 0..3 per Cartesian coordinate are exact here.
size = 4
a = sp.SparseMatrix(size, size, {(j-1, j): sp.sqrt(j) for j in range(1, size)})
q = (a+a.T)/sp.sqrt(2)
p = (a-a.T)/(sp.I*sp.sqrt(2))
i = sp.eye(size)
q1, q2 = sp.kronecker_product(q, i), sp.kronecker_product(i, q)
p1, p2 = sp.kronecker_product(p, i), sp.kronecker_product(i, p)
u = sp.symbols("u", positive=True)
c, d = (u + 1/u)/2, (u - 1/u)/2
angular = -p1*q2/u + u*p2*q1
vac_col = sp.eye(size**2)[:, 0]
axes = [sp.kronecker_product(a.T, i)*vac_col,
        sp.kronecker_product(i, a.T)*vac_col]
basis = sp.Matrix.hstack(*[(axes[0]-sp.I*sigma*axes[1])/sp.sqrt(2)
                            for sigma in (1,-1)])
def reduced(m):
    return (basis.H*m*basis).applyfunc(sp.simplify)

assert basis.H*basis == sp.eye(2)
assert (reduced(angular) - sp.diag(-c,c)).applyfunc(sp.simplify).is_zero_matrix
outside = sp.eye(size**2) - basis*basis.H
assert (reduced(angular*outside*angular)-2*d**2*sp.eye(2)).applyfunc(sp.simplify).is_zero_matrix
m = sp.symbols("m", real=True)
shifted = m*sp.eye(size**2)-angular
assert (reduced(shifted**2) - sp.diag((m+c)**2+2*d**2,(m-c)**2+2*d**2)
        ).applyfunc(sp.simplify).is_zero_matrix

# Co-rotation shifts the total angular generator by the matter angular
# generator and the residual scalar is the free rotor's phase curvature.
k, Irot, t, hbar = sp.symbols("k Irot t hbar", positive=True)
z = sp.symbols("z", real=True)
residual = ((hbar*m-z)**2/(2*Irot)-hbar**2*m**2/(2*Irot)+hbar*k*z/Irot)
assert sp.factor(residual - (-hbar*(m-k)*z/Irot+z**2/(2*Irot))) == 0
assert sp.factor(m**2-k**2-2*k*(m-k)-(m-k)**2) == 0

# Finite pointer windows, even lab momenta and localization identity.
theta = sp.symbols("theta",real=True)
assert sp.trigsimp((1-sp.cos(2*theta))/2-sp.sin(theta)**2) == 0
for bandwidth in (1,2,3,5):
    indices = list(range(-bandwidth,bandwidth+1))
    alpha = sp.pi/(2*(bandwidth+1))
    w = [sp.sin((j+bandwidth+1)*alpha)/sp.sqrt(bandwidth+1) for j in indices]
    assert sp.simplify(sp.expand(sum(x**2 for x in w)-1)) == 0
    overlap = sum(w[j]*w[j+1] for j in range(len(w)-1))
    assert sp.simplify(sp.expand(overlap - sp.cos(alpha))) == 0
    odd = 2*bandwidth+1
    assert all((odd+2*j)%2 == 1 and (odd+2*j+1)%2 == 0 for j in indices)
    assert sp.simplify(sp.expand(sum(j*x**2 for j,x in zip(indices,w)))) == 0

# Check the error powers and traversal times without replacing T by a fixed
# time. B is dimensionless inertia and k,D are power laws before rounding.
for kpow, expected_rate, tpow, energy_pow in (
    (sp.Rational(3,4), -sp.Rational(1,4), sp.Rational(1,4), sp.Rational(1,2)),
    (sp.Rational(1,2), -sp.Rational(1,6), sp.Rational(1,2), 0),
):
    dpow = kpow/3
    assert max(2*dpow-kpow, dpow-kpow, -kpow, -dpow, kpow-1) == expected_rate
    assert 1-kpow == tpow and 2*kpow-1 == energy_pow

print("H232 exact recoil compression, rotor localization and growing-duration scale checks pass.")
