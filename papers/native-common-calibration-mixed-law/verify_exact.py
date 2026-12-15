"""H254. Exact coefficient elimination and comparison with the Gram equations."""

import sys

import sympy as sp


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")


def real(names):
    return sp.symbols(names, real=True)


def check(value):
    for x in (list(value) if isinstance(value, sp.MatrixBase) else [value]):
        assert sp.cancel(x) == 0, x


def dot(a, b):
    return sp.expand((sp.conjugate(a)*b).as_real_imag()[0])


s, t = real("s t")
components = real("z1 z2 Z1 Z2 w1 w2 W1 W2")
z, Z, w, W = (x+sp.I*y for x, y in zip(components[::2], components[1::2]))


def rotation_spaces():
    # Upper bounds from one exact rotation for arbitrary real bilinear tensors.
    R = sp.Matrix([[3, -4], [4, 3]])/5
    V = sp.diag(1, R**2, R)
    both = sp.kronecker_product(V, V)
    swap = sp.zeros(25)
    for i in range(5):
        for j in range(5):
            swap[5*i+j, 5*j+i] = 1
    for target, symmetric, count in ((sp.eye(1), True, 3), (R**2, True, 4),
                                     (R, False, 8)):
        k = target.rows
        equations = (sp.kronecker_product(sp.eye(k), both.T)
                     -sp.kronecker_product(target, sp.eye(25)))
        if symmetric:
            equations = equations.col_join(
                sp.kronecker_product(sp.eye(k), swap-sp.eye(25)))
        assert 25*k-equations.rank() == count


def self_and_area():
    a, b, h, k = real("a b h k")
    # H(shear) has diagonal difference 2(h-k) in principal axes.
    cost = a*(h+k)**2+b*(h-k)**2
    assert sp.solve([cost.expand().coeff(h*k), cost.subs({h: 1, k: 0})-1],
                    [a, b], dict=True) == [{a: sp.S.Half, b: sp.S.Half}]
    L, P, Q, dz, dw = real("L P Q dz dw")
    r = L*s*t+P*dot(z, Z)+Q*dot(w, W)
    # Free pure-axis second derivatives occur in -d_u(r/s) only.
    free = -sum(r.diff(x)*d for x, d in zip((components[0], components[4]), (dz, dw)))/s
    terms = sp.Poly(sp.expand(s*free), dz, dw, *components).coeffs()
    assert sp.solve(terms, [P, Q], dict=True) == [{P: 0, Q: 0}]
    x, y, u, v = real("x y u v")
    ell = sp.log(1+x*u+y*v)
    check(ell.diff(u, v)+ell.diff(u)*ell.diff(v))
    assert sp.solve((L*s*t+s*t), L) == [-1]


def cross(z, Z, w, W, s, t, coeffs, L=-1, twist=0):
    A, B, D, E, F, G = coeffs
    dz = A*(t*z+s*Z)+B*w*W+sp.I*twist*(t*z-s*Z)
    dw = D*t*w+E*s*W+F*z*sp.conjugate(W)+G*Z*sp.conjugate(w)
    # Derive the differentiated slope directly including s_v=L*s*t.
    su = sp.Symbol("s_u", real=True)
    mi = -su/s-s/2-(dot(z, z)+dot(w, w))/(2*s)
    dm = (mi.diff(s)*L*s*t + mi.diff(su)*L*(su*t+s*L*s*t)
          -(dot(z, dz)+dot(w, dw))/s)
    return sp.cancel(dm)


def elimination():
    unknowns = real("ar ai br bi dr di er ei fr fi gr gi")
    coeffs = [a+sp.I*b for a, b in zip(unknowns[::2], unknowns[1::2])]
    A, B, D, E, F, G = coeffs
    defect = cross(z, Z, w, W, s, t, coeffs)-cross(Z, z, W, w, t, s, coeffs)
    equations = sp.Poly(sp.cancel(s*t*defect), s, t, *components).coeffs()
    assert sp.linear_eq_to_matrix(equations, unknowns)[0].rank() == 8
    for eq in (D-E+sp.S.Half, F-G-sp.S.Half):
        equations.extend(eq.as_real_imag())
    matrix, target = sp.linear_eq_to_matrix(equations, unknowns)
    assert matrix.rank() == 12
    selected = [-1, 0, -1, 0, -1, 0, 0, 0, 1, 0, 0, 0]
    check(matrix*sp.Matrix(selected)/2-target)


def alternatives():
    L, chi = real("lambda chi")
    coeffs = [L/2, -sp.S.Half, L/2, (L+1)/2, sp.S.Half, 0]
    v = cross(z, Z, w, W, s, t, coeffs, L=L)
    check(v-cross(Z, z, W, w, t, s, coeffs, L=L))
    check(v.subs(L, -1)-(dot(z, Z)-s*t)/2)
    c = [sp.sympify(x).subs(L, -1) for x in coeffs]
    # Without interchange symmetry the same oriented addition occurs
    # in both covariant derivatives. Reverse the coefficient when relabeling.
    a = cross(z, Z, w, W, s, t, c, twist=chi)
    b = cross(Z, z, W, w, t, s, c, twist=-chi)
    check(a-b)
    check(a-v.subs(L, -1)-chi*dot(z, sp.I*Z))


def column(x):
    return sp.Matrix(x.as_real_imag())


def H(x):
    a, b = x.as_real_imag()
    return sp.Matrix([[a, b], [b, -a]])


def midpoint():
    # Work in the center frame. G(0)=I, G'(0)=U, G''(0)=V.
    a, b, c, h1, h2, h3, eps = real("a b c h1 h2 h3 eps")
    U = sp.Matrix([[a, b], [b, c]])
    V = sp.Matrix([[h1, h2], [h2, h3]])
    A, B = U/2, V/4-U**2/8
    T = sp.eye(2)+eps*A+eps**2*B
    G = sp.eye(2)+eps*U+eps**2*V/2
    defect = T*T-G
    for j in range(3):
        check(defect.diff(eps, j).subs(eps, 0))
    ell_second = sp.log(G.det()).diff(eps, 2).subs(eps, 0)/2
    pair = column(w)
    coefficient = 2*sp.trace(B)+(pair.T*pair)[0]/2
    check(coefficient-ell_second-sp.trace(A*A)-dot(w, w)/2)


def gram():
    # At the crossing choose C=I by constant marking, keeping both frame rates.
    I = sp.eye(2)
    J = sp.Matrix([[0, -1], [1, 0]])
    ou, ov = real("ou ov")
    U, V = s*I+H(z), t*I+H(Z)
    R, T = U/2+ou*J, V/2+ov*J
    f, k = column(w)/sp.sqrt(2), column(W)/sp.sqrt(2)
    dz = -(s*Z+t*z+w*W)/2+2*sp.I*ov*z
    dw = (-t*w+z*sp.conjugate(W))/2+sp.I*ov*w
    dW = (-s*W+Z*sp.conjugate(w))/2+sp.I*ou*W
    du = -s*t*I+H(dz)+T.T*U+U*T
    mk = T.T*f+column(dw)/sp.sqrt(2)
    check(mk-R.T*k-column(dW)/sp.sqrt(2))
    check(mk-(H(z)*k+H(Z)*f)/2)
    stress = f*k.T+k*f.T-(f.T*k)[0]*I
    check(du+stress+(s*V+t*U)/2-(U*V+V*U)/2)
    check(sp.trace(du-U*V)/2+s*t)
    check((dot(z, Z)-s*t)/2+s*t-sp.trace(U*V)/4)
    check((s*s+dot(z, z)+dot(w, w))/2-sp.trace(U*U)/4-(f.T*f)[0])


if __name__ == "__main__":
    for test in (rotation_spaces, self_and_area, midpoint, elimination, alternatives, gram):
        test()
        print("PASS H254", test.__name__)
