#!/usr/bin/env python3
"""Exact arithmetic controls for PSM. No infinite-depth zero tested."""
from fractions import Fraction as Q
from math import gcd, lcm, prod
import argparse, json

count=0
def need(ok,msg):
    global count
    count+=1
    if not ok: raise RuntimeError(msg)

def sieve(n):
    mu=[0]*(n+1); mu[1]=1; lp=[0]*(n+1); primes=[]
    for a in range(2,n+1):
        if not lp[a]:
            lp[a]=a; primes.append(a); mu[a]=-1
        for p in primes:
            if p>lp[a] or p*a>n: break
            lp[p*a]=p
            mu[p*a]=0 if p==lp[a] else -mu[a]
    return primes,mu

def dec(q,places=9,up=False):
    g=10**places
    k=(-(-q.numerator*g//q.denominator)) if up else q.numerator*g//q.denominator
    return f"{k//g}.{k%g:0{places}d}"

def period(nums):
    P=prod(nums); phi=prod(p-1 for p in nums)
    vals=[0]*P
    a=0
    for m in range(1,P+1):
        a+=int(gcd(m,P)==1)
        vals[m%P]=P*a-phi*m
    need(a==phi and vals[0]==0,"exact period")
    return P,phi,vals

def crt_checks():
    pp=[2,3,5,7,11,13]
    periods={k:period(pp[:k]) for k in range(1,len(pp)+1)}
    records=[]
    for k,(P,phi,v) in periods.items():
        r=Q(phi,P); mean=Q(sum(v),P*P)
        var=Q(sum(x*x for x in v),P**3)-mean*mean
        need(mean==r/2,"complete period mean")
        need(var==r*(2**k-r)/12,"complete period variance")
        # Inspect actual new primes and old/new composites on common periods.
        for q in (2,3,5,7,11,13,17,6,15,22):
            if P*q>600000: continue
            L=lcm(P,q); g=gcd(P,q)
            sign=(-1)**sum(g%p==0 for p in pp[:k])
            cross=Q(sum(v[m%P]*(m%q) for m in range(L)),P*L)-mean*Q(q-1,2)
            need(cross==r*(1-sign*g)/12,"actual prime/composite covariance")
        for j in range(k,len(pp)+1):
            R,psi,w=periods[j]; rr=Q(psi,R)
            buckets=[0]*P
            for m,a in enumerate(w): buckets[m%P]+=a
            need(all(Q(a,R*(R//P))==rr/r*Q(v[i],P) for i,a in enumerate(buckets)),
                 "all residue-class conditional memory")
            cov=Q(sum(v[m%P]*a for m,a in enumerate(w)),P*R*R)-r*rr/4
            varz=rr*(2**j-rr)/12
            need(cov==rr*(2**k-r)/12,"cross-stage covariance")
            corr2=cov*cov/(var*varz)
            need(corr2==rr*(2**k-r)/(r*(2**j-rr)) and corr2<=Q(1,2**(j-k)),
                 "exponential normalized scale bound")
            records.append({"old_prime_count":k,"new_prime_count":j,"corr_squared":str(corr2)})
    return records

def shell_checks():
    ys=[16,32,64,128,256,512,1024,2048,4096]
    primes,mu=sieve(9*ys[-1])
    # Independent divisor-incidence source check on substantial prefix.
    independent=[0]*1025; independent[1]=1
    for d in range(1,1025):
        for m in range(2*d,1025,d): independent[m]-=independent[d]
    need(mu[1:1025]==independent[1:],"independent topology recurrence")
    pi=[0]*(9*ys[-1]+1)
    is_p=set(primes)
    for m in range(1,len(pi)): pi[m]=pi[m-1]+int(m in is_p)
    rows=[]
    for y in ys:
        small=[p for p in primes if p<=y]; P=prod(small); phi=prod(p-1 for p in small)
        density=Q(phi,P)
        rough=0
        maxm=9*y
        for n in range(1,maxm+1):
            rough+=int(gcd(n,P)==1)
            need(rough==1+max(0,pi[n]-pi[y]),"rough equals actual primes on first shell")
        L,U=8*y,9*y
        low=max(Q(0),pi[L]-pi[y]-U*density)**2*(Q(1,L)-Q(1,U+1))
        row={"cut":y,"prime_count":len(small),"density_interval":[dec(density),dec(density,up=True)],
             "positive_repair_squared_norm_lower":dec(low),
             "shells":[]}
        for Lfactor in (2,4,8):
            M=Lfactor*y
            qc={}
            # Source construction from actual new prime and Möbius word.
            for p in primes:
                if p<=y: continue
                if p>M: break
                for k in range(1,M//p+1):
                    q=p*k
                    need(q not in qc,"unique prime > cutoff")
                    if mu[k]: qc[q]=mu[k]
            # Independent incidence inversion of prime event indicator.
            increments=[0]*(M+1)
            for q,c in qc.items():
                for m in range(q,M+1,q): increments[m]+=c
            reconstructed=0
            for m in range(1,M+1):
                need(increments[m]==int(m>y and m in is_p),"exact prime event inversion")
                reconstructed+=increments[m]
                need(reconstructed==max(0,pi[m]-pi[y]),"every arithmetic prefix cell")
            S=sum((Q(c,q) for q,c in qc.items()),Q(0))
            neg=sum((Q(-c,q) for q,c in qc.items() if c<0),Q(0))
            anchor=density-S
            nmin=neg+max(Q(0),-anchor)
            need(S+anchor==density,"total correction mass")
            need(nmin==sum((max(Q(0),-Q(c,q)) for q,c in qc.items()),Q(0))+max(Q(0),-anchor),
                 "minimum negative mass attained")
            if Lfactor==2:
                need(all(c==1 and q in is_p for q,c in qc.items()),"doubling correction consists of new primes")
                need(nmin==max(Q(0),S-density),"first-shell signed anchor")
            row["shells"].append({"factor":Lfactor,"forced_nonzero":len(qc),
                "minimum_negative_mass_interval":[dec(nmin),dec(nmin,up=True)],
                "anchor_negative":anchor<0,"prefix_exact_through":M})
        rows.append(row)
    return rows

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--check",action="store_true");ap.parse_args()
    cr=crt_checks();sh=shell_checks()
    print(json.dumps({"status":"pass","checks":count,"crt":cr,"actual_shells":sh,
        "critical_gap_zero":"not proved","scope":"exact rational finite source controls; infinite statements are written proofs"},
        indent=2,sort_keys=True))
