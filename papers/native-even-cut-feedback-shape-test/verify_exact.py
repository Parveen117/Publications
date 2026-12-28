"""H229 exact response-class controls for the marked third-order Gram test."""
import sympy as sp


def zero(matrix):
    return matrix.applyfunc(sp.factor) == sp.zeros(*matrix.shape)


I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
L = sp.Matrix([[0, 1], [1, 0]])
A, B = sp.diag(1, 0), sp.Matrix([[0, 1], [0, 1]])
x, y, h, p = sp.symbols("x y h p", real=True, nonzero=True)
u0, u1, v0, v1 = sp.symbols("u0 u1 v0 v1")
seed = I+x*A+y*B
t = sp.symbols("t")
assert sp.factor((seed+t*I).det()-(1+x+y) - (t**2+t*(2+x+y)+x*y)) == 0
point = {x:0, y:0}


def gram_jets(X, Y, Z):
    cut = seed+x*y*X+x**2*y*Y/2+x*y**2*Z/2
    gram = cut.T*cut
    return [gram.diff(x, a).diff(y, b).subs(point) for a,b in ((1,1),(2,1),(1,2))]


def contrast(u,v):
    return (u[0,0]-u[1,1])/2+u[0,1]+v[0,1]


w, u, v = gram_jets(-I/2+h*J, u0*I+u1*J, v0*I+v1*J)
assert w == -I+L
assert sp.simplify(contrast(u,v)+2) == 0
q = -1/(2*p)
P, Q, z = p**2, q**2, p*q
uem = sp.Matrix([[(P-3)/2,-P/2-z-sp.Rational(1,4)],[-P/2-z-sp.Rational(1,4),(3-P)/2]])
vem = sp.Matrix([[-(3*z+Q)/2,-z-sp.Rational(9,4)],[-z-sp.Rational(9,4),(-5*z+Q)/2-2]])
assert sp.factor(contrast(uem,vem)+3) == 0
g1, g2 = sp.diag(1,-1)/2+L/2, L/2
assert sp.trace(g1.T*g1)+sp.trace(g2.T*g2) == sp.Rational(3,2)
w, u, v = gram_jets(-I/2-3*J/16, I/2-5*L/16, 5*I/16-3*L/16)
assert w == -I+L
assert zero(u-uem.subs(p,1)) and zero(v-vem.subs(p,1))
assert zero(u-uem.subs(p,-1)) and zero(v-vem.subs(p,-1))
# With the mixed Gram fixed, an additional off-diagonal odd direction at
# cubic order can change only off-diagonal entries of its symmetric part.
_, u, v = gram_jets(-I/2+h*J, u0*I+u1*L, v0*I+v1*L)
assert sp.simplify((u[0,0]-u[1,1])/2+1) == 0
assert sp.simplify((v[0,0]-v[1,1])/2-(1+2*h)) == 0
print("PASS: area correction, contrast -2 versus -3 and one-shear Gram-jet selection")
