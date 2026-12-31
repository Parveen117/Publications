#!/usr/bin/env python3
"""SCSR exact arithmetic + fresh frozen prime-Gamma adapter, no zero oracle."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
from math import isqrt
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-mixed-moment-cancellation"
spec=importlib.util.spec_from_file_location("smmc_exact",BASE/"verify.py")
smmc=importlib.util.module_from_spec(spec);spec.loader.exec_module(smmc)
C,add,sub,mul,div,conj,norm2,powc,scale,sumc=(getattr(smmc,k) for k in
    ["C","add","sub","mul","div","conj","norm2","powc","scale","sumc"])
COUNT=Counter()
def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNT[key]+=1
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def B(p,T):return F(p,T**(p-1))*(F(30,p-1)+F(1,(p-1)**2))
def upper(x):return smmc.strict_power(x)
def overlap(x,y):return max(x[0],y[0])<=min(x[1],y[1])
def box(x):return tuple(map(F,x))
def multiply_positive(x,y):
    ck(x[0]>0 and y[0]>0 and x[0]<=x[1] and y[0]<=y[1],"positive_interval_multiplication")
    return x[0]*y[0],x[1]*y[1]

def fresh():
    js="""
const S=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const iv=x=>[x.lo.toString(),x.hi.toString()];
const all=[];
for(const s of [29,31]){
  const j=S.sourceLayers(s,7,{cutoff:1024});
  all.push({s,a:j.a.toString(),degree:j.degree,q:iv(j.q0),
    moments:j.moments.map(iv),cutoff:j.components.euler.cutoff,
    prime_count:j.components.euler.retained_prime_count,
    last_prime:j.components.euler.last_retained_prime,protocol:j.protocol});
}
console.log(JSON.stringify(all));
"""
    return json.loads(subprocess.run(["node","-e",js],cwd=ROOT,check=True,
                          capture_output=True,text=True).stdout)

def actual():
    old=smmc.run()
    ck(old==json.loads((BASE/"CERTIFICATE.json").read_text()),"frozen_SMMC_full_replay")
    T=3*10**12
    ck(B(2,T)/2<F(1,10**10),"actual_integrated_phase_action_upper")
    primes=[p for p in range(2,1025) if all(p%d for d in range(2,isqrt(p)+1))]
    records=fresh()
    out={}
    for d in records:
        s=d["s"];a=F(d["a"]);q=box(d["q"])
        ck(s in [29,31] and a==F((2*s-1)**2,4) and d["degree"]==7 and len(d["moments"])==8,
           "fresh_actual_anchor_degree")
        ck(d["cutoff"]==1024 and d["prime_count"]==len(primes)==172 and d["last_prime"]==primes[-1]==1021,
           "fresh_actual_prime_enumeration")
        ck(d["protocol"]["rounding_decimal_places"]==110,"fresh_actual_outward_precision")
        prior=json.loads((ROOT/("papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json" if s==29 else
                              "papers/shunya-intrinsic-minimum/ACTUAL_MOMENTS_S31.json")).read_text())
        oq=box(prior["q0"]);ck(q[0]>0 and overlap(q,oq),"fresh_actual_q_overlap")
        bounds={}
        for k in [2,4,6,8]:
            c=box(d["moments"][k-1]);oc=box(prior["moments"][k-1])
            ck(overlap(c,oc),"fresh_actual_moment_overlap")
            P=multiply_positive(q,c);P=(a*P[0],a*P[1])
            OP=multiply_positive(oq,oc);OP=(a*OP[0],a*OP[1])
            ck(overlap(P,OP) and 0<P[0]<=P[1],"fresh_actual_Sk_baseline")
            z=F(k,T);H=k*a**k*B(2*k+1,T);area=F(k*k,2)*a**k*B(2*k+2,T)
            V=area/(2*a*q[0]);rel=H/P[0]
            ck(0<z<=1 and 0<H<1 and 0<area<1 and 0<V<1 and 0<rel<1,"actual_profile_envelopes")
            bounds["k"+str(k)]={"S_k_interval":[str(t) for t in P],
                "phase_zone_radians_strict_upper":str(z),
                "excess_height_strict_upper":upper(H),
                "excess_area_strict_upper":upper(area),
                "mixed_variance_strict_upper":upper(V),
                "relative_excess_height_strict_upper":upper(rel)}
        raw=json.dumps(d,sort_keys=True,separators=(",",":")).encode()
        out["s"+str(s)]={"fresh_source_sha256":hashlib.sha256(raw).hexdigest(),
                         "q_interval":d["q"],"prime_cutoff":1024,"primes":172,
                         "last_prime":1021,"degree":7,"bounds":bounds}
    ck(set(out)=={"s29","s31"},"fresh_both_anchors")
    return old,out

# Synthetic unit phases: rational cos/sin on circle.
def unit(t):return C((1-t*t)/(1+t*t),2*t/(1+t*t))
def normsq(xs):return sum(norm2(x) for x in xs)
def controls():
    z1=unit(F(1,20));z2=unit(F(1,13))
    us=[C(F(1,2)),scale(z1,F(1,4)),scale(conj(z1),F(1,4)),
        scale(z2,F(1,7)),scale(conj(z2),F(1,7))]
    phases=[C(1),z1,conj(z1),z2,conj(z2)]
    radii=[F(1,2),F(1,4),F(1,4),F(1,7),F(1,7)]
    nus=[2,1,1,3,3]
    for k in [2,4,6,8]:
        n=k//2;w=[v*r**k for v,r in zip(nus,radii)]
        betas=[powc(z,k) for z in phases]
        ck(all(norm2(b)==1 and b[0]>0 for b in betas),"synthetic_narrow_unit_phases")
        S=sum(v*b[0] for v,b in zip(w,betas));R=sum(w)
        D=sum(v*powc(u,n)[1]**2 for v,u in zip(nus,us))
        ck(R-S==2*D and D>0,"synthetic_phase_variance_identity")
        # Norm conservation and group/half-reflection identities at integer times.
        for t in range(1,7):
            X=[scale(powc(z,t),r**n) for z,r in zip(phases,radii)]
            Y=[scale(powc(conj(z),t),r**n) for z,r in zip(phases,radii)]
            ck(sum(v*norm2(x) for v,x in zip(nus,X))==R,"synthetic_self_identity_norm")
            ck(sumc(scale(x,v) for v,x in zip(nus,X))[1]==0,"synthetic_signed_pair_cancels")
            ck(sum(v*norm2(sub(x,y)) for v,x,y in zip(nus,X,Y))==
               4*sum(v*x[1]**2 for v,x in zip(nus,X)),"synthetic_reflection_energy")
            ck(all(mul(powc(z,t),conj(powc(z,t)))==C(1) for z in phases),"synthetic_reverse_cycle")
        # A full angle-modulo-period return of a single conjugate pair
        # is identity despite one-layer nonzero phase.
        ck(mul(z1,conj(z1))==C(1) and z1[1]!=0 and
           norm2(sub(z1,conj(z1)))==4*z1[1]**2>0,"synthetic_balanced_return_not_individual_zero")
        # exact alpha-grid incl. each |beta|. alpha in [0,pi/2],
        # so sort by rational sine and compare angles by sine.
        babs=[C(b[0],abs(b[1])) for b in betas]
        grid=sorted(set([C(1),C(0,1)]+babs+[unit(F(i,12)) for i in range(13)]),key=lambda z:z[1])
        def E(p):
            A=sum(v*abs(mul(p,b)[1]) for v,b in zip(w,betas))
            e=sum(v*(mul(b,conj(p))[1] if b[1]>p[1] else 0) for v,b in zip(w,babs))
            ck(A-S*p[1]==e and e>=0,"synthetic_pointwise_line_subtraction")
            return e
        Y=[E(p) for p in grid]
        ck(Y[0]>0 and Y[-1]==0 and all(x>=y for x,y in zip(Y,Y[1:])),"synthetic_localized_profile")
        # integrate each active oscillator exactly on every cell using
        # antiderivative cos(beta-alpha); endpoints all rational unit phases.
        area=F(0)
        for lo,hi in zip(grid,grid[1:]):
            aa=sum(v*(mul(b,conj(hi))[0]-mul(b,conj(lo))[0])
                   for v,b in zip(w,babs) if b[1]>=hi[1])
            ck(aa>=0,"synthetic_exact_cell_integral")
            area+=aa
        ck(area==R-S==2*D,"synthetic_exact_profile_area")
        # one-sided slopes at each displaced phase, equality atom gives
        # left derivative -mass and right derivative zero (jump +mass).
        for p in set(babs):
            if p[1]==0:continue
            left=-sum(v*mul(b,conj(p))[0] for v,b in zip(w,babs) if b[1]>=p[1])
            right=-sum(v*mul(b,conj(p))[0] for v,b in zip(w,babs) if b[1]>p[1])
            ck(right-left==sum(v for v,b in zip(w,babs) if b==p)>0,"synthetic_positive_cut_impulse")
        ck(E(max(babs,key=lambda b:b[1]))==0,"synthetic_exact_support_endpoint")
        # real-only control has zero profile for all tested phases.
        for p in grid:
            ck(abs(p[1])-p[1]==0,"synthetic_diagonal_no_excess")
    # A genuine full rotation after four quarter-turns (synthetic right angle).
    phase=C(0,1)
    ck(powc(phase,4)==C(1) and powc(conj(phase),4)==C(1) and phase[1]**2>0,
       "synthetic_full_period_positive_variance")
    # Actual-like resolvent mark transport, evaluated at distinct rational anchors.
    for g,d in [(F(100),F(1,4)),(F(110),F(-1,3)),(F(14),F(0))]:
        mu=powc(C(g,-d),2);last=None
        for a in [F(3249,4),F(3721,4),F(10**6),F(10**12)]:
            u=div(C(a),add(C(a),mu));du=div(scale(mu,a),powc(add(C(a),mu),2))
            logder=div(du,u);theta_dot=logder[1]
            ck(du==mul(u,sub(C(1),u)) and theta_dot==-u[1],"synthetic_anchor_phase_velocity")
            ck(a*theta_dot/norm2(u)==mu[1],"synthetic_invariant_scaled_velocity")
            ck((theta_dot==0)==(d==0),"synthetic_velocity_zero_iff_mark_zero")
            if last is not None:ck(abs(div(C(u[1]),C(u[0]))[0])<=last,"synthetic_anchor_phase_convergence")
            last=abs(u[1]/u[0])

SOURCES=[
 "papers/shunya-mixed-moment-cancellation/THEOREM.md",
 "papers/shunya-mixed-moment-cancellation/verify.py",
 "papers/shunya-mixed-moment-cancellation/CERTIFICATE.json",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "papers/native-infinite-layer-cut/source_layers.cjs",
 "papers/native-prime-innovation-window/full_source.cjs",
 "papers/native-prime-observation-closure/observation_adapter.cjs",
 "papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json",
 "papers/shunya-intrinsic-minimum/ACTUAL_MOMENTS_S31.json",
]
def run():
    old,bounds=actual();controls()
    return {"schema":"SCSR-1-8/v1","status":"PASS",
            "remote_base":"961a18ddb4570781ad47889315381f212a3d1e5e",
            "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
            "SMMC_replayed_assertions":old["new_assertions"],
            **{k:old[k] for k in ["SREX_replayed_assertions","SEG_replayed_assertions",
                   "SUCG_replayed_assertions","SCC_replayed_assertions","SIDA_replayed_assertions",
                   "SIMA_actual_replayed_assertions"]},
            "actual_fresh_baseline_and_envelopes":bounds,
            "integrated_phase_action_strict_upper":"1e-10",
            "actual_twisted_integral":"NOT EVALUATED","RH":"OPEN",
            "radial_source_closure":"OPEN","new_foundational_assumptions":0,
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "scope":"Fresh actual prime-Gamma interval source at degree 7 cutoff 1024; analytic phase profiles proved in THEOREM.md; finite Gaussian rational fixtures synthetic."}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({"status":r["status"],"new_assertions":r["new_assertions"],
        "profiles":{s:{k:{f:v for f,v in b.items() if f!="S_k_interval"} for k,b in x["bounds"].items()}
                    for s,x in r["actual_fresh_baseline_and_envelopes"].items()}}))
