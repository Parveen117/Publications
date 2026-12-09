"""Exact H166 stress, duality, curvature-jet and optical-loop checks.

Python 3.12 and SymPy 1.14. H155 verifies the Einstein–Maxwell
characteristic development and its corner shape derivatives.
"""

import itertools
import sympy as s


def equal(A, B):
    return all(s.trigsimp(s.simplify(e)) == 0 for e in A-B)


def sign_of(t):
    if len(set(t)) != len(t):
        return 0
    return (-1)**sum(bool(t[i] > t[j])
                     for i in range(len(t)) for j in range(i+1, len(t)))


def wedge4(A, B):
    return s.expand(sum(A[i, j]*B[k, l]*sign_of((i,j,k,l))
                        for i, j in itertools.combinations(range(4), 2)
                        for k, l in itertools.combinations(range(4), 2)))


def make_F(f, h):
    F = s.zeros(4)
    for i, j, value in ((0,2,f[0]), (0,3,f[1]),
                        (1,2,h[0]), (1,3,h[1])):
        F[i,j] = value
        F[j,i] = -value
    return F


J = s.Matrix([[0,-1], [1,0]])
Kd = s.diag(1,-1)
Ld = s.Matrix([[0,1], [1,0]])
I2 = s.eye(2)
g = s.Matrix([[0,-1,0,0],[-1,0,0,0],
              [0,0,1,0],[0,0,0,1]])
gi = g.inv()
a,b,c,d,alpha = s.symbols("a b c d alpha", real=True)
f = s.Matrix([a,b]); h = s.Matrix([c,d])
B = lambda f,h: f*h.T+h*f.T-(f.dot(h))*I2
F = make_F(f,h)
Fup = gi*F*gi
F2 = s.simplify(sum(F[i,j]*Fup[i,j]
                    for i in range(4) for j in range(4)))
T4 = s.simplify(F*gi*F.T-g*F2/4)
assert equal(T4[2:4,2:4], -B(f,h))
assert s.trace(T4[2:4,2:4]) == 0

# Constant electromagnetic duality with chosen (u,v,x,y)
# orientation: *du∧dx=-du∧dy; *dv∧dx=+dv∧dy.
star = s.Matrix(4,4,lambda i,j: s.Rational(1,2)*sum(
    sign_of((i,j,k,l))*Fup[k,l]
    for k in range(4) for l in range(4)))
assert equal(star, make_F(-J*f, J*h))
frot = s.cos(alpha)*f-s.sin(alpha)*J*f
hrot = s.cos(alpha)*h+s.sin(alpha)*J*h
assert equal(s.cos(alpha)*F+s.sin(alpha)*star,
             make_F(frot,hrot))
assert equal(B(frot,hrot), B(f,h))
Frot = make_F(frot,hrot)
Frotup = gi*Frot*gi
Frot2 = s.simplify(sum(Frot[i,j]*Frotup[i,j]
                       for i in range(4) for j in range(4)))
Trot = s.simplify(Frot*gi*Frot.T-g*Frot2/4)
assert equal(Trot,T4)

# The covariant stress derivative at the H155 corner equals
# the ordinary derivative because G_u=M_u=0 there.
au,bu,cu,du = s.symbols("au bu cu du", real=True)
fu = s.Matrix([au,bu]); hu=s.Matrix([cu,du])
assert equal(B(s.cos(alpha)*fu-s.sin(alpha)*J*fu,hrot)
             +B(frot,s.cos(alpha)*hu+s.sin(alpha)*J*hu),
             B(fu,h)+B(f,hu))
print("Full transverse stress, Hodge action and generic duality: passed")

p,r = s.symbols("p r",real=True,positive=True)
lam,u,v,U,V,eps,boost=s.symbols("lam u v U V eps boost",real=True)
f0=s.Matrix([p,0]); h0=s.Matrix([r,0])
fu0=s.Matrix([0,p*lam]); hu0=s.zeros(2,1)
S0=-B(f0,h0)
Su0=-B(fu0,h0)-B(f0,hu0)
assert equal(S0,-p*r*Kd)
assert equal(Su0,-p*r*lam*Ld)
assert equal(S0.diff(lam),s.zeros(2))
assert equal(g.diff(lam),s.zeros(4))
assert equal(make_F(f0,h0).diff(lam),s.zeros(4))
assert equal(T4[2:4,2:4].subs({a:p,b:0,c:r,d:0}).diff(lam),
             s.zeros(2))
comm=S0*Su0-Su0*S0
assert equal(comm,-2*p*p*r*r*lam*J)
coeff=s.simplify(-s.trace(J*comm)/2)
assert s.simplify(s.diff(coeff,lam)+2*p*p*r*r)==0
Kuv=coeff*u*u*v/2
assert s.simplify(s.diff(Kuv,u,2,v,1)-coeff)==0
assert s.simplify(Kuv+p*p*r*r*lam*u*u*v)==0

# Optical phase coordinate and normalized stress Q=2S/N.
N=2*p*r
Q0=s.simplify(2*S0/N)
QU0=s.simplify(2*Su0/(N*p))
assert equal(Q0,-Kd)
assert equal(QU0,-lam*Ld/p)
qcomm=Q0*QU0-QU0*Q0
C=s.simplify(-s.trace(J*qcomm)/2)
assert s.simplify(C+2*lam/p)==0
Kphase=s.simplify((Kuv/(p*r)).subs({u:U/p,v:V/r}))
assert s.simplify(Kphase-C*U*U*V/2)==0
assert s.simplify(s.diff(Kphase,U,2,V,1)-C)==0
theta=-s.integrate(Kphase,(U,eps,2*eps),(V,eps,2*eps))
assert s.simplify(theta+s.Rational(7,4)*C*eps**5)==0
assert s.simplify(theta-s.Rational(7,2)*lam*eps**5/p)==0
assert s.simplify((p/boost)*(r*boost)-p*r)==0
assert s.simplify((lam/boost)/(p/boost)-lam/p)==0
assert s.simplify(coeff.subs(lam,0))==0
assert S0 != s.zeros(2)
print("Oriented stress commutator, exact corner jet and phase loop: passed")

# Explicit pi/4 duality control: F∧F changes while S and K do not.
Fa = make_F(f0,h0)
Fdu = make_F(-J*f0,J*h0)
F45=(Fa+Fdu)/s.sqrt(2)
assert wedge4(Fa,Fa)==0
assert s.simplify(wedge4(F45,F45)+2*p*r)==0
assert equal(-B((f0-J*f0)/s.sqrt(2),
                 (h0+J*h0)/s.sqrt(2)),S0)
print("Aligned, reflection and pi/4 duality negative controls: passed")
