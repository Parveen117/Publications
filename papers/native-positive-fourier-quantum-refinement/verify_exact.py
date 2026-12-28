"""Exact controls for H213. General positivity and domain proofs are written."""

import sympy as sp


eps, z = sp.symbols("eps z", positive=True)
hbar = sp.symbols("hbar", positive=True)
pi = sp.pi

# Constant full positive metric and both contributions to the inverse-square
# integral. The means make the width homogeneous under common metric scaling.
A = eps
G = eps * sp.eye(2)
h = sp.sqrt(A**2 + sp.trace(G**2))
normalized = G / h
integral = 1 + 2 * pi * ((A / h) ** -2 + sp.trace(normalized**-2))
width = sp.simplify(h / (4 * integral))
assert sp.simplify(integral - (1 + 18 * pi)) == 0
assert sp.simplify(width - sp.sqrt(3) * eps / (4 * (1 + 18 * pi))) == 0
assert sp.simplify(eps * sp.diff(sp.log(width), eps)) == 1
assert sp.sqrt(3) < 2 and 1 + 18 * pi > 1
assert sp.simplify(2 * width / eps - sp.sqrt(3) / (2 * (1 + 18 * pi))) == 0

# Simultaneous Fourier rotation preserves point values at a shifted
# rational circle point and the coefficient energy used in the width.
rot = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5)],
                 [sp.Rational(4, 5), sp.Rational(3, 5)]])
assert rot.T * rot == sp.eye(2)
R = sp.Matrix([[sp.Rational(5, 13), -sp.Rational(12, 13)],
               [sp.Rational(12, 13), sp.Rational(5, 13)]])
axis = sp.Matrix([1, 0])
for n in range(1, 5):
    pair = sp.Matrix([2 * n + 3, n - 2])
    translated = (rot.T ** n) * pair
    assert translated.dot(translated) == pair.dot(pair)
    assert translated.dot((R**n) * axis) == pair.dot(((R * rot)**n) * axis)
    assert pair.dot(pair) - pair.dot(rot**n * axis)**2 == pair.dot(
        rot**n * sp.Matrix([0, 1])
    )**2

# Differential scaling identity and orthogonal derivative on a radial shape.
r, scale = sp.symbols("r scale", positive=True)
dimension = 8
shape = sp.Function("b")
w = r / scale
spectator = scale**(-dimension // 2) * shape(w)
dilation = w * sp.diff(shape(z), z).subs(z, w)
dilation += (dimension // 2) * shape(w)
assert sp.simplify(scale * spectator.diff(scale)
                   + scale**(-dimension // 2) * dilation) == 0

# A compact H^1 radial polynomial is an algebraic control for the integrals
# underlying the smooth construction. The arbitrary sphere area cancels.
b = (1 - r**2)**4
db = r * b.diff(r) + dimension * b / 2


def radial_integral(f):
    return sp.integrate(sp.expand(f * r**(dimension - 1)), (r, 0, 1))

norm2 = radial_integral(b**2)
assert radial_integral(b * db) == 0
dilation_cost = radial_integral(db**2) / norm2
derivative_cost = radial_integral(b.diff(r)**2) / norm2
assert dilation_cost > 0 and derivative_cost > 0
assert sp.simplify(
    radial_integral(sp.diff(r**dimension * b**2, r) / r**(dimension - 1))
) == 0
# Normalization at every low datum is the exact Jacobian cancellation.
assert sp.simplify(scale**dimension * (scale**(-dimension // 2))**2) == 1

# Representative Hessian compression with genuinely varying width. The
# scalar derivative is perpendicular to the normalized spectator. Its Gram
# is rank one even with dependence on two independent low coordinates.
x, y = sp.symbols("x y", positive=True)
test_width = x * y / (x + y)
hvec = sp.Matrix([sp.diff(sp.log(test_width), q) for q in (x, y)])
correction = hbar**2 * dilation_cost * hvec * hvec.T
assert sp.simplify(correction.det()) == 0
assert sp.simplify(sp.Matrix([x, y]).dot(hvec)) == 1
assert sp.simplify((sp.Matrix([[x, y]]) * correction * sp.Matrix([x, y]))[0]
                   - hbar**2 * dilation_cost) == 0
# On the shrinking constant cone, the chosen shell realizes the 1/eps²
# momentum-square scale also forced by support and one-dimensional CCR.
per_coordinate = derivative_cost * hbar**2 / (dimension * width**2)
assert sp.simplify(sp.diff(eps**2 * per_coordinate, eps)) == 0
assert sp.simplify(per_coordinate - hbar**2 / (16 * pi * eps**2)).is_positive

# Independent expansion: average the power-series monomials by the zero
# Fourier coefficient of cos(x)^k. Terms up to degree eight match (8).
long_r, cosx = sp.symbols("long_r cosx", real=True)
series = sp.series((1 + long_r * cosx)**(-sp.Rational(1, 2)), long_r, 0, 9).removeO()
averaged = 0
for j in range(0, 9, 2):
    cmoment = sp.binomial(j, j//2) / 2**j
    averaged += series.coeff(long_r, j).coeff(cosx, j) * cmoment * long_r**j
assert averaged.coeff(long_r, 2) == sp.Rational(3, 16)
assert averaged.coeff(long_r, 4) == sp.Rational(105, 1024)
for j in range(5):
    assert averaged.coeff(long_r, 2*j) == sp.binomial(4*j, 2*j) * sp.binomial(
        2*j, j
    ) / 4**(3*j)

# The complete old constant Maxwell principal trace equals e² at flat data.
e2, g1, g2, longitudinal = sp.symbols("e2 g1 g2 longitudinal", positive=True)
gmat = sp.diag(g1, g2)
constant_trace = sp.trace(e2 * gmat / (2 * sp.sqrt(longitudinal * gmat.det())))
assert sp.simplify(constant_trace.subs({longitudinal: 1, g1: 1, g2: 1}) - e2) == 0
transverse = constant_trace * sp.sqrt(longitudinal) / e2
assert sp.simplify(transverse**2 - 1 - (g1-g2)**2 / (4*g1*g2)) == 0
# For a radial profile in dimension eight, each selected pair receives 2/8
# of each total radial moment. The resulting lower product is at least one
# in units of hbar², as required by the two-coordinate integration by parts.
radial_second = radial_integral(r**2 * b**2) / norm2
selected_second = 2 * radial_second / dimension
selected_gradient = 2 * derivative_cost / dimension
assert selected_second * selected_gradient >= 1

print("H213 exact positive-chart refinements, momentum forms and principal mismatch pass.")
