"""Exact two-site classical/quantum and tangent-spin checks for QG-H190."""

import sympy as sp

a1,a2,p1,p2 = sp.symbols("a1 a2 p1 p2", real=True)
N1,N2,M1,M2 = sp.symbols("N1 N2 M1 M2", real=True)
d = a2-a1
C = N1*M2-N2*M1

def pb(f,g):
    return sum(sp.diff(f,q)*sp.diff(g,p)-sp.diff(f,p)*sp.diff(g,q)
               for q,p in ((a1,p1),(a2,p2)))

def h_symbol(u1,u2):
    return (u1*p1**2+u2*p2**2+(u1+u2)*d**2)/2

hN,hM = h_symbol(N1,N2),h_symbol(M1,M2)
shiftD = C*d*(p1+p2)
assert sp.expand(pb(hN,hM)-shiftD) == 0
Dconst = d*(p1-p2)
Hconst = h_symbol(1,1)
residual = -(p1-p2)**2+4*d**2
assert sp.expand(pb(Dconst,Hconst)-residual) == 0

# Forward differences fail the pointwise Leibniz rule.
assert sp.expand((a2*a2-a1*a1)-2*a1*(a2-a1)-d*d) == 0
# On two periodic sites the centered stencil is identically zero.
assert (a2-a2)/2 == 0 and (a1-a1)/2 == 0
# A real skew two-site matrix killing constants has zero coefficient.
rr=sp.symbols("rr",real=True)
skew=sp.Matrix([[0,rr],[-rr,0]])
assert skew*sp.Matrix([1,1]) == sp.Matrix([rr,-rr])
assert sp.solve(list(skew*sp.Matrix([1,1])),rr) == {rr:0}

# Check differential operators on a general smooth symbolic wavefunction;
# no finite state truncation or numerical matrix hides an ordering term.
hbar=sp.symbols("hbar",positive=True)
psi=sp.Function("psi")(a1,a2)

def pp1(f): return -sp.I*hbar*sp.diff(f,a1)
def pp2(f): return -sp.I*hbar*sp.diff(f,a2)
def h_op(u1,u2,f):
    return (u1*pp1(pp1(f))+u2*pp2(pp2(f))
            +(u1+u2)*d**2*f)/2
def d_op(f):
    return (d*(pp1(f)-pp2(f))+(pp1(d*f)-pp2(d*f)))/2
def p_sum(f): return pp1(f)+pp2(f)
def p_diff(f): return pp1(f)-pp2(f)

qhh=h_op(N1,N2,h_op(M1,M2,psi))-h_op(M1,M2,h_op(N1,N2,psi))
assert sp.simplify(sp.expand(qhh-sp.I*hbar*C*d*p_sum(psi))) == 0
qdh=d_op(h_op(1,1,psi))-h_op(1,1,d_op(psi))
rhs=sp.I*hbar*(-p_diff(p_diff(psi))+4*d*d*psi)
assert sp.simplify(sp.expand(qdh-rhs)) == 0

gaussian=sp.exp(-(a1*a1+a2*a2)/2)
gauss_res=-p_diff(p_diff(gaussian))+4*d*d*gaussian
assert sp.simplify(gauss_res.subs({a1:0,a2:0})+2*hbar**2) == 0

# Flat-transverse quadratic shape-spin coefficient from H174/H187.
kappa=sp.symbols("kappa",positive=True)
qK1,qL1,qK2,qL2,pK1,pL1=sp.symbols(
    "qK1 qL1 qK2 qL2 pK1 pL1",real=True)
K=sp.diag(1,-1)
L=sp.Matrix([[0,1],[1,0]])
J=sp.Matrix([[0,-1],[1,0]])
assert K*L-L*K == -2*J
normal=2*kappa*(pK1*K+pL1*L)
spatial=(qK2-qK1)*K+(qL2-qL1)*L
spin=-(normal*spatial-spatial*normal)/4
coefficient=-sp.trace(J*spin)/2
spin_expected=kappa*(pK1*(qL2-qL1)-pL1*(qK2-qK1))
assert sp.expand(coefficient-spin_expected) == 0

qpsi=sp.exp(-(qK1**2+qL1**2+qK2**2+qL2**2)/2)
def spin_op(f):
    return -sp.I*hbar*kappa*((qL2-qL1)*sp.diff(f,qK1)
                            -(qK2-qK1)*sp.diff(f,qL1))
expected=sp.I*hbar*kappa*(qL2*qK1-qK2*qL1)*qpsi
assert sp.simplify(spin_op(qpsi)-expected) == 0
divergence=(sp.diff(qL2-qL1,qK1)
            +sp.diff(-(qK2-qK1),qL1))
assert divergence == 0

print("H190 two-site H-H, failed D-H, exact Weyl commutator and spin core: passed")
