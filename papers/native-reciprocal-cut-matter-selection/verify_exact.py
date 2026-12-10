"""Exact H216 controls for mirrored cuts, mixed cost and focusing."""

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.factor(entry) == 0 for entry in entries), value


I = sp.eye(2)
e1, e2 = I[:, 0], I[:, 1]
P = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
alpha, p, q, x, dx, ddx = sp.symbols("alpha p q x dx ddx", real=True)
A = sp.Matrix([[1, 0], [alpha, 0]])
B = sp.Matrix([[0, alpha], [0, 1]])
check_zero(B - P*A*P)
h = alpha**2 / 2

# Independent full-arc null constraints on both incoming legs.
for derivative, role, strength in [(A, e1, p), (B, e2, q)]:
    C = I + x * derivative
    G = C.T * C
    Gi = G.inv()
    ell_i = dx/(1 + x)
    ell_ii = ddx/(1 + x) - ell_i**2
    shape_rate = Gi * G.diff(x) * dx
    shear = sp.trace(shape_rate**2) / 4
    field = strength * dx * C.T * role
    Mi = -ddx/dx - h*ell_i - strength**2*(1+x)*dx
    check_zero(G.det() - (1+x)**2)
    check_zero(shear - (1+h)*ell_i**2)
    check_zero((field.T*Gi*field)[0] - strength**2*dx**2)
    check_zero(-ell_ii - Mi*ell_i - shear - strength**2*dx**2)


def interaction(C, Cu, Cv, f, k):
    G = C.T*C
    Gi = G.inv()
    U = Cu.T*C + C.T*Cu
    V = Cv.T*C + C.T*Cv
    ell_u = sp.trace(Gi*U)/2
    ell_v = sp.trace(Gi*V)/2
    W = (-(f*k.T + k*f.T - (f.T*Gi*k)[0]*G)
         - (ell_u*V + ell_v*U)/2 + (U*Gi*V + V*Gi*U)/2)
    X = C.inv().T*(W - Cu.T*Cv - Cv.T*Cu)/2
    # S^{-1} S_i = ell_i I - G_i G^{-1}, S = det(C) G^{-1}.
    mixed_field = -((ell_u*I - U*Gi)*k + (ell_v*I - V*Gi)*f)/2
    return X, mixed_field, W


X, beta_xy, W = interaction(I, A, B, p*e1, q*e2)
w = 1 - alpha**2
check_zero(W - ((alpha**2 - 1)*I + (alpha-p*q)*P))
check_zero(X + (w*I + (p*q + alpha)*P)/2)
check_zero(X.trace() + w)
check_zero(sp.trace(X.T*X) - (w**2 + (p*q + alpha)**2)/2)
# The two eigen-probes measure the mixed Gram change relative to the
# transported reference seed. Their difference is signed and linear.
H = W - A.T*B - B.T*A
check_zero(H - (X + X.T))
zp, zm = (e1 + e2)/sp.sqrt(2), (e1 - e2)/sp.sqrt(2)
check_zero((zp.T*H*zp)[0] - (zm.T*H*zm)[0] + 2*(p*q + alpha))
U, V = A + A.T, B + B.T
check_zero(-(U*V - V*U)/4 - alpha*J)
check_zero(sp.det(sp.Matrix.hstack(A[:, 0], B[:, 1])) - w)

# Normalized four-dimensional Maxwell null stresses at the corner,
# where the u,v variables have equal area slope 'a'.
a = sp.symbols("a", real=True)
g = sp.diag(-P, I)
F = sp.zeros(4)
F[0, 2], F[1, 3] = a*p, a*q
F = F - F.T
Fup = g.inv()*F*g.inv()
F2 = sum(F[i, j]*Fup[i, j] for i in range(4) for j in range(4))
stress = F*g.inv()*F.T - g*F2/4
check_zero(stress[0, 0] - a**2*p**2)
check_zero(stress[1, 1] - a**2*q**2)

# The coordinate swap conjugates the cut interaction and interchanges
# Maxwell axes on a nontrivial rational first jet.
C0 = sp.Matrix([[2, 1], [-1, 3]])
Cu0 = sp.Matrix([[2, -1], [0, 3]])
Cv0 = sp.Matrix([[1, 2], [3, -1]])
f0, k0 = sp.Matrix([3, 2]), sp.Matrix([-1, 4])
target = interaction(C0, Cu0, Cv0, f0, k0)
exchanged = interaction(P*C0*P, P*Cv0*P, P*Cu0*P, P*k0, P*f0)
check_zero(exchanged[0] - P*target[0]*P)
check_zero(exchanged[1] - P*target[1])
check_zero(exchanged[2] - P*target[2]*P)
sign_flip = interaction(C0, Cu0, Cv0, -f0, -k0)
check_zero(sign_flip[0] - target[0])
check_zero(sign_flip[1] + target[1])

# Check positive, negative and zero shear without symbolic Abs branches.
t = sp.symbols("t", positive=True)
for shear_sign in (-1, 1):
    for field_sign in (-1, 1):
        selection = {alpha: shear_sign*t**2, p: field_sign*t,
                     q: -shear_sign*field_sign*t}
        check_zero((p*q + alpha).subs(selection))
        check_zero((p**2 - q**2).subs(selection))
        check_zero((p**2 - sp.Abs(alpha)).subs(selection))
        check_zero((X + w*I/2).subs(selection))
check_zero((X + I/2).subs({alpha: 0, p: 0, q: 0}))
# Sharp cost without metric exchange; metric exchange without sharp cost.
assert (p*q + alpha).subs({alpha: 2, p: 1, q: -2}) == 0
assert (p**2 - q**2).subs({alpha: 2, p: 1, q: -2}) != 0
assert (p*q + alpha).subs({alpha: 2, p: 0, q: 0}) != 0
assert (p**2 - q**2).subs({p: 0, q: 0}) == 0

# At zero wedge the selected mixed acceleration vanishes, but a third
# cut derivative along either exchange-related axis survives.
z = sp.symbols("z", real=True)
for shear in (-1, 1):
    values = {alpha: shear, p: 1, q: -shear}
    Au = A.subs(values)
    Bv = B.subs(values)
    X0 = X.subs(values)
    check_zero(X0)
    cut, _, _ = interaction(I + z*Au, Au, Bv + z*X0, (1+z)*e1,
                            -shear*e2 + z*beta_xy.subs(values))
    check_zero(cut.diff(z).subs(z, 0)
               - sp.Matrix([[1, -shear], [-shear, -1]])/2)

# Arbitrary constant real incident vectors. Their complex product
# gives exactly the two independent components of the mixed stress.
f1, f2, k1, k2 = sp.symbols("f1 f2 k1 k2", real=True)
incident_f, incident_k = sp.Matrix([f1, f2]), sp.Matrix([k1, k2])
for derivative, polarization in [(A, incident_f), (B, incident_k)]:
    Caxis = I + x*derivative
    covector = Caxis.T*polarization
    check_zero((covector.T*(Caxis.T*Caxis).inv()*covector)[0] - polarization.dot(polarization))
real_product = f1*k1 - f2*k2
imag_product = f1*k2 + f2*k1
D = sp.diag(1, -1)
S = incident_f*incident_k.T + incident_k*incident_f.T - incident_f.dot(incident_k)*I
check_zero(S - real_product*D - imag_product*P)
Xv, _, Wv = interaction(I, A, B, incident_f, incident_k)
check_zero(2*Xv + w*I + S + alpha*P)
check_zero(2*sp.trace(Xv.T*Xv) - w**2 - real_product**2 - (imag_product + alpha)**2)
Hv = Wv - A.T*B - B.T*A
check_zero(Hv[0, 0] - Hv[1, 1] + 2*real_product)
check_zero((zp.T*Hv*zp)[0] - (zm.T*Hv*zm)[0] + 2*(imag_product + alpha))
for shear_sign in (-1, 1):
    # Squared magnitude determines |alpha|; angle remains arbitrary.
    mirror_k = -shear_sign * P * incident_f
    rotation_family = {k1: mirror_k[0], k2: mirror_k[1], alpha: shear_sign*incident_f.dot(incident_f)}
    check_zero(real_product.subs(rotation_family))
    check_zero((imag_product + alpha).subs(rotation_family))
    check_zero(incident_f.dot(incident_f) - mirror_k.dot(mirror_k))

# Direct Hodge evaluation from epsilon_{0123}=1 on a nontrivial SPD
# orbit Gram. The chosen cut has positive determinant and e^{-M}=3.
G0 = C0.T*C0
rho0 = C0.det()
assert rho0 > 0
check_zero(rho0*J*G0.inv()*C0.T - C0.T*J)
metric = sp.diag(-3*P, G0)
inverse = metric.inv()
sqrt_abs_det = 3*rho0


def two_form(cu, cv):
    form = sp.zeros(4)
    form[0, 2:4] = cu.T
    form[1, 2:4] = cv.T
    return form - form.T


def hodge(form):
    raised = inverse*form*inverse
    return sp.Matrix(4, 4, lambda i, j: sqrt_abs_det * sum(
        sp.LeviCivita(i, j, r, s)*raised[r, s] for r in range(4) for s in range(4))/2)


def maxwell_stress(form):
    up = inverse*form*inverse
    contraction = sum(form[i, j]*up[i, j] for i in range(4) for j in range(4))
    return form*inverse*form.T - metric*contraction/4


form = two_form(C0.T*incident_f, C0.T*incident_k)
dual = hodge(form)
check_zero(dual - two_form(-C0.T*J*incident_f, C0.T*J*incident_k))
check_zero(hodge(dual) + form)
full_stress = maxwell_stress(form)
check_zero(full_stress[0, 0] - incident_f.dot(incident_f))
check_zero(full_stress[1, 1] - incident_k.dot(incident_k))
check_zero(full_stress[0, 1])
check_zero(full_stress[2:4, 2:4] + C0.T*S*C0/3)
ct, st = sp.Rational(3, 5), sp.Rational(4, 5)
Rplus, Rminus = ct*I + st*J, ct*I - st*J
rotated_form = ct*form + st*dual
check_zero(rotated_form - two_form(C0.T*Rminus*incident_f, C0.T*Rplus*incident_k))
check_zero(maxwell_stress(rotated_form) - full_stress)
# Finite group controls: quarter-duality has order four, simultaneous
# sign is its square, and full orientation-preserving exchange commutes.
zero = sp.zeros(2)
exchange = zero.row_join(P).col_join(P.row_join(zero))
quarter = sp.diag(-J, J)
check_zero(quarter**2 + sp.eye(4))
check_zero(quarter**4 - sp.eye(4))
check_zero(exchange**2 - sp.eye(4))
check_zero(exchange*quarter - quarter*exchange)
check_zero(P*Rminus - Rplus*P)

print("H216 exact: reciprocal constraints, arbitrary-polarization selector,")
print("Hodge signs, duality orbit, normalized focusing and zero-wedge jets pass.")
