"""Exact algebra and actual finite Fourier datum; no PDE simulation."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import argparse
import json

counts = Counter()
def ck(v, name):
    if not v:
        raise ArithmeticError(name)
    counts[name] += 1

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
def neg(k): return tuple(-x for x in k)
def dot(a,b):
    v=(0,0)
    for x,y in zip(a,b):
        v=add(v,mul(x,y))
    return v
def radius(k): return sum(x*x for x in k)
def transfers(sign):
    kvec=[(1,0,1),(0,1,1),(-1,-1,-2)]
    avec=[(1,0,-1),(1,0,0),(2,0,-1)]
    bh={}
    for j,(k,a) in enumerate(zip(kvec,avec)):
        v=tuple((sign*x,0) if j<2 else (0,sign*x) for x in a)
        bh[k]=v
        bh[neg(k)]=tuple(cj(x) for x in v)
    tr={}
    for k,v in bh.items():
        ck(dot(v,tuple((x,0) for x in k))==(0,0),"divergence_free")
        ck(k[2]!=0 and radius(k)>1,"actual_cut")
        s=[(0,0)]*3
        for p,bp in bh.items():
            q=tuple(x-y for x,y in zip(k,p))
            if q not in bh: continue
            z=dot(bp,tuple((x,0) for x in q))
            for i,bqi in enumerate(bh[q]):
                s[i]=add(s[i],mul(z,bqi))
        f=[mul((0,-1),x) for x in s]
        tr[k]=dot(tuple(cj(x) for x in v),f)[0]
    ck(sum(tr.values())==0,"energy_cancellation")
    e=sum(dot(tuple(cj(x) for x in v),v)[0] for v in bh.values())
    V=sum(radius(k)**2*dot(tuple(cj(x) for x in v),v)[0] for k,v in bh.items())
    M=sum(radius(k)*T for k,T in tr.items())
    return bh,tr,e,V,M

def replay():
    b,tr,e,V,M=transfers(1)
    bn,tn,en,Vn,Mn=transfers(-1)
    ck((e,V,M)==(16,384,8),"actual_fourier_totals")
    ck((en,Vn,Mn)==(e,V,-M),"source_sign_flip")
    ck(all(tr[k]==-tn[k] and tr[k]==tr[neg(k)] for k in tr),"source_pair_flip")
    nu=F(1,64)
    ck(max(M-nu*V/2,0)==5 and max(Mn-nu*Vn/2,0)==0,"actual_residual_collision")
    actual_positive=[tr[k] for k in [(1,0,1),(0,1,1),(-1,-1,-2)]]
    ck(actual_positive==[-4,3,1],"individual_actual_transfers")
    # Orthogonal two-case Gram, computed using unnormalized e,f;
    # divide squared missing response by ||e||²=2.
    S_e=(M,-M)
    ck(sum(S_e)==0 and F(sum(x*x for x in S_e),2)==64,"AEG_one_missing_direction")
    # All arithmetic below evaluates the heat identities exactly at rational
    # z=e^(-tau_min) in (0,1), with integer spectral frequencies and dyadic tau.
    for z in (F(1,2),F(3,4),F(7,8),F(15,16)):
        for lam in (1,2,3,6,9):
            for L in range(4):
                for U in range(L,7):
                    def G(j):
                        t=2**j
                        return (1-z**(lam*t))/(t*lam)
                    ps=[(1-z**(lam*2**j))**2/F(2*2**j*lam) for j in range(L,U+1)]
                    ck(all(p>0 for p in ps),"positive_heat_slots")
                    ck(sum(ps)==G(L)-G(U+1),"dyadic_telescope")
                    ck(sum(ps)<=G(L)<=F(1,2**L*lam),"coarse_viscous_budget")
        for k in range(6):
            tau=2**k
            raw=sum((1-z**(radius(q)*tau))**2*T/F(2*tau) for q,T in tr.items())
            smoothed=sum((-2*z**(radius(q)*tau)+z**(2*radius(q)*tau))*T/F(2*tau) for q,T in tr.items())
            ck(raw==smoothed,"unsmoothed_source_cancellation")
    for a in range(-5,6):
        for b2 in range(-5,6):
            ck(abs(max(a+b2,0)-max(a,0))<=abs(b2),"positive_part_lipschitz")
    ck(max(4-4,0)<max(4,0)+max(-4,0),"rectification_not_identity")
    return {"status":"PASS","counts":dict(sorted(counts.items())),"total":sum(counts.values()),
            "actual_fourier_positive_mode_transfers":actual_positive,
            "actual_fourier":{"energy":e,"palinstrophy":V,"stretching":M,"opposite_stretching":Mn,
                              "positive_residual":5,"opposite_residual":0},
            "scope":"Exact finite algebra and initial Fourier datum; no nonlinear time simulation, regularity or blowup proof."}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    d=replay()
    path=Path(__file__).with_name("NS49_CERTIFICATE.json")
    out=json.dumps(d,indent=2,sort_keys=True)+"\n"
    if args.check:
        if path.read_text()!=out: raise ArithmeticError("certificate mismatch")
    else: path.write_text(out)
    print(out,end="")
