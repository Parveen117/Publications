"""Independent symbolic checks for the H148 and candidate H149 metrics.

Run in scratch with Python 3.12 and SymPy. The written derivations,
not this script alone, define the theorem and its scope.
"""

import sympy as s


def zero(m):
    return all(s.simplify(e) == 0 for e in m)


def christoffel(g, coords):
    inv = s.simplify(g.inv())
    n = len(coords)
    return [
        [
            [
                s.simplify(
                    sum(
                        inv[k, l]
                        * (s.diff(g[l, j], coords[i])
                           + s.diff(g[l, i], coords[j])
                           - s.diff(g[i, j], coords[l]))
                        for l in range(n)
                    ) / 2
                )
                for j in range(n)
            ]
            for i in range(n)
        ]
        for k in range(n)
    ]


def ricci(g, coords):
    gamma = christoffel(g, coords)
    n = len(coords)
    return s.Matrix(n, n, lambda i, j: s.simplify(sum(
        s.diff(gamma[k][i][j], coords[k])
        - s.diff(gamma[k][i][k], coords[j])
        + sum(gamma[k][k][l]*gamma[l][i][j]
              - gamma[k][j][l]*gamma[l][i][k] for l in range(n))
        for k in range(n)
    )))


t, x, y, z = s.symbols('t x y z', real=True)
delta = 1-t*t-x*x
G = s.Matrix([[1+t,x],[x,1-t]])
J = s.Matrix([[0,-1],[1,0]])
K = s.diag(1,-1)
S = s.Matrix([[0,1],[1,0]])
Lt = s.simplify(G.inv()*G.diff(t))
Lx = s.simplify(G.inv()*G.diff(x))
F = s.simplify(-(Lt*Lx-Lx*Lt)/4)
E = s.Matrix([[1/s.sqrt(1+t),-x/(s.sqrt(1+t)*s.sqrt(delta))],
              [0,s.sqrt(1+t)/s.sqrt(delta)]])
Ct,Cx = Lt/2,Lx/2
Ot = s.simplify(E.inv()*(E.diff(t)+Ct*E))
Ox = s.simplify(E.inv()*(E.diff(x)+Cx*E))
assert zero(F-(J+t*S-x*K)/(2*delta**2))
assert zero(F**2+s.eye(2)/(4*delta**3))
assert zero(F.T*G+G*F)
assert zero(E.T*G*E-s.eye(2))
assert zero(Ot+J*x/(2*(1+t)*s.sqrt(delta)))
assert zero(Ox-J/(2*s.sqrt(delta)))
assert zero(s.simplify(Ox.diff(t)-Ot.diff(x)-J/(2*delta**s.Rational(3,2))))
print('H148 metric, connection, curvature, sign controls: passed')

u, v = s.symbols('u v', real=True)
D = 1-u*u-v*v
shape=s.Matrix([[1+u,v],[v,1-u]])
Lu=s.simplify(shape.inv()*shape.diff(u))
Lv=s.simplify(shape.inv()*shape.diff(v))
Fuv=s.simplify(-(Lu*Lv-Lv*Lu)/4)
Eu=s.Matrix([[1/s.sqrt(1+u),-v/(s.sqrt(1+u)*s.sqrt(D))],
             [0,s.sqrt(1+u)/s.sqrt(D)]])
assert zero(Fuv-(J+u*S-v*K)/(2*D**2))
assert zero(Eu.inv()*Fuv*Eu-J/(2*D**s.Rational(3,2)))
print('H148 generic two-shape Jacobian coefficient: passed')

# Explicit local Ricci-flat H149 metric on t>0, with Q=x.
H = s.Matrix([
    [2*t/(1+t*t), 2*t*x/(1+t*t)],
    [2*t*x/(1+t*t),t*(1+t*t)/2+2*t*x*x/(1+t*t)],
])
base = (1+t*t)/s.sqrt(t)
g4 = s.diag(-base,base,1,1)
g4[2:4,2:4]=H
assert zero(ricci(g4,(t,x,y,z)))
Ht = s.simplify(H.inv()*H.diff(t))
Hx = s.simplify(H.inv()*H.diff(x))
FH = s.simplify(-(Ht*Hx-Hx*Ht)/4)
EH = s.Matrix([[1/s.sqrt(H[0,0]),-H[0,1]/(s.sqrt(H[0,0])*t)],
               [0,s.sqrt(H[0,0])/t]])
OHt=s.simplify(EH.inv()*(EH.diff(t)+Ht*EH/2))
OHx=s.simplify(EH.inv()*(EH.diff(x)+Hx*EH/2))
assert zero(EH.T*H*EH-s.eye(2))
assert zero(OHt)
assert zero(OHx-J/(1+t*t))
assert zero(EH.inv()*FH*EH+2*t*J/(1+t*t)**2)
assert zero(FH.subs({t:1,x:0})-s.Matrix([[0,s.Rational(1,2)],[-s.Rational(1,2),0]]))
print('H149 full Ricci, induced spin and finite loop: passed')
