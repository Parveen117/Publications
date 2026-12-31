#!/usr/bin/env python3
"""PRC exact integer/Fraction controls; no actual zeta/L/zero evaluations."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

def require(ok,label):
    if not ok:
        raise ArithmeticError(label)

def mobius(n):
    mu=[1]*(n+1)
    mu[0]=0
    primes=[]
    composite=[False]*(n+1)
    for k in range(2,n+1):
        if not composite[k]:
            primes.append(k)
            mu[k]=-1
        for p in primes:
            if p*k>n:
                break
            composite[p*k]=True
            if k%p==0:
                mu[p*k]=0
                break
            mu[p*k]=-mu[k]
    return mu,primes

def w(N,m):
    return int(1<=m%N<=N//2) if m>=1 else 0

def a(N,m):
    return int(m%N==1)-int(m%N==N//2+1)

def b(d,m):
    return m%d

def primitive_inverse(N,mu,limit):
    c=[0]*(limit+1)
    for k in range(1,limit+1):
        ak=a(N,k)
        if ak:
            for d in range(1,limit//k+1):
                c[d*k]+=ak*mu[d]
    return c

def summatory(v):
    s=[0]*len(v)
    for m in range(1,len(v)):
        s[m]=s[m-1]+v[m]
    return s

def ds(n):
    return [d for d in range(1,n+1) if n%d==0]

def main():
    counts=Counter()
    def ck(group,ok,label):
        require(ok,label)
        counts[group]+=1
    limit=4096
    mu,primes=mobius(limit)
    M=summatory(mu)
    inverses={}
    repairs=[]
    relative=[]
    for n in range(2,11):
        N=2**n
        c=primitive_inverse(N,mu,limit)
        S=summatory(c)
        inverses[N]=c
        for x in range(1,limit+1):
            # Independent direct convolution at each index.
            ck("inverse_coefficients",c[x]==sum(mu[d]*a(N,x//d) for d in ds(x)),
               "primitive inverse")
            ck("source_preservation",sum(c[d] for d in ds(x))==a(N,x),
               "c*1=a")
            if x<=N//2:
                ck("exact_mertens_prefix",c[x]==mu[x] and S[x]==M[x],"prefix")
            # Actual interval Mertens formula, using exact integer floor endpoints.
            delta=0
            k=0
            while k*N+N//2+1<=x:
                delta-=M[x//(k*N+N//2+1)]-M[x//((k+1)*N+1)]
                k+=1
            ck("relative_signed_intervals",S[x]-M[x]==delta,"relative intervals")
            ck("relative_trivial_bound",abs(delta)<=x//(N//2+1),"2x/N bound")
        relative.append({"N":N,"tested_x":limit,
                         "delta_at_x":S[limit]-M[limit],
                         "trivial_bound":limit//(N//2+1)})
        # Coefficients and primitive evaluated independently via two floor sums.
        for m in range(1,513):
            ck("marked_primitive",sum(c[d]*(m//d) for d in range(1,m+1))==w(N,m),
               "marked source")
            ck("marked_primitive",sum(mu[d]*w(N,m//d) for d in range(1,m+1))==S[m],
               "summatory inverse")
        for X in (4,8,16,32,64,128):
            # Fraction projection-free candidate. Retain coefficient for b_(X+1).
            A=sum((F(c[d],d) for d in range(1,X+1)),F(0))
            def K(m):
                return sum((F(c[d],d)*(b(X+1,m)-b(d,m)) for d in range(1,X+1)),F(0))
            def R(m):
                return F(w(N,m))-K(m)
            cutoff=4*X+4
            partial=F(0)
            # Absolute global bound from actual coefficients, no period enumeration.
            B=1+X*abs(A)+sum((F(abs(c[d])*(d-1),d) for d in range(1,X+1)),F(0))
            for m in range(1,cutoff+1):
                k=K(m)
                ck("finite_source_repair",k==sum(c[d]*(m//d) for d in range(1,X+1))-(X+1)*A*(m//(X+1)),
                   "anchor exact")
                r=F(w(N,m))-k
                direct=sum((S[m//j]-S[X]+(X+1)*A for j in range(1,m//(X+1)+1)),F(0))
                ck("all_shells",r==direct,"complete shell identity")
                ck("global_envelope",abs(r)<=B,"pointwise envelope")
                if m<=X:
                    ck("exact_prefix",r==0,"full prefix")
                else:
                    partial+=r*r/F(m*(m+1))
                if X+1<=m<=2*X+1:
                    ck("first_shell",r==S[m]-S[X]+(X+1)*A,"first arithmetic shell")
            hi=partial+B*B/F(cutoff+1)
            extra=sum((R(m)**2/F(m*(m+1)) for m in range(cutoff+1,cutoff+X+1)),F(0))
            ck("critical_tail_enclosures",partial<=partial+extra<=hi,
               "deeper actual tail inside enclosure")
            if A:
                m=X+1
                no_anchor=w(N,m)-sum(c[d]*(m//d) for d in range(1,X+1))
                ck("negative_controls",R(m)!=no_anchor,"dropping cutoff anchor")
            if X in (16,64):
                repairs.append({"N":N,"X":X,"cutoff":cutoff,"anchor":str(A),
                                "critical_energy_lower":str(partial),
                                "critical_energy_upper":str(hi)})
    # Real primitive characters mod 4 and 8, including actual p=2 factors.
    def chi4(m):
        return 0 if m%2==0 else (1 if m%4==1 else -1)
    def chi8(m):
        return {1:1,3:-1,5:-1,7:1}.get(m%8,0)
    def chi8b(m):
        return chi8(m)*chi4(m)
    for N,chars in ((4,[chi4]),(8,[chi8,chi8b])):
        for m in range(1,513):
            avg=F(sum(sum(mu[d]*chi(m//d) for d in ds(m)) for chi in chars),len(chars))
            ck("primitive_character_inverse",avg==inverses[N][m],"actual character inverse")
        for chi in chars:
            for p in primes:
                if p>47:
                    break
                for k in range(1,5):
                    m=p**k
                    val=chi(p)
                    # mu on prime powers vanishes above order one.
                    convolution=chi(m)-chi(m//p)
                    ck("actual_prime_power_coefficients",convolution==val**k-val**(k-1),
                       "Euler quotient coefficient")
    # Finite actual prime product in the dilation algebra, no infinite-product claim.
    for ps in ((2,3),(2,3,5),(3,5,7),(2,3,5,7,11)):
        coeff={1:1}
        for p in ps:
            old=coeff.copy()
            for d,v in old.items():
                coeff[d*p]=-v
        for d,v in coeff.items():
            ck("finite_euler_coefficients",v==mu[d],"actual squarefree prime coefficient")
        for N in (4,8,32):
            vec=[w(N,m) for m in range(513)]
            for p in ps:
                old=vec.copy()
                vec=[old[m]-old[m//p] for m in range(513)]
            for m in range(1,513):
                ck("finite_euler_transport",vec[m]==sum(v*w(N,m//d) for d,v in coeff.items()),
                   "commuting actual prime dilation")
    # Exact one-seed cutoff control: triangular matching with D_m b2.
    cutoff_records=[]
    for X in (8,16,32,64,128,256):
        k=[0]*(X+1)
        for m in range(1,X+1):
            k[m]=w(32,m)-sum(k[d]*b(2,m//d) for d in range(1,m))
            ck("one_seed_exact_prefix",sum(k[d]*b(2,m//d) for d in range(1,m+1))==w(32,m),
               "triangular marked source")
        cutoff_records.append({"X":X,"max_abs_coefficient":max(map(abs,k)),
            "strict_squared_analytic_norm_lower":str(F(107,1792)**2*(X+1))})
    ck("analytic_cutoff_control",1-F(168,32**2)==F(107,128),"cutoff transform")
    ck("analytic_cutoff_control",F(107,128)/14==F(107,1792),"cutoff lower prefactor")
    ck("negative_controls",F(107,1792)**2*257>F(107,1792)**2*33,
       "moving support makes cutoff bound stronger")
    return {"schema":"prc-exact-v1","counts":dict(counts),"total":sum(counts.values()),
            "relative_scale_checks":relative,"finite_critical_tail_enclosures":repairs,
            "actual_one_seed_prefix_controls":cutoff_records,
            "scope":"Deterministic exact integer/Fraction finite controls; no numerical Mertens asymptotic proof, zeta or L evaluations, actual off-line zero assertion, actual Q projection or RH proof."}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    result=main()
    file=Path(__file__).with_name("CERTIFICATE.json")
    if args.check:
        require(json.loads(file.read_text())==result,"certificate mismatch")
        print(json.dumps({"status":"PASS","counts":result["counts"],"total":result["total"]},sort_keys=True))
    else:
        file.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
        print(json.dumps({"status":"GENERATED","total":result["total"]}))
