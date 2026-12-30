#!/usr/bin/env python3
"""Exact finite exponential path controls on rational dilation lattice.
The source is b2/b3 from TPR; these are real rational dilation paths,
not fitted prime values or a proof that the limiting norm is zero.
"""
from fractions import Fraction as Q
from math import lcm
import argparse,json


def need(v,msg):
    if not v: raise RuntimeError(msg)


def field(key,m):
    q,p=key
    return (m//p)%q


def log_bounds(q,J=48):
    a=Q(q-1,q+1)
    lo=2*sum((a**(2*k+1)/(2*k+1) for k in range(J)),Q(0))
    hi=lo+2*a**(2*J+1)/((2*J+1)*(1-a*a))
    return lo,hi


def bounds_decimal(lo,hi,P=9):
    D=10**P
    a=lo.numerator*D//lo.denominator
    b=-((-hi.numerator*D)//hi.denominator)
    return [f"{x//D}.{x%D:0{P}d}" for x in (a,b)]


def single_seed_lower(q):
    l,h=log_bounds(q)
    return 1-Q(q,(q-1)**2)*h*h,1-Q(q,(q-1)**2)*l*l


def round_int(n,d):
    k=n//d
    return k+int(2*(n-k*d)>d)


def train(seeds,pmax,M,sweeps):
    G=2**20; W=2**44
    # x=m/4; every seed is exactly 1 on x in [1,5/4) at p=4.
    anchor=(seeds[0],4)
    c={anchor:G}
    dirs=[(q,p) for q in seeds for p in range(4,pmax+1)
          if (q,p)!=anchor]
    ms=list(range(4,M+1))
    ws=[4*W//(m*(m+1)) for m in ms]
    r=[G*(field(anchor,m)-1) for m in ms]
    fields=[[field(k,m)-(field(anchor,m) if k[1]==4 else 0)
             for m in ms] for k in dirs]
    gram=[]
    for i in range(len(dirs)):
        row=[]
        for j in range(len(dirs)):
            if j<i: row.append(gram[j][i]);continue
            row.append(sum(w*x*y for w,x,y in zip(ws,fields[i],fields[j])))
        gram.append(row)
    cross=[sum(w*x*y for w,x,y in zip(ws,r,f)) for f in fields]
    cnt=0
    for _ in range(sweeps):
        for i,k in enumerate(dirs):
            A=gram[i][i]; need(A>0,"nonzero exponential path")
            v=round_int(-cross[i],A)
            need(v*v*A+2*v*cross[i]<=0,"exact projection objective descent")
            if not v: continue
            cnt+=1
            c[k]=c.get(k,0)+v
            if k[1]==4: c[anchor]=c.get(anchor,0)-v
            for j in range(len(dirs)): cross[j]+=v*gram[j][i]
    need(sum(v for (q,p),v in c.items() if p==4)==G,"retained first cut")
    return {k:Q(v,G) for k,v in c.items() if v},cnt


def certify(cs,M):
    D=lcm(*(v.denominator for v in cs.values()),1)
    ints=[(k,v.numerator*(D//v.denominator)) for k,v in cs.items()]
    S=2**72; low=high=0
    for m in range(4,M+1):
        v=sum(c*field(k,m) for k,c in ints)-D
        den=m*(m+1)
        low+=(4*S//den)*v*v
        high+=((4*S+den-1)//den)*v*v
    lo,hi=Q(low,S*D*D),Q(high,S*D*D)
    u=sum((c*Q(q-1,2) for (q,p),c in cs.items()),Q(0))-1
    P=u*u
    Delta=2*abs(u)*sum((abs(c)*p*q*Q(q-1,2) for (q,p),c in cs.items()),Q(0))
    keys=list(cs)
    for i,(q,p) in enumerate(keys):
        a=cs[q,p]
        for j in range(i,len(keys)):
            r,d=keys[j];b=cs[r,d];L=lcm(p*q,d*r)
            # Centered product cleared of quarters.
            cov=Q(sum((2*field((q,p),m)-q+1)*(2*field((r,d),m)-r+1)
                      for m in range(L)),4*L)
            fac=1 if i==j else 2
            P+=fac*a*b*cov
            Delta+=fac*abs(a*b)*L*(Q((q-1)*(r-1),4)+abs(cov))
    need(P>=0,"period square nonnegative")
    center=4*P/(M+1); error=4*Delta/Q((M+1)*(M+2))
    env=1+sum((abs(c)*(q-1) for (q,p),c in cs.items()),Q(0))
    lo+=max(Q(0),center-error)
    hi+=min(center+error,4*env*env/(M+1))
    need(lo<=hi,"outward critical norm")
    return lo,hi


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    p.add_argument("--pmax",type=int,default=40)
    p.add_argument("--train",type=int,default=2048)
    p.add_argument("--validation",type=int,default=262144)
    p.add_argument("--sweeps",type=int,default=32)
    a=p.parse_args()
    lo2,hi2=single_seed_lower(2)
    lo3,hi3=single_seed_lower(3)
    records=[]
    for seeds in [(2,),(3,),(2,3)]:
        c,moves=train(seeds,a.pmax,a.train,a.sweeps)
        lo,hi=certify(c,a.validation)
        records.append({"seeds":list(seeds),"squared_error":bounds_decimal(lo,hi),
                        "bounds":[str(lo),str(hi)],"nonincreasing_updates":moves,
                        "active_paths":len(c),"beats_single_2_lower":hi<lo2,
                        "beats_single_3_lower":hi<lo3,
                        "coefficients":{f"q{q}_r{p}/4":str(v) for (q,p),v in c.items()}})
    # Independent check: single seed lower bounds from exact cutoff factors.
    need(lo2>0 and lo3>0,"strict one-chart floors")
    need(not records[0]["beats_single_2_lower"] and not records[1]["beats_single_3_lower"],
         "single seed bound contradiction")
    print(json.dumps({"status":"pass","single_seed_chart_lower_2":bounds_decimal(lo2,hi2),
                      "single_seed_chart_lower_3":bounds_decimal(lo3,hi3),
                      "pmax":a.pmax,"train_cell":a.train,"validation_cell":a.validation,
                      "sweeps":a.sweeps,"records":records,"inner_gap_zero":"unproved"},
                      indent=2,sort_keys=True))
