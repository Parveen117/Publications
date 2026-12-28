#!/usr/bin/env python3
"""Exact SSC finite controls; actual prime arithmetic separated from synthetic bulk."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json, sys

counts = {}
def chk(k, test):
    if not test:
        raise AssertionError(k)
    counts[k] = counts.get(k, 0) + 1

@lru_cache(None)
def fact(n):
    f = {}
    for p in range(2, isqrt(n)+1):
        while n % p == 0:
            f[p] = f.get(p, 0)+1
            n //= p
        if n == 1: break
    if n > 1: f[n] = f.get(n, 0)+1
    return f

N = 256
fs = [{}]+[fact(n) for n in range(1,N+1)]
primes = [n for n in range(2,N+1) if fs[n] == {n:1}]
# Formal monomials: rational coefficient times product p^(e/4), 0<=e<4,
# times sorted prime-log labels. Formal equality implies evaluated equality;
# no independence of logarithmic monomials is asserted.
def add(a,b,c=Q(1)):
    out=a.copy()
    for k,v in b.items():
        out[k]=out.get(k,Q(0))+c*v
        if not out[k]: del out[k]
    return out
def scale(a,c):
    return {k:v*c for k,v in a.items() if v*c}
def total(xs):
    a={}
    for x in xs: a=add(a,x)
    return a

@lru_cache(None)
def power(q,e):
    q=Q(q); c=Q(1); key=[]
    f=fact(q.numerator).copy()
    for p,n in fact(q.denominator).items(): f[p]=f.get(p,0)-n
    for p,n in sorted(f.items()):
        a,b=divmod(e*n,4)
        c*=Q(p)**a
        if b: key.append((p,b))
    return c,tuple(key)

def mono(q=1,e=0,c=Q(1),logs=()):
    a,k=power(Q(q),e)
    return {(k,tuple(sorted(logs))):a*c} if c else {}

def prod(a,b):
    out={}
    for (ka,la),va in a.items():
        for (kb,lb),vb in b.items():
            f=dict(ka); c=va*vb; k=[]
            for p,n in kb: f[p]=f.get(p,0)+n
            for p,n in sorted(f.items()):
                q,r=divmod(n,4); c*=p**q
                if r:k.append((p,r))
            idx=(tuple(k),tuple(sorted(la+lb)))
            out[idx]=out.get(idx,Q(0))+c
            if not out[idx]:del out[idx]
    return out

def shift(a,q): return prod(a,mono(q,-2))
def sq(a): return prod(a,a)

def kernel(x,v,n,log=0):
    t=max(Q(x),Q(n)); logs=(log,) if log else ()
    if t>=v:return {}
    return add(mono(t,-2,2,logs),mono(v,-2,-2,logs))

@lru_cache(None)
def B(x):
    x=Q(x)
    if x<=1:return {}
    assert x<=N
    a=total([mono(1,0,4),mono(x,2,-2),mono(x,-2,-2)])
    for n in range(2,int(x)+1):
        if len(fs[n])==1: a=add(a,kernel(1,x,n,next(iter(fs[n]))))
    return a
def J(x,v):return add(B(v),B(x),-1)

def rough(P,x):
    return [n for n in range(1,int(x)+1) if not set(fs[n])&set(P)]

@lru_cache(None)
def GP(P,x):
    x=Q(x)
    if x<=1:return {}
    assert x<=N
    a={}
    # Independent typed current: atom coefficient plus integrated bulk.
    for n in range(2,int(x)+1):
        common=set(fs[n])&set(P)
        atom=fs[n] if not common else {next(iter(common)):1} if len(common)==1 else {}
        for p,e in atom.items(): a=add(a,kernel(1,x,n,p),e)
    for k in rough(P,x):
        a=total([a,mono(x,2,-Q(2,k)),mono(x,-2,-2),mono(k,-2,4)])
    return a
def A(P,x,v): return add(GP(P,v),GP(P,x),-1)
def H(P,x,v): return add(A(P,x,v),J(x,v),-1)
def moving(x): return tuple(p for p in primes if p*p<=2*x)

def K(x,v):
    return add(J(2*x,2*v),prod(mono(2,2),J(x,v)),-1)

def Ksource(x,v):
    a=scale(kernel(x,v,0),-1)
    for n in range(2,int(2*v)+1):
        if len(fs[n])!=1:continue
        p=next(iter(fs[n]))
        a=add(a,kernel(x,v,Q(n,2),p))
        a=add(a,kernel(x,v,n,p),-2)
    return shift(a,2)

# Actual PCO typed primitive, rough sum, two prime insertions and scale rectangle.
for P,p,q in [((),2,3),((2,),3,5),((2,3),5,7),((3,5),2,7),((2,3,5),7,11)]:
    Pp=tuple(sorted(P+(p,)));Pq=tuple(sorted(P+(q,)));Ppq=tuple(sorted(P+(p,q)))
    for x in [Q(2),Q(5,2),Q(4),Q(7),Q(12),Q(23),Q(32)]:
        for r in [Q(1),Q(5,4),Q(3,2),Q(2)]:
            v=x*r
            a=A(P,x,v);h=H(P,x,v)
            ap=A(Pp,x,v);aq=A(Pq,x,v);apq=A(Ppq,x,v)
            hp=H(Pp,x,v);hq=H(Pq,x,v);hpq=H(Ppq,x,v)
            chk("actual_rough_primitive", a==total(shift(J(x/k,v/k),k) for k in rough(P,v)))
            dec=shift(A(P,x/p,v/p),p)
            chk("complementary_A_insert",add(ap,a,-1)==scale(dec,-1))
            chk("complementary_H_insert",add(hp,h,-1)==scale(dec,-1))
            chk("preserved_actual_difference",add(ap,hp,-1)==J(x,v))
            mixed=shift(A(P,x/(p*q),v/(p*q)),p*q)
            chk("mixed_A_zero_cutoff_holonomy",total([apq,scale(ap,-1),scale(aq,-1),a])==mixed)
            chk("mixed_H_zero_cutoff_holonomy",total([hpq,scale(hp,-1),scale(hq,-1),h])==mixed)
            chk("two_insertion_orders",add(ap,shift(A(Pp,x/q,v/q),q),-1)==add(aq,shift(A(Pq,x/p,v/p),p),-1))
            left=total([A(Pp,2*x,2*v),scale(A(P,2*x,2*v),-1),scale(ap,-1),a])
            right=shift(add(A(P,2*x/p,2*v/p),A(P,x/p,v/p),-1),p)
            chk("mixed_insertion_scale_rectangle",left==scale(right,-1))
            leftH=total([H(Pp,2*x,2*v),scale(H(P,2*x,2*v),-1),scale(hp,-1),h])
            chk("mixed_H_scale_rectangle",leftH==left)

# Independent prime contrast and moving-block normalized correlation.
rvals=[Q(1),Q(9,8),Q(5,4),Q(3,2),Q(7,4),Q(2)]
rows=[]
for r in rvals:
    z=[];w=[];flux=[]
    for j in range(1,7):
        x=Q(2**j);v=x*r;P=moving(x)
        a=shift(A(P,x,v),x);h=shift(H(P,x,v),x)
        nextP=moving(2*x)
        an=shift(A(nextP,2*x,2*v),2*x);hn=shift(H(nextP,2*x,2*v),2*x)
        zj=add(a,h,-1);zn=add(an,hn,-1)
        da=add(an,a,-1);dh=add(hn,h,-1);wj=shift(K(x,v),2*x)
        chk("actual_bulk_free_prime_power_contrast",K(x,v)==Ksource(x,v))
        chk("moving_prime_only_complement",H(P,x,v)==total(shift(J(x/p,v/p),p) for p in primes if p*p>2*x and p<=v))
        chk("normalized_field_Z",zj==shift(J(x,v),x))
        chk("normalized_scale_innovation",add(da,dh,-1)==wj)
        chk("linear_flux",add(zj,wj)==zn)
        chk("quadratic_innovation_correlation",sq(wj)==total([sq(da),sq(dh),scale(prod(da,dh),-2)]))
        C=scale(add(scale(prod(zj,wj),2),sq(wj)),-1)
        chk("quadratic_flux",add(sq(zj),sq(zn),-1)==C)
        z.append(zj);w.append(wj);flux.append(C)
    z.append(zn)
    for j in range(6):
        for m in range(j+1,7):
            chk("finite_linear_telescoping",add(z[m],z[j],-1)==total(w[j:m]))
            chk("finite_quadratic_telescoping",add(sq(z[j]),sq(z[m]),-1)==total(flux[j:m]))
    rows.append({"r":str(r),"dyadic_innovations":6,"all_finite_flux_controls":True})

# Rational proxy geometric transfer with q in (0,1). These are algebraic
# certificate controls, not samples of the infinite prime gauge.
for q in [Q(1,4),Q(1,2),Q(3,4),Q(9,10)]:
    for n in range(1,25):
        g=sum((q**m for m in range(n)),Q(0))
        chk("finite_geometric_transfer",g==(1-q**n)/(1-q) and g<1/(1-q))
        vec=[Q((-1)**m*(m+1),m+3) for m in range(n)]
        # Cauchy-Schwarz with positive geometric weights, no square roots.
        lhs=sum(vec,Q(0))**2
        rhs=sum((vec[m]**2/q**m for m in range(n)),Q(0))*g
        chk("weighted_cauchy_schwarz",lhs<=rhs)

# Synthetic control, deliberately NOT the actual bulk.
def perturb(x):
    x=Q(x)
    if x<=1:return {}
    return total([mono(x,1,4),mono(x,-2,2),mono(1,0,-6)])
def GPc(P,x,c):
    return add(GP(P,x),total(shift(perturb(x/k),k) for k in rough(P,x)),-c)
def Bc(x,c):return add(B(x),perturb(x),-c)
for c in [Q(1),Q(2)]:
    for P,q in [((),2),((2,),3),((2,3),5),((2,3,5),7)]:
        Pq=tuple(sorted(P+(q,)))
        for t in [Q(1),Q(3,2),Q(2),Q(5),Q(11,2),Q(16),Q(30),Q(64)]:
            g=GPc(P,t,c); gq=GPc(Pq,t,c)
            chk("synthetic_rough_primitive",g==total(shift(Bc(t/k,c),k) for k in rough(P,t)))
            chk("synthetic_same_insertion",gq==add(g,shift(GPc(P,t/q,c),q),-1))
            R=rough(P,t); Rq=rough(Pq,t)
            chk("synthetic_positive_bulk_decrement_support",set(Rq)<=set(R) and set(R)-set(Rq)=={k for k in R if k%q==0})
            # Each added density term is positive: c*3/4*t^(-1/4)*k^(-3/4).
            bulk=total(prod(mono(t,-1,c*Q(3,4)),mono(k,-3)) for k in R)
            bulkq=total(prod(mono(t,-1,c*Q(3,4)),mono(k,-3)) for k in Rq)
            chk("synthetic_bulk_decrement_exact",add(bulk,bulkq,-1)==total(prod(mono(t,-1,c*Q(3,4)),mono(k,-3)) for k in R if k%q==0))
            allP=tuple(p for p in primes if p<=t)
            chk("synthetic_completed_cut",GPc(allP,t,c)==Bc(t,c))
for j in range(1,10):
    x=Q(16**j)
    difference=add(perturb(x),perturb(2*x),-1)
    # E_2-E_1 primitive, with nonzero power x^(1/4).
    explicit=total([mono(2*x,1,-4),mono(x,1,4),mono(x,-2,2),mono(2*x,-2,-2)])
    chk("synthetic_power_mode_exact",difference==explicit)
    chk("synthetic_nonzero_power_coefficient",explicit.get((((2,1),),()))==-4*2**j)
    if j>=2:chk("synthetic_power_lower_witness_rational",Q(7,6)**4<2 and 2*Q(4)**(-j)<=Q(1,6)*2**j)
# Algebraic sign controls for correlation flux (not actual prime counterexamples).
chk("flux_not_sign_definite", -2*Q(1)*Q(1)-Q(1)**2<0 and -2*Q(1)*Q(-1)-Q(-1)**2>0)

report={"schema":"SSC_T1_6_EXACT_SCALE_CORRELATION_V1",
        "predecessor":"e69ad435c2b6767d254ff7f654de925131160c95",
        "status":"PASS_EXACT_FINITE_CONTROLS_POWER_GATE_OPEN",
        "counts":counts,"total_assertions":sum(counts.values()),
        "actual_scale_windows":36,"profiles":rows,
        "scope":{"actual_prime_cut_and_scale_arithmetic":True,
                 "formal_radical_and_prime_log_products":True,
                 "synthetic_bulk_controls_are_not_actual_source":True,
                 "infinite_correlation_weighted_sum_proved":False,
                 "new_pnt_bound":False,"rh_proved":False}}
s=json.dumps(report,sort_keys=True,indent=2)+"\n"
dst=Path(__file__).with_name("SHUNYA_SCALE_CORRELATION_CERTIFICATE.json")
if "--check" in sys.argv:
    if dst.read_text()!=s:raise AssertionError("certificate changed")
else:dst.write_text(s)
print(s,end="")
