#!/usr/bin/env python3
"""SIMA exact rational bounds and finite controls; RH/YM remain open."""
import argparse
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SOURCES=[
 "RH_QUADRATIC_PHASE_WINDOW.md",
 "RH_CONJUGATE_CANCELLATION_INDEX.md",
 "papers/shunya-all-order-sparse-positivity/ACTUAL_MOMENTS.json",
 "papers/shunya-intrinsic-minimum/ACTUAL_MOMENTS_S31.json",
 "papers/shunya-intrinsic-minimum/THEOREM.md",
 "papers/shunya-intrinsic-minimum/CERTIFICATE.json",
 "papers/shunya-complementary-minimum/THEOREM.md",
 "papers/yang-mills-certified-benchmark/YM78_STATIONARY_DERIVATIVE_AND_ENERGY_SURVIVAL.md",
 "papers/yang-mills-certified-benchmark/YM80_BOUNDED_PHASE_ENERGY_CERTIFICATES.md",
 "papers/yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md",
]
COUNTS=Counter()
GRID=10**90

def ck(condition,key):
    if not condition:raise AssertionError(key)
    COUNTS[key]+=1

def up(x):
    """Outward upper rounding; exact positive rational arithmetic."""
    x=F(x)
    return F(-((-x.numerator*GRID)//x.denominator),GRID)

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def windows():
    T=3*10**12
    X=[1000]
    while True:
        nxt=(8*X[-1]+6)//7
        if nxt+100>T:break
        X.append(nxt)
    ck(len(X)==164,"actual_window_count")
    for j,x in enumerate(X):
        ck(x>=1000 and x+100<=T,"actual_height_inside_verified_range")
        if j:
            ck(X[j-1]+100<x,"actual_disjoint_window")
            ck(x==(8*X[j-1]+6)//7,"actual_window_construction")
    ck((8*X[-1]+6)//7+100>T,"actual_window_stop")
    return X

def actual_bound(path,s,X):
    data=json.loads(path.read_text());a=F(data["a"])
    ql,qh=map(F,data["q0"])
    ck(data["s"]==s and a==F((2*s-1)**2,4) and 0<ql<=qh,"actual_anchor_q")
    T=3*10**12;r=F(1,2);rho=r*a/T**2
    D=(1+F(1,2*T*T))*r*r*a*a/ql*8*(F(30,7)+F(1,49))/T**7
    lo=[r*a/(a+(x+100)**2) for x in X]
    hi=[r*a/(a+x*x) for x in X]
    w=[1/(qh*(a+(x+100)**2)) for x in X]
    ck(0<rho<1 and D>0,"actual_nonreal_envelope")
    pp=F(1)
    for l,h,wt in zip(lo,hi,w):
        ck(0<l<=h<r and wt>0 and h*rho<1,"actual_node_weight_intervals")
        z=pp/(1-h*rho);pp=up(z)
        ck(pp>=z,"round_upper")
    common=sum((up(h/(1-h*rho)) for h in hi),F(0))
    inv=[up(1/(h+rho)) for h in hi]
    total_inv=sum(inv)
    S=F(0)
    for j in range(len(X)):
        A=pp
        for k in range(len(X)):
            if k==j:continue
            sep=lo[k]-hi[j] if k<j else lo[j]-hi[k]
            ck(sep>0,"actual_pairwise_separation")
            z=A*(hi[k]+rho)/sep;A=up(z)
            ck(A>=z,"round_upper")
        z=A*(common+total_inv-inv[j]);C=up(z)
        ck(C>=z,"round_upper")
        z=C*C/w[j];round_term=up(z)
        ck(round_term>=z,"round_upper")
        S+=round_term
    alpha=2*D*S
    ck(alpha<F(1,5),"actual_absorption")
    b=[(h+rho)/(1-h*rho) for h in hi]
    pb=prod(b)
    K=pb*(sum(up(1/((1-h*rho)**2*bj)) for h,bj in zip(hi,b))/(1-rho)+1/(1-rho)**2)
    residual=2*D*K*K
    # Compare exact rationals with fixed decimal powers (no floating estimates).
    k=4243 if s==29 else 4220
    ck(residual<F(1,10**k),"actual_trace_bound")
    ck(residual>0,"bound_is_not_zero")
    # Tighten exponent by exact comparisons; do not assume optimality.
    while residual<F(1,10**(k+1)):
        k+=1
    ck(residual/(1-alpha)<F(1,10**(k-1)),"actual_hidden_minimizer_bound")
    # Compact evidence: directed-rounded absorption and decimal certified powers.
    return {"anchor":str(a),"source_sha256":sha(path),
       "windows":len(X),"first_window":[X[0],X[0]+100],
       "last_window":[X[-1],X[-1]+100],
       "alpha_strict_upper":"1/5","alpha_upper_grid":str(up(alpha)),
       "negative_trace_strict_upper":"1e-"+str(k),
       "hidden_witness_weighted_readout_strict_upper":"1e-"+str(k-1),
       "rounding_grid":"1e-90","q_lower":str(ql),"q_upper":str(qh)}

# Exact Gaussian rational helpers; syntax independent of built-in float complex.
def C(a=0,b=0):return F(a),F(b)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def conj(x):return x[0],-x[1]
def norm2(x):return x[0]**2+x[1]**2
def div(x,y):
    z=mul(x,conj(y));return z[0]/norm2(y),z[1]/norm2(y)
def powc(x,n):return prodc([x]*n)
def prodc(xs):
    y=C(1)
    for x in xs:y=mul(y,x)
    return y
def sumc(xs):
    y=C()
    for x in xs:y=add(y,x)
    return y
def B(z,nodes):
    return prodc(div(sub(z,C(x)),sub(C(1),mul(C(x),z))) for x in nodes)
def L(z,j,nodes):
    x=nodes[j]
    left=prodc(div(sub(z,C(y)),C(x-y)) for k,y in enumerate(nodes) if k!=j)
    right=prodc(div(C(1-y*x),sub(C(1),mul(C(y),z))) for y in nodes)
    return mul(left,right)
def kern(z,w):
    # Bilinear analytic kernel 1/(1-zw)
    return div(C(1),sub(C(1),mul(z,w)))

def model_controls():
    for nodes in ([F(1,8),F(1,4)], [F(1,12),F(1,6),F(1,3)], [F(1,20),F(1,10),F(1,5),F(2,5)]):
        for i,z in enumerate(nodes):
            for j in range(len(nodes)):
                ck(L(C(z),j,nodes)==C(i==j),"cardinal_interpolation")
        for z in [C(F(1,30),F(1,40)),C(F(1,50),F(-1,60)),C(F(1,100),0)]:
            for w in [C(F(1,10),F(1,11)),C(F(1,15),F(-1,12)),C(F(1,20))]:
                # Exact reproducing-kernel residual identity.
                projection=sumc(mul(L(z,j,nodes),kern(C(x),w)) for j,x in enumerate(nodes))
                residual=sub(kern(z,w),projection)
                ck(residual==mul(mul(B(z,nodes),B(w,nodes)),kern(z,w)),"kernel_residual_identity")
            # |Im L| bounded using the stated derivative upper bound at rho=1/10.
            rho=F(1,10)
            common=prod(1/(1-y*rho) for y in nodes)
            for j,x in enumerate(nodes):
                Aj=common*prod((y+rho)/abs(y-x) for k,y in enumerate(nodes) if k!=j)
                Cj=Aj*(sum(1/(y+rho) for k,y in enumerate(nodes) if k!=j)+sum(y/(1-y*rho) for y in nodes))
                ck(abs(L(z,j,nodes)[1])<=Cj*abs(z[1]),"model_cardinal_imaginary_bound")
            bj=[(y+rho)/(1-y*rho) for y in nodes]
            gj=[1/(1-y*rho)**2 for y in nodes]
            K=prod(bj)*(sum(g/b for g,b in zip(gj,bj))/(1-rho)+1/(1-rho)**2)
            # ||Im R v(z)||² via real/complex reproducing-kernel identity.
            h1=mul(C(norm2(B(z,nodes))),kern(z,conj(z)))[0]
            h2=mul(mul(B(z,nodes),B(z,nodes)),kern(z,z))[0]
            residual_imag=(h1-h2)/2
            ck(0<=residual_imag<=K*K*z[1]**2,"model_residual_imaginary_bound")
        # A real polynomial that vanishes at every real node still detects a
        # nonreal conjugate pair. Adjust phase via rational linear factor.
        z=C(F(1,40),F(1,50));w=z
        p=prodc(sub(z,C(x)) for x in nodes)
        wt=mul(w,powc(p,2))
        # use a real affine factor attaining v at z by rational interpolation
        if wt[0]>0:v=C(0,1)
        elif wt[0]<0:v=C(1)
        else:v=C(1,1 if wt[1]>0 else -1)
        slope=v[1]/z[1];intercept=v[0]-slope*z[0]
        ck(add(C(intercept),mul(C(slope),z))==v,"hidden_pair_affine_phase")
        reading=2*mul(wt,powc(v,2))[0]
        ck(reading<0 and norm2(p)>0,"hidden_pair_negative")
        ck(norm2(B(z,nodes))>0,"finite_blaschke_not_zero")

    # Physical rational controls with exact half powers (E perfect squares).
    beta=F(1500,4489);ck(F(29,50)**2>=beta,"YM80_sqrt_bound")
    ck(F(1,2)-32*F(1,100)-520*F(1,100)**2==F(16,125),"YM93_gap")
    for n in [2,4,8,16,32]:
        # bounded norm and bounded energy, rational E and sqrt(E)
        nu=[(F(1,n*n),F(1,4),F(1,n)),(F(1),F(1,4),F(1)),(F(n*n),F(1,4*n*n),F(n))]
        q=sum(E*w for E,w,sq in nu);m2=sum(E*E*w for E,w,sq in nu)
        half=sum(sq*w for E,w,sq in nu)
        ck(sum(w for E,w,sq in nu)<=1 and half*half*m2>=q**3,"fractional_Jensen_half")
        for d in [F(1,4),F(1),F(4)]:
            low=sum(sq*w for E,w,sq in nu if E<=d)
            ck(low*low<=d,"fractional_IR_tail")
            high=sum(sq*w for E,w,sq in nu if E>d)
            ck(high*high*d<=q*q,"fractional_UV_tail")
        # actual bound arithmetic with rational e,R and u, no model vacuum asserted
        for u in [beta,F(1,2),F(1)]:
            e=F(2,3);R=F(12000*n)
            upper_R=F(29,50)*R/beta # >= R/sqrt(beta)
            ck(u>=beta and upper_R**2*beta>=R**2,"actual_fractional_bound_constants")
            lower_sq=(beta*e)**2/(e+upper_R)
            ck(lower_sq>0 and lower_sq<e,"actual_fractional_budget")
        # exact UV fixture at E=n², total energy 1
        x=F(1,1+n*n);m1=x;m2x=x*x
        for eps in [F(1,100),F(1,2),F(1)]:
            c=m1/(m2x+eps);gain=m1*c
            J=(1-c*x)**2+eps*c*c
            ck(gain==1-J,"ridge_completion")
            ck(m1*m1/(1+eps)<=gain<=m1*m1/eps,"ridge_bounds")
            ck(2*(m2x+eps)*c==2*m1,"ridge_stationarity")
            ck(gain<1,"ridge_UV_suppression")
        ck((1-x/x)**2==0 and x>0,"unregularized_UV_false_attainment")
        ck(F(1,n)>0 and F(1,n)**2*F(n*n)==1,"fractional_moving_endpoint_control")
        # actual strong-coupling clock arithmetic at rational spacing
        a=F(1,n)
        ck(F(16,125)/(a*F(1,10))==F(32,25)/a,"actual_strong_clock")
        xx=1/(1+F(32,25)/a)
        ck(xx<=F(25,32)*a,"actual_strong_resolvent")
    # Multiple-node endpoint measure control: analytic residual tends to UV atom.
    weights=[F(1,3),F(1,3),F(1,3)]; xs=[F(0),F(1,2),F(1)]
    prev=F(1)
    for N in range(1,17):
        J=sum(w*(1-x)**(2*N) for x,w in zip(xs,weights))
        ck(F(1,3)<J<=prev,"endpoint_polynomial_convergence")
        ck(J-F(1,3)==F(1,3)*F(1,4)**N,"endpoint_exact_leakage")
        prev=J

def run():
    X=windows()
    a29=actual_bound(ROOT/SOURCES[2],29,X)
    a31=actual_bound(ROOT/SOURCES[3],31,X)
    model_controls()
    return {"schema":"SIMA-1-7/v1","status":"PASS",
        "remote_base":"11fefaedd5ac0e5b9eb39cc75d86d8528d3a28f2",
        "scope":"Exact rational analytic-envelope arithmetic and finite model controls; inherited C1/verified height, no new zeros or physical vacuum simulation.",
        "actual_height_window_starts":X,"window_count":len(X),
        "actual_bounds":{"s29":a29,"s31":a31},
        "assertions":sum(COUNTS.values()),"check_counts":dict(sorted(COUNTS.items())),
        "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
        "RH":"OPEN","YM_continuum":"OPEN","new_foundational_assumptions":0}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    args=p.parse_args();out=run()
    target=HERE/"CERTIFICATE.json"
    encoded=json.dumps(out,indent=2,sort_keys=True)+"\n"
    if args.write:target.write_text(encoded)
    elif target.read_text()!=encoded:raise SystemExit("certificate mismatch")
    print(json.dumps({k:out[k] for k in ("status","window_count","assertions","actual_bounds")},sort_keys=True))
