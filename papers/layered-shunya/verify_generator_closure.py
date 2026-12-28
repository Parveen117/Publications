#!/usr/bin/env python3
"""SGC finite exact replay using standard-library fractions; proofs in GENERATOR_CLOSURE.md."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
from verify import mat, eye, tr, plus, scale, minus, product, block, trace, ldl, down, up, div, actual

ORDER=8

def zero(n):
    return scale(0,eye(n))

def comm(A,B):
    return minus(product(A,B),product(B,A))

def powm(A,n):
    B=eye(len(A))
    for _ in range(n):
        B=product(B,A)
    return B

def series_exp(A,d=ORDER):
    return [scale(F(1,factorial(n)),powm(A,n)) for n in range(d+1)]

def series_mul(A,B,d):
    out=[]
    for n in range(d+1):
        C=zero(len(A[0]))
        for k in range(n+1):
            C=plus(C,product(A[k],B[n-k]))
        out.append(C)
    return out

def derivative(A):
    return [scale(n,A[n]) for n in range(1,len(A))]

def cov_derivative(A,connection):
    return [plus(v,comm(connection,A[n])) for n,v in enumerate(derivative(A))]

def sum_series(A,B,d):
    return [plus(A[i],B[i]) for i in range(d+1)]

def assert_constant(A,constant):
    assert A[0]==constant and all(v==zero(len(constant)) for v in A[1:])

def variational():
    I=eye(2); O=zero(2)
    Z=block(I,O,O,scale(-1,I))
    speed=mat([[F(2,3),0],[0,F(3,5)]])
    G=block(O,scale(-1,speed),speed,O)
    assert tr(G)==scale(-1,G) and product(product(Z,G),Z)==scale(-1,G)
    J=[product(a,Z) for a in series_exp(G)]
    assert_constant(series_mul(J,J,ORDER),eye(4))
    assert all(tr(a)==a for a in J)
    recovered=series_mul(derivative(J),J,ORDER-1)
    assert_constant(recovered,G)
    jj=derivative(derivative(J))
    assert series_mul(J,jj,ORDER-2)==series_mul(jj,J,ORDER-2)
    # D_s P = [G/2,P].  P0=(I+J0)/2, all higher Taylor coefficients J/2.
    P=[scale(F(1,2),plus(eye(4),J[0]))]+[scale(F(1,2),a) for a in J[1:]]
    assert derivative(P)==[comm(scale(F(1,2),G),p) for p in P[:-1]]
    print('SGC1: exact order-eight cut expansion, stationarity, conserved generator and CID factor PASS')
    # Same balance, different generator and nonstationary change: exp((s+s^2)G) Z.
    V=[Z]
    for n in range(ORDER):
        p=V[n]
        if n>=1:
            p=plus(p,scale(2,V[n-1]))
        V.append(scale(F(1,n+1),product(G,p)))
    assert_constant(series_mul(V,V,ORDER),eye(4))
    recovered=series_mul(derivative(V),V,ORDER-1)
    assert recovered[0]==G and recovered[1]==scale(2,G)
    assert all(a==zero(4) for a in recovered[2:])
    assert comm(V[0],derivative(derivative(V))[0])!=zero(4)
    # A second constant rate satisfies the same defining zero balance.
    assert_constant(series_mul([product(a,Z) for a in series_exp(scale(2,G))],
                               [product(a,Z) for a in series_exp(scale(2,G))],ORDER),eye(4))
    print('SGC1/7: variable-speed and alternative-rate counterexamples PASS')
    # Move to a noncommuting gauge Q=exp(sK), connection Γ=-K.
    r=mat([[0,-1],[1,0]])
    K=block(r,O,O,O)
    assert tr(K)==scale(-1,K) and comm(K,G)!=zero(4)
    Q=series_exp(K); Qi=series_exp(scale(-1,K))
    Jm=series_mul(series_mul(Q,J,ORDER),Qi,ORDER)
    Gm=series_mul(series_mul(Q,[G]+[zero(4)]*ORDER,ORDER),Qi,ORDER)
    Gamma=scale(-1,K)
    assert series_mul(cov_derivative(Jm,Gamma),Jm,ORDER-1)==Gm[:-1]
    assert all(a==zero(4) for a in cov_derivative(Gm,Gamma))
    assert derivative(Gm)[0]==comm(K,G)!=zero(4)
    # Orthogonal loop with rational entries which does not commute with G.
    H=block(mat([[0,1],[1,0]]),O,O,mat([[0,1],[1,0]]))
    assert product(tr(H),H)==eye(4) and comm(H,G)!=zero(4)
    # A nontrivial orthogonal commuting loop on same two-mode fibre.
    h=F(3,5); k=F(4,5)
    Hc=block(scale(h,I),scale(-k,I),scale(k,I),scale(h,I))
    assert product(tr(Hc),Hc)==eye(4) and comm(Hc,G)==zero(4)
    print('SGC6: moving gauge covariance and commuting/noncommuting holonomy controls PASS')

def top_n(A,n):
    return [a[:n] for a in A[:n]]

def chebyshev(C,count):
    X=[eye(len(C)),C]
    for i in range(1,count):
        X.append(minus(scale(2,product(C,X[-1])),X[-2]))
    return X[:count+1]

def polytrim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0: p.pop()
    return p

def polysub(a,b):
    a=a+[F(0)]*max(0,len(b)-len(a))
    b=b+[F(0)]*max(0,len(a)-len(b))
    return polytrim([x-y for x,y in zip(a,b)])

def polyrem(a,b):
    a,b=polytrim(a),polytrim(b)
    assert b!=[0]
    while a!=[0] and len(a)>=len(b):
        fac=a[-1]/b[-1]
        a=polysub(a,[F(0)]*(len(a)-len(b))+[fac*x for x in b])
    return a

def monic_gcd(a,b):
    while b!=[0]:
        a,b=b,polyrem(a,b)
    return [x/a[-1] for x in a]

def depth():
    a=[F(1,3),F(2,5),F(1,2),F(3,5)]
    b=[F(1,10),F(1,12),F(1,9)]
    Y=mat([[a[i] if i==j else b[min(i,j)] if abs(i-j)==1 else 0
            for j in range(4)] for i in range(4)])
    # Gershgorin gives strict source and complementary positivity.
    assert all(sum(abs(x) for j,x in enumerate(row) if i!=j)<min(row[i],1-row[i])
               for i,row in enumerate(Y))
    # Monic characteristic polynomials and gcd verify no shared spectrum.
    ps=[[F(1)],[-a[0],F(1)]]
    for j in range(1,4):
        p=ps[-1]
        ps.append(polysub(polysub([F(0)]+p,[a[j]*x for x in p]),
                          [b[j-1]**2*x for x in ps[-2]]))
        assert len(ps[-1])==j+2 and monic_gcd(ps[-2],ps[-1])==[1]
    C=minus(scale(2,Y),eye(4))
    # Exact composition of C compressions; no assuming G compression.
    for N in range(1,4):
        assert top_n(top_n(C,N+1),N)==top_n(C,N)
        y=top_n(Y,N); yy=top_n(Y,N+1)
        c=top_n(C,N); cc=top_n(C,N+1)
        rr=minus(top_n(product(yy,yy),N),product(y,y))
        x=chebyshev(c,2*N+1); xx=chebyshev(cc,2*N+1)
        assert top_n(xx[1],N)==x[1]
        gap=minus(top_n(xx[2],N),x[2])
        assert gap==scale(8,rr) and trace(gap)==8*b[N-1]**2
        h=F(1)
        for j in range(N): h*=b[j]**2
        assert all(x[j][0][0]==xx[j][0][0] for j in range(2*N))
        assert xx[2*N][0][0]-x[2*N][0][0]==2**(4*N-1)*h
        # Same first visible return in moments.
        assert all(powm(yy,j)[0][0]==powm(y,j)[0][0] for j in range(2*N))
        assert powm(yy,2*N)[0][0]-powm(y,2*N)[0][0]==h
    # Dropping coupling removes strict distinction, as required.
    Y2=mat([[F(1,3),0],[0,F(2,5)]])
    c2=minus(scale(2,Y2),eye(2))
    r2=chebyshev(c2,6)
    r1=chebyshev(top_n(c2,1),6)
    assert all(x[0][0]==y[0][0] for x,y in zip(r2,r1))
    print('SGC3–5: exact composable response, spectral nonintersection, first-visible returns, decoupled control PASS')

def source_bounds():
    source=json.loads(Path(__file__).with_name('source_intervals.json').read_text())
    c=[(down(F(x)),up(F(y))) for x,y in source['moments']]
    h=ldl([[c[i+j] for j in range(8)] for i in range(8)])
    bounds=['0.500101','0.384312','0.267245','0.154997','0.072410','0.030592','0.013429']
    for N,lo in enumerate(bounds,1):
        assert 2**(4*N-1)*h[N][0]>F(lo)
        assert div(h[N],h[N-1])[0]>0
        print(f'SGC5 pinned actual source: depth {N}->{N+1} first return {2*N}, gap > {lo}')
    print('SGC4–5 actual source: all seven Jacobi couplings strictly positive, first-visible bounds PASS')

if __name__=='__main__':
    actual() # same pinned source SHA and exact interval checks, require-source flag supported
    variational()
    depth()
    source_bounds()
    print('PASS_SHUNYA_GENERATOR_CLOSURE')
