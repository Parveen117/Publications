"""H161 corner source law, orientation, optical phase and duality control.

Python 3.12 and SymPy 1.14. The upstream H155 check establishes
the Einstein–Maxwell development and the quoted corner jets.
"""

import itertools
import sympy as s


def sign_of(t):
    if len(set(t)) != len(t):
        return 0
    return (-1)**sum(t[i] > t[j]
                     for i in range(len(t)) for j in range(i+1, len(t)))


def wedge4(A, B):
    return s.expand(sum(A[i, j]*B[k, l]*sign_of((i, j, k, l))
                        for i, j in itertools.combinations(range(4), 2)
                        for k, l in itertools.combinations(range(4), 2)))


def twoform(ux, uy, vx, vy):
    F = s.zeros(4)
    for i, j, value in ((0, 2, ux), (0, 3, uy),
                        (1, 2, vx), (1, 3, vy)):
        F[i, j] = value
        F[j, i] = -value
    return F


p, r, eps, boost = s.symbols("p r eps boost", real=True, positive=True)
lam, u, v, U, V = s.symbols("lam u v U V", real=True)
fx, fy, hx, hy = s.symbols("fx fy hx hy", real=True)
F = twoform(fx, fy, hx, hy)
assert s.simplify(wedge4(F, F) - 2*(fy*hx-fx*hy)) == 0
source_slope = 2*p*r*lam

J = s.Matrix([[0, -1], [1, 0]])
Kd = s.diag(1, -1)
Ld = s.Matrix([[0, 1], [1, 0]])
X = -2*p*r*Kd
Z = -2*p*r*lam*Ld
comm = X*Z-Z*X
assert comm == -8*p*p*r*r*lam*J
curv = -p*p*r*r*lam*u*u*v
Ijet = source_slope*u
assert s.simplify(curv + p*r*u*v*Ijet/2) == 0
assert s.simplify(s.diff(curv, u, 2, v, 1)
                  + p*r*s.diff(Ijet, u)) == 0

N = 2*p*r
curv_phase = s.simplify((curv/(p*r)).subs({u: U/p, v: V/r}))
Iphase = s.simplify(Ijet.subs(u, U/p))
assert s.simplify(curv_phase + U*V*Iphase/N) == 0
assert s.simplify(s.diff(curv_phase, U, 2, V, 1)
                  + 2*s.diff(Iphase, U)/N) == 0
phase_flux = s.integrate(-curv_phase,
                         (U, eps, 2*eps), (V, eps, 2*eps))
weighted = s.integrate(U*V*Iphase/N,
                       (U, eps, 2*eps), (V, eps, 2*eps))
assert s.simplify(phase_flux-weighted) == 0
assert s.simplify(phase_flux-s.Rational(7, 2)*lam*eps**5/p) == 0
assert s.simplify(curv_phase.subs(lam, -lam)+curv_phase) == 0
assert s.simplify(Iphase.subs(lam, -lam)+Iphase) == 0
assert s.simplify((p/boost)*(r*boost)-p*r) == 0
assert s.simplify((lam/boost)/(p/boost)-lam/p) == 0
print("Pseudoscalar wedge sign, commutator, phase law and weighted loop: passed")

# Exact aligned Bell–Szekeres metric and Maxwell field in the
# interaction patch, with cos(pu±rv)>0 and orientation (u,v,x,y).
w = p*u+r*v
z = p*u-r*v
g = s.Matrix([[0, -1, 0, 0], [-1, 0, 0, 0],
              [0, 0, s.cos(w)**2, 0],
              [0, 0, 0, s.cos(z)**2]])
gi = g.inv()
vol = s.cos(w)*s.cos(z)
F0 = twoform(p*s.cos(w), 0, r*s.cos(w), 0)
F0up = gi*F0*gi
F02 = s.trigsimp(sum(F0[i, j]*F0up[i, j]
                      for i in range(4) for j in range(4)))
assert s.simplify(F02+4*p*r) == 0
assert wedge4(F0, F0) == 0

# Define (*F)_ab = (sqrt|g|/2) epsilon_abcd F^{cd}.
star = s.zeros(4)
for a in range(4):
    for b in range(4):
        star[a, b] = s.simplify(vol*s.Rational(1, 2)*sum(
            sign_of((a,b,c,d))*F0up[c,d]
            for c in range(4) for d in range(4)))
Fdual = (F0+star)/s.sqrt(2)
Idual = s.trigsimp(wedge4(Fdual, Fdual)/vol)
assert s.simplify(Idual+2*p*r) == 0
assert s.simplify(-p*r*u*v*Idual/2-p*p*r*r*u*v) == 0

def stress(M):
    up = gi*M*gi
    m2 = s.simplify(sum(M[i,j]*up[i,j]
                        for i in range(4) for j in range(4)))
    return s.simplify(M*gi*M.T-g*m2/4)

assert all(s.trigsimp(e) == 0 for e in (stress(Fdual)-stress(F0)))
print("Exact aligned duality counterexample and unchanged stress: passed")
