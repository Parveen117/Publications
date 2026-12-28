"""Exact controls for H231's Gaussian doublet comparisons and triangle."""

import sympy as sp


def equal(left, right):
    delta = left - right
    entries = list(delta) if isinstance(delta, sp.MatrixBase) else [delta]
    assert all(sp.simplify(value) == 0 for value in entries), delta


I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
x, y = sp.symbols("x y", real=True)
v, w, c = sp.symbols("v w c", positive=True)


def shape(chi, height):
    return sp.Matrix([[1, chi], [chi, chi**2 + height**2]]) / height


S, T = shape(x, v), shape(y, w)
M = S.inv()*T
source_precision = c*(S.inv()+T.inv())
covariance = source_precision.inv()
equal(S.det(), 1)
equal(T.det(), 1)
equal((S.inv()+T.inv()).det(), 2+sp.trace(M))
# Divide the full projected linear map by its positive scalar 2d.
equal(c*T.inv()*covariance, (I+M).inv())

lam = sp.symbols("lam", positive=True)
d_sq = 4/(2+lam+1/lam)
equal((2*sp.sqrt(lam)/(1+lam))**2, d_sq)
equal(2*sp.sqrt(1/lam)/(1+1/lam), 2*sp.sqrt(lam)/(1+lam))
# Reciprocal eigenvalues also give a polynomial formula for M^(-1/2).
equal((I+M.inv())**2, (2+sp.trace(M))*M.inv())

vertices = (I, shape(1, 1), shape(0, 2))
return_matrix = I
projection_product = I
attenuation = sp.S.One
for source, target in zip(vertices, vertices[1:]+vertices[:1]):
    m = source.inv()*target
    denominator = 2+sp.trace(m)
    d = 2/sp.sqrt(denominator)
    unitary = (I+m.inv())/sp.sqrt(denominator)
    projected = 2*d*target.inv()*(source.inv()+target.inv()).inv()
    equal(unitary.T*target*unitary, source)
    equal(projected, d**2*unitary)
    equal(projected.T*target*projected, d**4*source)
    equal((I+m)/sp.sqrt(denominator)*unitary, I)
    return_matrix = sp.simplify(unitary*return_matrix)
    projection_product = sp.simplify(projected*projection_product)
    attenuation *= d**2

U = sp.Matrix([[7, 1], [-1, 7]])/sp.sqrt(50)
equal(return_matrix, U)
equal(U.T*U, I)
equal(attenuation, sp.Rational(128, 225))
equal(attenuation**2, sp.Rational(16384, 50625))
equal(projection_product, attenuation*U)
# Reversing each oriented step and composition reverses the rotation.
reverse = I
for source, target in ((vertices[0], vertices[2]), (vertices[2], vertices[1]),
                       (vertices[1], vertices[0])):
    m = source.inv()*target
    reverse = (I+m.inv())/sp.sqrt(2+sp.trace(m))*reverse
equal(reverse, U.T)

# Independent area check using the hyperbolic cosine law.
equal_sides = sp.Rational(3, 2)
base = sp.Rational(5, 4)
cos_A = (equal_sides*base-equal_sides)/sp.sqrt((equal_sides**2-1)*(base**2-1))
cos_B = (equal_sides**2-base)/(equal_sides**2-1)
equal(cos_A, 1/sp.sqrt(5))
equal(cos_B, sp.Rational(4, 5))
tan_A = sp.sqrt(1-cos_A**2)/cos_A
tan_half_B = sp.sqrt(1-cos_B**2)/(1+cos_B)
equal((tan_A+tan_half_B)/(1-tan_A*tan_half_B), 7)

# Signed linear analyzer and circular-quadrature controls.
e1, e2 = I[:, 0], I[:, 1]
for sign, probability in [(1, sp.Rational(9, 25)), (-1, sp.Rational(16, 25))]:
    analyzer = (e1 + sign*e2)/sp.sqrt(2)
    equal((analyzer.T*U*e1)[0]**2, probability)
helicity = (e1-sp.I*e2)/sp.sqrt(2)
equal(J*helicity, sp.I*helicity)
amplitude = (helicity.H*projection_product*helicity)[0]
equal(amplitude, attenuation*(7-sp.I)/sp.sqrt(50))
arm = sp.Matrix([1, amplitude])/sp.sqrt(1+attenuation**2)
pauli_x = sp.Matrix([[0, 1], [1, 0]])
pauli_y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
equal((arm.H*pauli_x*arm)[0], 2*sp.re(amplitude)/(1+attenuation**2))
equal((arm.H*pauli_y*arm)[0], 2*sp.im(amplitude)/(1+attenuation**2))

s = sp.symbols("s", real=True)
equal(sp.diff(1-1/sp.cosh(s/2)**2, s, 2).subs(s, 0)/2, sp.Rational(1, 4))
print("H231 exact: Gaussian cross-Gram, two equal singular values, oriented")
print("triangle, success probability, signed quadratures and vacuum metric pass.")
