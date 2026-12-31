#!/usr/bin/env python3
"""SNRA exact rational source bounds and synthetic resolution controls."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import isqrt
from pathlib import Path
import subprocess
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-dynamic-relational-exactness"
sp=importlib.util.spec_from_file_location("sdre_replay",BASE/"verify.py")
sdre=importlib.util.module_from_spec(sp);sp.loader.exec_module(sdre)
C,add,sub,mul,div,conj,norm2,powc,scale,sumc=(getattr(sdre,k) for k in
 ["C","add","sub","mul","div","conj","norm2","powc","scale","sumc"])
COUNT=Counter()
def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNT[key]+=1
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def B(p,T):return sdre.B(p,T)
def upper(x):return sdre.upper(x)
def box(x):return tuple(map(F,x))
def overlap(x,y):return max(x[0],y[0])<=min(x[1],y[1])

def fresh():
    js="""
const S=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const iv=x=>[x.lo.toString(),x.hi.toString()];const out=[];
for(const s of [101,501])for(const cutoff of [128,256]){
 const j=S.sourceLayers(s,3,{cutoff});
 out.push({s,a:j.a.toString(),degree:j.degree,q:iv(j.q0),moments:j.moments.map(iv),
 cutoff:j.components.euler.cutoff,count:j.components.euler.retained_prime_count,
 last:j.components.euler.last_retained_prime,protocol:j.protocol});
}
console.log(JSON.stringify(out));
"""
    return json.loads(subprocess.run(["node","-e",js],cwd=ROOT,check=True,
               capture_output=True,text=True).stdout)
def actual():
    old=sdre.run()
    ck(old==json.loads((BASE/"CERTIFICATE.json").read_text()),"frozen_SDRE_full_replay")
    T=3*10**12;records=fresh();out={}
    ck([(d["s"],d["cutoff"]) for d in records]==[(101,128),(101,256),(501,128),(501,256)],
       "fresh_actual_two_larger_anchors_two_cutoffs")
    for s in [101,501]:
        d,e=[x for x in records if x["s"]==s]
        a=F((2*s-1)**2,4);A=a-F(1,4)
        for x in [d,e]:
            primes=[p for p in range(2,x["cutoff"]+1) if all(p%j for j in range(2,isqrt(p)+1))]
            ck(F(x["a"])==a and x["degree"]==3 and len(x["moments"])==4,"fresh_anchor_degree")
            ck(len(primes)==x["count"] and primes[-1]==x["last"],"fresh_prime_enumeration")
            ck(x["protocol"]["rounding_decimal_places"]==110,"fresh_outward_rounding")
        q0,q1=box(d["q"]),box(e["q"])
        ck(overlap(q0,q1) and min(q0[0],q1[0])>0,"fresh_q_overlap")
        q=max(q0[0],q1[0]),min(q0[1],q1[1])
        for x,y in zip(d["moments"],e["moments"]):
            ck(overlap(box(x),box(y)) and min(box(x)[0],box(y)[0])>0,"fresh_moment_overlap")
        ck(d["count"]==31 and e["count"]==54,"fresh_prime_counts")
        # Exact rational bounds: angle^2 <= 1/(4A),
        # cos alpha >= 1-1/(8A), V <= 1/(2A) for n=1.
        coslo=1-F(1,8*A);phase2=F(1,4*A);V=phase2/coslo
        ck(coslo>F(1,2) and V<=F(1,2*A),"all_anchor_phase_normalized_bound")
        M=a*B(2,T);ordinary=a*B(4,T);adaptive=a**5*B(4,T)
        ck(0<ordinary<M<1 and adaptive>ordinary,"actual_resolution_envelope")
        ck(a*(q[0]-B(2,T))>0,"fresh_actual_seam_mass_lower")
        out["s"+str(s)]={"anchor":str(a),"q_interval":list(map(str,q)),
            "phase_squared_strict_upper":str(phase2),
            "uniform_n1_V_upper":str(V),
            "off_line_mass_strict_upper":upper(M),
            "fixed_resolution_one_filter_strict_upper":upper(ordinary),
            "adaptive_epsilon_a_minus2_filter_upper":upper(min(M,adaptive)),
            "adaptive_raw_bound_a5_B4":str(adaptive),
            "fresh_sources":[{"cutoff":x["cutoff"],"count":x["count"],"last":x["last"],
                "sha256":hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()} for x in [d,e]]}
    a0=F(out["s101"]["anchor"]);a1=F(out["s501"]["anchor"])
    ck(a0<a1 and F(out["s101"]["uniform_n1_V_upper"])>F(out["s501"]["uniform_n1_V_upper"]),
       "actual_normalized_envelope_decreases")
    ck(F(out["s101"]["adaptive_raw_bound_a5_B4"])<F(out["s501"]["adaptive_raw_bound_a5_B4"]),
       "actual_tail_bound_not_uniform_adaptive")
    return old,out

# Synthetic positive-height pair above T, NOT actual zeros.
def marked(g,dlt,a):
    mu=powc(C(g,-dlt),2);c,d=mu;D=(a+c)**2+d*d
    r2=a*a/D;sin2=d*d/D
    return mu,r2,sin2,D
def controls():
    T=3*10**12;g=F(T+1);delta=F(1,4)
    aa=[F(3249,4),g*g,100*g*g,10**6*g*g]
    prev_r=prev_s=None
    prev_filter=None
    eps=F(1,100);results=[]
    for a in aa:
        (c,d),r2,sin2,D=marked(g,delta,a);A=a-F(1,4)
        ck(c>0 and d!=0 and 0<r2<1 and 0<sin2<F(1,4*A),"synthetic_uniform_angle_bound")
        ck(a*a*sin2/r2==d*d,"synthetic_exact_scaled_mark")
        ck(c*(a+c)+d*d>0,"synthetic_positive_radial_derivative")
        adaptive=sin2/(F(1,a**4)+sin2)
        inverse=sin2/(F(1,a*a)+sin2)
        fixed=sin2/(eps*eps+sin2)
        ck(inverse==r2*d*d/(1+r2*d*d) and adaptive==r2*d*d/(F(1,a*a)+r2*d*d),
           "synthetic_exact_filter_scaling")
        ck(0<fixed<1 and 0<adaptive<1,"synthetic_filter_nonnegative")
        if prev_r is not None:
            ck(r2>prev_r and sin2<prev_s,"synthetic_phase_collapse_mass_survives")
            ck(inverse>prev_filter,"synthetic_monotone_inverse_anchor_filter")
        prev_r=r2;prev_s=sin2;prev_filter=inverse
        results.append({"a":str(a),"r_squared":str(r2),"fixed_filter":str(fixed),
                        "adaptive_filter":str(adaptive)})
    ck(r2>F(99,100)**2 and fixed<F(1,10**10) and adaptive>F(99,100),
       "synthetic_adaptive_count_survives_fixed_detector")
    # Total pair squared-mass lower; true mass >= 2*99/100.
    ck(2*F(99,100)*adaptive>F(19,10),"synthetic_adaptive_weighted_count_lower")
    # Pair's signed response cancels, real multiplicity 2 has zero defect.
    u=div(C(aa[-1]),add(C(aa[-1]),C(c,d)))
    ck(add(u,conj(u))[1]==0 and u[1]**2>0,"synthetic_signed_balance_not_fixed")
    for a in [F(3249,4),g*g,4*g*g,10**6*g*g]:
        oldbound=None
        for delta in [F(1,4),F(1,40),F(1,400),F(1,4000)]:
            mu,r2,sin2,D=marked(g,delta,a);c,d=mu;A=a+g*g
            u=div(C(a),add(C(a),mu));u0=C(a/A)
            bound=(delta*delta+2*g*delta)/(a+g*g-F(1,4))
            ck(norm2(sub(u,u0))<=bound*bound,"synthetic_uniform_resolvent_continuity")
            phasebound=2*g*delta/(a+g*g-F(1,4))
            ck(sin2<=phasebound*phasebound,"synthetic_uniform_near_seam_phase")
            BL=2*(bound+phasebound)
            if oldbound is not None:ck(BL<oldbound,"synthetic_near_seam_BL_envelope_shrinks")
            oldbound=BL
            qpair=2*(a+c)/D;qline=2/A
            exact=2*delta*delta*(a-3*g*g-delta*delta)/(A*D)
            ck(qpair-qline==exact,"synthetic_exact_second_order_q_difference")
            ck(d!=0 and sin2>0,"synthetic_count_still_two")
    return {"synthetic_only":True,"positive_height_pair_count":2,
        "real_control_count":0,"anchor_steps":results,"adaptive_mass_strict_lower_at_last":"19/10",
        "fixed_filter_strict_upper_at_last":"1e-10"}
SOURCES=[
 "papers/shunya-dynamic-relational-exactness/THEOREM.md",
 "papers/shunya-dynamic-relational-exactness/verify.py",
 "papers/shunya-dynamic-relational-exactness/CERTIFICATE.json",
 "papers/shunya-continuous-self-recognition/THEOREM.md",
 "papers/shunya-mixed-moment-cancellation/THEOREM.md",
 "papers/native-infinite-layer-cut/source_layers.cjs",
]
def run():
    old,actual_bounds=actual();synthetic=controls()
    return {"schema":"SNRA-1-8/v1","status":"PASS",
            "remote_base":"9b5248e1a12918110862729b33b3d291f2cc9bdd",
            "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
            "SDRE_replayed_assertions":old["new_assertions"],
            **{k:old[k] for k in ["SCSR_replayed_assertions","SMMC_replayed_assertions",
                  "SREX_replayed_assertions","SEG_replayed_assertions","SUCG_replayed_assertions",
                  "SCC_replayed_assertions","SIDA_replayed_assertions","SIMA_actual_replayed_assertions"]},
            "fresh_larger_actual_anchors":actual_bounds,"synthetic_resolution_controls":synthetic,
            "actual_adaptive_count_limit":"NOT EVALUATED","actual_curvature_record":"NOT EVALUATED",
            "RH":"OPEN","new_foundational_assumptions":0,
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "scope":"Exact analytic all-anchor and limit laws in THEOREM.md, fresh finite actual prime–Gamma and rational synthetic controls here; no logical independence assertion."}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({"status":r["status"],"new_assertions":r["new_assertions"],
        "fresh_larger_anchors":{k:{f:v for f,v in d.items() if f not in ["q_interval","fresh_sources"]}
                                 for k,d in r["fresh_larger_actual_anchors"].items()},
        "synthetic_adaptive_mass_lower":r["synthetic_resolution_controls"]["adaptive_mass_strict_lower_at_last"]}))
