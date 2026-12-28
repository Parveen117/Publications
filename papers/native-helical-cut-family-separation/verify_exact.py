"""H236 axial ODE and bivariate controls for a fixed positive trace weight."""
import importlib.util
import math
from pathlib import Path

import sympy as sp


def zero(m):
    return m.applyfunc(sp.simplify) == sp.zeros(*m.shape)


I = sp.eye(2)
H = sp.Matrix([[2,1],[1,1]])
A, D = sp.diag(1,0), sp.Matrix([[0,1],[0,1]])
x = sp.symbols("x", real=True)
assert H.det() == 1
for mat in (A,D):
    cut = I+x*mat
    assert sp.expand(sp.trace(H*cut.T*cut) - (3+4*x+2*x**2)) == 0
strength = sp.Matrix([[2*sp.sqrt(2),0],[-3/(2*sp.sqrt(2)),sp.sqrt(sp.Rational(247,8))]])
J = sp.Matrix([[8,-3],[-3,32]])
assert zero(strength*strength.T-J)
d = 10-3*sp.sqrt(17)/2
assert sp.simplify((8-2*d)*(32-2*d)-9)==0 and 0<d<4

G = sp.diag((1+x)**2,1)
U, a = G.diff(x), sp.diag(1+x,0)
V, b = D+D.T, sp.diag(0,1)
W = []
for order in range(3):
    inv = G.inv()
    hx, hy = sp.trace(inv*U)/2, sp.trace(inv*V)/2
    wb = -((hx*I-U*inv)*b+(hy*I-V*inv)*a)/2
    wv = (-a*J*b.T-b*J*a.T+sp.trace(J*a.T*inv*b)*G
          -(hx*V+hy*U)/2+(U*inv*V+V*inv*U)/2)
    coefficient = lambda expr: expr.diff(x,order).subs(x,0)/math.factorial(order)
    w, h = coefficient(wv), coefficient(wb)
    W.append(w)
    V = V+x**(order+1)*w/(order+1)
    b = b+x**(order+1)*h/(order+1)
assert [sp.trace(H*w) for w in W] == [4,0,1]

# H214 works in a polynomial ring with independent P, z and Q.
ledger = Path(__file__).resolve().parents[1]/"native-two-event-gram-identification"/"baseline_ledger.py"
spec = importlib.util.spec_from_file_location("h214_gram", ledger)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
for (i,j),expected in {(1,1):4,(2,1):0,(1,2):0,(3,1):2,(2,2):-81,(1,3):sp.Rational(43,4)}.items():
    entries = module.gram(i,j)
    poly = 2*entries[0]+entries[1]+entries[2]+entries[3]
    answer = sum(sp.Rational(int(q.numerator),int(q.denominator))*8**r*(-3)**s*32**t
                 for (r,s,t),q in poly.items())*math.factorial(i)*math.factorial(j)
    assert answer == expected
print("PASS: trace weight, sharp single-field separation and independent fourth-order rejections")
