"""Exact symbolic controls for the declared H151 two-by-two adapter.

Requires Python 3.12 and SymPy. Polynomial identities are checked
before interpreting the rational-angle transport by analytic sine.
"""

import sympy as s


def equal(left, right):
    return all(s.simplify(e) == 0 for e in (left - right))


R = s.Matrix([[0, -1], [1, 0]])
K = s.Matrix([[0, 1], [1, 0]])
I = s.eye(2)
H = R * K
P = (I + K) / 2
Q = I - P
x, y, z, w, a, b, c, d = s.symbols('x y z w a b c d', real=True)
E = lambda x, y: x * K + y * H

assert equal(R**2, -I)
assert equal(K**2, I)
assert equal(K*R, -R*K)
assert equal(E(x,y)**2, (x*x+y*y)*I)
assert equal((E(x,y)+K*E(x,y)*K)/2, x*K)
assert equal((E(x,y)-K*E(x,y)*K)/2, y*H)
assert s.simplify(s.trace(K*E(x,y))/2-x) == 0
assert s.simplify(s.trace(H*E(x,y))/2-y) == 0

dot = x*z+y*w
wedge = x*w-y*z
assert equal(E(x,y)*E(z,w), dot*I-wedge*R)
assert s.simplify(s.trace(E(x,y)*E(z,w))/2-dot) == 0
assert s.simplify(s.trace(R*E(x,y)*E(z,w))/2-wedge) == 0

# Use the polynomial relation a^2+b^2=1 for unit rotors.
U = a*I+b*R
Uinv = a*I-b*R
Ad = s.expand(U*E(x,y)*Uinv)
expected = E((a*a-b*b)*x-2*a*b*y, 2*a*b*x+(a*a-b*b)*y)
assert equal(Ad, expected)
assert equal((R*E(x,y)-E(x,y)*R)/2, E(-y,x))

V=c*I+d*R
def check_defect():
    defect=P*U*V*P-(P*U*P)*(P*V*P)
    assert equal(defect,P*U*Q*V*P)
    assert equal(defect,-b*d*P)

check_defect()
assert equal(P*U*P,a*P)
assert equal(P*V*P,c*P)
assert equal((a*I+b*R)*K*(a*I-b*R),
             E(a*a-b*b,2*a*b))
print('H151 operator, trace, parity, adjoint and compression checks: passed')
