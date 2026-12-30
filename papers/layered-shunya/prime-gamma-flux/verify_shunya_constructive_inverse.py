#!/usr/bin/env python3
"""Actual source Gram/recovery controls. Infinite convergence is in proof."""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import argparse
import hashlib
import json
import verify_critical_line_information_conservation as gram

HERE=Path(__file__).resolve().parent
PROOF=HERE/"SHUNYA_CONSTRUCTIVE_INVERSE.md"
CERT=HERE/"SHUNYA_CONSTRUCTIVE_INVERSE_CERTIFICATE.json"
OLD=HERE/"verify_critical_line_information_conservation.py"
PIN="3e18fc4a0ab3224fed94bcb307768e3097a6ba151e5ffed12ff29fe3b025d08f"
SOURCE_PIN="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
M=16384
DEG=8
QGRID=10**24
TAU=Q(1,16)
CHECKS=Counter()


def need(c,g):
    if not c:
        raise ArithmeticError("failed: "+g)
    CHECKS[g]+=1


def asq(q):
    return [Q(1)]+[Q(x,QGRID) for x in q]


def iterate(c,degree,steps,checkpoints):
    # Integer midpoint on CIC grid. Each update rounds downward on QGRID;
    # actual SOURCE energy is enclosed independently using full Gram intervals.
    mid=[(a+b)//2 for a,b in c[:degree+1]]
    q=[0]*degree
    observed=[]
    prior=None
    for k in range(steps+1):
        if k in checkpoints:
            energy=gram.sub(gram.eval_energy(c,asq(q)),gram.ONE)
            need(energy[1]>=0,"T1_actual_trial_energy_nonnegative")
            if prior is not None and energy[1]<prior[0]:
                CHECKS["T7_certified_checkpoint_improvement"]+=1
            observed.append({"iteration":k,"epsilon_actual_interval":gram.fmt(energy),
                             "trial_coefficients":[str(x) for x in asq(q)]})
            prior=energy
        if k==steps:
            break
        nxt=[]
        for i in range(1,degree+1):
            num=-mid[i]*QGRID-sum(mid[abs(i-j)]*q[j-1] for j in range(1,degree+1))
            den=16*gram.GRID
            dq=num//den
            need(0<=num-den*dq<den,"T5_exact_coordinate_rounding")
            nxt.append(q[i-1]+dq)
        q=nxt
    rad=max(max(abs(m-a),abs(b-m)) for m,(a,b) in zip(mid,c))
    return observed,Q(rad,gram.GRID)


def dot(a,b): return sum((x*y for x,y in zip(a,b)),Q(0))
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def scale(c,a): return [c*x for x in a]
def norm2(a): return dot(a,a)


def synthetic_ledgers():
    # 3x2 exact finite fixture, rank-deficient output, NOT Riemann data.
    A=[[Q(1),Q(0)],[Q(0),Q(2)],[Q(0),Q(0)]]
    def av(x): return [dot(row,x) for row in A]
    def adj(y): return [dot([row[i] for row in A],y) for i in range(2)]
    def kfun(y): return scale(TAU,av(adj(y)))
    u=[Q(2),Q(-1),Q(1,3)]
    q=[Q(0),Q(0)]
    r=u[:]
    release=[Q(0)]*3
    ledger=Q(0)
    v=[Q(2),Q(-1,2)]
    target=norm2(sub(u,av(v)))
    for j in range(1,65):
        k=kfun(r)
        n=r[:]
        rnew=sub(r,k)
        qnew=add(q,scale(TAU,adj(r)))
        need(rnew==sub(u,av(qnew)),"T1_synthetic_exact_correction")
        need(norm2(r)==norm2(rnew)+norm2(k)+2*dot(k,rnew),"T2_synthetic_energy_ledger")
        need(dot(k,rnew)>=0,"T2_synthetic_nonnegative_cross")
        ledger+=norm2(k)+2*dot(k,rnew)
        release=add(release,k)
        need(add(release,rnew)==u,"T2_synthetic_full_complement_memory")
        need(ledger+norm2(rnew)==norm2(u),"T2_synthetic_global_energy_conservation")
        need(norm2(rnew)<=norm2(r)-TAU*norm2(adj(r)),"T3_synthetic_descent")
        lhs=norm2(rnew)-target
        rhs=(norm2(sub(q,v))-norm2(sub(qnew,v)))/TAU
        need(lhs<=rhs,"T3_synthetic_comparator_progress")
        need(norm2(rnew)<=target+16*norm2(v)/j,"T3_synthetic_regret_bound")
        need(rnew[2]==Q(1,3),"T4_synthetic_irreducible_component")
        q,r=qnew,rnew


def analytic_constants():
    need(Q(1,16)*16==1,"T1_contraction_step")
    for n in (1,2,3,8,64,1024):
        rho=Q(1,32*n**5)
        need(TAU*n*n*rho< Q(1,2),"T5_precision_exponential_argument")
        e=2*n*rho*(TAU*n*(n+1)/2+n)
        need(e<=4*n**3*rho==Q(1,8*n*n),"T5_exact_precision_budget")
        need(4*e<=Q(1,2*n*n),"T5_exact_output_precision_budget")
    need(4+Q(1,2)*16==12,"T6_actual_Laplace_derivative_bound")
    speed=Q(1,4)+34**2
    need(speed/2048<1,"T6_line_zero_local_arc")
    need(12*speed<14000,"T6_actual_boundary_slope_bound")
    need(4*Q(22,7)*Q(1,200)**2<Q(1,2048),"T6_inverse_cost_arc_budget")
    need(56000*Q(22,7)==176000,"T6_inverse_cost_constant")
    need(4*Q(75,10**14)==Q(3,10**12),"T4_inherited_unresolved_floor_bound")


def actual():
    need(hashlib.sha256(OLD.read_bytes()).hexdigest()==PIN,"actual_CIC_verifier_pin")
    need(hashlib.sha256(gram.SOURCE.read_bytes()).hexdigest()==SOURCE_PIN,"actual_source_archive_pin")
    gram.M=M
    gram.DEG=DEG
    c,tails,cross,scalar=gram.arithmetic_gram()
    anchors=gram.source_and_euler(cross)
    need(scalar[0]<=gram.GRID<=scalar[1],"T1_source_mass_contained")
    # Every certified Gram is actual CIC comparison energy with full tail.
    minima=[]
    for n in range(DEG+1):
        a,piv=gram.schur(c,n)
        trial=gram.explicit_multiplier(c,n)
        e=gram.eval_energy(c,trial)
        a=(max(gram.GRID,a[0]),min(a[1],e[1]))
        need(a[0]<=a[1],"T1_finite_Gram_minimum_consistency")
        minima.append({"degree":n,"epsilon_interval":gram.fmt(gram.sub(a,gram.ONE)),
                       "positive_pivot_count":len(piv)+1})
    diag=[]
    for n in range(1,DEG+1):
        obs,rad=iterate(c,n,n,{n})
        rho=Q(1,32*n**5)
        # These finite runs use the actual measured radius. Record whether
        # the asymptotic sufficient precision budget is also met.
        met=rad<=rho and Q(1,QGRID)<=rho
        if met:
            CHECKS["T5_actual_diagonal_precision_schedule_met"]+=1
        diag.append({"degree":n,"iterations":n,"actual_entry_error_upper":str(rad),
                     "prescribed_rho":str(rho),"precision_schedule_met":met,
                     "trial":obs[-1]})
    results,rad=iterate(c,DEG,4096,{0,8,32,128,512,1024,2048,4096})
    lower=Q(results[0]["epsilon_actual_interval"][0])
    upper=Q(results[-1]["epsilon_actual_interval"][1])
    need(upper<lower,"T7_actual_initial_to_final_energy_improvement")
    need(upper<Q(129566,10**6),"T7_actual_trial_beats_CIC_degree5_upper")
    return {"actual_Gram_c_j_intervals": [{"j":j,"interval":gram.fmt(x)} for j,x in enumerate(c)],
            "retained_tail_bounds":tails,"actual_scalar_conservation_interval":gram.fmt(scalar),
            "actual_Euler_Laplace":anchors,"actual_finite_minima":minima,
            "actual_diagonal_trials":diag,"actual_degree8_correction_trials":results,
            "degree8_entry_midpoint_error_upper":str(rad)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    analytic_constants()
    synthetic_ledgers()
    data=actual()
    inherited=dict(sorted(gram.CHECKS.items()))
    out={"status":"PASS_SCI_T1_T8_EXACT_CONTROLS",
         "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
         "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         "prior_CIC_verifier_sha256":PIN,"source_archive_sha256":SOURCE_PIN,
         "actual_integer_cutoff":M,"maximum_filter_degree":DEG,
         "exact_checks":sum(CHECKS.values())+sum(inherited.values()),
         "new_checks":sum(CHECKS.values()),"fresh_reused_CIC_checks":sum(inherited.values()),
         "new_checks_by_group":dict(sorted(CHECKS.items())),
         "reused_CIC_checks_by_group":inherited,
         "limit_energy":"exp(2 B(1/2))-1; nonnegative, inherited strict upper 3e-12; NOT proved zero",
         "scope":"Fresh exact actual Gram/tail and Euler/Laplace enclosures, certified real rational correction trial energies, analytic strong convergence and exact memory/cost bounds in proof. Synthetic finite controls do not model zeta zeros. No new zero verification, no exact one-channel inversion or RH proof.",**data}
    payload=json.dumps(out,indent=2,sort_keys=True)+"\n"
    if args.check:
        if CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(out["status"],out["exact_checks"],"cutoff",M,"degree",DEG,flush=True)
    for x in data["actual_degree8_correction_trials"]:
        print(x["iteration"],x["epsilon_actual_interval"],flush=True)


if __name__=="__main__":
    main()
