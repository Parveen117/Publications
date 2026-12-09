"""Independent full Einstein-Maxwell and spin checks for H153.

Signature (-+++), geometric convention Ric=2(F_iα F_j{}^α
−g_ij F²/4).  Python 3.12 and SymPy 1.14.
"""

import sympy as s


def zero(m):
    # Force only positive-domain radical products (Delta, delta, F > 0).
    return all(s.simplify(s.powdenest(s.simplify(e), force=True)) == 0
               for e in m)


def ricci(g, coords):
    n = len(coords)
    gi = s.simplify(g.inv())
    C = [[[s.simplify(sum(
        gi[k, l] * (s.diff(g[l, j], coords[i])
                    + s.diff(g[l, i], coords[j])
                    - s.diff(g[i, j], coords[l])) / 2
        for l in range(n))) for j in range(n)]
        for i in range(n)] for k in range(n)]
    return s.Matrix(n, n, lambda i, j: s.simplify(sum(
        s.diff(C[k][i][j], coords[k])
        - s.diff(C[k][i][k], coords[j])
        + sum(C[k][k][l]*C[l][i][j]
              - C[k][j][l]*C[l][i][k] for l in range(n))
        for k in range(n))))


tau, sig, xx, yy = s.symbols("tau sig xx yy", real=True)
coords=(tau,sig,xx,yy)
Delta=1-tau**2
delta=1-sig**2
q=s.Rational(3,4)
F=(9+sig**2)/8
G=s.Matrix([[delta/F,-q*tau*delta/F],
            [-q*tau*delta/F,Delta*F+q*q*tau*tau*delta/F]])
g=s.diag(-F/Delta,F/delta,1,1)
g[2:4,2:4]=G
assert s.simplify(G.det()-delta*Delta)==0
assert s.simplify(g.det()+F*F)==0

EM=s.zeros(4)
EM[0,3]=(9-sig**2)/(9+sig**2)
EM[1,2]=48*sig/(9+sig**2)**2
EM[1,3]=-q*tau*EM[1,2]
EM=EM-EM.T
for i in range(4):
    for j in range(i+1,4):
        for k in range(j+1,4):
            assert s.simplify(s.diff(EM[j,k],coords[i])
                              +s.diff(EM[k,i],coords[j])
                              +s.diff(EM[i,j],coords[k]))==0
inv=s.simplify(g.inv())
EMup=s.simplify(inv*EM*inv)
for j in range(4):
    assert s.simplify(sum(s.diff(F*EMup[i,j],coords[i])
                          for i in range(4)))==0
F2=s.simplify(sum(EM[i,j]*EMup[i,j]
                  for i in range(4) for j in range(4)))
stress=s.simplify(2*(EM*inv*EM.T-g*F2/4))
R=ricci(g,coords)
assert zero(R-stress)
assert s.simplify(sum(inv[i,j]*R[i,j]
                      for i in range(4) for j in range(4)))==0
print("Exact CPBS Einstein-Maxwell Ricci, dF and Maxwell divergence: passed")

# The transverse Gram-Schmidt spin, checked against the ambient connection.
J=s.Matrix([[0,-1],[1,0]])
Ltau=s.simplify(G.inv()*G.diff(tau))
Lsig=s.simplify(G.inv()*G.diff(sig))
Fts=s.simplify(-(Ltau*Lsig-Lsig*Ltau)/4)
E=s.Matrix([[s.sqrt(F)/s.sqrt(delta),q*tau/(s.sqrt(F)*s.sqrt(Delta))],
            [0,1/(s.sqrt(F)*s.sqrt(Delta))]])
Ot=s.simplify(E.inv()*(E.diff(tau)+Ltau*E/2))
Os=s.simplify(E.inv()*(E.diff(sig)+Lsig*E/2))
w=-3*s.sqrt(delta)/((9+sig**2)*s.sqrt(Delta))
k=-3*sig*(11-sig**2)/(s.sqrt(Delta)*s.sqrt(delta)*(9+sig**2)**2)
assert zero(E.T*G*E-s.eye(2))
assert zero(Ot-w*J)
assert zero(Os)
assert s.simplify(-s.diff(w,sig)-k)==0
for point in ({tau:s.Rational(1,2),sig:s.Rational(1,4)},
              {tau:s.Rational(4,5),sig:s.Rational(3,5)}):
    assert zero((E.inv()*Fts*E-k*J).subs(point))
assert s.simplify(k.subs({tau:s.Rational(1,2),sig:s.Rational(1,4)})
                  +224/(841*s.sqrt(5)))==0
print("Exact transverse spin curvature and interior point: passed")

# Aligned Bell-Szekeres member remains electrovac with zero spin.
g0=s.diag(-1/Delta,1/delta,delta,Delta)
EM0=s.zeros(4)
EM0[0,3]=1
EM0=EM0-EM0.T
inv0=s.simplify(g0.inv())
up0=s.simplify(inv0*EM0*inv0)
F20=s.simplify(sum(EM0[i,j]*up0[i,j]
                   for i in range(4) for j in range(4)))
assert zero(ricci(g0,coords)-2*(EM0*inv0*EM0.T-g0*F20/4))
G0=s.diag(delta,Delta)
L0t=s.simplify(G0.inv()*G0.diff(tau))
L0s=s.simplify(G0.inv()*G0.diff(sig))
assert zero(L0t*L0s-L0s*L0t)
for j in range(4):
    assert s.simplify(sum(s.diff(up0[i,j],coords[i])
                          for i in range(4)))==0
print("Aligned Bell-Szekeres electrovac spin-flat control: passed")
