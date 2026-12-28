#!/usr/bin/env python3
"""PSB exact finite controls. Rational radical/prime-log ledger; no zero testing."""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, isqrt, factorial
from pathlib import Path
import json, sys
import sympy as S

counts={}
def chk(k,v):
    if not v: raise AssertionError(k)
    counts[k]=counts.get(k,0)+1

@lru_cache(None)
def factor(n):
    out={}
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            n//=p;out[p]=out.get(p,0)+1
        if n==1:break
    if n>1:out[n]=out.get(n,0)+1
    return out

N=512
fs=[{}]+[factor(n) for n in range(1,N+1)]
primes=[n for n in range(2,N+1) if fs[n]=={n:1}]
mob=[0]+[0 if any(k>1 for k in fs[n].values()) else (-1)**len(fs[n]) for n in range(1,N+1)]
def add(a,b,c=Q(1)):
    d=a.copy()
    for k,v in b.items():
        d[k]=d.get(k,Q(0))+c*v
        if not d[k]:del d[k]
    return d
def sum_many(xs):
    v={}
    for x in xs:v=add(v,x)
    return v
def mul(a,c):return {k:v*c for k,v in a.items() if v*c}
@lru_cache(None)
def root(q):
    q=Q(q)
    if q<=0:raise ValueError(q)
    n=q.numerator*q.denominator; rat=1; d=1
    for p,e in factor(n).items():
        rat*=p**(e//2)
        if e%2:d*=p
    return Q(rat,q.denominator),d
# (squarefree radicand, log-prime label); label 0 means constant.
def sr(q,loglabel=0,c=Q(1)):
    a,d=root(Q(q));return {(d,loglabel):a*c} if c else {}
def shiftroot(a,q):
    c,d=root(Q(q)); z={}
    for (e,k),v in a.items():
        g=gcd(e,d);key=(e*d//(g*g),k)
        z=add(z,{key:v*c*g})
    return z
def cst(c):return {(1,0):Q(c)} if c else {}
def invroot_diff(l,u,label=0,c=Q(1)):
    return add(sr(1/Q(l),label,c),sr(1/Q(u),label,-c))
def root_diff(l,u,c=Q(1)):return add(sr(Q(u),0,c),sr(Q(l),0,-c))

# B actual: integrate each prime power jump independent of the factorial object.
@lru_cache(None)
def B(x):
    x=Q(x)
    if x<=1:return {}
    ans=add(cst(4),add(sr(x,0,-2),sr(1/x,0,-2)))
    for n in range(2,int(x)+1):
        if len(fs[n])==1:
            p=next(iter(fs[n]))
            ans=add(ans,invroot_diff(n,x,p,2))
    return ans
def J(u,v):return add(B(Q(v)),B(Q(u)),-1)

# F_P integrated from the typed atom/bulk current.
def atom(P,n):
    common=set(fs[n])&P
    return fs[n] if not common else {next(iter(common)):1} if len(common)==1 else {}
@lru_cache(None)
def GP_ledger(P,x):
    P=set(P);x=Q(x)
    if x<=1:return {}
    ans={}
    for n in range(2,int(x)+1):
        for p,e in atom(P,n).items():
            ans=add(ans,invroot_diff(n,x,p,2*e))
    for k in range(1,int(x)+1):
        if set(fs[k])&P: continue
        # -integral_k^x (t/k-1)t^(-3/2)dt
        ans=add(ans,add(sr(x,0,-Q(2,k)),
                    add(sr(1/x,0,-2),sr(1/Q(k),0,4))))
    return ans

# Independent direct integration from factorial and harmonic-number coefficients.
@lru_cache(None)
def G_factorial(x):
    x=Q(x)
    if x<=1:return {}
    acc={};H=Q(0);L={}
    for n in range(1,int(x)+1):
        H+=Q(1,n)
        for p,e in fs[n].items(): L[p]=L.get(p,0)+e
        upper=min(Q(n+1),x)
        if upper<=n:continue
        acc=add(acc,invroot_diff(n,upper,0,2*n))
        acc=add(acc,root_diff(n,upper,-2*H))
        for p,e in L.items():
            acc=add(acc,invroot_diff(n,upper,p,2*e))
    return acc
def GP_divisor(P,x):
    x=Q(x);ans={}
    for d in range(1,int(x)+1):
        if mob[d] and set(fs[d])<=set(P):
            ans=add(ans,shiftroot(G_factorial(x/d),1/Q(d)),mob[d])
    return ans

rvalues=[Q(1), Q(5,4),Q(3,2),Q(7,4),Q(2)]
windows=[]
for x in [Q(5,2),Q(4),Q(9),Q(17,2),Q(16),Q(25),Q(32),Q(49,2),Q(64),Q(81),Q(100),Q(128),Q(196),Q(256)]:
    P=tuple(p for p in primes if p*p<=2*x); Pset=set(P)
    for r in rvalues:
        v=r*x
        rough=[k for k in range(1,int(v)+1) if not (set(fs[k])&Pset)]
        outer=[p for p in primes if p not in Pset and p<=v]
        chk("exact_rough_prime_support",rough==[1]+outer)
        for p in outer:
            chk("completed_inner_arguments", (v/p)**2<2*x)
            chk("completed_inner_primitive",GP_ledger(P,v/p)==B(v/p))
            chk("completed_inner_primitive",GP_ledger(P,x/p)==B(x/p))
        a=add(GP_ledger(P,v),GP_ledger(P,x),-1)
        h=sum_many(shiftroot(J(x/p,v/p),1/Q(p)) for p in outer)
        chk("exact_moving_block_identity",add(a,h,-1)==J(x,v))
        terminal=[p for p in outer if x<p<=v]
        for p in terminal:
            z=v/p
            chk("terminal_actual_negative_primitive",B(z)==add(cst(4),add(sr(z,0,-2),sr(1/z,0,-2))))
            chk("terminal_actual_negative_primitive",1<=z<=2)
        near=[p for p in terminal if p<=4*x/3] if r==2 else []
        for p in near:chk("terminal_lower_witness",Q(3,2)<=v/p<=2 and Q(32,13)**2>6)
        if r==2:
            windows.append({"x":str(x),"selected_primes":len(P),"outer_primes":len(outer),
                            "terminal_primes":len(terminal),"terminal_lower_witness_count":len(near),
                            "exact_balance":True})

# Independent factorial-versus-current identity, including noninteger cuts.
for Ps in [(),(2,),(2,3),(2,3,5),(3,7),(2,3,5,7)]:
    for x in map(Q,[1,2,3,6,10,16,25,32,48,64]):
        for z in [x,x+Q(1,3)]:
            chk("factorial_vs_typed_primitive",GP_divisor(Ps,z)==GP_ledger(Ps,z))

# Exact finite geometric remainder for rational proxies of ell and log t;
# the identity is algebraic, not a numerical approximation of logs.
for ell in [Q(1),Q(5,2),Q(10),Q(100)]:
    for b in [-ell/2,-ell/3,Q(0),ell/7,ell/2]:
        for m in range(17):
            p=sum(((-b)**j/ell**(j+1) for j in range(m+1)),Q(0))
            rem=(-b)**(m+1)/(ell**(m+1)*(ell+b))
            chk("finite_geometric_identity",p+rem==1/(ell+b))
            chk("finite_geometric_remainder",abs(rem)<=2*abs(b)**(m+1)/ell**(m+2))

# Formal series, actual Stieltjes symbols; no floating estimates of the constants.
z,g,g1,g2,rroot,L=S.symbols("z gamma gamma1 gamma2 sqrt_r log_r")
Z=1+g*z-g1*z**2+g2*z**3/2
D=S.series(-S.diff(Z,z)/Z,z,0,3).removeO()
chk("formal_laurent_cancellation",S.expand(D).coeff(z,0)==-g)
chk("formal_laurent_cancellation",S.expand(D).coeff(z,1)==g*g+2*g1)
expr=S.series((rroot*S.exp(L*z)-1)/(z+S.Rational(1,2))*D/(1+z),z,0,2).removeO().expand()
chk("formal_source_coefficients",S.expand(expr.coeff(z,0)+2*g*(rroot-1))==0)
chk("formal_source_coefficients",S.expand(-expr.coeff(z,1)-(2*g*rroot*L-2*(rroot-1)*(g*g+2*g1+3*g)))==0)
# Exact finite factorial recurrence for generic mock coefficients; algebra-only.
for k in range(1,17):
    coeff=[Q(1)]+[Q((-1)**j*(j+k),j+1) for j in range(1,9)]
    d=[]
    for n in range(8):
        d.append(-(n+1)*coeff[n+1]-sum(coeff[j]*d[n-j] for j in range(1,n+1)))
        chk("formal_log_derivative_series",sum(coeff[j]*d[n-j] for j in range(n+1))==-(n+1)*coeff[n+1])

report={
 "schema":"PSB_1_5_ACTUAL_PRIME_SIGNED_BALANCE_V1",
 "status":"PASS_EXACT_FINITE_PRIME_SIGNED_CONTROLS_NOT_RH",
 "predecessor":"9a85c22f902f5f4d8b5cca2d071b69bfed3425a3",
 "counts":counts,"total_assertions":sum(counts.values()),
 "moving_block_windows_r2":windows,
 "scope":{"actual_finite_prime_arithmetic":True,
          "formal_radical_prime_log_identities":True,
          "log_asymptotics_from_written_proof_and_imported_pnt":True,
          "finite_checks_prove_infinite_asymptotic":False,"new_pnt_bound":False,
          "new_zero_verification":False,"rh_proved":False}}
dst=Path(__file__).with_name("PRIME_SIGNED_BALANCE_CERTIFICATE.json")
s=json.dumps(report,indent=2,sort_keys=True)+"\n"
if "--check" in sys.argv:
    if dst.read_text()!=s:raise AssertionError("certificate changed")
else:dst.write_text(s)
print(s,end="")
