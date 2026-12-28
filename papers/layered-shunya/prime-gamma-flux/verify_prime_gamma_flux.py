#!/usr/bin/env python3
"""Rigorous rational-grid complete prime–Gamma Cayley jets and flux endpoint margins.

No float, zero catalogue, analytic-continuation numerics, or assumed RH positivity.
Every finite interval uses integer floor/ceiling at 10**DIGITS; analytic tails in THEOREM.
"""
from __future__ import annotations
import argparse, json, hashlib, sys
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache
from pathlib import Path

DIGITS = 185
S = 10**DIGITS

def ceildiv(a,b):
    assert b>0
    return -((-a)//b)

class I:
    __slots__=('lo','hi')
    def __init__(self,x=0,y=None,*,raw=False):
        if raw:
            self.lo,self.hi=x,y
        elif isinstance(x,I) and y is None:
            self.lo,self.hi=x.lo,x.hi
        else:
            x=F(x); y=x if y is None else F(y)
            self.lo=x.numerator*S//x.denominator
            self.hi=ceildiv(y.numerator*S,y.denominator)
        assert self.lo<=self.hi
    def __add__(self,b):
        b=I(b); return I(self.lo+b.lo,self.hi+b.hi,raw=True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,raw=True)
    def __sub__(self,b): return self+-I(b)
    def __rsub__(self,b): return I(b)+-self
    def __mul__(self,b):
        if type(b) is int:
            return I(min(b*self.lo,b*self.hi),max(b*self.lo,b*self.hi),raw=True)
        if isinstance(b,F):
            a,c=self.lo*b.numerator,self.hi*b.numerator
            return I(min(a,c)//b.denominator,ceildiv(max(a,c),b.denominator),raw=True)
        b=I(b); v=[self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi]
        return I(min(v)//S,ceildiv(max(v),S),raw=True)
    __rmul__=__mul__
    def __truediv__(self,b):
        if isinstance(b,(int,F)):
            return self* (1/F(b))
        b=I(b)
        if b.lo<=0<=b.hi: raise ZeroDivisionError("interval contains zero")
        if b.hi<0: return (-self)/(-b)
        low=min(self.lo*S//b.lo,self.lo*S//b.hi,self.hi*S//b.lo,self.hi*S//b.hi)
        high=max(ceildiv(self.lo*S,b.lo),ceildiv(self.lo*S,b.hi),ceildiv(self.hi*S,b.lo),ceildiv(self.hi*S,b.hi))
        return I(low,high,raw=True)
    def __pow__(self,n):
        assert type(n) is int and n>=0
        a=I(1); b=self
        while n:
            if n&1:a=a*b
            n//=2
            if n:b=b*b
        return a
    def positive(self): return self.lo>0
    def contains(self,b):
        b=I(b); return self.lo<=b.lo and self.hi>=b.hi
    def overlaps(self,b):
        b=I(b); return self.lo<=b.hi and b.lo<=self.hi
    def bounds(self): return [str(F(self.lo,S)),str(F(self.hi,S))]
    def maxabs(self): return max(abs(self.lo),abs(self.hi))

def widen(x,e):
    x=I(x); e=I(e); assert e.lo>=0
    return I(x.lo-e.hi,x.hi+e.hi,raw=True)
def upper(x): return I(0,max(0,I(x).hi),raw=True)
def floor_power10(x):
    """Greatest e with 10**e < positive lower bound; strict even at exact power."""
    assert x.lo>0
    e=len(str(x.lo))-1-DIGITS
    if F(x.lo,S)<=F(10)**e: e-=1
    return e

LOG_TERMS=230
@lru_cache(None)
def atanh_log_unit(r):
    """log r for 1<=r<=2, positive tail of atanh expansion."""
    r=F(r); assert 1<=r<=2
    t=I((r-1)/(r+1)); zz=t*t; p=t; out=I(0)
    for j in range(LOG_TERMS):
        out=out+p/F(2*j+1); p=p*zz
    tail=p/(I(1)-zz)/F(2*LOG_TERMS+1)
    return (out+upper(tail))*2

@lru_cache(None)
def lograt(r):
    r=F(r); assert r>0
    e=0
    while r>=2:r/=2;e+=1
    while r<1:r*=2;e-=1
    return atanh_log_unit(r)+atanh_log_unit(F(2))*e

def loginterval(x):
    assert x.lo>0
    a=lograt(F(x.lo,S)); b=lograt(F(x.hi,S))
    return I(a.lo,b.hi,raw=True)

def atan_inverse(q,terms=150):
    out=I(0)
    for j in range(terms):
        out+=I(F((-1)**j,(2*j+1)*q**(2*j+1)))
    nxt=I(F((-1)**terms,(2*terms+1)*q**(2*terms+1)))
    return out+I(min(0,nxt.lo),max(0,nxt.hi),raw=True)

@lru_cache(None)
def logpi():
    return loginterval(16*atan_inverse(5)-4*atan_inverse(239))

@lru_cache(None)
def bernoulli(n):
    B=[F(1)]
    for k in range(1,n+1):
        B.append(-sum(F(comb(k+1,j))*B[j] for j in range(k))/F(k+1))
    return B

def rising(r,k):
    a=1
    for j in range(k):a*=r+j
    return a

def gamma_layers(s,degree,shift=512,terms=44):
    v=F(s,2); y=v+shift; B=bernoulli(2*terms)
    psi=lograt(y)-I(1/(2*y))
    for j in range(1,terms+1):
        psi-=I(B[2*j]/(2*j*y**(2*j)))
    psi=widen(psi,abs(B[2*terms]/(2*terms*y**(2*terms))))
    psi-=sum((I(1/(v+j)) for j in range(shift)),I(0))
    result=[(psi-logpi())/2]; rem=[]
    for k in range(1,degree+1):
        r=k+1
        z=sum((I(1/(v+j)**r) for j in range(shift)),I(0))
        z+=I(y**(1-r)/(r-1)+1/(2*y**r))
        last=F(0)
        for j in range(1,terms+1):
            last=B[2*j]*rising(r,2*j-1)/(factorial(2*j)*y**(r+2*j-1))
            z+=I(last)
        z=widen(z,abs(last))
        result.append(z*F((-1)**(k+1),2**(k+1)))
        rem.append(I(abs(last)/2**(k+1)))
    return result,rem

def primes(C):
    a=bytearray(b'\1')*(C+1);a[:2]=b'\0\0'
    p=2
    while p*p<=C:
        if a[p]:a[p*p:C+1:p]=b'\0'*((C-p*p)//p+1)
        p+=1
    return [j for j in range(2,C+1) if a[j]]

def eulerian(d):
    rows=[[1]]
    for k in range(d):
        a=rows[-1]; b=[0]*(len(a)+1)
        for j,w in enumerate(a):
            b[j]+=(j+1)*w;b[j+1]+=(k-j)*w
        while len(b)>1 and b[-1]==0:b.pop()
        rows.append(b)
    for k,row in enumerate(rows):
        assert row[0]==1 and sum(row)==factorial(k) and min(row)>=0
    return rows

def euler_layers(s,d,C):
    ps=primes(C); rows=eulerian(d); E=[I(0) for _ in range(d+1)]
    logC=lograt(C)
    assert (logC*s).lo>(d+1)*S, "integral test monotonicity"
    for p in ps:
        u=I(F(1,p**s)); ub=I(1)/(I(1)-u)
        l=lograt(p); lfac=l; den=ub
        for k,row in enumerate(rows):
            h=I(0)
            for coeff in reversed(row):h=h*u+coeff
            E[k]+=lfac*u*h*den
            lfac=lfac*l/F(k+1); den=den*ub
    u0=F(1,(C+1)**s); tails=[]
    # P_k(u)<=1+(k!-1)u preserves the 1/k! tail factor.
    for k in range(d+1):
        h=k+1
        integral=sum((logC**(h-j)*F(factorial(h),factorial(h-j)*(s-1)**(j+1)) for j in range(h+1)),I(0))*F(1,C**(s-1))
        tail=integral*F(1+(factorial(k)-1)*u0,factorial(k)*(1-u0)**(k+1))
        E[k]=E[k]+upper(tail)
        tails.append(tail)
    return [x*((-1)**(k+1)) for k,x in enumerate(E)],tails,len(ps)

def toeplitz(s,m,C,shift=512,terms=44):
    # Q(t)=xi'(t)/xi(t), expanded at ordinary s. Need degrees 0..m-1.
    d=m-1; gamma,gt=gamma_layers(s,d,shift,terms); prime,pt,count=euler_layers(s,d,C)
    pole=[I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1)))) for k in range(m)]
    Q=[pole[k]+gamma[k]+prime[k] for k in range(m)]
    assert Q[0].positive()
    # Cayley s(z)=s+(2s-1)z/(1-z).
    g=[Q[0]]
    for n in range(1,m):
        g.append(sum((Q[k]*((2*s-1)**k*comb(n-1,k-1)) for k in range(1,n+1)),I(0))/2)
    return Q,g,gt,pt,count

def ldl_toeplitz(g):
    m=len(g); L=[[I(0) for j in range(m)] for i in range(m)]; piv=[]; dlo=F(1);dhi=F(1);dets=[]
    for i in range(m):
        for j in range(i):
            L[i][j]=(g[i-j]-sum((L[i][k]*L[j][k]*piv[k] for k in range(j)),I(0)))/piv[j]
        p=g[0]-sum((L[i][k]*L[i][k]*piv[k] for k in range(i)),I(0))
        if not p.positive():break
        L[i][i]=I(1); piv.append(p);dlo*=F(p.lo,S);dhi*=F(p.hi,S);dets.append((dlo,dhi))
    return piv,dets

def strict_pow10(x):
    x=F(x); assert x>0
    e=len(str(x.numerator))-len(str(x.denominator))
    while F(10)**e>=x:e-=1
    while F(10)**(e+1)<x:e+=1
    return e

def pair_bounds(p):return [str(p[0]),str(p[1])]

def cheb(n):
    # T_n(1-2y)
    a=[1];b=[1,-2]
    for k in range(1,n):
        c=[0]*(len(b)+1)
        for i,v in enumerate(b):c[i]+=2*v;c[i+1]-=4*v
        for i,v in enumerate(a):c[i]-=v
        a,b=b,c
    return a if n==0 else b

def overlap_source(g,archive):
    c=[I(F(lo),F(hi)) for lo,hi in archive["moments"]]
    n=min(len(g),len(c)); assert n>=16
    for k in range(n):
        target=sum((c[j]*v for j,v in enumerate(cheb(k))),I(0))
        reading=g[k]/g[0]
        assert reading.overlaps(target),("archive mismatch",k)
    return n

def controls():
    # Closed-form interval operation checks on exact rational constants.
    for p in (F(-7,3),F(2,7),F(0),F(9,11)):
        for q in (F(-5,7),F(11,13)):
            assert (I(p)+I(q)).contains(p+q)
            assert (I(p)*I(q)).contains(p*q)
            assert (I(p)/I(q)).contains(p/q)
    # Pole of 1/(s-1) has Cayley root (1-2b)/(1+2b) with radius <1.
    b=F(57,2); r=-(b+F(1,2))/(b-F(1,2))
    assert abs(r)>1
    for n in range(1,15):
        # coefficient via direct Q Taylor composition vs rational recurrence
        actual=sum(F((-1)**k,(b-F(1,2))**(k+1))*(2*b)**k*comb(n-1,k-1) for k in range(1,n+1))
        exact=(r-1)*r**(n-1)/(b-F(1,2))
        assert actual==exact
    # CND failure despite positive first two distances (LSG fixture).
    assert len(ldl_toeplitz([I(1),I(F(9,4))])[0])==1
    # Non-positive pivot is not accepted, even if interval includes zero.
    assert len(ldl_toeplitz([I(1),I(1)])[0])==1
    return 16+16+16+14+2  # item count reported separately from source pivots

def one(s,m,C,archive=None):
    Q,g,gt,pt,count=toeplitz(s,m,C)
    piv,det=ldl_toeplitz(g)
    checks=overlap_source(g,archive) if archive is not None else 0
    print(f"s={s} cutoff={C}: {len(piv)}/{m} positive pivots, archive overlaps {checks}",flush=True)
    if piv:print("smallest pivot > 10^",min(floor_power10(p) for p in piv),"last determinant > 10^",strict_pow10(det[-1][0]),flush=True)
    return {"s":s,"m":m,"cutoff":C,"retained_primes":count,"positive_pivots":len(piv),"archive_overlaps":checks,
            "Q0":Q[0].bounds(),"raw_wave":[x.bounds() for x in g],"Q_coefficients":[x.bounds() for x in Q],
            "gamma_remainders":[x.bounds() for x in gt],"prime_tail_upper":[x.bounds() for x in pt],
            "pivots":[x.bounds() for x in piv],"determinants":[pair_bounds(x) for x in det],
            "strict_pivot_power10":[floor_power10(p) for p in piv],"strict_det_power10":[strict_pow10(p[0]) for p in det]}

def run(m=32,C=16384,anchors=(29,31)):
    base=Path(__file__).resolve().parent
    archive=json.loads((base/"source_intervals.json").read_text())
    assert archive["anchor"]=="3249/4"
    controls()
    records=[one(s,m,C,archive if s==29 else None) for s in anchors]
    margins=[]
    if len(records)>1:
        a,b=records[:2]
        for k in range(1,min(a["positive_pivots"],b["positive_pivots"])+1):
            d0=tuple(map(F,a["determinants"][k-1]));d1=tuple(map(F,b["determinants"][k-1]));q0=tuple(map(F,a["Q0"]))
            assert d0[0]>0 and d1[0]>0
            # Unnormalized integrated flux = det G(b)-det G(a).
            flux=(d1[0]-d0[1],d1[1]-d0[0])
            # Ratio F / [J D(b)] cancels Q0**k exactly.
            ratio=(1-d0[1]/d1[0],1-d0[0]/d1[1])
            gap=(d0[0]/q0[1]**k,d0[1]/q0[0]**k)
            margins.append({"order":k,"raw_integral":pair_bounds(flux),"flux_over_endpoint_budget":pair_bounds(ratio),
                            "strict_raw_margin_power10":strict_pow10(d0[0]),
                            "strict_normalized_margin_power10":strict_pow10(gap[0])})
    result={"schema":"PGF_COMPLETE_SOURCE_RATIONAL_GRID_V1","decimal_grid":DIGITS,"log_terms":LOG_TERMS,"hurwitz_shift":512,"gamma_terms":44,
            "status":"PASS_ALL_REQUESTED_FINITE_BANKS" if all(r["positive_pivots"]==m for r in records) else "INCOMPLETE_INTERVAL_POSITIVITY",
            "records":records,"short_interval_flux":margins,"all_order_RH":False,
            "archive_sha256":hashlib.sha256((base/"source_intervals.json").read_bytes()).hexdigest(),
            "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,default=32);p.add_argument('--cutoff',type=int,default=16384)
    p.add_argument('--anchors',type=int,nargs='+',default=[29,31]);p.add_argument('--output',default='PGF_CERTIFICATE.json');args=p.parse_args()
    assert args.order>=16 and args.cutoff>=2 and all(s>=3 for s in args.anchors)
    r=run(args.order,args.cutoff,args.anchors)
    Path(args.output).write_text(json.dumps(r,indent=2)+'\n')
    print(r['status'],flush=True)
