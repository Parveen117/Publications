#!/usr/bin/env python3
"""SCC exact fraction controls, pinned arithmetic-envelope replay; RH open."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-infinite-depth-absorption"
spec=importlib.util.spec_from_file_location("sida_exact",BASE/"verify.py")
sida=importlib.util.module_from_spec(spec);spec.loader.exec_module(sida)
C,L,mul,powc,norm2=sida.C,sida.L,sida.mul,sida.powc,sida.norm2
COUNT=Counter()

def ck(ok,label):
    if not ok:raise AssertionError(label)
    COUNT[label]+=1

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mat(a):return [[F(v) for v in row] for row in a]
def eye(n):return mat([[int(i==j) for j in range(n)] for i in range(n)])
def diag(a):return [[v if i==j else F(0) for j in range(len(a))] for i,v in enumerate(a)]
def tr(a):return list(map(list,zip(*a)))
def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,t):return [[t*x for x in row] for row in a]
def sub(a,b):return add(a,scale(b,-1))
def mm(a,b):return [[sum(x*y for x,y in zip(r,s)) for s in tr(b)] for r in a]
def block(a,b,c,d):return [r+s for r,s in zip(a,b)]+[r+s for r,s in zip(c,d)]
def inv(a):
    n=len(a);r=[x+y for x,y in zip(mat(a),eye(n))]
    for j in range(n):
        p=next(k for k in range(j,n) if r[k][j]);r[j],r[p]=r[p],r[j]
        p=r[j][j];r[j]=[x/p for x in r[j]]
        for k in range(n):
            if k!=j:
                p=r[k][j];r[k]=[x-p*y for x,y in zip(r[k],r[j])]
    return [row[n:] for row in r]
def det2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def scalar_controls():
    X=mat([[0,1],[1,0]]);J=mat([[0,-1],[1,0]]);I=eye(2)
    ck(mm(X,X)==I and det2(X)==-1 and mm(mm(X,J),X)==scale(J,-1),"axis_swap")
    plus=scale(add(I,X),F(1,2));minus=scale(sub(I,X),F(1,2))
    ck(mm(plus,plus)==plus and mm(minus,minus)==minus and add(plus,minus)==I,"diagonal_projectors")
    ck(mm(plus,minus)==mat([[0,0],[0,0]]) and mm(X,minus)==scale(minus,-1),"odd_orientation")
    for a,b,c in [(F(2),F(1),F(5)),(F(3),F(-2),F(4)),(F(1),F(0),F(1))]+[(F(1),1-F(1,n),F(1)) for n in [2,10,100,1000,10**6]]:
        delta=a*c-b*b;H=mat([[a,b],[b,c]])
        post=scale(mm(mm(J,inv(H)),tr(J)),-1)
        ck(post==scale(H,-1/delta) and det2(post)==1/delta,"post_hessian")
        ck(scale(mm(mm(J,inv(post)),tr(J)),-1)==H,"double_legendre_involution")
        a1,b1,c1=post[0][0],post[0][1],post[1][1];d1=det2(post)
        for T,V in [(F(2),F(3)),(F(7,3),F(5,4))]:
            cv,cp,ks,kt=T/a,T*c/delta,V*c,V*delta/a
            cv1,cp1,ks1,kt1=V/a1,V*c1/d1,T*c1,T*d1/a1
            ck((cv1,cp1,ks1,kt1)==(-kt,-ks,-cp,-cv),"signed_caloric_mechanical_exchange")
            ck(cp/cv==ks/kt==cp1/cv1==ks1/kt1,"reciprocal_capacity_ratio")
            ck(1-cv/cp==1-cv1/cp1==b*b/(a*c),"coupling_invariance")
            # Actual potential values from arbitrary shifted quadratic source.
            S,P=F(4,3),F(9,5);U=F(7,8)
            Hent,Fpot,G=U+P*V,U-T*S,U+P*V-T*S
            U1,T1,V1,S1,P1=G,V,T,P,S
            ck((U1+P1*V1,U1-T1*S1,U1+P1*V1-T1*S1)==(Hent,Fpot,U),
               "potential_exchange")
        if a==c==1 and b>0:
            ck(1/delta>1/(2*(1-b)) and delta>0,"flat_stable_no_uniform_gap")
    for A in [F(0),F(1,100),F(1,10),F(1),F(7),F(10**8)]:
        eta=A/(1+A);Z=1/(1-eta*eta)
        ck(0<=eta<1 and 1-eta==1/(1+A),"saturation_formula")
        ck(Z==(1+A)**2/(1+2*A)==1+A*A/(1+2*A),"capacity_formula")
        H=mat([[1,eta],[eta,1]])
        post=scale(mm(mm(J,inv(H)),tr(J)),-1)
        ck(post==scale(H,-Z),"balanced_dual_inverse")
        ck(mm(mm(X,H),X)==H,"balanced_swap_invariance")
        ck(mm(mm(X,mat([[1,A],[A,1]])),X)==mat([[1,A],[A,1]]),"raw_swap_invariant")
        if A>1:ck(det2(mat([[1,A],[A,1]]))<0,"raw_exchange_not_positive")

def pair_rows(xs,zs,kaps):
    # Store weighted pair Gram as K*G (similar to symmetric sqrt(K)*G*sqrt(K));
    # no square roots or numerical eigenvalue comparisons.
    ds=[[L(z,j,xs)[1] for j in range(len(xs))] for z in zs]
    w=xs
    p=[[sum(x*y/t for x,y,t in zip(r,s,w)) for s in ds] for r in ds]
    D=[[sum(k*d[i]*d[j] for k,d in zip(kaps,ds)) for j in range(len(xs))] for i in range(len(xs))]
    return p,D,w

def model_controls():
    # Distinct synthetic conjugate pairs, not zeros of zeta. At each fixed
    # power, the source stays narrow and pairs remain distinct.
    z0=[C(F(1,8),F(1,64)),C(F(1,10),F(1,80))]
    w0=[C(F(1,10**12),F(1,8*10**12)),C(F(1,10**12),F(1,8*10**12))]
    out={}
    for n in [1,2,3]:
        z=[powc(p,n) for p in z0];w=[mul(t,powc(p,n-1)) for p,t in zip(z0,w0)]
        kap=[2*norm2(t)/t[0] for t in w]
        ck(z[0]!=z[1] and all(p[1]>0 for p in z) and all(t[0]>0 for t in w),"synthetic_distinct_narrow_pairs")
        for N in [2,3,4,6,8,10,12]:
            xs=[F(1,4*2**j)**n for j in range(1,N+1)]
            p,D,ww=pair_rows(xs,z,kap)
            trace=kap[0]*p[0][0]+kap[1]*p[1][1]
            determinant=kap[0]*kap[1]*det2(p)
            ck(trace>0 and determinant>=0,"synthetic_pair_gram_psd")
            # For positive eigenvalues lambda_min>=det/trace.
            if N==12:
                ck(determinant>trace,"synthetic_two_modes_capacity_above_one")
                ck(determinant>0,"synthetic_two_independent_modes")
            # Trace of W^-1 D equals the trace of the pair Gram.
            ck(sum(D[j][j]/ww[j] for j in range(N))==trace,"synthetic_modal_trace")
            # tr(G²) also equal, proving characteristic polynomial for rank<=2.
            ck(sum(D[i][j]**2/(ww[i]*ww[j]) for i in range(N) for j in range(N))
                 ==trace**2-2*determinant,"synthetic_modal_second_trace")
            if N<=4:
                W=diag(ww);A=add(W,D);Ap=add(W,scale(D,2))
                H=block(A,D,D,A)
                E=eye(N);O=scale(E,0);X=block(O,E,E,O);J=block(O,scale(E,-1),E,O)
                # Unnormalized sum/difference change (not orthonormal).
                S=block(E,E,E,scale(E,-1))
                ck(mm(mm(tr(S),H),S)==scale(block(Ap,O,O,W),2),"synthetic_positive_two_leg_decomposition")
                ck(mm(mm(X,H),X)==H,"synthetic_positive_swap")
                post=scale(mm(mm(J,inv(H)),tr(J)),-1)
                ck(scale(mm(mm(J,inv(post)),tr(J)),-1)==H,"synthetic_matrix_double_legendre")
                # Generalized B form A^-1 D is similar to whitened B.
                b=mm(inv(A),D);G=mm(inv(W),D)
                ck(b==mm(inv(add(E,G)),G),"synthetic_generalized_coupling")
                Z=inv(sub(E,mm(b,b)))
                ck(mm(Z,sub(E,mm(b,b)))==E,"synthetic_operator_reciprocal")
                ck(Z==mm(mm(add(E,G),add(E,G)),inv(add(E,scale(G,2)))),"synthetic_operator_capacity")
        out[str(n)]={"depth":12,"two_independent_capacity_modes_gt_1":True}
    return out

SOURCES=[
 "papers/shunya-infinite-depth-absorption/THEOREM.md",
 "papers/shunya-infinite-depth-absorption/verify.py",
 "papers/shunya-infinite-depth-absorption/CERTIFICATE.json",
 "papers/native-thermodynamic-curvature/THEOREM.md",
 "papers/thermo-compass-foundations/THEOREM.md",
 "RH_SHUNYA_POTENTIAL.md",
 "papers/native-relational-zero-coherence/THEOREM.md",
]

def actual():
    old=json.loads((BASE/"CERTIFICATE.json").read_text())
    replay=sida.run()
    ck(old==replay,"actual_SIDA_exact_replay")
    out={}
    for s in ["s29","s31"]:
        d=replay["actual_bounds"][s]
        A=F(d["base_capacity_strict_upper"])
        ck(A==F(1,10),"actual_164_relative_capacity_bound")
        eta=A/(1+A);gap=1-eta;Z=1/(1-eta*eta)
        ck((eta,gap,Z)==(F(1,11),F(10,11),F(121,120)),"actual_164_cut_capacity_bounds")
        out[s]={"eta_strict_upper":str(eta),"gap_strict_lower":str(gap),"C_strict_upper":str(Z)}
    return out,replay["new_assertions"],replay["actual_predecessor_envelope_assertions"]

def run():
    bounds,prior,older=actual()
    scalar_controls();models=model_controls()
    return {"schema":"SCC-1-7/v1","status":"PASS",
            "remote_base":"d78cc358b60f1190f51f6b0977636ac849e08df4",
            "actual_164_bounds":bounds,"synthetic_multi_pair_controls":models,
            "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
            "SIDA_replayed_assertions":prior,"SIMA_actual_replayed_assertions":older,
            "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
            "scope":"Exact rational adapters and synthetic controls; actual inherited prime-Gamma envelope. Infinite results analytic, no new ordinates.",
            "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({k:r[k] for k in ["status","new_assertions","SIDA_replayed_assertions","SIMA_actual_replayed_assertions","actual_164_bounds","synthetic_multi_pair_controls"]}))
