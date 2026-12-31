#!/usr/bin/env python3
"""Exact Fraction replay: actual inherited bounds and synthetic controls.

No actual log integral or unknown zero is numerically evaluated.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-relational-exactness"
spec=importlib.util.spec_from_file_location("srex_exact",BASE/"verify.py")
srex=importlib.util.module_from_spec(spec);spec.loader.exec_module(srex)
C,add,sub,mul,div,conj,norm2,powc=(getattr(srex,k) for k in
    ["C","add","sub","mul","div","conj","norm2","powc"])
scale,sumc=srex.scale,srex.sumc
COUNTS=Counter()
def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNTS[key]+=1
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def B(p,T):return F(p,T**(p-1))*(F(30,p-1)+F(1,(p-1)**2))
def strict_power(x):
    if not 0<x<1:raise ValueError(x)
    j=0
    while x<F(1,10**(j+1)):j+=1
    return "1e-"+str(j)
def actual():
    rec=srex.run()
    ck(rec==json.loads((BASE/"CERTIFICATE.json").read_text()),"actual_SREX_full_replay")
    src=json.loads((ROOT/"papers/shunya-intrinsic-attainment/CERTIFICATE.json").read_text())
    T=3*10**12;out={}
    ck(F(1)-F(T//2,T)**2/2==F(7,8),"actual_cosine_bound_through_T_over_2")
    ck(T//2==1500000000000,"actual_finite_sign_window")
    for s in [29,31]:
        a=F(src["actual_bounds"]["s"+str(s)]["anchor"])
        ql=F(src["actual_bounds"]["s"+str(s)]["q_lower"])
        ck(a==F((2*s-1)**2,4) and ql>0,"actual_anchor_q")
        special=2*a*B(3,T);central=4*B(3,T)
        ck(special<F(1,10**20) and central<F(1,10**22),"actual_special_integral_upper")
        for k in [1,2,4,20]:
            m=3*k
            ck(F(4,m*m-k*k)<=F(1,2*k*k),"universal_fold_coefficient_lower_sample")
        k=2;m=10**14
        gap=8*k*k*a**(k-1)*B(2*k,T)/(ql*(m*m-k*k))
        ck(0<gap<F(1,10**56),"actual_estimator_error_upper")
        out["s"+str(s)]={"anchor":str(a),
            "I_2_1_strict_upper":strict_power(special),
            "central_log_integral_strict_upper":strict_power(central),
            "Vhat_minus_V_n1_m_1e14_strict_upper":strict_power(gap),
            "mixed_variance_estimator_value":"NOT EVALUATED",
            "all_orders_through":T//2}
    return out,rec

def prodc(xs):
    z=C(1)
    for v in xs:z=mul(z,v)
    return z

def synthetic_fold():
    a=F(3249,4);mu,u,q,*_=srex.seg.bank(a,1);nu=srex.seg.NU
    def P(z,m=1):
        return prodc(powc(sub(C(1),mul(z,powc(x,m))),int(v)) for x,v in zip(u,nu))
    for z in [C(1,3),C(F(2,3)),C(-2,1)]:
        for m,roots in [(2,[C(1),C(-1)]),(4,[C(1),C(-1),C(0,1),C(0,-1)])]:
            ck(P(powc(z,m),m)==prodc(P(mul(z,w)) for w in roots),"exact_root_fold_polynomial")
    for n in range(1,9):
        k=2*n;R=sum(v*norm2(x)**n for x,v in zip(u,nu))
        S=sumc(scale(powc(x,k),v) for x,v in zip(u,nu))
        D=2*sum(v*powc(x,n)[1]**2 for x,v in zip(u,nu))
        ck(S[1]==0 and R-S[0]==D and D>0,"synthetic_radial_holomorphic_defect")
    for k in [2,4]:
        R=sum(v*norm2(x)**(k//2) for x,v in zip(u,nu))
        off=sum(v*norm2(x)**(k//2) for x,v in zip(u,nu) if x[1])
        for m in [2*k,3*k,4*k]:
            L=8
            CL=F(1,k*k)-2*sum(F(1,m*m*l*l-k*k) for l in range(1,L+1))
            I=R/F(k*k);corr=F(0)
            for x,v in zip(u,nu):
                mass=v*norm2(x)**(k//2)
                for l in range(1,L+1):
                    cs=powc(x,l*m)[0]/norm2(x)**(l*m//2)
                    ck(-1<=cs<=1,"exact_synthetic_phase_cosine")
                    term=2*mass*(1-cs)/(m*m*l*l-k*k)
                    ck(term>=0 and (x[1]!=0 or term==0),"line_exact_correction")
                    corr+=term
                    I-=2*mass*cs/(m*m*l*l-k*k)
            ck(I-CL*R==corr and corr>=0,"exact_truncated_fold_correction")
            ck(corr<=8*off/(m*m-k*k),"synthetic_fold_tail_bound")
            if m>=3*k:
                ck(CL>=F(1,2*k*k),"synthetic_fold_coefficient_lower")
                ck(0<=I/CL-R<=16*k*k*off/(m*m-k*k),"synthetic_one_sided_recovery")
            else:
                ck(CL==F(1,k*k*(2*L+1)),"special_fold_telescoping")
                A=sum(v*abs(powc(x,k)[1]) for x,v in zip(u,nu))
                tail=2*R/F((m*m-k*k)*L)
                ck(I-tail<=F(22,7)*A/(2*k*k) and I+tail>=3*A/(2*k*k),
                   "synthetic_special_fold_integral_enclosure_control")
    for p in range(5):
        for r in range(5):
            if p+r==0:continue
            M=lambda i,j:sumc(scale(mul(powc(x,i),powc(conj(x),j)),v) for x,v in zip(u,nu))
            dm=[]
            for h,x,v in zip(mu,u,nu):
                dx=div(scale(h,a),powc(add(C(a),h),2));terms=[]
                if p:terms.append(scale(mul(mul(powc(x,p-1),dx),powc(conj(x),r)),p))
                if r:terms.append(scale(mul(powc(x,p),mul(powc(conj(x),r-1),conj(dx))),r))
                dm.append(scale(sumc(terms),v))
            ck(sumc(dm)==sub(sub(scale(M(p,r),p+r),scale(M(p+1,r),p)),scale(M(p,r+1),r)),
               "mixed_lattice_chain_rule")
    # Exact adjacent-power and rational generating recurrence for synthetic pair.
    for x in [u[2],u[4],C(F(1,4),F(1,4))]:
        R=norm2(x);U=powc(x,2)
        Ds=[2*(R**n-powc(x,2*n)[0]) for n in range(1,15)]
        for n in range(1,14):
            ck(Ds[n-1]+Ds[n]>0,"synthetic_adjacent_power_nonalias")
        for i in range(3,len(Ds)):
            ck(Ds[i]-(R+2*U[0])*Ds[i-1]+(R*R+2*R*U[0])*Ds[i-2]-R**3*Ds[i-3]==0,
               "synthetic_radial_pole_recurrence")
    # Alias at power 4, while neighboring power separates.
    x=C(F(1,4),F(1,4))
    ck(powc(x,4)[1]==0 and powc(x,5)[1]!=0,"explicit_power_alias_negative_control")

def higher_change():
    # Synthetic pair mu=1+i with multiplicity 1, a=1. Not an actual marked zero.
    mu=C(1,1);w=add(C(1),mu);v=F(1);d=mu[1]
    ck(div(C(2*v*d*d),powc(sub(conj(mu),mu),2))==C(-v/2),"nonreal_double_pole_coefficient")
    g=[]
    for j in range(45):
        t=sumc(div(C((l+1)*(j-l+1)*2*v*d*d),
            mul(powc(w,l+2),powc(conj(w),j-l+2))) for l in range(j+1))
        ck(t[1]==0,"synthetic_real_derivative_coefficients");g.append(t[0])
    pos=[j for j,x in enumerate(g) if x>0];neg=[j for j,x in enumerate(g) if x<0]
    ck(0 in pos and len(pos)>3 and len(neg)>3 and any(i>neg[0] for i in pos),
       "synthetic_eventual_both_derivative_signs")
    # denominator (z^2-4z+5)^2, ascending coefficients
    aa=[25,-40,26,-8,1]
    for j in range(len(g)):
        ck(sum(aa[i]*g[j-i] for i in range(min(j,4)+1))==(2 if j==0 else 0),
           "synthetic_exact_rational_meromorphic_recurrence")
    return {"synthetic_only":True,"first_negative_order":neg[0],
        "first_later_positive_order":next(j for j in pos if j>neg[0]),"tested_through":44}

SOURCES=[
 "papers/shunya-relational-exactness/THEOREM.md",
 "papers/shunya-relational-exactness/verify.py",
 "papers/shunya-relational-exactness/CERTIFICATE.json",
 "papers/shunya-emergent-geometry/THEOREM.md",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "papers/shunya-intrinsic-attainment/CERTIFICATE.json",
 "papers/lambda-tower-necessity/THEOREM.md",
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
]
def run():
    bounds,old=actual();synthetic_fold();signs=higher_change()
    return {"schema":"SMMC-1-8/v1","status":"PASS",
        "remote_base":"a088ae6a1ddb17be641094da145690db222c83dd",
        "actual_fold_bounds":bounds,"synthetic_higher_change":signs,
        "new_assertions":sum(COUNTS.values()),"check_counts":dict(sorted(COUNTS.items())),
        "SREX_replayed_assertions":old["new_assertions"],
        **{k:old[k] for k in ["SEG_replayed_assertions","SUCG_replayed_assertions",
           "SCC_replayed_assertions","SIDA_replayed_assertions","SIMA_actual_replayed_assertions"]},
        "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
        "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0,
        "scope":"Inherited actual prime–Gamma envelope + exact rational bound checks; synthetic folds, lattice and pole controls. Actual integral not evaluated. Infinite statements proved in THEOREM.md."}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");args=p.parse_args()
    rec=run();s=json.dumps(rec,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if args.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({k:rec[k] for k in ["status","new_assertions","actual_fold_bounds","synthetic_higher_change"]}))
