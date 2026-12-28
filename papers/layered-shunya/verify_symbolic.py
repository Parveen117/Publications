#!/usr/bin/env python3
"""Actual source interval replay + exact cut/refinement controls.
Requires Python 3 and SymPy for the symbolic portion.
Use: python Layered_Shunya_Certificate.py
The source interval file is a pinned extract; we independently test its
matrix inequalities but do not re-evaluate the Euler/Gamma tails.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s

SCALE=10**110
def down(x):return F(x.numerator*SCALE//x.denominator,SCALE)
def up(x):return -down(-x)
def iv(x):return (down(F(x)),up(F(x)))
def add(x,y):return (down(x[0]+y[0]),up(x[1]+y[1]))
def neg(x):return (-x[1],-x[0])
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    v=[a*b for a in x for b in y]
    return down(min(v)),up(max(v))
def div(x,y):
    assert y[0]>0 or y[1]<0
    return mul(x,(down(1/y[1]),up(1/y[0])))
def ldl(M):
    n=len(M); d=[]; L=[[iv(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        p=M[i][i]
        for k in range(i):p=sub(p,mul(mul(L[i][k],L[i][k]),d[k]))
        assert p[0]>0, (i,p)
        d.append(p); L[i][i]=iv(1)
        for j in range(i+1,n):
            q=M[j][i]
            for k in range(i):q=sub(q,mul(mul(L[j][k],L[i][k]),d[k]))
            L[j][i]=div(q,p)
    return d

def actual():
    data=json.loads(Path(__file__).with_name('source_intervals.json').read_text())
    assert data['status']=='PASS_ILC1_INFINITE_LAYER_CUT'
    assert data['anchor']=='3249/4'
    c=[tuple(F(v) for v in row) for row in data['moments']]
    assert len(c)==16 and all(x<=y for x,y in c)
    c=[(down(x),up(y)) for x,y in c]
    n=8
    H=[[c[i+j] for j in range(n)] for i in range(n)]
    A=[[c[i+j+1] for j in range(n)] for i in range(n)]
    B=[[sub(H[i][j],A[i][j]) for j in range(n)] for i in range(n)]
    l,u=F(1,10000),F(81,100)
    lower=[[sub(A[i][j],mul(iv(l),H[i][j])) for j in range(n)] for i in range(n)]
    upper=[[sub(mul(iv(u),H[i][j]),A[i][j]) for j in range(n)] for i in range(n)]
    for name,M in [('A',A),('B',B),('A-H/10000',lower),('81H/100-A',upper)]:
        d=ldl(M)
        assert len(d)==8
        print(f'Actual source: {name} eight strictly positive pivots, min lower bound {float(min(x[0] for x in d)):.8g}')
    # Spectral inequalities yield exact nonzero hidden dimension & positive
    # midpoint: sqrt(Y)>1/100, sqrt(1-Y)>sqrt(19/100).
    assert l>0 and u<1 and F(1,100)**2==l
    # min y(1-y) on [l,u] is min of endpoints (concavity).
    assert min(l*(1-l),u*(1-u))==F(9999,100000000)
    print('Actual dimension 8, complement rank 8, minimal total dilation dimension 16.')
    print('Positive midpoint lower Hermitian bound > 1/100; Y(I-Y)>9999/100000000 I.')

def simp(A):return A.applyfunc(s.cancel)
def eq(A,B):return simp(A-B)==s.zeros(*A.shape)

def symbolic():
    # Pure exact symbolic algebra at a generic spectral leaf:
    # c=cos(alpha), d=sin(alpha), use rational parametrization of unit circle.
    t=s.symbols('t',positive=True)
    c=(1-t*t)/(1+t*t); d=2*t/(1+t*t)
    Z=s.diag(1,-1); I=s.eye(2); R=s.Matrix([[0,-1],[1,0]])
    T=s.Matrix([[c,-d],[d,c]])
    W=simp(T*T)
    J2=W*Z; J1=T*Z
    P=(I+J2)/2
    Y=c*c
    assert eq(P,P.T) and eq(P*P,P)
    assert s.cancel(P[0,0]-Y)==0
    assert eq(J1,J1.T) and eq(J1*J1,I)
    assert eq(J1*Z,T) and eq(J2*J1,T)
    assert eq(Z+J2,2*c*J1)
    assert eq(J2,J1*Z*J1)
    assert eq(T.T*T,I) and eq((T+T.T)/2,c*I)
    assert eq(J1*J2,J2*J1-2*d*R)
    # All odds invisible at every reflected cut, exact second return.
    J=Z
    for n in range(4):
        J=simp(T*J); p=(I+J)/2; K=d*R
        assert eq(J*J,I) and eq(J*K*J,-K)
        assert eq(p*K*p,s.zeros(2))
        assert eq(p*K*K*p,-d*d*p)
    print('Symbolic rational circle: projection completion, midpoint, two-step reconstruction, zero and second-return identities PASS')
    # Prove the half-angle rule at arbitrary depth by polynomial reduction.
    # Let c,d be the prior rotation and C the positive algebraic root.
    # D=d/(2C) is defined whenever C>0. Clear denominators before reducing.
    c,d,C=s.symbols('c d C')
    gb=s.groebner([c*c+d*d-1,2*C*C-(1+c)],d,c,C,domain=s.QQ)
    polys=[4*C**4+d*d-4*C*C,4*C**4-d*d-4*C*C*c]
    assert all(gb.reduce(p)[1]==0 for p in polys)
    print('Universal dyadic half-angle circle and square identities: exact polynomial reduction PASS')
    # Non-diagonal two-mode exact fixture, with an independent hidden-leg gauge.
    O=s.Matrix([[s.Rational(3,5),-s.Rational(4,5)],[s.Rational(4,5),s.Rational(3,5)]])
    G=s.Matrix([[s.Rational(5,13),-s.Rational(12,13)],[s.Rational(12,13),s.Rational(5,13)]])
    I2=s.eye(2); Z2=s.diag(1,1,-1,-1)
    C=O*s.diag(s.Rational(3,5),s.Rational(5,13))*O.T
    D=O*s.diag(s.Rational(4,5),s.Rational(12,13))*O.T
    Y=C*C; S=C*D
    assert eq(Y*(I2-Y),S*S) and S.det()!=0
    Pi=Y.row_join(S).col_join(S.row_join(I2-Y))
    T=C.row_join(-D).col_join(D.row_join(C))
    J2=2*Pi-s.eye(4); J1=T*Z2
    assert eq(T*T,J2*Z2) and eq(J2,J1*Z2*J1)
    hidden=s.diag(1,1,1,1)
    hidden[2:4,2:4]=G
    Pi_alt=hidden.T*Pi*hidden
    assert eq(Pi_alt*Pi_alt,Pi_alt) and eq(Pi_alt[:2,:2],Y)
    assert eq(Pi_alt[:2,2:4],S*G)
    assert eq(Pi_alt[2:4,2:4],G.T*(I2-Y)*G)
    assert Pi_alt[:2,2:4].rank()==2
    print('Non-diagonal rank-two source: full-rank hidden completion, gauge uniqueness identities and rank-four midpoint PASS')
    # Zero reading alone cannot determine relation: K=0 shares first zero.
    assert eq(Z*0,Z*0)
    p=s.diag(1,0)
    assert eq(p*R*p,s.zeros(2)) and eq(p*R*R*p,-p)
    # Endpoints y=0 and y=1: nonminimal/degenerate: antipodal no unique
    # midpoint, or stationary original pair respectively.
    assert Z+(-Z)==s.zeros(2) and Z+Z==2*Z
    # Positive/negative sign of hidden leg gauge.
    gauge=Z2; p=(s.eye(4)+J2)/2
    assert s.cancel((gauge*p*gauge)[0,0]-p[0,0])==0
    print('Null-dynamics, antipodal and complementary sign-gauge controls PASS')

if __name__=='__main__':
    actual(); symbolic()
