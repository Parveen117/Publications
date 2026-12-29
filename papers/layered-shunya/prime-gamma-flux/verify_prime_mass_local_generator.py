#!/usr/bin/env python3
"""Exact finite controls. Infinite prime/source results are in the proof."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import argparse
import hashlib
import json

HERE=Path(__file__).resolve().parent
PROOF=HERE/"PRIME_MASS_LOCAL_GENERATOR.md"
CERT=HERE/"PRIME_MASS_LOCAL_GENERATOR_CERTIFICATE.json"
SOURCE=HERE.parent/"source_intervals.json"
PIN="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
CHECKS=Counter()
LIMIT=257


def need(c,group):
    if not c:
        raise ArithmeticError("failed: "+group)
    CHECKS[group]+=1


def factor(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        out[n]=out.get(n,0)+1
    return out


@lru_cache(None)
def log_unit(r):
    u=(r-1)/(r+1)
    if not 1<=r<=2:
        raise ArithmeticError("log domain")
    lo=sum((2*u**(2*j+1)/Q(2*j+1) for j in range(24)),Q(0))
    return lo, lo+2*u**49/(49*(1-u*u))


@lru_cache(None)
def log_bounds(p):
    j=p.bit_length()-1
    a,b=log_unit(Q(2))
    c,d=log_unit(Q(p,2**j))
    return j*a+c,j*b+d


def interval(c):
    lo=hi=Q(0)
    for p,v in c.items():
        a,b=log_bounds(p)
        lo+=min(v*a,v*b)
        hi+=max(v*a,v*b)
    return lo,hi


def add(a,b):
    return {p:a.get(p,0)+b.get(p,0) for p in a.keys()|b.keys()}


def cross(a,b):
    # Formal product of log-prime linear forms, with canonical monomials.
    c={}
    for p,x in a.items():
        for r,y in b.items():
            monomial=tuple(sorted((p,r)))
            c[monomial]=c.get(monomial,Q(0))+x*y
    return {k:v for k,v in c.items() if v}


def controls():
    need(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==PIN,"actual_archive_pin")
    a=json.loads(SOURCE.read_text())
    need(a["status"]=="PASS_ILC1_INFINITE_LAYER_CUT","actual_archive_status")
    need(Q(a["anchor"])==Q(3249,4),"actual_anchor")
    d=Q(1,10**23)
    need(96/(1-d)<=97,"T2_pointwise_window_constant")
    need(99/(1-97*d)<=100,"T2_local_new_mass_constant")
    need(100/(1-100*d)<=101,"T2_log_increment_constant")
    need(Q(101)*Q(3,100)==Q(303,100),"T3_native_curvature_constant")
    # Independent prime-power enumeration and exact log-weight symbols.
    primes=[n for n in range(2,LIMIT+1) if factor(n)=={n:1}]
    powers={}
    for p in primes:
        n=p
        while n<=LIMIT:
            need(n not in powers,"actual_distinct_prime_powers")
            powers[n]=p
            n*=p
    for n in range(2,LIMIT+1):
        f=factor(n)
        need(powers.get(n)==(next(iter(f)) if len(f)==1 else None),"actual_von_Mangoldt_support")

    def weights(lo,hi,z):
        c={}
        for n,p in powers.items():
            if lo<n<=hi:
                c[p]=c.get(p,Q(0))+Q(n)**z
        return c

    for X,Y in zip(primes,primes[1:]):
        old=weights(1,X,0)
        new=weights(X,Y,0)
        full=weights(1,Y,0)
        need(add(old,new)==full,"T2_formal_prime_mass_insert")
        oldlo,oldhi=interval(old)
        newlo,newhi=interval(new)
        fulllo,fullhi=interval(full)
        need(0<newlo<=newhi and 0<oldlo<=oldhi,"actual_positive_log_prime_mass")
        need((oldlo+newlo,oldhi+newhi)==(fulllo,fullhi),"actual_log_weight_interval_addition")
        need(Y in powers and powers[Y]==Y,"actual_next_prime_insert")
        for z in (-2,-1,0,1,2):
            # Surrogate exponent, actual prime weights kept symbolic.
            ax,nx,ay=weights(1,X,z),weights(X,Y,z),weights(1,Y,z)
            need(add(ax,nx)==ay,"T2_formal_weighted_numerator_insert")
            # Cleared-denominator proof of (3). Products of formal log
            # symbols certify the identity for ANY positive log values.
            left=cross(ay,old)
            right=add(cross(ax,old),cross(nx,old))
            need(left==right,"T2_formal_cross_multiplied_insert_identity")
            # Actual rigorous log-prime interval proof of strict monotonicity.
            al,ah=interval(ax)
            nl,nh=interval(nx)
            if z>0:
                need(nl*oldlo>ah*newhi,"T4_actual_weights_synthetic_positive_strain")
            elif z<0:
                need(nh*oldhi<al*newlo,"T4_actual_weights_synthetic_negative_strain")
            else:
                need(ax==old and nx==new,"T4_exact_zero_strain")
    # Rational substitution tests (not actual log values): log/exp
    # generator proof is analytic. Exact multiplicative telescoping
    # checks sign-coherent metric variation for the actual supports.
    rational={p:sum(log_bounds(p),Q(0))/2 for p in primes}
    def evalq(c):
        return sum((rational[p]*v for p,v in c.items()),Q(0))
    for z in (-1,0,1):
        first=evalq(weights(1,2,z))/evalq(weights(1,2,0))
        prev=first
        prod=Q(1)
        for X,Y in zip(primes,primes[1:]):
            full=evalq(weights(1,Y,0))
            old=evalq(weights(1,X,0))
            nw=evalq(weights(X,Y,0))
            new_average=evalq(weights(X,Y,z))/nw
            current=evalq(weights(1,Y,z))/full
            b=current/prev
            eta=nw/full
            need(0<eta<1 and old+nw==full,"T2_exact_surrogate_mass")
            need(b==1+eta*(new_average/prev-1),"T2_exact_surrogate_metric_insert")
            need((b>1 if z>0 else b<1 if z<0 else b==1),"T4_no_sign_cancellation")
            even=(b+1/b)/2-1
            need(even==(b-1)**2/(2*b)>=0,"T3_quadratic_identity")
            prod*=b
            need(prod==current/first,"T4_full_metric_product")
            prev=current
    # Independent exact toy increments: summable quadratic errors
    # and diverging directed product are distinct.
    quad=Q(0)
    prod=Q(1)
    for n in range(1,257):
        b=Q(n+2,n+1)
        quad+=(b+1/b)/2-1
        prod*=b
        need(quad==Q(1,4)-Q(1,2*(n+2)),"T5_toy_quadratic_telescoping")
        need(prod==Q(n+2,2),"T5_toy_directed_growth")
    return len(primes),len(powers)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    primes,powers=controls()
    out={"status":"PASS_PML_T1_T5_EXACT_CONTROLS",
         "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
         "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         "source_archive_sha256":PIN,
         "prime_cutoff":LIMIT,"actual_primes":primes,"actual_prime_powers":powers,
         "exact_checks":sum(CHECKS.values()),"checks_by_group":dict(sorted(CHECKS.items())),
         "scope":"Actual prime-power supports and log-prime symbols/enclosures. Integer exponents and rational substitutions are synthetic, not actual zero data. Infinite PNT estimates, generator limit, quadratic norm convergence and operator variation identity are in the written proof. No RH proof."}
    payload=json.dumps(out,indent=2,sort_keys=True)+"\n"
    if args.check:
        if CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(out["status"],out["exact_checks"],"primes",primes,"prime powers",powers)


if __name__=="__main__":
    main()
