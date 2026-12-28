"""Exact native ordered gain, finite modes, area and current controls."""

from itertools import product

import sympy as sp


def check_zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.simplify(entry) == 0 for entry in entries), value


I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
P = sp.Matrix([[0, 1], [1, 0]])
Ax, Ay = sp.diag(1, -1)/sp.sqrt(2), -P/sp.sqrt(2)
r1, r2, s1, s2 = sp.symbols("r1 r2 s1 s2", real=True)
r, s = sp.Matrix([r1, r2]), sp.Matrix([s1, s2])
w, mu = r1*s2-r2*s1, r.dot(s)/2
Ar, As = r1*Ax + r2*Ay, s1*Ax + s2*Ay
check_zero(Ax*Ay - Ay*Ax - J)
check_zero(Ar*As - mu*I - w*J/2)
check_zero((J*Ar*As + (J*Ar*As).T)/2 + w*I/2)
check_zero((J*As*Ar + (J*As*Ar).T)/2 - w*I/2)

# Generate the unit packet from the listed source amplitudes and check
# its trace spectrum. Complex-conjugate partners carry half weights.
u, v = sp.symbols("u v", real=True)
eta = {1: 1, 4: -1}
spectrum = {}
amplitude_sum = 0
for n, m in product(eta, repeat=2):
    ky = 2*sp.sqrt(n*m)
    kx = m - n
    weight = -sp.Rational(eta[n]*eta[m], 9)
    assert abs(kx)+ky <= 8 and ky.is_integer
    Ds = []
    for sign in (1, -1):
        D = sp.Matrix([[1, sign*sp.sqrt(sp.Rational(m, n))],
                       [sign*sp.sqrt(sp.Rational(n, m)), 1]])/2
        Ds.append(D)
        check_zero(D*((n+m)*I/sp.sqrt(2) + kx*Ax + sign*ky*Ay))
        amplitude_sum += abs(weight)*sp.sqrt(sp.trace(D.T*D))
    check_zero(Ds[0] + Ds[1] - I)
    spectrum[n, m] = weight/2
    spectrum[-n, -m] = weight/2
check_zero(amplitude_sum - 1)
F = sum(c*sp.cos(n*u+m*v) for (n, m), c in spectrum.items())
check_zero(F.subs(v, 0))
check_zero(F.subs(u, 0))
origin = {u: 0, v: 0}
check_zero(F.diff(u, v).subs(origin) - 1)
check_zero(F.diff(u, u, v).subs(origin))
check_zero(F.diff(u, v, v).subs(origin))

A = sp.Matrix.hstack(r, sp.zeros(2, 1))
B = sp.Matrix.hstack(sp.zeros(2, 1), s)
Gu, Gv = A.T+A, B.T+B
check_zero(-(Gu*Gv-Gv*Gu)/4 - mu*J)
# Independent full determinant formula for arbitrary scalar mixer and
# independently marked incident sine amplitudes.
su, sv, f, L = sp.symbols("su sv f L", real=True)
C = I + su*A + sv*B + L*f*I
defect = w*su*sv + L*f*(2+r1*su+s2*sv) + L**2*f**2
check_zero(C.det() - 1 - r1*su - s2*sv - defect)
# Taylor polynomials to total degree three. F=uv+O(degree 4).
defect3 = defect.subs({su:u-u**3/6, sv:v-v**3/6, f:u*v})
for gain, expected_area, expected_exchange in [
    (-w/2, 0, -2*w), (w/2, 2*w, 2*w)
]:
    X = gain*I
    gram_uv = X + X.T + A.T*B + B.T*A
    # The two pure wrong-channel Gram derivatives vanish on the axes.
    Ku = sp.sqrt(2)*gram_uv[0,0]
    Kv = sp.sqrt(2)*gram_uv[1,1]
    check_zero((Ku+Kv)/sp.sqrt(2) - expected_exchange)
    current_defect = defect3.subs(L, gain)
    check_zero(current_defect.diff(u,v).subs(origin) - expected_area)
    check_zero(current_defect.diff(u,u,v).subs(origin) - 2*gain*r1)
    check_zero(current_defect.diff(u,v,v).subs(origin) - 2*gain*s2)
# The terminal (8,8) coefficient of F^2 cannot cancel against any
# lower term. Check convolution directly, retaining both frequency signs.
coeff88 = sum(c*spectrum.get((8-n, 8-m), 0) for (n,m),c in spectrum.items())
check_zero(coeff88 - sp.Rational(1, 324))
assert not any((8-dx,8-dy) in spectrum
               for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)])

print("H228 exact: ordered native gain, all torus waves, area and spin,")
print("current-order reversal, third derivatives and terminal Fourier control pass.")
