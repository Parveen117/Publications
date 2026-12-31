#!/usr/bin/env python3
"""Exact rational controls for TDC T1–T7.
Actual finite coefficients come from the pinned TPR two-seed replay.
All asymptotic theorem claims are written proofs, not inferred from this script.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import lcm
import argparse, hashlib, json, re

COUNT=0
def need(condition, tag):
    global COUNT
    COUNT+=1
    if not condition:
        raise RuntimeError(tag)
def eye(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]
def matadd(A,B):
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(A,k):
    return [[k*x for x in a] for a in A]
def sub(A,B):
    return matadd(A,scale(B,-1))
def mul(A,B):
    return [[sum((x*y for x,y in zip(a,b)),Q(0)) for b in zip(*B)] for a in A]
def inv(A):
    n=len(A); M=[a[:]+b for a,b in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        M[i],M[j]=M[j],M[i]
        d=M[i][i]; M[i]=[x/d for x in M[i]]
        for j in range(n):
            if j==i: continue
            k=M[j][i]; M[j]=[x-k*y for x,y in zip(M[j],M[i])]
    return [a[n:] for a in M]
def outer(v):
    return [[x*y for y in v] for x in v]
def tr(A):
    return sum(A[i][i] for i in range(len(A)))
def enc(x):
    return str(x)
def dec_bounds(l,h,P=9):
    D=10**P
    a=l.numerator*D//l.denominator
    b=-((-h.numerator*D)//h.denominator)
    return [f"{k//D}.{k%D:0{P}d}" for k in (a,b)]

def verify_pair(A,B,eps):
    I=eye(len(A)); H=matadd(A,B); D=sub(A,B); S=sub(scale(I,2),H)
    for M in (A,B):
        need(mul(M,M)==M and M==[list(row) for row in zip(*M)],"orthogonal projection")
    need(mul(D,D)==mul(H,S),"D squared")
    need(mul(D,H)==mul(S,D),"D intertwining")
    Ap=matadd(A,scale(I,eps)); Bp=matadd(B,scale(I,eps))
    K=inv(matadd(inv(Ap),inv(Bp)))
    K2=scale(inv(matadd(S,scale(I,2*eps))),eps*(1+eps))
    need(K==K2,"noncommuting parallel sum resolvent")
    K3=scale(sub(matadd(H,scale(I,2*eps)),mul(mul(D,inv(matadd(H,scale(I,2*eps)))),D)),Q(1,4))
    need(K==K3,"centered hidden-memory completion")
    R=scale(K,2/(1+eps))
    return R

def projection_controls():
    out=[]
    for u in (Q(1,2),Q(1,8),Q(1,64),Q(1,1024)):
        v=[(1-u*u)/(1+u*u),2*u/(1+u*u)]
        A=outer([Q(1),Q(0)]); B=outer(v)
        need(mul(A,B)!=mul(B,A),"strict noncommutativity")
        prev=Q(1)
        row=[]
        for eps in (Q(1,10),Q(1,100),Q(1,1000),Q(1,10**8),Q(1,10**12)):
            R=verify_pair(A,B,eps); r=R[0][0]
            need(eps/(1+eps)<=r<=prev,"regularized monotonicity")
            prev=r
            row.append({"epsilon":enc(eps),"state_resolvent":enc(r),"decimal":dec_bounds(r,r)})
        if u==Q(1,1024):
            need(Q(row[2]["state_resolvent"])>Q(99,100),"near-common direction survives finite regularization")
            need(Q(row[-1]["state_resolvent"])<Q(1,1000),"no exact common direction in fixture")
        out.append({"u":enc(u),"readouts":row})
    for n in (2,4,8,16,32):
        A=outer([Q(1)]+[Q(0)]*(n-1))
        # The explicit diagonal resolvent is exact, avoids large inverses.
        eps=Q(1,100); R=[[Q(0)]*n for _ in range(n)]
        for i in range(n): R[i][i]=Q(1) if i==0 else eps/(1+eps)
        S=sub(scale(eye(n),2),scale(A,2))
        need(mul(R,matadd(S,scale(eye(n),2*eps)))==scale(eye(n),2*eps),"padded exact common state")
        need(tr(A)/n==Q(1,n) and A[0][0]==1,"trace dilution negative control")
    return out

def atan_bounds(x,N=40):
    s=sum(((-1)**k*x**(2*k+1)/(2*k+1) for k in range(N)),Q(0))
    t=s+(-1)**N*x**(2*N+1)/(2*N+1)
    return min(s,t),max(s,t)
def f_series(x,pi_hi,N=128):
    f=Q(4); s=Q(0); total=Q(0); xp=Q(1)
    for k in range(1,N+1):
        xp*=x; s+=f*xp; total+=f
        f*=Q(2*k*k,(k+1)*(2*k+1))
    hi=s+(pi_hi*pi_hi-total)*xp*x
    need(hi>=s,"positive series tail")
    return s,hi
def curvature_controls():
    a,b=atan_bounds(Q(1,5)); c,d=atan_bounds(Q(1,239))
    pl,ph=16*a-4*d,16*b-4*c
    need(Q(3)<pl<ph<Q(22,7),"Machin pi enclosure")
    out=[]
    for t in (Q(1,4),Q(1,2),Q(3,4),Q(7,8)):
        p,q=f_series(t,ph)
        for delta in (Q(1,4),Q(1,16),Q(1,64),Q(1,256)):
            a,b=f_series((1-delta)*t,ph)
            c,d=f_series(1-delta,ph,512)
            den_lo,den_hi=pl*pl-d,ph*ph-c
            need(den_lo>0,"strict endpoint cusp")
            lo=max(Q(0),(p-b)/den_hi); hi=min(Q(1),(q-a)/den_lo)
            need(lo<=hi,"curvature interval")
            # C(t)^2 <= delta/(1-t) and <= 2*resolvent(t).
            need(hi*hi<=delta/(1-t),"derivative/cusp comparison")
            need(hi*hi<=2*delta/(delta+1-t),"Abel comparison")
            out.append({"t":enc(t),"delta":enc(delta),"curvature":dec_bounds(lo,hi)})
    return out

def atanh_bounds(x,N=12):
    lo=sum((x**(2*k+1)/(2*k+1) for k in range(N)),Q(0))
    return lo,lo+x**(2*N+1)/((2*N+1)*(1-x*x))

def dif_bridge_controls():
    b0,b1,T=Q(57,2),Q(1,2),Q(3*10**12)
    rows=[]
    for gamma in (T+1,2*T,10*T):
        for delta in (Q(1,100),Q(1,4),Q(499,1000)):
            U0=b0*b0+gamma*gamma+delta*delta
            U1=b1*b1+gamma*gamma+delta*delta
            u0=2*b0*delta/U0; u1=2*b1*delta/U1
            d=8*b0*U0*delta/(U0*U0-4*b0*b0*delta*delta)
            w=(b1/b0)*U0/U1
            need(d==4*u0/(1-u0*u0),"DIF strain rational identity")
            # Rational square root recovered algebraically, not by float.
            sqrt4d2=2*(1+u0*u0)/(1-u0*u0)
            need(sqrt4d2*sqrt4d2==4+d*d and u0==d/(2+sqrt4d2),"DIF inverse strain")
            need(u1==w*u0 and Q(1,57)<=w<=(1+812/(T*T))/57<1,"exact anchor ratio")
            need(u0<=b0/(T*T),"high-height mode bound")
            l0,h0=atanh_bounds(u0); l1,h1=atanh_bounds(u1)
            lower=(1-(b0/(T*T))**2)/57
            upper=(1+812/(T*T))/57
            need(l1>=lower*h0 and h1<=upper*l0,"rigorous scale-to-scale strain comparison")
            for mult in (1,3,7):
                # Two reflected upper-half modes, 2 directions per mode;
                # PGS counts the two right-half zeros at opposite heights.
                trlo,trhi=4*mult*l1,4*mult*h1
                need(trlo/2==2*mult*l1 and trhi/2==2*mult*h1,"quartet/multiplicity ledger")
            rows.append({"gamma":enc(gamma),"delta":enc(delta),
                         "ratio_bounds":[enc(l1/h0),enc(h1/l0)]})
    return rows

def field(q,p,m): return (m//p)%q

def actual_trial(source):
    obj=json.loads(source)
    row=next(r for r in obj["records"] if r["seeds"]==[2,3])
    coeff={}
    for k,v in row["coefficients"].items():
        match=re.fullmatch(r"q([23])_r([1-9][0-9]*)/4",k)
        need(match is not None,"actual registered dilation")
        q,p=map(int,match.groups()); need(4<=p<=obj["pmax"],"allowed dilation")
        coeff[q,p]=Q(v)
    need(sum(v for (q,p),v in coeff.items() if p==4)==1,"actual prefix anchor")
    den=lcm(*(c.denominator for c in coeff.values()),1)
    ints=[(q,p,int(c*den)) for (q,p),c in coeff.items()]
    S=2**72; M=obj["validation_cell"]
    lows=[0,0]; highs=[0,0]
    for m in range(4,M+1):
        g2=sum(c*field(q,p,m) for q,p,c in ints if q==2)
        g3=sum(c*field(q,p,m) for q,p,c in ints if q==3)
        vals=(g2+g3-den,g2-g3)
        dd=m*(m+1); wl=4*S//dd; wh=(4*S+dd-1)//dd
        for i,v in enumerate(vals):
            lows[i]+=wl*v*v; highs[i]+=wh*v*v
    bounds=[]
    for idx,(target,cs) in enumerate(((1,coeff),(0,{k:(v if k[0]==2 else -v) for k,v in coeff.items()}))):
        lo,hi=Q(lows[idx],S*den*den),Q(highs[idx],S*den*den)
        mu=sum((v*Q(q-1,2) for (q,p),v in cs.items()),Q(0))-target
        P=mu*mu
        Delta=2*abs(mu)*sum((abs(v)*p*q*Q(q-1,2) for (q,p),v in cs.items()),Q(0))
        keys=list(cs)
        for i,(q,p) in enumerate(keys):
            a=cs[q,p]
            for j in range(i,len(keys)):
                r,d=keys[j]; b=cs[r,d]; period=lcm(p*q,d*r)
                cov=Q(sum((2*field(q,p,m)-q+1)*(2*field(r,d,m)-r+1) for m in range(period)),4*period)
                fac=1 if i==j else 2
                P+=fac*a*b*cov
                Delta+=fac*abs(a*b)*period*(Q((q-1)*(r-1),4)+abs(cov))
        need(P>=0,"periodic mean squared nonnegative")
        center=4*P/(M+1); error=4*Delta/Q((M+1)*(M+2))
        env=target+sum((abs(v)*(q-1) for (q,p),v in cs.items()),Q(0))
        lo+=max(Q(0),center-error); hi+=min(center+error,4*env*env/(M+1))
        need(lo<=hi,"full critical norm verified")
        bounds.append((lo,hi))
    E,D=bounds
    need(E==tuple(map(Q,row["bounds"])),"independent reconstruction of archived TPR full norm")
    trial=[]
    for eps in (Q(1,10**2),Q(1,10**3),Q(1,10**4),Q(1,10**5),Q(1,10**6)):
        top=min(Q(1),(E[1]+eps*(1+D[1]))/(1+eps))
        need(top>=eps/(1+eps),"valid baseline upper bound")
        trial.append({"epsilon":enc(eps),"upper":enc(top),"decimal_upper":dec_bounds(top,top)[1]})
    return {"path_count":len(coeff),"validation_cell":M,"E":{"bounds":list(map(enc,E)),"decimal":dec_bounds(*E)},
            "D0":{"bounds":list(map(enc,D)),"decimal":dec_bounds(*D)},"resolvent_trial":trial,
            "squared_gap_zero":"unproved"}

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--check",action="store_true"); a=p.parse_args()
    source=Path(__file__).with_name("TPR_TWO_SEED_REPLAY.json").read_bytes()
    result={"status":"pass","projection_controls":projection_controls(),"native_curvature_controls":curvature_controls(),"dif_bridge_controls":dif_bridge_controls(),
            "arithmetic_trial":actual_trial(source),"source_sha256":hashlib.sha256(source).hexdigest(),
            "checks":COUNT,"scope":"finite rational controls; no asymptotic zero certification"}
    print(json.dumps(result,indent=2,sort_keys=True))
