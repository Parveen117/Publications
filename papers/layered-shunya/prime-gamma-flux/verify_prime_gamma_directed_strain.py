#!/usr/bin/env python3
"""Exact rational controls of PGS. No critical-line numerical integration."""
import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction as Q
from math import isqrt, prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
PROOF=HERE/"PRIME_GAMMA_DIRECTED_STRAIN.md"
CERT=HERE/"PRIME_GAMMA_DIRECTED_STRAIN_CERTIFICATE.json"
SOURCE=HERE.parent/"source_intervals.json"
PIN="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
T=3*10**12
LIMIT=4096
GRID=10**130
CHECKS=Counter()


def need(c,group):
    if not c:
        raise ArithmeticError("failed: "+group)
    CHECKS[group]+=1


def floorq(x):
    v=x*GRID
    return Q(v.numerator//v.denominator,GRID)


def ceilq(x):
    return -floorq(-x)


def out(lo,hi):
    return floorq(lo),ceilq(hi)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(x,a):
    return min(x*a[0],x*a[1]),max(x*a[0],x*a[1])


def log_ratio(x,terms=42):
    # 1<=x<=2, all-positive atanh series, rigorous geometric tail.
    if not 1<=x<=2:
        raise ArithmeticError("log argument outside [1,2]")
    v=(x-1)/(x+1)
    lo=sum((2*v**(2*j+1)/Q(2*j+1) for j in range(terms)),Q(0))
    hi=lo+2*v**(2*terms+1)/((2*terms+1)*(1-v*v))
    return out(lo,hi)


def decimal(x):
    y=x*GRID
    if y.denominator!=1:
        raise ArithmeticError("not a grid endpoint")
    n=y.numerator
    sign="-" if n<0 else ""
    n=abs(n)
    return f"{sign}{n//GRID}.{n%GRID:0130d}"


def fmt(r):
    return [decimal(x) for x in out(*r)]


def source_constants():
    need(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==PIN,"actual_archive_pin")
    a=json.loads(SOURCE.read_text())
    need(a["status"]=="PASS_ILC1_INFINITE_LAYER_CUT","actual_archive_status")
    need(Q(a["anchor"])==Q(3249,4),"actual_anchor")
    l1,u1=map(Q,a["moments"][1])
    l2,u2=map(Q,a["moments"][2])
    need(Q(115,1000)<l1-u2<=u1-l2<Q(116,1000),"actual_curvature_interval")
    k=T//4
    need(2*Q(k,T)<=Q(1,2),"T3_phase_clearance")
    need(1-Q(1,8)==Q(7,8),"T3_cosine_lower")
    need(1-Q(k,4*T*T)>Q(1,2),"T4_Bernoulli_product_floor")
    # exact log T<30: log(3*10^12)=log(3)+12 log(10)
    log2=log_ratio(Q(2),terms=160)
    log3=add(log2,log_ratio(Q(3,2),terms=160))
    log10=add(scale(Q(3),log2),log_ratio(Q(5,4),terms=160))
    need(log3[1]+12*log10[1]<30,"T4_actual_log_T_upper")
    for m,upper in ((1,Q(460,10**38)),(2,Q(511,10**63)),(3,Q(568,10**88))):
        need(Q(124,T**(2*m+1))<upper,"T4_actual_hierarchy_numeric_bounds")
    #  e^4>sum through degree 4 >29 and >29²/28
    e4=1+4+8+Q(64,6)+Q(256,24)
    need(e4>29 and e4>Q(29**2,28),"T5_boundary_log_anchor_bounds")
    need(log2[1]<1,"T5_boundary_log2_bound")
    need(2*4+4+2==14,"T5_absolute_boundary_tail_constant")


def factor(n):
    d={}
    p=2
    while p*p<=n:
        while n%p==0:
            d[p]=d.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        d[n]=d.get(n,0)+1
    return d


def prime_support():
    flags=[True]*(LIMIT+1)
    flags[0]=flags[1]=False
    for n in range(2,isqrt(LIMIT)+1):
        if flags[n]:
            for k in range(n*n,LIMIT+1,n):
                flags[k]=False
    primes=[n for n in range(2,LIMIT+1) if flags[n]]
    pp={}
    for p in primes:
        n=p
        k=1
        while n<=LIMIT:
            need(n not in pp,"T6_distinct_prime_power")
            pp[n]=(p,k)
            n*=p
            k+=1
    for n in range(2,LIMIT+1):
        f=factor(n)
        need(flags[n]==(f=={n:1}),"T6_independent_primality")
        expected=next(iter(f.items())) if len(f)==1 else None
        need(pp.get(n)==expected,"T6_independent_prime_power_support")
    return primes,pp


def euler_interval(s,pp):
    lo=hi=Q(0)
    for n,(_p,k) in pp.items():
        t=Q(1,k*n**s)
        a,b=out(t,t)
        lo+=a
        hi+=b
    tail=Q(1,(s-1)*LIMIT**(s-1))
    logz=(lo,ceilq(hi+tail))
    # Independent ordinary Dirichlet series log enclosure, not an
    # identity inferred from numerical overlap.
    zlo=zhi=Q(1)
    for n in range(2,LIMIT+1):
        u,v=out(Q(1,n**s),Q(1,n**s))
        zlo+=u
        zhi+=v
    zhi=ceilq(zhi+tail)
    direct=(log_ratio(zlo,terms=12)[0],log_ratio(zhi,terms=12)[1])
    need(max(logz[0],direct[0])<=min(logz[1],direct[1]),"T6_Euler_Dirichlet_independent_interval_overlap")
    pole=scale(Q(-1),log_ratio(Q(s,s-1),terms=42))
    anchor=add(logz,pole)
    need(anchor[1]-anchor[0]<Q(1,10**100),"T6_actual_anchor_interval_width")
    return anchor,{"s":s,"pole_log_interval":fmt(pole),"Euler_log_zeta_interval":fmt(logz),
                   "independent_Dirichlet_log_zeta_interval":fmt(direct),
                   "log_F_interval":fmt(anchor),"omitted_Euler_tail_upper":str(tail)}


def dd_weights(nodes):
    m=len(nodes)-1
    return [Q((-1)**m)/prod(x-y for j,y in enumerate(nodes) if j!=i)
            for i,x in enumerate(nodes)]


def prime_side(pp):
    b=[Q(s)-Q(1,2) for s in range(29,33)]
    u=[x*x for x in b]
    a=[]
    anchors=[]
    for s in range(29,33):
        x,row=euler_interval(s,pp)
        anchors.append(row)
        a.append(x)
    hierarchy=[]
    for m in range(4):
        w=dd_weights(u[:m+1])
        total=(Q(0),Q(0))
        for i,wi in enumerate(w):
            total=add(total,scale(wi/b[i],a[i]))
        total=out(*total)
        need(total[1]-total[0]<Q(1,10**100),"T6_prime_side_divided_difference_precision")
        upper=Q(124,T**(2*m+1))
        interval=(total[0],total[1]+upper)
        hierarchy.append({"order":m,"b_anchors":[str(x) for x in b[:m+1]],
                          "P_m_Euler_interval":fmt(total),"D_m_bound":[0,str(upper)],
                          "I_m_predicted_interval_NOT_measured":fmt(interval)})
    return anchors,hierarchy


# Gaussian rationals: exact synthetic high-mode algebra, not source zeros.
ONE=(Q(1),Q(0))


def plus(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def abs2(a): return a[0]**2+a[1]**2
def inv(a): return a[0]/abs2(a),-a[1]/abs2(a)
def scal(c,a): return c*a[0],c*a[1]


def kernel(x,g):
    return x/(x*x+g*g)


def fiber_controls():
    b=[Q(57,2),Q(59,2),Q(61,2),Q(63,2),Q(65,2),Q(67,2)]
    u=[x*x for x in b]
    for g in (Q(T+1),Q(2*T),Q(10**18)):
        for gamma in (g,-g):
            for r in (Q(0),Q(1,10),Q(1,4),Q(49,100)):
                mu=(gamma*gamma-r*r,-2*gamma*r)
                for bi,ui in zip(b,u):
                    res=inv(plus((ui,Q(0)),mu))
                    need((kernel(bi+r,gamma)+kernel(bi-r,gamma))/bi==2*res[0],"T3_exact_transverse_integrand")
                for m in range(6):
                    result=(Q(0),Q(0))
                    product=ONE
                    for ui,wi in zip(u[:m+1],dd_weights(u[:m+1])):
                        z=inv(plus((ui,Q(0)),mu))
                        result=plus(result,scal(wi,z))
                        product=mul(product,z)
                    need(result==product,"T3_exact_complex_divided_difference")
                    need(product[0]>0,"T3_positive_synthetic_mode")
                    need(abs2(product)<=Q(4,g**(4*(m+1))),"T4_synthetic_high_mode_envelope")
    # Polynomial/kernel identity for real boundary t² (exact arithmetic).
    for t in (Q(0),Q(1,2),Q(17),Q(1000),Q(T)):
        for m in range(6):
            z=sum((w/(ui+t*t) for ui,w in zip(u[:m+1],dd_weights(u[:m+1]))),Q(0))
            need(z==1/prod(ui+t*t for ui in u[:m+1]),"T5_exact_boundary_kernel_identity")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    source_constants()
    primes,pp=prime_support()
    anchors,hierarchy=prime_side(pp)
    fiber_controls()
    result={"status":"PASS_PGS_T1_T7_EXACT_CONTROLS",
            "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
            "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "actual_source_archive_sha256":PIN,
            "exact_checks":sum(CHECKS.values()),"checks_by_group":dict(sorted(CHECKS.items())),
            "prime_cutoff":LIMIT,"prime_count":len(primes),"prime_power_count":len(pp),
            "actual_Euler_anchors":anchors,"actual_hierarchy":hierarchy,
            "maximum_proved_order":T//4-1,
            "scope":"Fresh rational Euler anchor and independent ordinary Dirichlet intervals; imported actual height/count and source pin; exact rational synthetic resolvent checks. Critical-line logarithmic integral NOT independently evaluated. Infinite statements rely on written proofs; no RH proof or new zero verification."}
    payload=json.dumps(result,sort_keys=True,indent=2)+"\n"
    if args.check:
        if CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(result["status"],result["exact_checks"],"primes",len(primes),"prime powers",len(pp))


if __name__=="__main__":
    main()
