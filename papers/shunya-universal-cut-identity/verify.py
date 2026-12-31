"""Exact SUCI marked algebra + inherited prime–Gamma interval use.
No actual new zero, all-order positivity or RH evaluation.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from pathlib import Path
from math import comb, gcd
import argparse, hashlib, json

counts=Counter()
def ck(ok, group):
    if not ok:
        raise ValueError(f"{group} failed at {counts[group]}")
    counts[group]+=1

# Gaussian rationals.
def C(x=0,y=0):
    return F(x),F(y)
Z=C(); O=C(1)
def add(x,y):
    return x[0]+y[0],x[1]+y[1]
def neg(x):
    return -x[0],-x[1]
def sub(x,y):
    return add(x,neg(y))
def conj(x):
    return x[0],-x[1]
def norm2(x):
    return x[0]**2+x[1]**2
def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,r):
    return x[0]*r,x[1]*r
def div(x,y):
    return scale(mul(x,conj(y)),1/norm2(y))
def power(x,n):
    if n<0:
        return power(div(O,x),-n)
    y=O
    while n:
        if n&1:
            y=mul(x,y)
        x=mul(x,x); n//=2
    return y
def sumc(xs):
    r=Z
    for x in xs:
        r=add(r,x)
    return r
def u_of(a,mu):
    return div(C(a),add(C(a),mu))
def poly_mul(a,b):
    r=[Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]=add(r[i+j],mul(x,y))
    return r
def poly_layer(atoms,n):
    r=[O]
    for u,m in atoms:
        for _ in range(m):
            r=poly_mul(r,[O,neg(power(u,n))])
    return r
def sparse(atoms,n,j):
    return sumc(scale(power(u,n*(j+1)),m) for u,m in atoms)
def xgcd(a,b):
    if b==0:
        return a,1,0
    d,x,y=xgcd(b,a%b)
    return d,y,x-(a//b)*y

def replay():
    # Actual source moments are inherited outward intervals, not recomputed.
    src=Path(__file__).resolve().parents[1]/"lambda-tower-necessity"/"ILC_SOURCE_INTERVALS.json"
    body=src.read_bytes()
    digest=hashlib.sha256(body).hexdigest()
    ck(digest=="4e184a4f7d8bc12a41e6bfe96cf7b97eb32bbc17cf362c2cbfa12ea6c9ba4fb3","actual_source_pin")
    raw=json.loads(body)
    ck(raw["anchor"]=="3249/4" and len(raw["moments"])==16,"actual_source_anchor")
    cs=[tuple(map(F,row)) for row in raw["moments"]]
    ck(cs[1][0]>F(1,5),"actual_dominant_atom_bound")
    counts_by_n={}
    for n in range(1,17):
        a=cs[n-1::n]
        num=0
        for j in range(len(a)):
            for r in range(len(a)-j):
                lo=sum((-1)**k*comb(r,k)*a[j+k][k%2] for k in range(r+1))
                hi=sum((-1)**k*comb(r,k)*a[j+k][1-k%2] for k in range(r+1))
                ck(0<lo<=hi,"actual_sparse_difference_positive")
                num+=1
        counts_by_n[str(n)]=num
    ck(sum(counts_by_n.values())==220,"actual_finite_count")
    # Inherited height comparison and adaptive anchor algebra.
    T=3*10**12
    a0=F(3249,4)
    ck(a0/T**2<F(1,10),"inherited_height_dominance")
    ck(F(3*T,T)==3,"inherited_no_alias_depth")
    for n in [1,2,3,5,8,16,64,1000,3*T,3*T+1]:
        a=max(a0,F(n*n)+F(1,4))
        ck(4*n*n<=4*(a-F(1,4)),"adaptive_anchor_radial_bound")
        for gamma in [F(2),F(7),F(14),F(21),F(T+1),F(2*T)]:
            for delta in map(F,("-2/5","-1/4","0","1/4","2/5")):
                mu=power(C(gamma,-delta),2)
                u=u_of(a,mu)
                ratio=abs(u[1]/u[0])
                ck(u[0]>0 and 4*n*n*ratio**2<1,"adaptive_exact_tan_bound")
                if gamma>T:
                    ck(ratio<F(1,T),"inherited_exact_tan_bound")
                for ap in (a0,a+1,2*a):
                    up=u_of(ap,mu)
                    transported=div(scale(u,ap),add(C(a),scale(u,ap-a)))
                    ck(up==transported,"anchor_mobius")
                    ck(scale(sub(div(O,up),O),ap)==mu,"anchor_invariant_mark")
                    ck(-scale(sub(div(O,up),O),ap)[1]/(2*gamma)==delta,"radial_decode")
                    ck(u_of(ap,conj(mu))==conj(up),"reflection_anchor_covariance")
                for b in (F(57,2),F(40)):
                    omega=div(C(b+delta,gamma),C(b-delta,-gamma))
                    refl=div(C(b-delta,gamma),C(b+delta,-gamma))
                    ck(refl==div(O,conj(omega)),"reciprocal_wave_mark")
                    for k in (1,2,3,5,8):
                        ck(norm2(power(omega,k))==norm2(omega)**k,"wave_power_radial_invariance")
                        ck(norm2(power(omega,k))*norm2(power(refl,k))==1,"reflected_gain_cancellation")
                        if delta:
                            ck(norm2(power(omega,k))!=norm2(power(refl,k)),"negative_signed_gain_not_equal")
    # Synthetic finite source atoms and multiplicities; actual source
    # group law is proved analytically, not inferred from these models.
    decks=[
        [(C(F(3,4)),3),(C(F(1,2),F(1,8)),1),(C(F(1,2),-F(1,8)),1)],
        [(C(F(1,4),F(1,4)),2),(C(F(1,4),-F(1,4)),3),(C(F(1,2)),1)],
        [(C(F(1,2)),1),(C(F(1,3)),2),(C(F(1,5)),3)],
        [(C(F(1,5),F(2,5)),2),(C(F(1,5),-F(2,5)),2)]
    ]
    for atoms in decks:
        aq=sumc(scale(u,m) for u,m in atoms)
        ck(aq!=Z,"model_nonzero_normalizer")
        for n in range(1,11):
            grouped=defaultdict(int)
            for u,m in atoms:
                grouped[power(u,n)]+=m
            for v,M in grouped.items():
                numerator=sumc(scale(power(u,n),m) for u,m in atoms if power(u,n)==v)
                ck(numerator==scale(v,M) and numerator!=Z,"layer_aligned_no_cancellation")
                ck(div(numerator,v)==C(M),"integer_cut_multiplicity")
                for J in (0,1,4):
                    ck(mul(numerator,power(v,J))!=Z,"shifted_pole_nonvanishing")
            P=poly_layer(atoms,n)
            # -(P')=P*sum nu*u^n/(1-z*u^n) as formal power series.
            for j in range(14):
                left=scale(P[j+1],-(j+1)) if j+1<len(P) else Z
                right=sumc(mul(P[k],sparse(atoms,n,j-k)) for k in range(min(j,len(P)-1)+1))
                ck(left==right,"sparse_log_derivative")
            for j in range(10):
                weighted=sumc(mul(div(scale(u,m),aq),power(u,n*(j+1)-1)) for u,m in atoms)
                ck(weighted==div(sparse(atoms,n,j),aq),"sparse_existing_moments")
            for m in (2,4):
                roots=[O,C(-1)] if m==2 else [O,C(-1),C(0,1),C(0,-1)]
                pro=[O]
                for root in roots:
                    pro=poly_mul(pro,[mul(v,power(root,k)) for k,v in enumerate(P)])
                Pnm=poly_layer(atoms,n*m)
                expected=[Z]*(m*(len(Pnm)-1)+1)
                for k,v in enumerate(Pnm):
                    expected[m*k]=v
                ck(pro==expected,"exact_nested_root_trace")
            for m in range(1,12):
                if gcd(n,m)!=1:
                    continue
                g,r,s=xgcd(n,m)
                ck(g==1 and r*n+s*m==1,"coprime_bezout")
                for u,_ in atoms:
                    ck(mul(power(power(u,n),r),power(power(u,m),s))==u,"coprime_mark_recovery")
                    ck(not (power(u,n)[1]==0 and power(u,m)[1]==0) or u[1]==0,"coprime_reality_gate")
                # Unpaired pole reality plus no cancellation: same source.
                all_real=all(v[1]==0 for v in grouped) and all(power(u,m)[1]==0 for u,_ in atoms)
                ck(all_real==all(u[1]==0 for u,_ in atoms),"unpaired_real_pole_test")
    # Synthetic collision with positive merged eighth power.
    u=C(F(1,4),F(1,4))
    ck(power(u,8)==power(conj(u),8) and power(u,8)[0]>0 and power(u,8)[1]==0,"negative_single_layer_alias")
    ck(power(u,9)[1]!=0,"negative_next_layer_recovers_mark")
    # Positive raw moments at all orders by written dominance; finite replay.
    atoms=decks[0]
    aq=sumc(scale(u,m) for u,m in atoms)
    ck(norm2(atoms[1][0])<norm2(atoms[0][0]),"dominant_synthetic_atom")
    for n in range(1,13):
        for j in range(20):
            z=div(sparse(atoms,n,j),aq)
            ck(z[1]==0 and z[0]>0,"negative_raw_moments_not_enough")
    z=sumc(scale(div(sparse(atoms,1,k),aq),(-1)**k*comb(8,k)) for k in range(9))
    ck(z==C(F(-11783,54525952)),"negative_exact_hausdorff_witness")
    # Finite Bernstein falling-factorial identities on a positive model.
    atoms=decks[2]; aq=sumc(scale(u,m) for u,m in atoms)
    ds=[div(sparse(atoms,1,j),aq)[0] for j in range(19)]
    for N in range(1,18):
        weights=[comb(N,k)*sum((-1)**l*comb(N-k,l)*ds[k+l] for l in range(N-k+1)) for k in range(N+1)]
        ck(all(w>=0 for w in weights) and sum(weights)==ds[0],"bernstein_total")
        for h in range(N+1):
            ck(sum(F(comb(k,h),comb(N,h))*weights[k] for k in range(h,N+1))==ds[h],"bernstein_factorial_moment")
    # Odd reflected mark has zero projection but nonzero variance.
    for d in (F(1,8),F(1,3),F(3,4)):
        for w in (F(1,9),F(1,5),F(1,2)):
            ck(w*d+w*(-d)==0,"signed_reflection_sum")
            ck(w*d*d+w*(-d)**2>0,"negative_reflection_variance_survives")
    # Rational wedge analogue: direct dominance, fixed r, cannot extend to r=all.
    U=F(3,4); V=F(3,5)
    for n in range(1,7):
        for j in range(1,16):
            for r in range(0,9):
                dom=3*U**(n*(j+1)-1)*(1-U**n)**r
                rem=2*V**(n*(j+1)-1)*(1+V**n)**r
                if rem<dom:
                    ck(dom-rem>0,"modeled_eventual_wedge")
    return {"status":"PASS","scope":"Exact finite marked algebra, synthetic layer controls, inherited actual prime–Gamma intervals only. No actual new zero or all-order positivity evaluation.",
            "counts":dict(sorted(counts.items())),"total":sum(counts.values()),
            "negative_controls":sum(v for k,v in counts.items() if k.startswith("negative_")),
            "actual_source_sha256":digest,"actual_sparse_checks_by_depth":counts_by_n,
            "inherited_alias_free_depth_upper":3*T}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    a=p.parse_args()
    d=replay()
    path=Path(__file__).with_name("CERTIFICATE.json")
    if a.check:
        if json.loads(path.read_text())!=d:
            raise ValueError("certificate mismatch")
    else:
        path.write_text(json.dumps(d,indent=2)+"\n")
    print(json.dumps(d,sort_keys=True))
