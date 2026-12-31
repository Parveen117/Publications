#!/usr/bin/env python3
"""SEG exact rational certificates: genuine fixed-source arithmetic envelopes and models."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-uniform-capacity-gap"
spec=importlib.util.spec_from_file_location("sucg_exact",BASE/"verify.py")
sucg=importlib.util.module_from_spec(spec);spec.loader.exec_module(sucg)
sima=sucg.sima
C,add,sub,mul,div,conj,norm2,powc=(getattr(sima,k) for k in ["C","add","sub","mul","div","conj","norm2","powc"])
COUNT=Counter()

def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNT[key]+=1

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sumc(xs):
    r=C()
    for x in xs:r=add(r,x)
    return r
def scale(z,t):return mul(z,C(t))
def contract(z,s):return C(z[0],s*z[1])
def anchor(z,a,b):return div(scale(z,b),add(C(a),scale(z,b-a)))
def mix(f,i,partner,s):return add(scale(f[i],(1+s)/2),scale(f[partner[i]],(1-s)/2))

SOURCES=[
 "papers/shunya-uniform-capacity-gap/THEOREM.md",
 "papers/shunya-uniform-capacity-gap/verify.py",
 "papers/shunya-uniform-capacity-gap/CERTIFICATE.json",
 "papers/shunya-complementary-capacity/THEOREM.md",
 "papers/shunya-infinite-depth-absorption/THEOREM.md",
 "papers/shunya-intrinsic-attainment/THEOREM.md",
 "papers/shunya-intrinsic-attainment/CERTIFICATE.json",
 "papers/shunya-intrinsic-minimum/THEOREM.md",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
]

def actual():
    old=json.loads((BASE/"CERTIFICATE.json").read_text());replay=sucg.run()
    ck(old==replay,"actual_SUCG_full_replay")
    earlier=json.loads((ROOT/SOURCES[6]).read_text());T=3*10**12
    def B(p):return F(p,T**(p-1))*(F(30,p-1)+F(1,(p-1)**2))
    def upper(v):
        k=0
        ck(0<v<1,"actual_positive_not_equality")
        while v<F(1,10**(k+1)):k+=1
        return "1e-"+str(k)
    out={}
    for s in [29,31]:
        d=earlier["actual_bounds"]["s"+str(s)]
        a=F(d["anchor"]);ql=F(d["q_lower"]);qu=F(d["q_upper"])
        ck(a==F((2*s-1)**2,4) and 0<ql<=qu and a<3*T*T,"actual_anchors_and_height_dominance")
        v=a*B(6)/ql;rad=(1+a/T**2)*B(4)
        ck(v<F(1,10**55) and rad<F(1,10**35),"actual_tail_bound_thresholds")
        for n in [1,2,3,10,20]:
            vn=n*n*(a/T**2)**(2*(n-1))*v
            ck(0<vn<=v,"actual_sparse_defect_envelope")
            ck(n*n*(a/T**2)**(2*(n-1))<=1,"actual_fixed_power_amplitude_bound")
        out["s"+str(s)]={"V1_strict_upper":upper(v),"marked_radial_q_defect_strict_upper":upper(rad),
                         "all_power_envelope":"n^2*(a/T^2)^(2(n-1))*a*B_6/q_low"}
    a=F(3249,4);b=F(3721,4);d=(b-a)*B(6)
    ck(0<d<F(1,10**58),"actual_two_anchor_defect_envelope")
    out["two_anchor"]={"coordinate_q_defect_strict_upper":upper(d),"a":str(a),"b":str(b)}
    return out,replay

# Synthetic marked bank: positive integer multiplicities, two real atoms,
# two nonreal conjugate pairs. NOT actual zero heights.
MARKS=[(F(14),F(0),1),(F(30),F(0),2),
       (F(100),F(1,4),1),(F(100),F(-1,4),1),
       (F(110),F(1,3),2),(F(110),F(-1,3),2)]
PARTNER=[0,1,3,2,5,4]
NU=[F(v[2]) for v in MARKS]
def bank(a,n):
    mu=[powc(C(g,-d),2) for g,d,_ in MARKS]
    u=[div(C(a),add(C(a),m)) for m in mu]
    q=sumc(scale(div(C(1),add(C(a),m)),v) for m,v in zip(mu,NU))
    ck(q[1]==0 and q[0]>0,"synthetic_resolvent_normalization")
    y=[powc(z,n) for z in u]
    w=[scale(z,v/(a*q[0])) for z,v in zip(y,NU)]
    pi=[z[0] for z in w];theta=[z[1]/z[0] for z in w]
    lam=[norm2(z)/z[0] for z in w]
    ck(all(x>0 for x in pi) and all(x>0 for x in lam),"synthetic_positive_derived_ledgers")
    ck(all(w[PARTNER[i]]==conj(w[i]) and pi[PARTNER[i]]==pi[i] and lam[PARTNER[i]]==lam[i]
           for i in range(len(y))),"synthetic_reflected_source")
    return mu,u,q[0],y,w,pi,theta,lam
def moment(y,w,k):return sumc(mul(v,powc(z,k)) for z,v in zip(y,w))
def dotw(lam,d,f):return sumc(scale(mul(x,y),l) for l,x,y in zip(lam,d,f))

def lift_controls():
    a=F(3249,4);b=F(3721,4)
    for n in [1,2,3]:
        mu,u,q,y,w,pi,theta,lam=bank(a,n)
        d=[scale(v,1/l) for v,l in zip(w,lam)]
        ck(all(norm2(v)<=1 for v in d),"bounded_density")
        for i,z in enumerate(y):
            m0=F(1);m1=z[0];V=z[1]**2
            ck(powc(z,2)[0]==m1*m1-V,"second_order_geometry")
            for k in range(6):
                m2=2*m1*powc(z,k+1)[0]-(m1*m1+V)*powc(z,k)[0]
                ck(m2==powc(z,k+2)[0],"stabilized_pair_recurrence")
            ck(V==0 if PARTNER[i]==i else V>0,"stable_pair_not_collapsed")
        for s in [F(1),F(3,4),F(1,2),F(1,10)]:
            ds=[mix(d,i,PARTNER,1/s) for i in range(len(d))]
            ck(sum(l*norm2(v) for l,v in zip(lam,ds)) ==
               sum(l*(v[0]**2+v[1]**2/s**2) for l,v in zip(lam,d)),"dual_odd_memory_amplification")
            for k in range(7):
                f=[powc(z,k) for z in y];ft=[mix(f,i,PARTNER,s) for i in range(len(f))]
                ck(dotw(lam,ds,ft)==moment(y,w,k),"source_faithful_dual_moments")
                ck(sumc(scale(z,l) for z,l in zip(ft,lam))==sumc(scale(z,l) for z,l in zip(f,lam)),
                   "positive_ledger_stationary")
                again=[mix(ft,i,PARTNER,F(2,5)) for i in range(len(ft))]
                ck(again==[mix(f,i,PARTNER,s*F(2,5)) for i in range(len(f))],"lift_semigroup")
            for i,z in enumerate(y):
                ck(mix(y,i,PARTNER,s)==contract(z,s),"mean_contraction")
                f=[powc(t,2) for t in y]
                ck(sub(mix(f,i,PARTNER,s),powc(mix(y,i,PARTNER,s),2))
                   ==C(-(1-s*s)*z[1]**2),"nonmultiplicative_mean_defect")
            # Matrix-valued conditional memory, finite vector truncation.
            r=F(1,2);g=[[powc(scale(z,r**n),k)[1] for k in range(5)] for z in y]
            for i in range(5):
                for j in range(5):
                    M=sum(l*t[i]*t[j] for l,t in zip(lam,g))
                    observed=sum(l*(s*t[i])*(s*t[j]) for l,t in zip(lam,g))
                    conditional=sum(l*(t[i]*t[j]-(s*t[i])*(s*t[j])) for l,t in zip(lam,g))
                    ck(observed==s*s*M and conditional==(1-s*s)*M and observed+conditional==M,
                       "exact_retained_gram_memory")
        _,ub,qb,yb,wb,pib,tb,lb=bank(b,n)
        ck(all(anchor(x,a,b)==v for x,v in zip(u,ub)),"exact_anchor_transport")
        # Reflection equivariance is the source of pullback naturality.
        ck(all(anchor(conj(x),a,b)==conj(anchor(x,a,b)) for x in u),"anchor_reflection_equivariance")
        ck(all(powc(conj(x),n)==conj(powc(x,n)) for x in u),"power_reflection_equivariance")
        # Phase and positive Radon-Nikodym ratio separate the marked bank.
        signature=[(x,y,pb/pa) for x,y,pa,pb in zip(theta,tb,pi,pib)]
        ck(len(set(signature))==len(signature),"two_anchor_rigidity_signature")
        # Nontrivial real Markov mixing of two line atoms preserves all w at a,
        # but fails at b (both full ledgers are not simultaneously stationary).
        K=[[F(int(i==j)) for j in range(len(y))] for i in range(len(y))]
        p=pi[1]/(pi[0]+pi[1]);qq=pi[0]/(pi[0]+pi[1])
        K[0][0]=1-p;K[0][1]=p;K[1][0]=qq;K[1][1]=1-qq
        def push(ww):return [sumc(scale(v,K[i][j]) for i,v in enumerate(ww)) for j in range(len(ww))]
        ck(push(w)==w and push(wb)!=wb,"one_anchor_mixing_not_two_anchor")
        ck(moment(yb,push(wb),1)!=moment(yb,wb,1),"second_anchor_detects_line_mixing")
        ck(sum(pi[i]*K[i][j]*(theta[i]-theta[j])**2 for i in range(len(y)) for j in range(len(y)))==0,
           "stationary_phase_square")
        # Bare pair lift preserves pi and lambda but not w.
        for s in [F(1,2),F(1,10)]:
            shifted=[mix(w,i,PARTNER,s) for i in range(len(w))]
            ck(shifted!=w and all(z[0]==pi[i] for i,z in enumerate(shifted)),"pair_markov_not_complex_stationary")
            ck(moment(y,shifted,1)!=moment(y,w,1),"pair_markov_prime_moment_defect")

def contractions():
    a=F(3249,4);b=F(3721,4);gap=b-a
    for n in [1,2,3]:
        mu,u,q,y,w,pi,theta,lam=bank(a,n)
        V=sum(v*z[1]**2 for v,z in zip(NU,y))/(a*q)
        ck(V>0,"synthetic_nonreal_memory_positive")
        for s in [F(0),F(1,5),F(1,2),F(1)]:
            yy=[contract(z,s) for z in y];ww=[scale(z,v/(a*q)) for z,v in zip(yy,NU)]
            ck(moment(yy,ww,0)==moment(y,w,0),"contracted_first_sparse_moment_preserved")
            ck(sub(moment(yy,ww,1),moment(y,w,1))==C((1-s*s)*V),"exact_second_sparse_moment_defect")
            if n==1:
                sumdef=F(0)
                for z,v in zip(u,NU):
                    A=a+gap*z[0];lhs=anchor(z,a,b)[0]-anchor(contract(z,s),a,b)[0]
                    rhs=b*a*gap*A*(1-s*s)*z[1]**2/((A*A+gap*gap*z[1]**2)*(A*A+gap*gap*s*s*z[1]**2))
                    ck(lhs==rhs>=0,"exact_anchor_commutator_defect")
                    sumdef+=v*rhs/b
                q_b=sumc(scale(anchor(z,a,b),v/b) for z,v in zip(u,NU))
                qs_b=sumc(scale(anchor(contract(z,s),a,b),v/b) for z,v in zip(u,NU))
                ck(sub(q_b,qs_b)==C(sumdef),"exact_two_anchor_q_defect")
                if s<1:ck(sumdef>0,"synthetic_strict_coordinate_q_gap")
                # Synthetic gamma above sqrt(a/3) for hypothetical off-line pairs.
                r0=F(0);r1=F(0);bound=F(0)
                for g,d,v in MARKS:
                    A=a+g*g;t=d*d;tt=s*s*t
                    def R(t):return (A-t)/((A-t)**2+4*g*g*t)
                    if d:
                        ck(a<3*g*g and (A-t)**2-4*g*g*A<0,"marked_contraction_sign_condition")
                        ck(R(tt)>=R(t),"marked_contraction_increases_resolvent")
                        bound+=v*(1-s*s)*(1+a/g**2)/g**4
                    r0+=v*R(t);r1+=v*R(tt)
                ck(r0==q and 0<=r1-r0<=bound,"marked_radial_q_envelope")
                if s<1:ck(r1>r0,"synthetic_strict_marked_q_gap")

def run():
    bounds,replay=actual();lift_controls();contractions()
    return {"schema":"SEG-1-8/v1","status":"PASS",
            "remote_base":"af505a4b1df03899cb8125d89b95c3fb21215f5f",
            "actual_arithmetic_envelopes":bounds,"new_assertions":sum(COUNT.values()),
            "check_counts":dict(sorted(COUNT.items())),
            "SUCG_replayed_assertions":replay["new_assertions"],
            "SCC_replayed_assertions":replay["SCC_replayed_assertions"],
            "SIDA_replayed_assertions":replay["SIDA_replayed_assertions"],
            "SIMA_actual_replayed_assertions":replay["SIMA_actual_replayed_assertions"],
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "scope":"Actual inherited tail envelopes; exact synthetic lift, dual, moment, Markov and contraction controls; infinite arguments proved analytically. No new zero heights.",
            "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0,
            "last_attempt":"source-preserving observer lift proved; real Markov two-anchor atom motion rigid; actual diagonal closure not proved"}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({k:r[k] for k in ["status","new_assertions","SUCG_replayed_assertions","SCC_replayed_assertions","SIDA_replayed_assertions","SIMA_actual_replayed_assertions","actual_arithmetic_envelopes"]}))
