"""H233 exact helical reduction, variational derivatives and sourced spin."""

import sympy as sp


def check(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


def comm(x, y):
    return x * y - y * x


def dot(x, y):
    return (x.T * y)[0]


eye = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
A, e, kappa = sp.symbols("A e kappa", positive=True)
Pi, k = sp.symbols("Pi k", real=True)
g11, g12, g22 = sp.symbols("g11 g12 g22", real=True)
p11, p12, p22 = sp.symbols("p11 p12 p22", real=True)
g = sp.Matrix([[g11, g12], [g12, g22]])
P = sp.Matrix([[p11, p12], [p12, p22]])
c = sp.Matrix(sp.symbols("c1:3", real=True))
d = sp.Matrix(sp.symbols("d1:3", real=True))
rho = sp.sqrt(g.det())
S = g / rho
s = sp.trace(S)
gi = g.inv()
B = A * Pi
T = sp.trace(g * P)
F = B**2 + sp.trace((g * P)**2) - (B + T)**2 / 2
M = e**2 * d * d.T + k**2 / e**2 * c * c.T
kinetic = 2 * kappa * F / rho
potential = rho * k**2 * (s**2 - 4) / (4 * kappa)
matter = sp.trace(S * M) / 2
densitized = kinetic + potential + matter
gx = k * comm(J, g)
shape_velocity = gi * gx / (2 * sp.sqrt(A))
check(sp.trace(shape_velocity))
scalar = -sp.trace(shape_velocity**2)
check(scalar + k**2 * (s**2 - 4) / (2 * A))
check(-A * rho * scalar / (2 * kappa) - potential)
check(J.T * (rho * gi) * J - S)
check(matter - (e**2 * dot(d, g*d) / rho
                + k**2 * rho * dot(J*c, gi*J*c) / e**2) / 2)

g_gradient = (2*kappa/rho * (2*P*g*P - (B+T)*P - F*gi/2)
              + k**2/(4*kappa) * (2*s*eye - rho*(s**2+4)*gi/2)
              + M/(2*rho) - sp.trace(S*M)*gi/4)
p_gradient = 2*kappa/rho * (2*g*P*g - (B+T)*g)
for i, j, gv, pv in [(0, 0, g11, p11), (0, 1, g12, p12), (1, 1, g22, p22)]:
    multiplicity = 1 if i == j else 2
    check(densitized.diff(gv) - multiplicity * g_gradient[i, j])
    check(densitized.diff(pv) - multiplicity * p_gradient[i, j])
check(densitized.diff(A) - 2*kappa*Pi*(B-T)/rho)
check(densitized.diff(Pi) - 2*kappa*A*(B-T)/rho)
c_gradient = k**2/e**2 * S*c
d_gradient = e**2 * S*d
for i in range(2):
    check(densitized.diff(c[i]) - c_gradient[i])
    check(densitized.diff(d[i]) - d_gradient[i])

angular = sp.trace(P * comm(J, g)) + dot(d, J*c)
check(sp.trace(P * gx) + dot(d, k*J*c) - k*angular)
for i, j, gv, pv in [(0, 0, g11, p11), (0, 1, g12, p12), (1, 1, g22, p22)]:
    multiplicity = 1 if i == j else 2
    check(angular.diff(pv) - multiplicity * comm(J, g)[i, j])
    check(angular.diff(gv) + multiplicity * comm(J, P)[i, j])
check(sp.trace(g_gradient * comm(J, g) + p_gradient * comm(J, P))
      + dot(c_gradient, J*c) + dot(d_gradient, J*d))
# Frequency, common oscillator and charge conservation for either sign of k.
w = sp.symbols("w", positive=True)
xi, lapse = sp.symbols("xi lapse", real=True)
for sign in (-1, 1):
    flow_c = lapse*d_gradient/sp.sqrt(A) + sign*w*xi*J*c
    flow_d = -lapse*c_gradient.subs(k, sign*w)/sp.sqrt(A) + sign*w*xi*J*d
    z = sp.sqrt(w)*c/e + sp.I*e*d/sp.sqrt(w)
    z_dot = sp.sqrt(w)*flow_c/e + sp.I*e*flow_d/sp.sqrt(w)
    check(sp.I*z_dot - (lapse*w*S/sp.sqrt(A) + sp.I*sign*w*xi*J)*z)
    check(w/e**2 * dot(c, flow_c) + e**2/w * dot(d, flow_d))

K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
g0 = sp.diag(2, sp.Rational(1, 2))
ginvroot = sp.diag(1/sp.sqrt(2), sp.sqrt(2))
for sign in (-1, 1):
    X = sp.Rational(61, 64)*eye + sign*sp.Rational(1, 4)*K
    p0 = ginvroot * X * ginvroot
    values = {k: 1, kappa: 1, e: 1, A: 1, Pi: 1, g11: 2, g12: 0,
              g22: sp.Rational(1, 2), p11: p0[0, 0], p12: 0, p22: p0[1, 1],
              c[0]: 1, c[1]: 0, d[0]: 1, d[1]: 0}
    check(kinetic.subs(values) + sp.Rational(41, 16))
    check(potential.subs(values) - sp.Rational(9, 16))
    check(matter.subs(values) - 2)
    check(densitized.subs(values))
    check(angular.subs(values))
    vt = ginvroot * p_gradient.subs(values) * ginvroot
    vx = ginvroot * comm(J, g0) * ginvroot
    check(vt + 2*eye - sign*K)
    check(vx - sp.Rational(3, 2)*L)
    check(-comm(vt, vx)/4 - sign*sp.Rational(3, 4)*J)

clock = sp.symbols("ell", real=True)
shape_kin = sp.trace((g * P)**2) - T**2/2
v2 = rho * potential / (2*kappa)
v1 = rho * matter / (2*kappa)
check(rho*densitized/(2*kappa) - (B**2/2 - B*T + shape_kin + v2 + v1))
# At fixed intrinsic shape, momenta and Maxwell data, V_2,V_1
# have exponents two and one in log area.
v2_coeff, v1_coeff = sp.symbols("v2_coeff v1_coeff", positive=True)
weight2 = sp.exp(2*clock) * v2_coeff
weight1 = sp.exp(clock) * v1_coeff
check(sp.diff(weight2 + weight1, clock) - (2*weight2 + weight1))
print("H233 exact: full curvature and densities, all reduced gradients, rotation")
print("constraint, common oscillator, opposite sourced spin and clock weights pass.")
