#!/usr/bin/env python3
"""Exact finite controls for the prime-change singularity calculus.
No floating-point logarithms or empirical zero verification.
"""
from fractions import Fraction as Q
from math import isqrt, prod
from pathlib import Path
import json

N = 128
def factor(n):
    a = {}
    for p in range(2, isqrt(n)+1):
        while n % p == 0:
            a[p] = a.get(p, 0)+1
            n //= p
        if n == 1:
            break
    if n > 1:
        a[n] = a.get(n, 0)+1
    return a

def mu(f):
    return 0 if any(e>1 for e in f.values()) else (-1)**len(f)

def add(a,b,c=1):
    out = a.copy()
    for p,e in b.items():
        out[p] = out.get(p,0)+c*e
        if not out[p]:
            del out[p]
    return out

fac=[{}]+[factor(n) for n in range(1,N+1)]
mus=[0]+[mu(fac[n]) for n in range(1,N+1)]
primes={n for n in range(2,N+1) if fac[n]=={n:1}}
lf=[{} for _ in range(N+1)]
h=[Q(0)]*(N+1)
for n in range(1,N+1):
    lf[n]=add(lf[n-1],fac[n])
    h[n]=h[n-1]+Q(1,n)

def atom(P,n):
    common=set(fac[n]) & P
    if not common:
        return fac[n]
    if len(common)==1:
        return {next(iter(common)):1}
    return {}

def fbase(x):
    n=x.numerator//x.denominator
    return lf[n], Q(n)-x*h[n]

def fcut(P,x):
    a={}; b=Q(0)
    for d in range(1,x.numerator//x.denominator+1):
        if mus[d] and set(fac[d]) <= P:
            v,c=fbase(x/d)
            a=add(a,v,mus[d]); b+=mus[d]*c
    return a,b

def fledger(P,x):
    a={}; b=Q(0)
    for n in range(1,x.numerator//x.denominator+1):
        a=add(a,atom(P,n))
        if not set(fac[n]) & P:
            b-=x/n-1
    return a,b

def actual(x):
    a={}
    for n in range(2,x.numerator//x.denominator+1):
        if len(fac[n])==1:
            a=add(a,{next(iter(fac[n])):1})
    return a,1-x

def sub(u,v):
    return add(u[0],v[0],-1),u[1]-v[1]

sets=[set(),{2},{2,3},{2,3,5},{2,3,5,7},{3,7,11},primes]
replay=0
for P in sets:
    for j in range(2,2*N+1):
        x=Q(j,2)
        assert fcut(P,x)==fledger(P,x),(P,x)
        replay+=1
full=0
for j in range(2,2*N+1):
    x=Q(j,2)
    assert fcut(primes,x)==actual(x)
    full+=1

monotone_atoms=0
insertion=0
for P,q in [(set(),2),({2},3),({2,3},5),({2,3,5},7),({3,7},11)]:
    Pq=P|{q}
    for n in range(2,N+1):
        diff=add(atom(P,n),atom(Pq,n),-1)
        assert all(v>=0 for v in diff.values())
        assert diff==(atom(P,n//q) if n%q==0 else {})
        monotone_atoms+=1
    for j in range(2,2*N+1):
        x=Q(j,2)
        assert sub(fcut(P,x),fcut(Pq,x))==fcut(P,x/q)
        # bulk residue magnitude is nonincreasing with inserted primes
        a=sum((Q(1,n) for n in range(1,int(x)+1) if not set(fac[n]) & P),Q(0))
        b=sum((Q(1,n) for n in range(1,int(x)+1) if not set(fac[n]) & Pq),Q(0))
        c=sum((Q(1,n) for n in range(1,int(x/q)+1) if not set(fac[n]) & P),Q(0))
        assert a-b==c/q>=0
        insertion+=1

first=0
for P,q in [({2},3),({2,3},5),({2,3,5},7),({2,3,5,7},11)]:
    for j in range(2*q,4*q):
        x=Q(j,2)
        residue=-sum((x/p-1 for p in sorted(primes-P) if q<=p<=x),Q(0))
        assert sub(fcut(P,x),actual(x))==({},residue)
        assert residue<=0
        first+=1

# One and the same prime insertion has opposite signed changes.
# For x=14, -E(2)=1-log 2>0. For x=35, -E(5)=4-log60<0.
P={2,3,5}; Pq=P|{7}
assert sub(fcut(Pq,Q(14)),fcut(P,Q(14)))==({2:-1},Q(1))
assert sub(fcut(Pq,Q(35)),fcut(P,Q(35)))==({2:-2,3:-1,5:-1},Q(4))
# e< sum_{j=0}^3 1/j! + (1/24)/(1-1/5)<11/4; exp(4)<60
assert Q(8,3)+Q(5,96)<Q(11,4) and Q(11,4)**4<60
# log 2<1 by integration of 1/t on [1,2].

# Finite arbitrary-sign stress: in x<k<=4x/3, only d=1 from any
# finite prime block contributes to the kernel. G(2x/k)<=-1/16.
# 10/sqrt(6)-4>1/16 follows from 6<(32/13)^2.
assert 6<Q(32,13)**2
maxn=4*16384//3
sqfree=[True]*(maxn+1)
for p in range(2,isqrt(maxn)+1):
    # marking composite squares again is harmless
    for n in range(p*p,maxn+1,p*p):
        sqfree[n]=False
stress=[]
for P in [1,6,30,210]:
    from math import gcd
    for x in [256,1024,4096,16384]:
        count=sum(sqfree[k] and gcd(k,P)==1 for k in range(x+1,4*x//3+1))
        assert count>0
        assert isqrt(x)**2==x
        lower=Q(count,32*isqrt(x))
        stress.append({"P":P,"x":x,"terminal_squarefree_rough_count":count,
                       "certified_worst_sign_lower_bound":str(lower)})
# Exact s=2 weighted change-current path costs on finite [1,X].
# Atomic entries are rational coefficients of the prime-log basis.
def weighted_ledger(P,X):
    a={}
    for n in range(2,X+1):
        a=add(a,atom(P,n),Q(1,n*n))
    b=sum((Q(1,n*n)-Q(1,n*X) for n in range(1,X+1)
           if not set(fac[n]) & P),Q(0))
    return a,b

path_controls=0
for X in [16,32,64,128]:
    for order in [(2,3,5,7),(7,5,3,2),(3,7,2,5)]:
        P=set(); initial=weighted_ledger(P,X)
        prev=initial; summed=({},Q(0))
        for q in order:
            P.add(q); nxt=weighted_ledger(P,X)
            change=sub(prev,nxt)
            assert all(e>=0 for e in change[0].values()) and change[1]>=0
            summed=(add(summed[0],change[0]),summed[1]+change[1])
            prev=nxt
        assert summed==sub(initial,prev)
        path_controls+=1

out={"status":"PASS_EXACT_PRIME_CHANGE_OBJECT_CONTROLS",
     "cut_ledger_equalities":replay,"full_prime_source_equalities":full,
     "positive_atom_insertion_equalities":monotone_atoms,
     "bulk_and_signed_insertion_equalities":insertion,
     "first_missing_prime_seam_equalities":first,
     "opposite_sign_same_prime_controls":2,"weighted_typed_path_equalities":path_controls,"terminal_arbitrary_sign_controls":stress,
     "scope":"Finite exact formal prime-log/rational controls; written all-order proofs separate; no RH proof."}
path=Path(__file__).with_name('PRIME_CHANGE_OBJECT_CERTIFICATE.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
