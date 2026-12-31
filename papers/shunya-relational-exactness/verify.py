#!/usr/bin/env python3
"""SREX exact rational replay and finite recognition countercontrols."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import lcm
from pathlib import Path

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-emergent-geometry"
spec=importlib.util.spec_from_file_location("seg_exact",BASE/"verify.py")
seg=importlib.util.module_from_spec(spec);spec.loader.exec_module(seg)
sima=seg.sima;scc=seg.sucg.scc
C,add,sub,mul,div,conj,norm2,powc=(getattr(sima,k) for k in ["C","add","sub","mul","div","conj","norm2","powc"])
COUNT=Counter()

def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNT[key]+=1

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def scale(z,t):return seg.scale(z,t)
def anchor(z,a,b):return seg.anchor(z,a,b)
def sumc(xs):return seg.sumc(xs)

SOURCES=[
 "papers/shunya-emergent-geometry/THEOREM.md",
 "papers/shunya-emergent-geometry/verify.py",
 "papers/shunya-emergent-geometry/CERTIFICATE.json",
 "papers/shunya-uniform-capacity-gap/THEOREM.md",
 "papers/shunya-complementary-capacity/THEOREM.md",
 "papers/shunya-infinite-depth-absorption/THEOREM.md",
 "papers/shunya-intrinsic-attainment/THEOREM.md",
 "papers/shunya-intrinsic-attainment/CERTIFICATE.json",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
]

def actual():
    old=json.loads((BASE/"CERTIFICATE.json").read_text());replay=seg.run()
    ck(old==replay,"actual_SEG_full_replay")
    earlier=json.loads((ROOT/SOURCES[7]).read_text());T=3*10**12
    B4=F(4,T**3)*(F(30,3)+F(1,9));B6=F(6,T**5)*(F(30,5)+F(1,25))
    out={}
    for s in [29,31]:
        prior=earlier["actual_bounds"]["s"+str(s)]
        a=F(prior["anchor"]);ql=F(prior["q_lower"]);qu=F(prior["q_upper"])
        ck(0<ql<=qu and a==F((2*s-1)**2,4),"actual_q_interval_and_anchor")
        U=B4/ql
        ck(0<U<F(1,10**33),"actual_phase_risk_upper")
        first=F(64,49)*4*a/T**2;ratio=F(9,4)*a/T**2
        ck(0<first<1 and 0<ratio<1,"actual_uniform_n_ge_two_risk")
        for n in [2,3,10,20]:
            ck(F(64,49)*n*n*(a/T**2)**(n-1)<1,"actual_power_risk_sample_arithmetic")
        ck(2*a*B6/ql<F(1,10**55),"actual_reflection_defect_upper")
        k=0
        while U<F(1,10**(k+1)):k+=1
        out["s"+str(s)]={"phase_risk_unnormalized_strict_upper":"1e-"+str(k),
                         "all_admitted_fixed_anchor_powers":True,
                         "linear_reflection_defect_n1_strict_upper":"1e-55",
                         "normalized_risk_claim":"only n=1 mass=1"}
    return out,replay

def affine_controls():
    R=scc.mat([[-1,0],[0,1]]);I=scc.eye(2)
    for t in [F(0),F(1,4),F(3),F(-2)]:
        G=scc.mat([[1,t],[t,1+t*t]]);b=scc.mat([[t],[F(2,3)]])
        Ginv=scc.inv(G);Rt=scc.mm(scc.mm(G,R),Ginv)
        H=scc.mm(scc.tr(Ginv),Ginv)
        ck(scc.mm(Rt,Rt)==I,"transported_involution")
        for delta in [F(0),F(1,7),F(-1,4)]:
            v=scc.mat([[delta],[F(29)]])
            def frame(x):return scc.add(scc.mm(G,x),b)
            defect=scc.sub(frame(v),frame(scc.mm(R,v)))
            transported=scc.sub(frame(v),scc.add(scc.mm(Rt,scc.sub(frame(v),b)),b))
            ck(defect==transported==scc.mm(G,scc.sub(v,scc.mm(R,v))),"affine_relational_covariance")
            ck(scc.mm(scc.mm(scc.tr(defect),H),defect)[0][0]==4*delta*delta,
               "transported_metric_exactness")
            ck((defect==scc.mat([[0],[0]]))==(delta==0),"individual_fixed_predicate")
        # Explicit polynomial G, dot G, ddot G: Gamma=dot G G^-1;
        # nonzero fixed defect has first and second covariant derivatives zero.
        dG=scc.mat([[0,1],[1,2*t]]);ddG=scc.mat([[0,0],[0,2]])
        Gamma=scc.mm(dG,Ginv)
        dGamma=scc.sub(scc.mm(ddG,Ginv),scc.mm(Gamma,Gamma))
        v0=scc.mat([[F(2,7)],[0]])
        d=scc.mm(G,v0);dd=scc.mm(dG,v0);ddd=scc.mm(ddG,v0)
        ck(d!=scc.mat([[0],[0]]) and scc.sub(dd,scc.mm(Gamma,d))==scc.mat([[0],[0]]),
           "nonzero_constant_covariant_first_change")
        cov2=scc.add(scc.sub(scc.sub(ddd,scc.mm(dGamma,d)),scc.scale(scc.mm(Gamma,dd),2)),
                     scc.mm(scc.mm(Gamma,Gamma),d))
        ck(cov2==scc.mat([[0],[0]]),"nonzero_constant_covariant_second_change")

def uncertainty_controls():
    for s in [F(0),F(1,10),F(1,2),F(3,4),F(1)]:
        p=(1+s)/2;q=(1-s)/2
        ck((abs(p-q)+abs(q-p))/2==s,"pair_total_variation")
        ck(max(p,q)==(1+s)/2 and min(p,q)==(1-s)/2,"optimal_sign_classification")
        for H in [F(1,7),F(3),F(-5,4)]:
            for output in [H,-H]:
                mu=s*output
                ck(p*output+q*(-output)==mu,"conditional_mean")
                var=p*(output-mu)**2+q*(-output-mu)**2
                ck(var==(1-s*s)*H*H,"conditional_variance")
                for g in [F(0),mu,F(7,3)]:
                    ck(p*(output-g)**2+q*(-output-g)**2==var+(mu-g)**2,"exact_risk_decomposition")
                ck(mu*mu+var==H*H,"retained_recognition_energy")
            ck(H*H==(-H)**2,"orbit_magnitude_exact_regardless_sign")
        if s>0:
            for eta,z in [(F(1,10),F(0)),(F(1,10),F(1,10)),(F(1,10),F(3,10)),(F(0),F(1,7))]:
                lo=(z-eta)/s;hi=(z+eta)/s;mid=z/s
                ck(abs(s*lo-z)==eta and abs(s*hi-z)==eta,"inverse_interval_endpoints")
                ck(hi-mid==mid-lo==eta/s,"inverse_minimax_radius")
                if abs(z)>eta:ck(lo*hi>0,"interval_certifies_nonzero")
                else:ck(lo<=0<=hi,"interval_contains_zero")

def actual_like_reflection_controls():
    a=F(3249,4)
    for n in [1,2,3]:
        _,u,q,y,w,pi,theta,lam=seg.bank(a,n)
        V=sum(v*z[1]**2 for v,z in zip(seg.NU,y))/(a*q)
        normal=seg.moment(y,w,1)
        mixed=sumc(mul(t,conj(z)) for t,z in zip(w,y))
        ck(normal[1]==0 and mixed[1]==0 and sub(mixed,normal)==C(2*V) and V>0,
           "linear_reflection_vs_actual_pair_covariance")
        U=sum(t*h*h for t,h in zip(pi,theta))
        for s in [F(0),F(1,3),F(2,3),F(1)]:
            observed=sum(t*(s*h)**2 for t,h in zip(pi,theta))
            risk=sum(t*(1-s*s)*h*h for t,h in zip(pi,theta))
            ck(risk==(1-s*s)*U and observed+risk==U,"phase_energy_and_recognition_risk")
        for k in [0,1,2,6]:
            f=[powc(z,k) for z in y]
            cf=[conj(f[seg.PARTNER[i]]) for i in range(len(f))]
            ck(sumc(mul(x,t) for x,t in zip(w,cf))==conj(sumc(mul(x,t) for x,t in zip(w,f))),
               "actual_like_antilinear_covariance")

def rank(cols):
    if not cols:return 0
    rows=[list(row) for row in zip(*cols)];nr=len(rows);nc=len(cols);r=0
    for j in range(nc):
        piv=next((i for i in range(r,nr) if rows[i][j]),None)
        if piv is None:continue
        rows[r],rows[piv]=rows[piv],rows[r]
        p=rows[r][j];rows[r]=[x/p for x in rows[r]]
        for i in range(r+1,nr):
            p=rows[i][j]
            if p:rows[i]=[x-p*y for x,y in zip(rows[i],rows[r])]
        r+=1
        if r==nr:break
    return r

def solve_basis(cols,target):
    rows=[list(row)+[v] for row,v in zip(zip(*cols),target)]
    d=len(cols)
    for j in range(d):
        p=next(i for i in range(j,len(rows)) if rows[i][j])
        rows[j],rows[p]=rows[p],rows[j];v=rows[j][j]
        rows[j]=[t/v for t in rows[j]]
        for i in range(len(rows)):
            if i!=j:
                v=rows[i][j]
                if v:rows[i]=[x-v*y for x,y in zip(rows[i],rows[j])]
    ck(all(all(v==0 for v in row[:d]) and row[-1]==0 for row in rows[d:]),"synthetic_rational_span_solution")
    return [rows[j][-1] for j in range(d)]

def source_node(a,g,d):return div(C(a),add(C(a),powc(C(g,-d),2)))
def eval_readout(a,z,desc):
    if desc is None:return C(1)
    b,k=desc
    return scale(powc(anchor(z,a,b),k),1/b)

def finite_counterbanks():
    a=F(3249,4);b=F(3721,4);c=F(421,1)*3;T=3*10**12
    tests=[
        [None,(a,1),(a,2),(a,3),(b,1),(b,2),(b,4),(b,6)],
        [None,(a,1),(a,2),(b,1),(b,3),(b,5),(c,1),(c,4),(c,6),(a,2)],
    ]
    out=[]
    for case,desc in enumerate(tests):
        nodes=[];cols=[]
        # All real line nodes correspond to positive rational heights above T.
        for j in range(len(desc)+5):
            x=source_node(a,F((j+2)*T+case+1),F(0))
            col=[eval_readout(a,x,f)[0] for f in desc]
            if rank(cols+[col])>len(cols):nodes.append(x);cols.append(col)
        z=source_node(a,F(3*T+123+case),F(1,3))
        ck(z[1]!=0 and z[0]>0 and norm2(z)<1,"synthetic_narrow_nonreal_mark_above_T")
        target=[2*eval_readout(a,z,f)[0] for f in desc]
        coeff=solve_basis(cols,target)
        for i,t in enumerate(target):
            ck(sum(r*col[i] for r,col in zip(coeff,cols))==t,"exact_rational_readout_interpolation")
        D=lcm(*(r.denominator for r in coeff))
        corr=[int(D*r) for r in coeff]
        ck(all(F(v)==D*r for v,r in zip(corr,coeff)) and D>0,"multiplicity_common_denominator")
        base=[max(1,1-v) for v in corr];real=[v+w for v,w in zip(base,corr)]
        ck(all(isinstance(v,int) and v>0 for v in base+real+[D]),"positive_integer_multiplicities")
        real_bank=list(zip(nodes,real))
        mixed_bank=list(zip(nodes,base))+[(z,D),(conj(z),D)]
        def observe(bank,f):return sumc(scale(eval_readout(a,x,f),v) for x,v in bank)
        for f in desc:
            lhs=observe(real_bank,f);rhs=observe(mixed_bank,f)
            ck(lhs==rhs and lhs[1]==0,"exact_finite_multi_anchor_matching")
        ck(sum(real)==sum(base)+2*D,"matching_total_integer_multiplicity")
        ck(all(x[1]==0 for x,v in real_bank) and any(x[1]!=0 for x,v in mixed_bank),
           "opposite_individual_reflection_predicates")
        # Explicit check normalized q,c at every selected anchor.
        for B in sorted({f[0] for f in desc if f is not None}):
            q0=observe(real_bank,(B,1));q1=observe(mixed_bank,(B,1))
            ck(q0==q1 and q0[0]>0,"synthetic_matching_positive_q")
            for f in desc:
                if f is not None and f[0]==B:
                    ck(div(observe(real_bank,f),q0)==div(observe(mixed_bank,f),q1),
                       "synthetic_matching_normalized_moment")
        # Infinite record differs: Vandermonde guarantees a held-out power.
        miss=next(k for k in range(1,len(nodes)+3) if observe(real_bank,(b,k))!=observe(mixed_bank,(b,k)))
        ck((b,miss) not in desc,"held_out_readout_distinguishes_banks")
        q=observe(mixed_bank,(a,1))[0]
        V0=sum(F(v)*x[1]**2 for x,v in real_bank)/(a*q)
        V1=sum(F(v)*x[1]**2 for x,v in mixed_bank)/(a*q)
        ck(V0==0 and V1>0,"matched_finite_data_different_reflection_defect")
        out.append({"readout_count_including_redundancy":len(desc),"independent_real_nodes":len(nodes),
                    "positive_integer_pair_multiplicity_bit_length":D.bit_length(),
                    "held_out_anchor":str(b),"held_out_power":miss,
                    "exact_matching":True,"V_real_zero_V_mixed_positive":True,
                    "scope":"synthetic only; not actual q, not asserted actual count bound"})
    return out

def run():
    bounds,prior=actual()
    affine_controls();uncertainty_controls();actual_like_reflection_controls();models=finite_counterbanks()
    return {"schema":"SREX-1-8/v1","status":"PASS",
            "remote_base":"048ff93e18834a7f1ead0f1b5413383e9c2a6311",
            "actual_phase_uncertainty_bounds":bounds,
            "synthetic_finite_integer_marked_counterbanks":models,
            "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
            "SEG_replayed_assertions":prior["new_assertions"],
            "SUCG_replayed_assertions":prior["SUCG_replayed_assertions"],
            "SCC_replayed_assertions":prior["SCC_replayed_assertions"],
            "SIDA_replayed_assertions":prior["SIDA_replayed_assertions"],
            "SIMA_actual_replayed_assertions":prior["SIMA_actual_replayed_assertions"],
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0,
            "scope":"Actual inherited uncertainty envelope; synthetic exact moving frame, stochastic risk and finite multi-anchor readout controls; infinite proofs written. No new ordinate or prime moment."}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({k:r[k] for k in ["status","new_assertions","SEG_replayed_assertions","SUCG_replayed_assertions","SCC_replayed_assertions","SIDA_replayed_assertions","SIMA_actual_replayed_assertions","actual_phase_uncertainty_bounds","synthetic_finite_integer_marked_counterbanks"]}))
