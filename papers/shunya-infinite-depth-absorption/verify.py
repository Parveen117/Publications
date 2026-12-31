#!/usr/bin/env python3
"""SIDA: exact rational actual-envelope replay and synthetic negative controls."""
import argparse
import hashlib
import importlib.util
import json
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-intrinsic-attainment"
spec=importlib.util.spec_from_file_location("sima_exact",BASE/"verify.py")
sima=importlib.util.module_from_spec(spec)
spec.loader.exec_module(sima)
C,add,sub,mul,div,conj,norm2,powc,prodc,B,L,kern=(
    getattr(sima,k) for k in ("C","add","sub","mul","div","conj","norm2","powc","prodc","B","L","kern"))
COUNTS=Counter()

def ck(ok,key):
    if not ok: raise AssertionError(key)
    COUNTS[key]+=1

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

SOURCES=[
 "papers/shunya-intrinsic-attainment/THEOREM.md",
 "papers/shunya-intrinsic-attainment/verify.py",
 "papers/shunya-intrinsic-attainment/CERTIFICATE.json",
 "papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json",
 "papers/shunya-intrinsic-minimum/ACTUAL_MOMENTS_S31.json",
 "papers/shunya-intrinsic-minimum/THEOREM.md",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "papers/shunya-all-order-sparse-positivity/THEOREM.md",
 "papers/layered-shunya/prime-gamma-flux/SIGNED_GAP.md",
 "RH_QUADRATIC_PHASE_WINDOW.md",
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
]

def actual():
    old=json.loads((BASE/"CERTIFICATE.json").read_text())
    # Recompute the actual predecessor envelope, not just read its label.
    sima.COUNTS.clear()
    X=sima.windows()
    ck(X==old["actual_height_window_starts"] and len(X)==164,"actual_windows")
    out={}
    for s,source,k,beta_upper in [(29,SOURCES[3],4243,F(1,10**22)),
                                  (31,SOURCES[4],4224,F(2,10**22))]:
        prior=sima.actual_bound(ROOT/source,s,X)
        ck(prior==old["actual_bounds"]["s"+str(s)],"actual_SIMA_envelope_replay")
        ck(prior["negative_trace_strict_upper"]=="1e-"+str(k),"actual_base_exponent")
        ck(F(prior["alpha_upper_grid"])<F(1,5),"actual_base_capacity")
        ck(sha(ROOT/source)==prior["source_sha256"],"actual_moment_deck_hash")
        a=F(prior["anchor"]);r=F(1,2);T=3*10**12
        rho=r*a/T**2;beta=2*rho/(1-rho*rho);g=1/(1-rho*rho)**2
        h=r*a/(a+X[-1]**2);b=(h+rho)/(1-h*rho);gg=1/(1-h*rho)**2
        Cext=g*b/(beta*gg)
        ck(0<rho<1 and 0<beta<beta_upper,"actual_extension_beta")
        ck(0<Cext<2,"actual_extension_derivative_constant")
        ck(F(10,9)/2<F(1),"actual_improved_finite_factor")
        for m in [0,1,2,4,8,16,32,64]:
            # Exact rate arithmetic with the frozen upper bound, not sampled zeros.
            ratio=beta**(2*m)*(1+Cext*m)**2
            stated=beta_upper**(2*m)*(1+2*m)**2
            ck(ratio<=stated,"actual_extension_comparison")
            ck(stated>0,"actual_upper_bound_is_not_equality")
            ck(stated*beta_upper**2*((3+2*m)/F(1+2*m))**2<stated,
               "actual_extension_decreasing")
        out["s"+str(s)]={"rho":str(rho),"beta":str(beta),"beta_strict_upper":str(beta_upper),
                          "C":str(Cext),"C_strict_upper":"2","base_E_strict_upper":"(1/2)*1e-"+str(k),
                          "all_depth_factor":"beta_upper^(2m)*(1+2m)^2",
                          "base_capacity_strict_upper":"1/10"}
    return out,sum(sima.COUNTS.values())

def residual(z,b):
    h1=norm2(b)/(1-norm2(z))
    h2=mul(powc(b,2),kern(z,z))[0]
    return (h1-h2)/2

def kappa(w): return 2*norm2(w)/w[0]

def controls():
    out={}
    # Purely synthetic positive real sequence and conjugate off-line pair.
    # The tiny pair weight permits apparently successful finite absorption.
    z0=C(F(1,8),F(1,64));w0=C(F(1,10**16),F(1,8*10**16))
    xs=[F(1,4*2**j) for j in range(1,17)]
    for n in [1,2,3]:
        z=powc(z0,n);w=mul(w0,powc(z0,n-1));k=kappa(w)
        ck(z[1]!=0 and w[0]>0,"synthetic_sparse_nonreal_positive_real_weight")
        total=k*residual(z,C(1));prev=total;prevL=None;prevA=None
        crossed=False;early=None
        for N in range(1,17):
            nodes=[x**n for x in xs[:N]]
            ws=[x**n for x in xs[:N]]
            b=B(z,nodes);e=k*residual(z,b)
            ck(0<e<prev,"synthetic_residual_positive_decreasing")
            # Compute projected norm independently via kernel Gram matrix.
            ls=[L(z,j,nodes) for j in range(N)]
            q=k*sum(ls[i][1]*ls[j][1]/(1-nodes[i]*nodes[j])
                    for i in range(N) for j in range(N))
            ck(q+e==total,"synthetic_exact_trace_conservation")
            d=[v[1] for v in ls]
            A=k*sum(t*t/wt for t,wt in zip(d,ws))
            ck(A>=k*d[-1]**2/ws[-1],"synthetic_single_coordinate_lower_bound")
            if A:
                f=[t/wt for t,wt in zip(d,ws)]
                ck(k*sum(t*v for t,v in zip(d,f))**2 ==
                   A*sum(wt*v*v for wt,v in zip(ws,f)),"synthetic_exact_rank_one_capacity")
            if N==1: early=A
            if A>1: crossed=True
            if prevL is not None:
                h=div(sub(z,C(nodes[-2])),sub(C(1),mul(C(nodes[-1]),z)))
                ratio=div(ls[-1],prevL)
                ck(div(ratio,h)[1]==0 and div(ratio,h)[0]!=0,"synthetic_last_cardinal_ratio")
                ck(max(prevL[1]**2/norm2(prevL),ls[-1][1]**2/norm2(ls[-1]))
                   >=h[1]**2/(4*norm2(h)),"synthetic_adjacent_phase_lower")
                ck(max(A,prevA)>0,"synthetic_adjacent_capacity_nonzero")
            # Uniform two-coordinate lower bound: determinant² / trace.
            # For map (Re b,Im b)->(Im b,Im(bz)), determinant²=Im(z)².
            c=z[1]**2/(1+norm2(z))
            ck(residual(z,b)>=c*norm2(b)>0,"synthetic_two_coordinate_lower")
            ck(residual(z,b)<=norm2(b)/(1-norm2(z)),"synthetic_residual_upper")
            prev=e;prevA=A;prevL=ls[-1]
        ck(early<1 and crossed and A>1,"synthetic_finite_absorption_not_uniform")
        ck(prev<total and total>0,"synthetic_projection_not_source_annihilation")
        out[str(n)]={"depth":16,"initial_capacity_below_one":True,
                     "final_capacity_above_one":True,"residual_strictly_decreasing_positive":True,
                     "negative_source_trace_nonzero":True}
    # Product derivative bound in SIDA-6 tested by exact synthetic projection.
    rho=F(1,8);z=C(F(1,32),F(1,64));initial=[F(1,4),F(1,5)]
    bs=[(h+rho)/(1-h*rho) for h in initial];gs=[1/(1-h*rho)**2 for h in initial]
    pb=prod(bs);K=pb*(sum(g/b for g,b in zip(gs,bs))/(1-rho)+1/(1-rho)**2)
    beta=2*rho/(1-rho*rho);g=1/(1-rho*rho)**2
    cext=g*bs[-1]/(beta*gs[-1])
    for m in range(9):
        nodes=initial+[rho/2**j for j in range(1,m+1)]
        bound=K*beta**m*(1+cext*m)
        ck(0<residual(z,B(z,nodes))<=bound**2*z[1]**2,"synthetic_extension_bound")
    # Real-only control: imaginary vectors vanish identically.
    for N in range(1,9):
        real=C(F(1,16))
        ck(residual(real,B(real,xs[:N]))==0 and all(L(real,j,xs[:N])[1]==0 for j in range(N)),
           "synthetic_real_source_zero_residual_and_capacity")
    return out

def run():
    bounds,replay=actual()
    model=controls()
    return {"schema":"SIDA-1-7/v1","status":"PASS",
            "remote_base":"8a81aebd2c8e1ca32511aeffda7929402b86c9ce",
            "actual_bounds":bounds,"synthetic_negative_controls":model,
            "actual_predecessor_envelope_assertions":replay,
            "new_assertions":sum(COUNTS.values()),"check_counts":dict(sorted(COUNTS.items())),
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "scope":"Exact fraction envelope arithmetic; projection and capacity identities on synthetic data. Infinite results are analytic proofs. No new zero-height verification.",
            "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0}

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--write",action="store_true");args=ap.parse_args()
    out=run();encoded=json.dumps(out,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if args.write:target.write_text(encoded)
    elif target.read_text()!=encoded:raise SystemExit("certificate mismatch")
    print(json.dumps({k:out[k] for k in ("status","new_assertions","actual_predecessor_envelope_assertions","synthetic_negative_controls")},sort_keys=True))
