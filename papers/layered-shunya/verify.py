#!/usr/bin/env python3
"""Exact rational replay; see THEOREM.md for general proofs."""
from fractions import Fraction as F
from pathlib import Path
import json
import hashlib
import sys
from math import comb, factorial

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
    source=Path(__file__).resolve().parent.parent/'native-infinite-layer-cut'/'CERTIFICATE.json'
    if source.exists():
        raw=source.read_bytes()
        assert hashlib.sha256(raw).hexdigest()=='1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d'
        doc=json.loads(raw)
        assert doc['fixtures'][2]['jet']['moments']==data['moments']
        print('Pinned source certificate hash and interval extract PASS')
    else:
        assert '--require-source' not in sys.argv, 'Pinned upstream source missing'
        print('Standalone extract: upstream raw certificate unavailable; repository CI checks pin')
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
    h=ldl(H)
    bounds=['0.083350','0.064039','0.057948','0.048331','0.038931','0.035206','0.036582']
    for i,b in enumerate(bounds,1):
        assert F(4,3)*div(h[i],h[i-1])[0]>F(b)
        print(f'T5 source trace {i}->{i+1}: >{b}')
    print('Actual dimension 8, complement rank 8, minimal total dilation dimension 16.')
    print('Positive midpoint lower Hermitian bound > 1/100; Y(I-Y)>9999/100000000 I.')



def mat(rows): return [[F(x) for x in row] for row in rows]
def eye(n): return mat([[int(i==j) for j in range(n)] for i in range(n)])
def tr(A): return list(map(list,zip(*A)))
def plus(A,B): return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(k,A): return [[k*x for x in a] for a in A]
def minus(A,B): return plus(A,scale(-1,B))
def product(A,B): return [[sum(x*y for x,y in zip(a,b)) for b in tr(B)] for a in A]
def block(A,B,C,D): return [a+b for a,b in zip(A,B)]+[c+d for c,d in zip(C,D)]
def inverse(A):
    n=len(A); M=[a+b for a,b in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        M[i],M[j]=M[j],M[i]
        q=M[i][i]; M[i]=[x/q for x in M[i]]
        for j in range(n):
            if i!=j:
                q=M[j][i]; M[j]=[x-q*y for x,y in zip(M[j],M[i])]
    return [a[n:] for a in M]
def det2(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def trace(A): return sum(a[i] for i,a in enumerate(A))
def top(A): return [a[:2] for a in A[:2]]

def controls():
    O=mat([[F(3,5),-F(4,5)],[F(4,5),F(3,5)]])
    G=mat([[F(5,13),-F(12,13)],[F(12,13),F(5,13)]])
    C=product(product(O,mat([[F(3,5),0],[0,F(5,13)]])),tr(O))
    D=product(product(O,mat([[F(4,5),0],[0,F(12,13)]])),tr(O))
    Y=product(C,C); S=product(C,D); I=eye(2); Z=block(I,scale(0,I),scale(0,I),scale(-1,I))
    P=block(Y,S,S,minus(I,Y))
    T=block(C,scale(-1,D),D,C)
    J2=minus(scale(2,P),eye(4)); J1=product(T,Z)
    assert P==tr(P) and product(P,P)==P and top(P)==Y
    assert product(S,S)==product(Y,minus(I,Y)) and det2(S)!=0
    assert product(T,T)==product(J2,Z) and product(product(J1,Z),J1)==J2
    assert product(tr(T),T)==eye(4) and product(J1,J1)==eye(4)
    gauge=block(I,scale(0,I),scale(0,I),G)
    alt=product(product(tr(gauge),P),gauge)
    assert top(alt)==Y and product(alt,alt)==alt
    assert [r[2:] for r in alt[:2]]==product(S,G)
    print('Exact non-diagonal hidden closure, gauge and midpoint PASS')

    for n in range(1,17):
        a=F(2*4**n,n*n*comb(2*n,n))
        assert a==F(2*4**n*factorial(n-1)*factorial(n),factorial(2*n)*n)
        if n>1: assert a==prev*F(2*(n-1)**2,n*(2*n-1))
        prev=a
    assert F(2*4**2,4*comb(4,2))==F(4,3)
    print('T5 positive coefficients and integral moments PASS')

    for cyclic in (True,False):
        b=F(1,8) if cyclic else F(0)
        X3=mat([[F(1,2),b,0],[b,F(1,2),F(1,10)],[0,F(1,10),F(1,2)]])
        # Gershgorin: both X3 and I-X3 strictly positive.
        assert all(sum(abs(x) for j,x in enumerate(row) if i!=j)<min(row[i],1-row[i]) for i,row in enumerate(X3))
        X=top(X3); B=mat([[0],[F(1,10)]])
        total=scale(0,eye(2))
        for t in (F(1,4),F(1,2)):
            M=inverse(minus(eye(2),scale(t,X)))
            R=minus(top(inverse(minus(eye(3),scale(t,X3)))),M)
            v=product(M,B)
            schur=1-t*X3[2][2]-t*t*product(tr(B),v)[0][0]
            assert 0<schur<1
            assert R==scale(t*t/schur,product(v,tr(v)))
            assert det2(R)==0 and trace(R)>t*t*F(1,100)
            total=plus(total,R)
        assert (det2(total)>0) if cyclic else (det2(total)==0)
    print('T5 resolvent, cyclic full-rank and noncyclic negative controls PASS')

if __name__=='__main__':
    actual()
    controls()
    print('PASS_LAYERED_SHUNYA_SOURCE_DEPTH')
