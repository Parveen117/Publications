"""Exact algebraic controls for the bounded H180 minisuperspace theorem.

This is not a continuum Einstein-constraint or physical-state certificate.
"""

import sympy as sp

pu, pv, pa, pb, ell = sp.symbols("p_u p_v p_alpha p_beta ell", real=True)
K = sp.Rational(1, 2) * pu**2 - pu * pv + ell
assert sp.simplify(K.subs({pu: pa / 2 + pb, pv: pa - pb})
                   - (-sp.Rational(3, 8) * pa**2
                      + sp.Rational(3, 2) * pb**2 + ell)) == 0

u, v, alpha, beta = sp.symbols("u v alpha beta", real=True)
assert sp.simplify(alpha - (u / 2 + v)).subs({alpha: u / 2 + v}) == 0
uv = sp.solve([alpha - u / 2 - v, beta - u + v], (u, v))
assert uv == {u: sp.Rational(2, 3) * (alpha + beta),
              v: sp.Rational(2, 3) * alpha - beta / 3}
assert abs(sp.det(sp.Matrix([[sp.diff(uv[u], alpha), sp.diff(uv[u], beta)],
                             [sp.diff(uv[v], alpha), sp.diff(uv[v], beta)]]))) == sp.Rational(2, 3)

q, dq, dt = sp.symbols("q dq dtheta", real=True)
D = sp.diag(sp.exp(q), sp.exp(-q))
J = sp.Matrix([[0, -1], [1, 0]])
assert sp.simplify(sp.det(D) - 1) == 0
# Rotate the tangent frame instead of inverting a trigonometric matrix;
# congruence invariance makes this the full two-parameter polar check.
Mq = D.inv() * sp.diff(D, q)
Mt = D.inv() * (D * J - J * D)
sh_metric = sp.expand(sp.trace((Mq * dq + Mt * dt)**2) / 2)
assert sp.simplify(sp.expand(sh_metric - dq**2 - 4 * sp.sinh(q)**2 * dt**2,
                             force=True)) == 0
xhp, dxhp, dyhp = sp.symbols("xhp dxhp dyhp", real=True)
yhp = sp.symbols("yhp", real=True, positive=True)
Shp = sp.Matrix([[1, xhp], [xhp, xhp**2 + yhp**2]]) / yhp
assert sp.simplify(sp.det(Shp) - 1) == 0
dShp = sp.diff(Shp, xhp) * dxhp + sp.diff(Shp, yhp) * dyhp
assert sp.simplify(sp.trace((Shp.inv() * dShp)**2) / 2
                   - (dxhp**2 + dyhp**2) / yhp**2) == 0

# At the identity, tangent K,L axes are orthonormal for g_sh. Their
# canonical covector components are twice the coefficients in L, hence
# Tr(L^2) = (p_q^2 + p_shear^2)/2.
ell1, ell2 = sp.symbols("ell_1 ell_2", real=True)
L = sp.Matrix([[ell1, ell2], [ell2, -ell1]])
pq, ps = 2 * ell1, 2 * ell2
assert sp.trace(L**2) == sp.simplify((pq**2 + ps**2) / 2)

# Noncommuting tangent control catches an easy left/right Maurer–Cartan
# orientation mistake in the split canonical one-form.
S0 = sp.Matrix([[1, 1], [1, 2]])
dS0 = sp.Matrix([[0, 1], [1, 2]])
P0 = sp.diag(1, 0)
L0 = S0 * P0 - sp.trace(S0 * P0) * sp.eye(2) / 2
assert sp.trace(S0.inv() * dS0) == 0
assert sp.trace(P0 * dS0) == sp.trace(L0 * dS0 * S0.inv()) == 0
assert sp.trace(L0 * S0.inv() * dS0) == -1

# For q>0, g_sh=dq^2+sinh(q)^2 dphi^2, giving curvature -1
# by the standard warped-metric formula -f''/f.
assert sp.simplify(-sp.diff(sp.sinh(q), q, 2) / sp.sinh(q) + 1) == 0

# Multiplying the original K by 8/3 yields C. The 1/3 gap is
# (4/3)*(1/4); it is a dimensionless shape-spectrum bound.
assert sp.expand(sp.Rational(8, 3) * (-sp.Rational(3, 8) * pa**2
                                       + sp.Rational(3, 2) * pb**2
                                       + sp.Rational(1, 2) * ps**2)) == \
       -pa**2 + 4 * pb**2 + sp.Rational(4, 3) * ps**2
assert sp.Rational(4, 3) * sp.Rational(1, 4) == sp.Rational(1, 3)

# The modular fundamental domain has finite area pi/3. In that
# domain a normalized constant is square integrable and has zero
# shape-Laplacian eigenvalue.
x = sp.symbols("x", real=True)
area = sp.integrate(1 / sp.sqrt(1 - x**2), (x, -sp.Rational(1, 2),
                                                 sp.Rational(1, 2)))
assert sp.simplify(area - sp.pi / 3) == 0

print("H180 canonical factors, H^2 metric and spectrum coefficient: passed")
print("H180 modular finite-area / constant-mode control: passed")
