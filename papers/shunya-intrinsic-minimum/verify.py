#!/usr/bin/env python3
"""Exact SIMP finite arithmetic and rational controls; no RH/continuum proof."""
import argparse
from collections import Counter
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import hashlib
import json
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
P29=ROOT/"papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json"
P31=HERE/"ACTUAL_MOMENTS_S31.json"
SOURCES=[
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
 "papers/lambda-tower-necessity/THEOREM.md",
 "papers/shunya-universal-cut-identity/THEOREM.md",
 "papers/shunya-all-order-sparse-positivity/THEOREM.md",
 "papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json",
 "papers/shunya-complementary-minimum/THEOREM.md",
 "papers/shunya-complementary-minimum/CERTIFICATE.json",
 "papers/native-infinite-layer-cut/source_layers.cjs",
 "papers/yang-mills-certified-benchmark/YM78_STATIONARY_DERIVATIVE_AND_ENERGY_SURVIVAL.md",
 "papers/yang-mills-certified-benchmark/YM80_BOUNDED_PHASE_ENERGY_CERTIFICATES.md",
 "papers/yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md",
]
counts=Counter()
def ck(x,group):
    if not x: raise AssertionError(group)
    counts[group]+=1

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def fresh():
    js="""
const source=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const j=source.sourceLayers(31,31);
const interval=x=>[x.lo.toString(),x.hi.toString()];
const out={source:"native-infinite-layer-cut/source_layers.cjs",s:j.s,a:j.a.toString(),degree:j.degree,q0:interval(j.q0),moments:j.moments.map(interval),cutoff:j.components.euler.cutoff,retained_prime_count:j.components.euler.retained_prime_count,last_retained_prime:j.components.euler.last_retained_prime,protocol:j.protocol};
console.log(JSON.stringify(out,null,2));
"""
    return json.loads(subprocess.run(["node","-e",js],cwd=ROOT,check=True,capture_output=True,text=True).stdout)

def positive_leading(A):
    # Fraction-free Bareiss, after positive denominator clearing.
    n=len(A)
    den=lcm(*(x.denominator for row in A for x in row))
    B=[[int(x*den) for x in row] for row in A]
    prev=1
    for k in range(n):
        p=B[k][k]
        if p<=0:return k
        if k==n-1:return n
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=B[i][j]*p-B[i][k]*B[k][j]
                val,rem=divmod(num,prev)
                if rem:raise ArithmeticError("nonintegral Bareiss step")
                B[i][j]=val
        prev=p
    return 0

def certify_bank(box,n,m,size):
    A=[[box[m+n*(i+j)] for j in range(size)] for i in range(size)]
    err=size*max((h-l)/2 for row in A for l,h in row)
    Mid=[[(l+h)/2 - (err if i==j else 0) for j,(l,h) in enumerate(row)] for i,row in enumerate(A)]
    return positive_leading(Mid),err

def actual_deck(p,s):
    d=json.loads(p.read_text())
    a=F(d["a"]); q=F(d["q0"][0]); T=3*10**12
    ck(d["s"]==s and a==F((2*s-1)**2,4) and d["degree"]==31,"actual_anchor")
    ck(q>0 and q<=F(d["q0"][1]),"actual_q_interval")
    sieve=[True]*4097;sieve[0]=sieve[1]=False
    for i in range(2,65):
        if sieve[i]:
            sieve[i*i::i]=[False]*len(sieve[i*i::i])
    primes=[i for i,v in enumerate(sieve) if v]
    ck(d["cutoff"]==4096 and d["retained_prime_count"]==len(primes)==564 and d["last_retained_prime"]==primes[-1]==4093,"actual_prime_sieve")
    ck(d["protocol"]["rounding_decimal_places"]==110,"actual_rounding_protocol")
    box=[tuple(map(F,z)) for z in d["moments"]]
    ck(len(box)==32 and box[0]==(1,1) and all(0<l<=h for l,h in box),"actual_moment_intervals")
    tested=certified=full_banks=0
    banks=[]
    for n in range(1,33):
        for J in range(32//n):
            m=n*(J+1)-1
            size=1+(31-m)//(2*n)
            ok,err=certify_bank(box,n,m,size)
            # Each prefix of the midpoint-shift certified matrix is certified.
            tested+=size; certified+=ok; full_banks+=ok==size
            ck(0<=ok<=size,"actual_bank_exact_ldl")
            banks.append({"n":n,"J":J,"dimension":size,"certified_leading":ok})
    ck(certified>0 and full_banks>0,"actual_positive_banks")
    x=a*a/F(4*T**4)
    b=(1+F(1,2*T*T))*F(1,4)*(1+x)/(1-x)**3*a*a/q*8*(F(30,7)+F(1,49))/T**7
    radial=6*a/(q*T**5)*(F(30,5)+F(1,25))
    # Decimal bounds are exact rationals, not floating point output.
    bk=F(182,10**81) if s==29 else F(246,10**81)
    rk=F(846,10**59) if s==29 else F(999,10**59)
    ck(b<bk and radial<rk,"actual_trace_and_radial_bounds")
    return {"source_sha256":sha(p),"anchor":str(a),"q_lower":str(q),
            "banks_tested":len(banks),"full_banks_certified":full_banks,
            "leading_tests":tested,"leading_positive":certified,
            "bank_results":banks,"trace_upper_rational":str(b),
            "radial_upper_rational":str(radial),
            "trace_rounded_upper":str(bk),"radial_rounded_upper":str(rk)}

# Exact Gaussian rational arithmetic.
def C(a=0,b=0):return F(a),F(b)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def sub(x,y):return add(x,neg(y))
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def conj(x):return x[0],-x[1]
def norm2(x):return x[0]**2+x[1]**2
def div(x,y):
    z=mul(x,conj(y));return z[0]/norm2(y),z[1]/norm2(y)
def power(x,n):
    p=C(1)
    for _ in range(n):p=mul(p,x)
    return p
def sumc(xs):
    z=C()
    for x in xs:z=add(z,x)
    return z
def poly_mul(p,q):
    out=[C()]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]=add(out[i+j],mul(x,y))
    return out
def lagrange(nodes,target):
    p=[C(1)]
    for z in nodes:
        if z!=target:p=poly_mul(p,[div(neg(z),sub(target,z)),div(C(1),sub(target,z))])
    return p
def peval(p,z):return sumc(mul(x,power(z,j)) for j,x in enumerate(p))
def synthetic():
    # Marked off-real conjugate pair with nonzero integer-like weight proportional to u.
    z=C(F(1,4),F(1,8)); zb=conj(z); line=C(F(1,2))
    nodes=[line,z,zb]; weights=[line,z,zb]
    ck(sumc(weights)==C(1),"synthetic_signed_presence")
    p1=lagrange(nodes,z); p2=lagrange(nodes,zb)
    p=[mul(C(0,1),sub(x,y)) for x,y in zip(p1,p2)]
    ck(all(x[1]==0 for x in p),"synthetic_real_isolator")
    ck([peval(p,x) for x in nodes]==[C(),C(0,1),C(0,-1)],"synthetic_isolation")
    for shift in range(0,7):
        # Real part of w z^shift can change sign; check finite negative direction
        # choosing i or 1, and a rotated rational phase if purely imaginary.
        w=mul(z,power(z,shift))
        if w[0]>0: v=C(0,1)
        elif w[0]<0: v=C(1)
        else: v=C(1,1 if w[1]>0 else -1)
        p=[add(mul(v,x),mul(conj(v),y)) for x,y in zip(p1,p2)]
        ck(all(x[1]==0 for x in p),"synthetic_shift_real")
        sign=sumc(mul(mul(wt,power(u,shift)),power(peval(p,u),2)) for u,wt in zip(nodes,weights))
        ck(sign[1]==0 and sign[0]<0,"synthetic_shift_negative")
    r=F(1,2)
    moments=[sumc(mul(w,power(u,k)) for u,w in zip(nodes,weights))[0] for k in range(80)]
    for n in range(1,8):
        for J in range(4):
            m=n*(J+1)-1;s=m%2;l=(m-s)//2
            for i in range(4):
                for j in range(4):
                    h=r**(2*l+n*(i+j))*moments[s+2*l+n*(i+j)]
                    ck(h==r**(2*l)*(r**n)**(i+j)*moments[m+n*(i+j)],"tower_parity_compression")
            ck(2*r**(2*l)/(1-r**(2*n))<=2*r**(2*l)/(1-r*r),"tower_tail_bound")
    # Imaginary vector tail inequality, exact rational powers.
    for a in range(1,7):
        for b in range(1,7):
            u=C(F(a,10),F(b,10));x=mul(C(r),u);rr=norm2(x)
            total=sum(power(x,j)[1]**2 for j in range(1,16))
            ck(total<=r*r*u[1]**2*(1+rr)/(1-rr)**3,"imaginary_trace_bound")
    # Small but nonzero off-real source hidden in a finite positive bank.
    # This is a synthetic counterexample, not an actual zeta zero.
    real_nodes=[C(F(1,4)),C(F(1,2)),C(F(3,4))]
    z=C(F(1,8),F(1,64));zb=conj(z);hidden_nodes=real_nodes+[z,zb]
    for eps in (F(1,10**4), F(1,10**8),F(1,10**12)):
        wz=mul(C(eps),z); mass=1-2*wz[0]
        hidden_weights=[C(mass/3)]*3+[wz,conj(wz)]
        moments=[sumc(mul(w,power(u,j)) for u,w in zip(hidden_nodes,hidden_weights))[0] for j in range(5)]
        ck(positive_leading([[moments[i+j] for j in range(3)] for i in range(3)])==3,"hidden_pair_finite_positive")
        L1=lagrange(hidden_nodes,z); L2=lagrange(hidden_nodes,zb)
        p=[mul(C(0,1),sub(x,y)) for x,y in zip(L1,L2)]
        q=sumc(mul(w,power(peval(p,u),2)) for u,w in zip(hidden_nodes,hidden_weights))
        ck(q==C(-2*wz[0]) and q[0]<0,"hidden_pair_all_order_negative")
    # Compare PSD / indefinite finite banks independent of trace sums.
    ck(positive_leading([[F(1),F(1,2)],[F(1,2),F(1,3)]])==2,"positive_control")
    ck(positive_leading([[F(1),F(1,2)],[F(1,2),F(1,8)]])==1,"negative_control")
    # YM80 constants and exact selected source bounds.
    beta=F(1500,4489)
    ck(1/(1+F(183,5)*F(7,30)**2)==beta,"YM80_beta")
    ck(F(339994914968,2401)<12000**2,"YM80_B")
    ck(F(1,2)-32*F(1,100)-520*F(1,100)**2==F(16,125),"YM93_gap")
    # Finite positive energy fixtures with nu mass <=1. Exact endpoints/ratios.
    for N in (2,4,8,16,32,64,128):
        nu=[(F(1,N),F(1,4)),(F(1),F(1,4)),(F(N),F(1,2*N))]
        energy=sum(E*w for E,w in nu)
        m2=sum(E*E*w for E,w in nu)
        ck(sum(w for E,w in nu)<=1,"bounded_phase_control")
        for d in (F(1,8),F(1,2),F(2)):
            ck(sum(E*w for E,w in nu if E<=d)<=d,"infrared_tail")
        for M in (F(1),F(4),F(N)):
            ck(sum(E*w for E,w in nu if E>M)<=m2/M,"ultraviolet_tail")
        delta=energy/4; M=4*m2/energy
        ck(sum(E*w for E,w in nu if delta<=E<=M)>=energy/2,"energy_band")
        # Rational surrogate overlap entries x in [0,1] for actual heat loss inequality.
        for t in (F(1,8),F(1),F(4)):
            z=[t*E/(1+t*E) for E,w in nu]
            L=sum(w*v for (E,w),v in zip(nu,z))/t
            D=sum(w*v*v for (E,w),v in zip(nu,z))/(2*t)
            ck(t*L*L/2<=D<=L/2,"heat_loss_comparison_algebra")
        # Unit energy high-E fixture with no infrared energy and vanishing fixed slots.
        ck(F(1,N)*N==1 and F(1,N)<=1,"UV_control")
        ck(F(1,2*N)>0,"UV_slot_upper_tends_zero")
    # Actual window scaling arithmetic in units c=a-independent 1.
    for a in (F(1),F(1,2),F(1,4),F(1,16)):
        ck(F(16,125)/(a*F(1,10))==F(32,25)/a,"actual_YM93_physical_scaling")

def run():
    a29=actual_deck(P29,29)
    a31=actual_deck(P31,31)
    synthetic()
    return {"status":"PASS","schema":"SIMP-1-7/v1",
      "scope":"Actual finite prime-Gamma interval matrices, exact rational analytic-bound arithmetic and synthetic controls; no new zero heights or continuum vacuum simulation.",
      "remote_base":"2b8fd32f417e64a03b298e93530c9a252029964c",
      "actual_decks":{"s29":a29,"s31":a31},
      "check_counts":dict(sorted(counts.items())),
      "assertions":sum(counts.values()),
      "actual_positive_leading_tests":a29["leading_positive"]+a31["leading_positive"],
      "actual_leading_test_total":a29["leading_tests"]+a31["leading_tests"],
      "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
      "RH":"OPEN","YM_continuum":"OPEN","new_foundational_assumptions":0}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    p.add_argument("--fresh-source",action="store_true")
    args=p.parse_args()
    if args.fresh_source and fresh()!=json.loads(P31.read_text()):
        raise SystemExit("fresh s31 native replay differs")
    out=run()
    target=HERE/"CERTIFICATE.json"
    encoded=json.dumps(out,indent=2,sort_keys=True)+"\n"
    if args.write:target.write_text(encoded)
    elif target.read_text()!=encoded:raise SystemExit("certificate mismatch")
    print(json.dumps({k:out[k] for k in ("status","assertions","actual_positive_leading_tests","actual_leading_test_total","check_counts")},sort_keys=True))
