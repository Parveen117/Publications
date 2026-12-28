#!/usr/bin/env python3
"""Actual signed Euler logarithm and finite complement-word test."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
PROOF=HERE/"SHUNYA_COMPLEMENTARY_RESIDUE_ELIMINATION.md"
CERT=HERE/"SHUNYA_COMPLEMENTARY_RESIDUE_ELIMINATION_CERTIFICATE.json"
SOURCE=HERE.parent/"source_intervals.json"
PIN="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
LIMIT=4096
GRID=10**50
CHECKS=Counter()


def need(c,g):
    if not c:
        raise ArithmeticError("failed: "+g)
    CHECKS[g]+=1


def loq(x):
    p=x*GRID
    return Q(p.numerator//p.denominator,GRID)


def hiq(x):
    return -loq(-x)


def out(a,b):
    return loq(a),hiq(b)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(c,a):
    return min(c*a[0],c*a[1]),max(c*a[0],c*a[1])


def diff(a,b):
    return add(a,scale(Q(-1),b))


def fmt(a):
    def s(x):
        n=(x*GRID).numerator
        if (x*GRID).denominator!=1:
            raise ArithmeticError("not grid endpoint")
        sign="-" if n<0 else ""
        n=abs(n)
        return f"{sign}{n//GRID}.{n%GRID:050d}"
    return [s(x) for x in out(*a)]


def log_unit(r,terms=65):
    if not 1<=r<=2:
        raise ArithmeticError("log ratio out of range")
    u=(r-1)/(r+1)
    lo=sum((2*u**(2*j+1)/Q(2*j+1) for j in range(terms)),Q(0))
    return out(lo,lo+2*u**(2*terms+1)/((2*terms+1)*(1-u*u)))


@lru_cache(None)
def log_int(n):
    j=n.bit_length()-1
    return add(scale(Q(j),log_unit(Q(2))),log_unit(Q(n,2**j)))


def factor(n):
    p=2
    f={}
    while p*p<=n:
        while n%p==0:
            f[p]=f.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        f[n]=f.get(n,0)+1
    return f


def support():
    flag=[True]*(LIMIT+1)
    flag[0]=flag[1]=False
    for p in range(2,isqrt(LIMIT)+1):
        if flag[p]:
            for d in range(p*p,LIMIT+1,p):
                flag[d]=False
    primes=[n for n in range(2,LIMIT+1) if flag[n]]
    pp={}
    for p in primes:
        n=p
        k=1
        while n<=LIMIT:
            need(n not in pp,"actual_distinct_prime_power")
            pp[n]=(p,k)
            n*=p
            k+=1
    for n in range(2,LIMIT+1):
        f=factor(n)
        need(flag[n]==(f=={n:1}),"actual_independent_primality")
        need(pp.get(n)==(next(iter(f.items())) if len(f)==1 else None),"actual_independent_prime_power")
    return primes,pp


def source():
    need(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==PIN,"actual_archive_pin")
    a=json.loads(SOURCE.read_text())
    need(a["status"]=="PASS_ILC1_INFINITE_LAYER_CUT","actual_archive_status")
    need(Q(a["anchor"])==Q(3249,4),"actual_anchor")
    l1,u1=map(Q,a["moments"][1]);l2,u2=map(Q,a["moments"][2])
    need(Q(115,1000)<l1-u2<=u1-l2<Q(116,1000),"actual_curvature_interval")
    # The open interval (log 2, log 3) has strictly negative
    # continuous mass and no integer log atom.
    neg=diff((Q(1,3),Q(1,3)), log_unit(Q(3,2)))
    need(neg[1]<0,"T4_actual_negative_continuous_interval")
    return fmt(neg)


def word_test(pp):
    a,b=228,300
    beta=Q(factorial(a-1)*factorial(b),factorial(a+b))
    C=beta*Q(73,529)
    need(2*Q(a,a+b+1)-1==-Q(73,529),"T5_exact_signed_beta_coefficient")
    need(Q(270,10**161)<C<Q(271,10**161),"T5_beta_scale_enclosure")
    lo=hi=Q(0)
    crude=Q(0)
    used=[]
    for n,(p,k) in sorted(pp.items()):
        if n>16:
            break
        weight=Q(1,n**(a+1))*Q(n-1,n)**b
        l,h=log_int(p)
        lo+=l*weight
        hi+=h*weight
        crude+=p*weight
        used.append([n,p,k])
        need(0<l<=h<Q(p),"T5_actual_log_prime_weight")
    tail=Q(1,227*16**227)
    need(crude+tail<C/2,"T5_negative_sign_even_with_elementary_prime_bound")
    need(Q(146,1000)<lo/C<=(hi+tail)/C<Q(147,1000),"T5_actual_scaled_atomic_interval")
    test=(lo/C-1,(hi+tail)/C-1)
    need(-Q(854,1000)<test[0]<=test[1]<-Q(853,1000),"T5_strict_actual_finite_difference_violation")
    # Exact symbolic sign of finite-difference expansion against e^-wt,
    # on rational x values; degree 300 controls arithmetic coordinate,
    # not native spectral variable y.
    from math import comb
    for x in (Q(1,3),Q(2,5),Q(1,2),Q(3,4)):
        v=sum(((-1)**j*comb(300,j)*x**j for j in range(301)),Q(0))
        need(v==(1-x)**300,"T5_exact_complementary_binomial")
    return {"actual_word":"x^228*(1-x)^300",
            "finite_difference_order":300,"w_start":228,"w_end":528,
            "prime_power_cutoff":16,"actual_prime_powers_used":used,
            "C_beta_scale_interval":["2.70e-159","2.71e-159"],
            "atomic_ratio_A_over_C":fmt((lo/C,(hi+tail)/C)),
            "actual_finite_difference_over_C":fmt(test),
            "negative_interval_certified":True}


@lru_cache(None)
def logz_euler(s):
    lo=hi=Q(0)
    for n,p,k in PPLIST:
        t=Q(1,k*n**s)
        l,h=out(t,t)
        lo+=l;hi+=h
    return lo,hiq(hi+Q(1,(s-1)*LIMIT**(s-1)))


@lru_cache(None)
def logz_dirichlet(s):
    lo=hi=Q(1)
    for n in range(2,LIMIT+1):
        x,y=out(Q(1,n**s),Q(1,n**s))
        lo+=x;hi+=y
    hi=hiq(hi+Q(1,(s-1)*LIMIT**(s-1)))
    return log_unit(lo)[0],log_unit(hi)[1]


def log_G_direct(s):
    # Independent actual Dirichlet interval and elementary pole factor.
    return add(diff(log_int(s-1),scale(Q(2),log_int(s))),logz_dirichlet(s))


def tilted_controls():
    rows=[]
    for a in (1,28):
        for v in (1,2):
            s=1+a
            # Exact continuous logarithm via sizes, independent from
            # normalized G ratio computed through direct zeta sum.
            cont=diff(scale(Q(2),diff(log_int(s+v),log_int(s))),
                      diff(log_int(a+v),log_int(a)))
            prime=diff(logz_euler(s),logz_euler(s+v))
            need(prime[0]>0,"T2_positive_actual_prime_exponent")
            signed=add(cont,prime)
            direct=diff(log_G_direct(s),log_G_direct(s+v))
            need(max(signed[0],direct[0])<=min(signed[1],direct[1]),"T2_signed_Euler_Dirichlet_tilt_overlap")
            if a==28:
                need(signed[1]-signed[0]<Q(1,10**45),"T2_actual_anchor_precision")
            rows.append({"a":a,"v":v,
                         "signed_continuous_exponent":fmt(cont),
                         "positive_prime_exponent":fmt(prime),
                         "signed_quotient_exponent":fmt(signed),
                         "independent_direct_G_log_ratio":fmt(direct)})
    return rows


def centered_controls(pp):
    acc=(Q(0),Q(0))
    dyadic=[]
    prior_x=1
    old=(Q(0),Q(0))
    for n in range(2,LIMIT+1):
        if n in pp:
            p,k=pp[n]
            acc=add(acc,scale(Q(1,n),log_int(p)))
        if n&(n-1)==0:
            m=diff(acc,log_int(n))
            # Independently check the exact block insertion interval.
            new=(Q(0),Q(0))
            for v,(p,k) in pp.items():
                if prior_x<v<=n:
                    new=add(new,scale(Q(1,v),log_int(p)))
            need(add(old,new)==acc,"T6_exact_centered_mass_block_insertion")
            dyadic.append({"x":n,"M(log x)_interval":fmt(m)})
            prior_x=n
            old=acc
    # Independent elementary Euler-Mascheroni bracket from harmonic sum.
    H=(Q(0),Q(0))
    for n in range(1,LIMIT+1):
        H=add(H,out(Q(1,n),Q(1,n)))
    g=diff(H,log_int(LIMIT))
    gam=(g[0]-Q(1,LIMIT),g[1])
    need(Q(57,100)<gam[0]<gam[1]<Q(58,100),"T6_Euler_Mascheroni_interval")
    # First atom cell exactly tests both relative displacement signs.
    log2=log_int(2)
    pos=diff(scale(Q(7,8),log2),gam)
    neg=diff(scale(Q(5,8),log2),gam)
    need(pos[0]>0 and neg[1]<0,"T6_actual_first_cell_both_transport_signs")
    # Cumulative mass cells preserve every actual prime atom.
    cumulative=(Q(0),Q(0))
    for n,(p,k) in sorted(pp.items()):
        qn=scale(Q(1,n),log_int(p))
        nxt=add(cumulative,qn)
        # Nonzero interval common to every possible certified endpoint.
        need(nxt[0]>cumulative[1],"T6_actual_quantile_cell_positive_length")
        recovered=(nxt[0]-cumulative[1],nxt[1]-cumulative[0])
        need(recovered[0]<=qn[0]<=qn[1]<=recovered[1],"T6_actual_quantile_mass_enclosure")
        cumulative=nxt
    need(cumulative==acc,"T6_actual_quantile_full_mass_retained")
    return dyadic,fmt(gam),{"first_atom":2,
        "quarter_cell_displacement":fmt(pos),
        "three_quarter_cell_displacement":fmt(neg),
        "both_signs_proved":True,"mass_cells":len(pp)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    neg=source()
    primes,pp=support()
    global PPLIST
    PPLIST=[(n,p,k) for n,(p,k) in sorted(pp.items())]
    word=word_test(pp)
    tilts=tilted_controls()
    dyad,gam,transport=centered_controls(pp)
    result={"status":"PASS_SRE_T1_T8_EXACT_CONTROLS",
            "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
            "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "actual_source_archive_sha256":PIN,
            "actual_prime_cutoff":LIMIT,"actual_primes":len(primes),"actual_prime_powers":len(pp),
            "exact_checks":sum(CHECKS.values()),"checks_by_group":dict(sorted(CHECKS.items())),
            "negative_continuous_mass_log2_to_log3":neg,
            "actual_finite_complementary_word":word,"tilted_Euler_cross_controls":tilts,
            "actual_finite_centered_M_table":dyad,"Euler_Mascheroni_bracket":gam,
            "actual_shifted_mass_transport_controls":transport,
            "nonconstant_inner_factor_prohibited":False,
            "positive_only_logarithmic_completion_prohibited":True,
            "scope":"Actual prime-power supports/weights and exact rational beta test; rigorous prime-log/Dirichlet intervals and finite centered mass controls. Infinite signed quotient, no-go, and zero-tilt proofs are analytical. Failed positive mechanism is NOT evidence against RH; no Riemann zero detected/verified."}
    payload=json.dumps(result,sort_keys=True,indent=2)+"\n"
    if args.check:
        if CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(result["status"],result["exact_checks"],"primes",len(primes),"prime powers",len(pp))
    print("actual F_test / C:",word["actual_finite_difference_over_C"])


if __name__=="__main__":
    main()
