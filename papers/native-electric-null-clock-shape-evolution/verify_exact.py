"""Algebra and finite matrix checks for the fixed-flux null clock."""

import sympy as sp

alpha, beta, u, v = sp.symbols("alpha beta u v", real=True)
pu, pv, pa, pb = sp.symbols("pu pv pa pb", real=True)
k, ell = sp.symbols("k ell", real=True, nonzero=True)
kap = sp.symbols("kappa", positive=True)
null_map = sp.Matrix([alpha-beta/2, alpha+beta/2])
jac = null_map.jacobian([alpha, beta])
assert jac.T * sp.Matrix([pu, pv]) == sp.Matrix([pu+pv, (pv-pu)/2])
assert (jac.T).inv() * sp.Matrix([pa, pb]) == sp.Matrix([pa/2-pb, pa/2+pb])
assert jac*sp.Matrix([1, 2]) == sp.Matrix([0, 2])
assert sp.expand(-(pu+pv)**2 + 4*((pv-pu)/2)**2) == -4*pu*pv
assert sp.simplify((2*alpha-beta).subs({alpha:(u+v)/2, beta:v-u}) - 2*u) == 0
b = sp.Function("B")(u)
C = -4*pu*pv+b
h = 3*kap*sp.exp(-(u+v)/2)*C/4
assert -sp.diff(C, v) == 0
assert sp.simplify(-sp.diff(h, v)-h/2) == 0
assert sp.diff(C, pu) == -4*pv
print("Canonical momenta, cyclic symmetry and original weak bracket passed")

f = sp.Function("f")(u,v)
du = lambda expr: sp.diff(expr,u)
dv = lambda expr: sp.diff(expr,v)
dalpha = lambda expr: du(expr)+dv(expr)
dbeta = lambda expr: (-du(expr)+dv(expr))/2
assert sp.expand(dalpha(dalpha(f))-4*dbeta(dbeta(f))-4*du(dv(f))) == 0
V = sp.exp(2*u/3)
differential = lambda expr: 4*du(dv(expr))+V*expr
assert sp.simplify(differential(dv(f))-dv(differential(f))) == 0
phi = sp.Function("phi")(u)
wave = sp.exp(sp.I*k*v)*phi
assert sp.simplify(differential(wave)/sp.exp(sp.I*k*v)
                   - (4*sp.I*k*sp.diff(phi,u)+V*phi)) == 0
assert sp.solve(4*sp.I*k*sp.Symbol("z")+V*phi, sp.Symbol("z"))[0]*sp.I == -V*phi/(4*k)
print("Null kinetic normalization, commuting translation and Fourier sign passed")

# Exact noncommuting finite-shape test; unitary evolution demands skew-adjoint
# instantaneous derivative even when shape Hamiltonians at different u differ.
kin = sp.Matrix([[3, 1],[1, 2]])
potential = sp.diag(1,2)
assert (kin-sp.eye(2)/3).is_positive_definite and potential.is_positive_definite
shape = kin + V*potential
assert kin*potential != potential*kin
generator = sp.I*shape/(4*k)
assert sp.simplify(generator.H + generator) == sp.zeros(2)
assert shape.subs(u, 0).det() == 15
# For a scalar shape eigenvalue in the fixed generator symbol.
mass = sp.symbols("mass", positive=True)
omega = sp.sqrt(ell**2+mass)
kv = (ell-omega)/2
nu = -(ell+omega)/2
assert sp.simplify(-4*kv*nu + mass) == 0
# The positive spatial measure dβ=2dy fixes a factor two on u=constant.
jv = sp.I * (sp.I*k - (-sp.I*k))
assert 2*jv == -4*k
assert sp.simplify((omega-ell)*(omega+ell) - mass) == 0
print("Shape-generator sign, vacuum dispersion and null-current normalization passed")
