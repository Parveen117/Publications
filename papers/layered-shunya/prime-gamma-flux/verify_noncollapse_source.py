#!/usr/bin/env python3
"""Fresh complete prime-power/Gamma curvature jets, rational interval arithmetic.
No zero catalogue or RH sign assumption. Prime powers above cutoff are
included through an absolute integer-sum integral bound.
"""
from fractions import Fraction as F
from math import comb,factorial,lcm
from pathlib import Path
import json,hashlib,argparse
from verify_prime_gamma_flux import (I,S,primes,lograt,gamma_layers,upper,
                                     strict_pow10)
T=3*10**12
U=T//2

def prime_power_layers(s,d,C):
    out=[I(0) for _ in range(d+1)]; count=0;ps=primes(C)
    for p in ps:
        logp=lograt(p);m=p;ell=1
        while m<=C:
            t=logp*F(1,m**s);z=logp*ell
            for k in range(d+1):
                out[k]+=t
                if k<d:t=t*z/F(k+1)
            count+=1;m*=p;ell+=1
    lc=lograt(C);assert (lc*s).lo>(d+1)*S
    tails=[]
    for k in range(d+1):
        h=k+1
        integ=sum((lc**(h-j)*F(factorial(h),factorial(h-j)*(s-1)**(j+1))
                   for j in range(h+1)),I(0))*F(1,C**(s-1)*factorial(k))
        out[k]+=upper(integ);tails.append(integ)
    return [v*((-1)**(k+1)) for k,v in enumerate(out)],tails,len(ps),count

def taylor(s,d,C):
    gamma,gt=gamma_layers(s,d,512,44)
    prime,pt,np,npp=prime_power_layers(s,d,C)
    pole=[I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1)))) for k in range(d+1)]
    Q=[pole[k]+gamma[k]+prime[k] for k in range(d+1)]
    assert Q[0].positive()
    return Q,gt,pt,np,npp

def gb(x,k):
    v=F(1)
    for j in range(k):v*=F(x-j,j+1)
    return v

def rows(s,n):
    # Q(s)c_l = [z^l] Q(1/2 + b sqrt(1-z))/sqrt(1-z).
    # Expand (sqrt(1-z)-1)^k/sqrt(1-z) by finite binomial sum.
    d=2*n;b=F(2*s-1,2)
    tab=[[(-1)**l*gb(F(j-1,2),l) for j in range(d+1)] for l in range(d+1)]
    c=[[F(0)]*(d+1) for _ in range(d+1)]
    for l in range(d+1):
        for k in range(l+1):
            c[l][k]=b**k*sum(((-1)**(k-j)*comb(k,j)*tab[l][j] for j in range(k+1)),F(0))
    B=[[c[l+1][k]-c[l+2][k] for k in range(d+1)] for l in range(d-1)]
    return c,B

def integer_rows(B):
    D=lcm(*(x.denominator for row in B for x in row))
    return D,[[int(x*D) for x in row] for row in B]

def enclosure(coeff,D,Q):
    lo=0;hi=0
    for c,v in zip(coeff,Q):
        a=c*v.lo;b=c*v.hi
        lo+=min(a,b);hi+=max(a,b)
    return I(lo//D,-((-hi)//D),raw=True)

def proposal(H):
    n=len(H);t=[[(v.lo+v.hi)//2 for v in row] for row in H]
    L=[[0]*n for _ in range(n)];d=[]
    for i in range(n):
        for j in range(i):
            v=t[i][j]-sum(L[i][k]*L[j][k]*d[k] for k in range(j))//(S*S)
            if d[j]==0:raise ValueError('zero proposal pivot')
            L[i][j]=v*S//d[j]
        di=t[i][i]-sum(L[i][k]**2*d[k] for k in range(i))//(S*S)
        if di==0:raise ValueError('zero proposal pivot')
        d.append(di);L[i][i]=S
    R=[[0]*n for _ in range(n)]
    for i in range(n):
        R[i][i]=S
        for j in range(i-1,-1,-1):
            R[i][j]=-sum(R[i][k]*L[k][j] for k in range(j+1,i+1))//S
    return R

def certify(s,n,C,prior):
    Q,gt,pt,np,npp=taylor(s,2*n,C)
    old=[I(*map(F,z)) for z in prior['raw_wave']]
    for l in range(min(len(old),len(Q))):
        v=Q[0] if l==0 else sum((Q[k]*((2*s-1)**k*comb(l-1,k-1)) for k in range(1,l+1)),I(0))/2
        assert v.overlaps(old[l]),('old wave mismatch',l)
    print('Fresh Q jets',s,len(Q),'old overlaps',min(len(old),len(Q)),flush=True)
    cr,B=rows(s,n);D,BI=integer_rows(B)
    Hs=[enclosure(row,D,Q) for row in BI];H=[[Hs[i+j] for j in range(n)] for i in range(n)]
    R=proposal(H)
    assert all(R[i][i]==S and all(R[i][j]==0 for j in range(i+1,n)) for i in range(n))
    A=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            c=[0]*(2*n-1)
            for k in range(i+1):
                for l in range(j+1):c[k+l]+=R[i][k]*R[j][l]
            coeff=[sum(v*BI[k][t] for k,v in enumerate(c) if v) for t in range(2*n+1)]
            A[i][j]=A[j][i]=enclosure(coeff,D*S*S,Q)
    # Certify the largest leading block satisfying the exact relative diagonal bound.
    size=0
    for m in range(1,n+1):
        ds=[A[i][i].lo for i in range(m)]
        if min(ds)<=0:break
        if any((2*m*A[i][j].maxabs())**2>=ds[i]*ds[j] for i in range(m) for j in range(i)):break
        size=m
    assert size>0
    a=F(2*s-1,2)**2;qhi=F(Q[0].hi,S)
    def tail(height):
        u=a/(a+height**2-F(1,4))
        v=[sum(F(abs(R[i][j]),S)*u**j for j in range(i+1)) for i in range(size)]
        return 4*u*qhi*sum(K*K/F(A[i][i].lo,S) for i,K in enumerate(v))
    bt,bu=tail(T),tail(U)
    assert bu<1
    beta=bt/(1-bu);rate=(a+U*U)/(a+T*T-F(1,4))
    def ceil(x):
        grid=10**30;return F(-((-x.numerator*grid)//x.denominator),grid)
    result={'s':s,'requested_dimension':n,'certified_dimension':size,'prime_cutoff':C,
            'retained_primes':np,'retained_prime_powers':npp,'prior_wave_overlaps':min(len(old),len(Q)),
            'relative_diagonal_controls':size*(size-1)//2,
            'tail_M_upper_T':str(ceil(bt)),'tail_M_upper_U':str(ceil(bu)),
            'deficit_upper':str(ceil(2*bt/(1+2*bt))),
            'shifted_deficit_upper_r0':str(ceil(2*beta/(1+beta))),
            'shifted_decay_base_upper':str(ceil(rate*rate)),
            'Q_intervals_sha256':hashlib.sha256(json.dumps([v.bounds() for v in Q],separators=(',',':')).encode()).hexdigest(),
            'basis_sha256':hashlib.sha256(json.dumps(R,separators=(',',':')).encode()).hexdigest()}
    print(json.dumps(result,indent=2),flush=True)
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--dimension',type=int,default=40);p.add_argument('--cutoff',type=int,default=65536);p.add_argument('--anchors',type=int,nargs='+',default=[29,31]);p.add_argument('--output',default='NONCOLLAPSE_SOURCE_CERTIFICATE.json');args=p.parse_args()
    base=Path(__file__).resolve().parent;src=base/'PGF_SOURCE_EXTRACT.json';prior=json.loads(src.read_text())['records']
    rec=[certify(s,args.dimension,args.cutoff,next(x for x in prior if x['s']==s)) for s in args.anchors]
    out={'status':'FINITE_SIGNED_CURVATURE_ONLY','source_extract_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'records':rec,'all_order_RH':False}
    (base/args.output).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
