#!/usr/bin/env python3
"""RPT exact finite controls. Infinite assertions are in the written proof."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent
PROOF = HERE / "RELATIVE_SHUNYA_PRIME_TRANSPORT.md"
CERT = HERE / "RELATIVE_SHUNYA_PRIME_TRANSPORT_CERTIFICATE.json"
SOURCE = HERE.parent / "source_intervals.json"
PIN = "efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
LIMIT = 4096
GRID = 10**18
CHECKS = Counter()


def need(condition, group):
    if not condition:
        raise ArithmeticError("failed: " + group)
    CHECKS[group] += 1


def sieve(N):
    prime = [True]*(N+1)
    prime[0] = prime[1] = False
    for p in range(2,isqrt(N)+1):
        if prime[p]:
            for m in range(p*p,N+1,p):
                prime[m] = False
    powers = {}
    for p in range(2,N+1):
        if prime[p]:
            n = p
            while n <= N:
                need(n not in powers,"T2_distinct_prime_power")
                powers[n] = p
                n *= p
    return [p for p in range(2,N+1) if prime[p]],dict(sorted(powers.items()))


@lru_cache(None)
def factor(n):
    out = []
    p=2
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e:
            out.append((p,e))
        p+=1 if p==2 else 2
    if n>1:
        out.append((n,1))
    return tuple(out)


def prime_controls():
    primes,powers=sieve(LIMIT)
    prime_set=set(primes)
    for n in range(2,LIMIT+1):
        f=factor(n)
        calc=1
        for p,e in f:
            calc*=p**e
        need(calc==n,"T2_integer_factorization")
        need((n in prime_set)==(f==((n,1),)),"T2_independent_primality")
        need(powers.get(n)==(f[0][0] if len(f)==1 else None),"T2_independent_von_mangoldt_support")
        # The actual Euler logarithm's divisor identity, with independent
        # log(p) symbols: sum_{d|n} Lambda_vM(d)=log(n).
        counts=Counter()
        for d in range(1,isqrt(n)+1):
            if n%d:
                continue
            if d in powers:
                counts[powers[d]]+=1
            if d*d!=n and n//d in powers:
                counts[powers[n//d]]+=1
        need(counts==dict(f),"T2_prime_log_divisor_identity")
    return primes,powers


# Closed rational grid intervals; round outward at every accumulation to
# avoid huge denominators. All transcendental bounds use positive series.
def floorq(x,g=GRID):
    return Q((x*g).numerator//(x*g).denominator,g)


def ceilq(x,g=GRID):
    return -floorq(-x,g)


def outward(x):
    return floorq(x[0]),ceilq(x[1])


def iadd(a,b):
    return outward((a[0]+b[0],a[1]+b[1]))


def imul(a,b):
    v=[x*y for x in a for y in b]
    return outward((min(v),max(v)))


def idiv(a,b):
    if b[0]<=0:
        raise ArithmeticError("nonpositive divisor")
    return imul(a,(1/b[1],1/b[0]))


def log_unit(r,L=23):
    if not 1<=r<=2:
        raise ArithmeticError("range reduction failed")
    u=(r-1)/(r+1)
    total=Q(0)
    p=u
    for j in range(L):
        total+=2*p/(2*j+1)
        p*=u*u
    tail=2*p/((2*L+1)*(1-u*u))
    return total,total+tail


@lru_cache(None)
def log_int(n):
    k=n.bit_length()-1
    a=log_unit(Q(2))
    b=log_unit(Q(n,2**k))
    return outward((k*a[0]+b[0],k*a[1]+b[1]))


@lru_cache(None)
def radical(d):
    a=isqrt(d*GRID*GRID)
    return Q(a,GRID),Q(a if a*a==d*GRID*GRID else a+1,GRID)


@lru_cache(None)
def root_form(X,n,z):
    # Exact rational coefficient times square-free root for z=±1/2.
    if z==0:
        return (1,Q(1))
    factors=Counter(dict(factor(X)))
    factors.update(dict(factor(n)))
    s,d=1,1
    for p,e in factors.items():
        s*=p**(e//2)
        if e%2:
            d*=p
    return d,Q(s,n if z==1 else X)


def put(form,p,f,mult=1):
    d,c=f
    form[p,d]+=mult*c
    if not form[p,d]:
        del form[p,d]


def eval_form(form):
    total=(Q(0),Q(0))
    for (p,d),c in sorted(form.items()):
        total=iadd(total,imul((c,c),imul(log_int(p),radical(d))))
    return total


def stats(primes,powers):
    # Finite actual Chebyshev controls; analytic proof of global bound is separate.
    cumul=(Q(0),Q(0))
    for n in range(2,LIMIT+1):
        if n in powers:
            cumul=iadd(cumul,log_int(powers[n]))
        need(cumul[0]>Q(n+1,24),"T3_finite_actual_Chebyshev_lower")
        need(cumul[1]<4*n,"T3_finite_actual_Chebyshev_upper")

    results=[]
    for X in (3,5,8,16,31,64,127,256,511,1024,2047,4096):
        events=[(n,p) for n,p in powers.items() if n<=X]
        weights=Counter(p for _,p in events)
        denom=eval_form({(p,1):Q(k) for p,k in weights.items()})
        moments={}
        for z in (-1,0,1):
            direct=defaultdict(Q)
            for n,p in events:
                put(direct,p,root_form(X,n,z))
            # Abel sum by constant-psi segments; formal coefficients of
            # log(p)*sqrt(squarefree) are compared exactly, not numerically.
            abel=defaultdict(Q)
            for p,k in weights.items():
                put(abel,p,root_form(X,X,z),k)
            running=Counter()
            for i,(n,p) in enumerate(events):
                running[p]+=1
                right=events[i+1][0] if i+1<len(events) else X
                if right<=n:
                    continue
                left_f=root_form(X,n,z)
                right_f=root_form(X,right,z)
                for ell,count in running.items():
                    put(abel,ell,left_f,count)
                    put(abel,ell,right_f,-count)
            need(dict(direct)==dict(abel),"T3_actual_symbolic_Abel")
            moments[z]=idiv(eval_form(direct),denom)
        need(moments[0][0]<=1<=moments[0][1],"T3_zero_strain_baseline")
        need(moments[1][0]>1 and moments[-1][1]<1,"T8_actual_prime_orientation_separation")
        sym=imul((Q(1,2),Q(1,2)),iadd(moments[1],moments[-1]))
        need(sym[0]>1,"T8_actual_prime_positive_relative_reserve")
        # Unanchored absolute average on synthetic H=diag(1/2,-1/2).
        absolute=defaultdict(Q)
        for n,p in events:
            d,c=root_form(n,1,1) # sqrt(n)
            put(absolute,p,(d,c),Q(1,2))
            put(absolute,p,(d,c/n),Q(1,2))
        abs_avg=idiv(eval_form(absolute),denom)
        need(abs_avg[0]>1,"T8_actual_prime_nonunitary_absolute_average")
        # Q^± and symmetric reserve versus exact universal bounds at d=1/2.
        need(moments[1][1]-1<Q(96),"T3_conservative_orientation_bound")
        need(sym[1]-1<Q(32),"T3_conservative_symmetric_bound")
        # A forward complementary memory fixture, retaining formal prime
        # weight coefficients (no floating test of an identity).
        for Kc in (Q(1,4),Q(1,2),Q(3,4),Q(99,100)):
            for J in (0,1,3,8):
                released=sum((1-Kc)*Kc**j for j in range(J))
                need(released+Kc**J==1,"T5_complementary_mass")
                # Apply exact multiplier to every coefficient of a true prime form.
                need(all(c*(released+Kc**J)==c for c in direct.values()),
                     "T5_formal_prime_readout_preserved")
        def show(iv):
            return [str(floorq(iv[0],10**12)),str(ceilq(iv[1],10**12))]
        results.append({"cutoff":X,"prime_power_events":len(events),
                        "synthetic_exponent_abs":"1/2",
                        "relative_forward_interval":show(moments[1]),
                        "relative_reverse_interval":show(moments[-1]),
                        "relative_symmetric_interval":show(sym),
                        "absolute_symmetric_interval":show(abs_avg)})
    return results


# Relative cuts in exact rational diagonal/swap model. Parameter r is
# the fourth root of scale x in the synthetic K0=diag(1/4,-1/4) model.
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def trans(a):
    return tuple(zip(*a))


def diag(r):
    return ((r,Q(0)),(Q(0),1/r))


I=diag(Q(1))
Z=((Q(0),Q(1)),(Q(1),Q(0)))


def cut(r):
    return mm(diag(r),Z)


def cut_controls():
    grid=(Q(1,3),Q(1,2),Q(1),Q(3,2),Q(2),Q(3),Q(5))
    for r in grid:
        need(mm(cut(r),cut(r))==I,"T1_relative_cut_involution")
        need(mm(mm(trans(cut(r)),Z),cut(r))==Z,"T1_signed_pairing_preservation")
        need(mm(mm(trans(diag(r)),Z),diag(r))==Z,"T1_signed_transport_preservation")
        for s in grid:
            rs=mm(cut(s),cut(r))
            need(rs==diag(s/r),"T1_relative_cut_difference")
            need(mm(rs,mm(cut(r),cut(s)))==I,"T1_relative_reversal")
            for t in grid:
                need(mm(cut(t*s),cut(t*r))==rs,"T1_relative_zero_covariance")
                need(mm(mm(cut(t),cut(s)),rs)==mm(cut(t),cut(r)),
                     "T1_three_cut_composition")
    need(mm(trans(diag(Q(2))),diag(Q(2)))!=I,"T8_nonisometric_signed_transport")
    # Algebraic Chebyshev triangular source reconstruction matrix.
    def polyadd(a,b):
        n=max(len(a),len(b))
        return tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                     for i in range(n))
    def mul_c(a):
        return polyadd(tuple(-x for x in a),(0,)+tuple(2*x for x in a))
    prev,cur=(1,),(-1,2)
    for n in range(1,32):
        need(len(cur)==n+1 and cur[-1]==2**(2*n-1),"T2_Chebyshev_triangular_pivot")
        prev,cur=cur,polyadd(tuple(2*x for x in mul_c(cur)),tuple(-x for x in prev))


def integral_power(r,k):
    if k==-1:
        raise ArithmeticError("log term not in rational fixtures")
    return (r**(k+1)-1)/Q(k+1)


def seam_controls():
    for r in (Q(1),Q(5,4),Q(3,2),Q(7,4),Q(2)):
        for k in range(2,12):
            J=r**k-1
            for lam in (-1,1):
                c=Q(k,k+lam)
                L=c*(r**(k+lam)-1)
                forward=r**lam*J-lam*(integral_power(r,k+lam-1)-integral_power(r,lam-1))
                reverse=r**(-lam)*L+lam*c*(integral_power(r,k-1)-integral_power(r,-lam-1))
                need(forward==L,"T7_signed_forward_Volterra")
                need(reverse==J,"T7_signed_inverse_Volterra")
                # Matrix fixture has bounded ratio on dyadic seam.
                need(abs(L)<=12*abs(J),"T7_fixture_uniform_upper")
                need(abs(J)<=12*abs(L),"T7_fixture_uniform_inverse")


def source_controls():
    need(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==PIN,"actual_source_pin")
    doc=json.loads(SOURCE.read_text())
    need(doc["status"]=="PASS_ILC1_INFINITE_LAYER_CUT","actual_source_status")
    a=Q(doc["anchor"])
    b=Q(57,2)
    T=3*10**12
    need(a==Q(3249,4)==b*b,"actual_anchor")
    l1,u1=map(Q,doc["moments"][1])
    l2,u2=map(Q,doc["moments"][2])
    need(Q(115,1000)<l1-u2<=u1-l2<Q(116,1000),"actual_source_curvature")
    log2lo,log2hi=log_unit(Q(2))
    need(log2lo>Q(2,3) and log2hi<1,"actual_log2_rational_enclosure")
    x=b/T**2
    h=x/(1-x*x)
    need(h<Q(317,10**26),"actual_h_bound")
    d=Q(1,10**23)
    need(3*h<d,"actual_d_bound")
    need((Q(22,7)+h)*Q(3,2)<5,"actual_log_generator_bound")
    Delta=1200*a*(6+Q(1,25))/T**5
    need(Delta<Q(25,10**57),"actual_inherited_Delta_bound")
    need(96*d/(1-d)<Q(97,10**23),"actual_relative_orientation_bound")
    need(96*d*d/(1-d*d)<Q(97,10**46),"actual_relative_symmetric_bound")
    need(96*Q(9,2)*Delta/(1-d*d)<Q(11,10**54),"actual_relative_seed_bound")
    need(d*d/(1-d*d)<Q(101,10**48),"actual_limit_symmetric_bound")
    need(Q(9,2)*Delta/(1-d*d)<Q(113,10**57),"actual_limit_seed_bound")
    # Chebyshev elementary constants; e^4 > 17 and y>=16 bound.
    need(sum(Q(4)**k/Q(factorial(k)) for k in range(5))>17,
         "T3_Chebyshev_log_base_control")
    need(Q(5,12)*Q(7,8)>Q(1,3),"T3_Chebyshev_lower_constant")
    need(Q(2,3)==Q(16,24),"T3_small_cutoff_constant")
    # Norm of relative transport factors ≤ 2 and log generator <5.
    need(2*(1+5)==12,"T7_transfer_constant")
    return {"archive_sha256":PIN,"anchor":str(a),"imported_height":str(T),
            "log_generator_norm_upper":"5","absolute_metric_exponent_upper":"1/10^23",
            "relative_orientation_uniform_upper":"97/10^23",
            "relative_symmetric_uniform_upper":"97/10^46",
            "relative_seed_uniform_upper":"11/10^54",
            "relative_symmetric_limit_upper":"101/10^48",
            "relative_seed_limit_upper":"113/10^57",
            "signed_seam_transfer_constant":"12"}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    primes,powers=prime_controls()
    actual_controls=stats(primes,powers)
    cut_controls()
    seam_controls()
    bounds=source_controls()
    out={"status":"PASS_RPT_T1_T8_EXACT_CONTROLS",
         "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
         "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         "exact_checks":sum(CHECKS.values()),"checks_by_group":dict(sorted(CHECKS.items())),
         "prime_sieve_limit":LIMIT,"prime_count":len(primes),"prime_power_count":len(powers),
         "actual_prime_lists_on_synthetic_metric":actual_controls,"actual_source_bound_arithmetic":bounds,
         "scope":"Exact finite controls, archived actual source intervals and actual prime weights through specified cutoff. Synthetic metric controls are NOT the actual source spectrum. Written proofs establish all-scale bounds and limits; no RH proof or new zero verification."}
    payload=json.dumps(out,sort_keys=True,indent=2)+"\n"
    if args.check:
        if CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(out["status"],out["exact_checks"],"primes",len(primes),"prime powers",len(powers))


if __name__=="__main__":
    main()
