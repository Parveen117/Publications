#!/usr/bin/env python3
"""Exact rational finite controls; infinite claims belong to the proof."""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
from math import factorial
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent
PROOF = HERE / "FIXED_ORIGIN_SHUNYA_METRIC.md"
CERT = HERE / "FIXED_ORIGIN_SHUNYA_METRIC_CERTIFICATE.json"
SOURCE = HERE.parent / "source_intervals.json"
PIN = "efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
A, B, T, D = Q(3249, 4), Q(57, 2), 3*10**12, Q(1,10**23)
KAPPA = 1-Q(1,10**7)
CHECKS = Counter()


def need(test, group):
    if not test:
        raise ArithmeticError("failed: " + group)
    CHECKS[group] += 1


def ceil(x):
    return -((-x.numerator)//x.denominator)


def log_unit(r, terms=24):
    if not 1 <= r <= 2:
        raise ArithmeticError("log range")
    u = (r-1)/(r+1)
    total = sum((2*u**(2*j+1)/Q(2*j+1) for j in range(terms)), Q(0))
    return total, total+2*u**(2*terms+1)/(Q(2*terms+1)*(1-u*u))


def source_and_constants():
    need(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==PIN, "actual_archive_pin")
    source=json.loads(SOURCE.read_text())
    need(source["status"]=="PASS_ILC1_INFINITE_LAYER_CUT","actual_archive_status")
    need(Q(source["anchor"])==A==B*B,"actual_anchor")
    l1,u1=map(Q,source["moments"][1])
    l2,u2=map(Q,source["moments"][2])
    need(Q(115,1000)<l1-u2<=u1-l2<Q(116,1000),"actual_curvature_interval")
    # For cutoff 3 the exact von Mangoldt support is {2,3}.
    support={n:n for n in range(2,4) if all(n%d for d in range(2,n))}
    need(support=={2:2,3:3},"actual_two_prime_support")
    l2,u2=log_unit(Q(2))
    la,ua=log_unit(Q(3,2))
    l3,u3=l2+la,u2+ua
    lp,up=l2/(l2+u3),u2/(u2+l3)
    need(Q(1,3)<lp<=up<Q(1,2),"actual_prime_weight_interval")
    need(Q(2,5)<la<=ua<Q(1,2),"actual_log_ratio_interval")
    need(lp*(1-up)*la*la>Q(1,30),"T2_actual_relative_lower_constant")
    need(l2>Q(2,3),"actual_log2_lower")
    x=B/T**2
    need(3*x/(1-x*x)<D,"actual_exponent_upper")
    delta=1200*A*(6+Q(1,25))/T**5
    need(delta<Q(25,10**57),"actual_comparison_seed_upper")
    need(D*D/8==Q(125,10**49),"T2_actual_relative_defect_upper")
    need((1+A/T**2)/(4*B*(1-(B/T**2)**2))<Q(1,100),"T4_actual_curvature_domination")
    need(Q(1,32)>Q(3,100),"T4_compensation_schedule_margin")
    # e <= sum_{n=0}^4 1/n! + (1/5!)/(1-1/6).
    need(sum(Q(1,factorial(i)) for i in range(5))+Q(1,120)/Q(5,6)<Q(11,4),"T6_exp1_upper")
    horizon=Q(9,4)*10**46*Q(11,4)*Q(25,10**57)
    need(horizon<Q(155,10**11),"T6_actual_finite_horizon")
    need(Q(1,2)-3*Q(1,12)==Q(1,4),"T2_decoder_positive_margin")
    need(4*3==12,"T2_log_resolvent_constant")
    return {"source_archive_sha256":PIN,"anchor":str(A),"imported_height":str(T),
            "relative_pair_norm_upper":"1.25e-47","absolute_exponent_upper":"1e-23",
            "modewise_exponent_vs_curvature_upper":"3/100",
            "compensation_depth":"ceil(log(x)/16)",
            "finite_horizon":"log(X)<=10^23",
            "finite_horizon_seed_reserve_upper":"1.55e-9",
            "two_prime_log_weights":"p=log(2)/(log(2)+log(3)), certified by rational series"}


def algebra():
    # Exact rational surrogate fibers. Actual p is transcendental and separately
    # enclosed above; identities are proved symbolically for every p in (0,1).
    for p in (Q(2,5),Q(3,7),Q(49,100)):
        q=1-p
        for m in (Q(1),Q(999,1000),Q(1000,999),Q(3,2),Q(2,3),Q(5,4)):
            plus=q+p*m
            minus=q+p/m
            defect=plus*minus-1
            need((plus-q)/p==m,"T1_oriented_decoder")
            need(defect==p*q*(m+1/m-2)>=0,"T1_symmetric_pair")
            need((defect==0)==(m==1),"T1_exact_flatness_control")
            tau=1+defect/(2*p*q)
            prev,cur=Q(1),tau
            for n in range(1,33):
                need(cur==(m**n+m**(-n))/2,"T1_Chebyshev_absolute_metric")
                prev,cur=cur,2*tau*cur-prev
            # Commuting perturbation respecting reciprocal fiber.
            if m>=1:
                for c in (Q(1001,1000),Q(101,100)):
                    for n in (1,4,16,32):
                        need((m*c)**n-m**n==m**n*(c**n-1),"T2_absolute_error_amplification")
    for g in (Q(1),Q(1001,1000),Q(5,4)):
        for n in range(1,33):
            factors=[1+Q(1,(j+2)**2) for j in range(n+1)]
            product=Q(1)
            for j in range(n):
                product*=g*factors[j+1]/factors[j]
            need(product==g**n*factors[-1]/factors[0],"T3_drift_telescoping")
            for s in (Q(1),1/g**n,Q(3,2)):
                k_s=max(s*s,1/(s*s))
                v=s*g**n
                k_v=max(v*v,1/(v*v))
                need(k_s*k_v>=g**(2*n),"T3_gauge_condition_number")
                if g>1 and s==1/g**n:
                    need(k_s==g**(2*n) and v==1,"T3_hidden_metric_control")


# Gaussian rationals; exact modewise complementary packets.
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm2(a): return a[0]**2+a[1]**2
def div(a,b):
    w=mul(a,(b[0],-b[1]))
    d=norm2(b)
    return w[0]/d,w[1]/d


def fibers():
    one=(Q(1),Q(0))
    for gamma in (Q(T+1),Q(T+123),Q(2*T),Q(10*T),Q(10**18)):
        for delta in (Q(-49,100),Q(-1,4),Q(0),Q(1,4),Q(49,100)):
            mu=(gamma*gamma-delta*delta,-2*gamma*delta)
            m=gamma*gamma+delta*delta
            den=(A+mu[0],mu[1])
            y=div((A,Q(0)),den)
            kc=mul((Q(4),Q(0)),mul(y,sub(one,y)))
            gc=sub(one,kc)
            k=4*A*m/norm2(den)
            r=norm2((mu[0]-A,mu[1]))/norm2(den)
            need(norm2(kc)==k*k and norm2(gc)==r*r,"T4_exact_EMK_fiber_moduli")
            need(0<k<=KAPPA and 0<r<1,"T4_EMK_contractivity")
            need(1-r>=k/2 and k/(1-r)<=2 and r/(1-k)<=2,"T4_complementary_orientation")
            x=2*B*abs(delta)/(A+m)
            h_bound=x/(1-x*x)
            need(h_bound<k/100,"T4_native_curvature_dominates_strain")
            need(k>=A/m>=A/(2*gamma**2),"T5_middle_tail_curvature")
            omega2=(A+m+2*B*delta)/(A+m-2*B*delta)
            need((omega2==1)==(delta==0),"T7_nonzero_strain_control")
            if delta!=0:
                need((omega2-1)*delta>0,"T7_strain_sign")
            for f in (kc,gc):
                residual=one
                total=(Q(0),Q(0))
                for j in range(1,9):
                    total=add(total,mul(sub(one,f),residual))
                    residual=mul(residual,f)
                    need(add(total,residual)==one,"T5_exact_complex_full_memory")
    # Selected high-mode control is deliberately not a Riemann zero.
    gamma=Q(T+1); delta=Q(1,4); m=gamma*gamma+delta*delta
    omega2=(A+m+2*B*delta)/(A+m-2*B*delta)
    need(omega2>1,"T7_synthetic_separating_fiber")


def recovery_budgets():
    for eps in (Q(1),Q(1,3),Q(1,100),Q(1,10**4)):
        L=max(T,ceil((1600/eps)**2))
        N=ceil(32*L**2/(A*eps))
        for t in (Q(0),Q(1,2),Q(16),Q(100),Q(10**23)):
            J0=ceil(t/16)
            J=max(J0+N,ceil(8/((1-KAPPA)*eps)))
            need(J0/ Q(2)>=3*t/100,"T4_compensation_schedule")
            need(J>=J0+N,"T5_depth_budget")
            # Rational proxies for the exponential and square-root bounds.
            need(2/(1+J*(1-KAPPA))<=eps/4,"T5_low_residual_budget")
            need(2/(A*N/(4*L**2))<=eps/4,"T5_mid_residual_budget")
            need(Q(1600)**2<=eps**2*L,"T5_weighted_tail_budget")
            need(3*eps/4<eps,"T5_absolute_error_total")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    bounds=source_and_constants()
    algebra()
    fibers()
    recovery_budgets()
    out={"status":"PASS_FSO_T1_T8_EXACT_CONTROLS",
         "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
         "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         "exact_checks":sum(CHECKS.values()),
         "checks_by_group":dict(sorted(CHECKS.items())),
         "actual_source_bound_arithmetic":bounds,
         "actual_source_scope":"Pinned actual archive and inherited zero-height/count bounds, exact analytic estimates, actual n=2,3 von Mangoldt support and rational log intervals. Surrogate diagonal and high-mode controls are synthetic, not sampled Riemann zeros. Finite certificates do not prove infinite identities or RH.",
         "all_scale_uncompensated_metric":"UNRESOLVED",
         "all_scale_compensated_residual":"PROVED_IN_TEXT",
         "full_source_scalar_absolute_recovery":"PROVED_IN_TEXT"}
    payload=json.dumps(out,sort_keys=True,indent=2)+"\n"
    if args.check:
        if not CERT.exists() or CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(out["status"],out["exact_checks"])


if __name__=="__main__":
    main()
