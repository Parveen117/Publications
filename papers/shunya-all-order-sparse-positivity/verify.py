"""Exact finite SASP verification. Optional --fresh-source replays frozen native prime–Gamma adapter.
Analytic all-order, asymptotic and energy results are not certified by finite checks.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from math import comb
import argparse, hashlib, json, subprocess

counts=Counter()
def ck(ok,group):
    if not ok:
        raise ValueError(f"{group} failed at {counts[group]}")
    counts[group]+=1

def add(x,y):
    return x[0]+y[0],x[1]+y[1]
def mul_real(x,r):
    return (x[0]*r,x[1]*r) if r>=0 else (x[1]*r,x[0]*r)
def overlap(x,y):
    return max(x[0],y[0])<=min(x[1],y[1])
def contains(x,y):
    return x[0]<=y[0]<=y[1]<=x[1]
def diffbox(a,j,r):
    lo=hi=F(0)
    for k in range(r+1):
        q=mul_real(a[j+k],(-1)**k*comb(r,k))
        lo+=q[0];hi+=q[1]
    return lo,hi

# Gaussian rational helpers for finite synthetic records and exact geometry.
def C(x=0,y=0):
    return F(x),F(y)
Z=C();O=C(1)
def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sub(x,y):
    return x[0]-y[0],x[1]-y[1]
def scale(x,r):
    return x[0]*r,x[1]*r
def norm2(x):
    return x[0]**2+x[1]**2
def div(x,y):
    return scale(mul(x,(y[0],-y[1])),1/norm2(y))
def power(x,n):
    z=O
    while n:
        if n&1:z=mul(z,x)
        n//=2;x=mul(x,x)
    return z
def sumc(xs):
    z=Z
    for x in xs:z=add(z,x)
    return z

def deck(atoms,N):
    # Precompute powers to keep exact large degrees cheap.
    ps=[]
    for v,w in atoms:
        q=sub(O,v)
        a=[O]; b=[O]
        for _ in range(N):
            a.append(mul(a[-1],v));b.append(mul(b[-1],q))
        ps.append((w,a,b))
    out=[]
    for k in range(N+1):
        z=scale(sumc(mul(w,mul(a[k],b[N-k])) for w,a,b in ps),comb(N,k))
        ck(z[1]==0,"model_real_deck")
        out.append(z[0])
    return out

def reexecute_source(root):
    js="""
const source=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const j=source.sourceLayers(29,31);
const interval=x=>[x.lo.toString(),x.hi.toString()];
const out={source:"native-infinite-layer-cut/source_layers.cjs",s:j.s,a:j.a.toString(),degree:j.degree,q0:interval(j.q0),moments:j.moments.map(interval),cutoff:j.components.euler.cutoff,retained_prime_count:j.components.euler.retained_prime_count,last_retained_prime:j.components.euler.last_retained_prime,protocol:j.protocol};
console.log(JSON.stringify(out,null,2));
"""
    out=subprocess.run(["node","-e",js],cwd=root,check=True,capture_output=True,text=True)
    return json.loads(out.stdout)

def replay(fresh_source=False):
    here=Path(__file__).resolve().parent
    path=here/"ACTUAL_MOMENTS.json"
    body=path.read_bytes()
    digest=hashlib.sha256(body).hexdigest()
    ck(digest=="ece1c96809b3735a43f6f51156f81bff2fdd20d43be8473d3367a4216b7db810","fresh_source_deck_digest")
    data=json.loads(body)
    ck(data["s"]==29 and data["a"]=="3249/4" and data["degree"]==31 and len(data["moments"])==32,"fresh_source_anchor_and_degree")
    ck(data["cutoff"]==4096 and data["retained_prime_count"]==564 and data["last_retained_prime"]==4093,"actual_prime_cutoff")
    ck(data["protocol"]["rounding_decimal_places"]==110,"native_interval_precision")
    if fresh_source:
        if reexecute_source(here.parents[1])!=data:
            raise ValueError("native source reexecution differs")
    oldp=here.parent/"lambda-tower-necessity"/"ILC_SOURCE_INTERVALS.json"
    oldbody=oldp.read_bytes()
    oldhash=hashlib.sha256(oldbody).hexdigest()
    ck(oldhash=="4e184a4f7d8bc12a41e6bfe96cf7b97eb32bbc17cf362c2cbfa12ea6c9ba4fb3","frozen_old_source_digest")
    old=json.loads(oldbody)
    c=[tuple(map(F,x)) for x in data["moments"]]
    qc=tuple(map(F,data["q0"]))
    ck(qc[0]>F(1,100) and qc[1]<F(1,2),"actual_q0_positive")
    ck(overlap(qc,tuple(map(F,old["q0"]))),"old_q0_overlap")
    for k,x in enumerate(old["moments"]):
        ck(overlap(c[k],tuple(map(F,x))),"old_moment_overlap")
    actual_counts={}
    new=0
    for n in range(1,33):
        a=c[n-1::n]
        count=0
        for j in range(len(a)):
            for r in range(len(a)-j):
                lo,hi=diffbox(a,j,r)
                ck(0<lo<=hi,"actual_sparse_positive_sign")
                count+=1
                if n*(j+r+1)-1>=16:new+=1
        actual_counts[str(n)]=count
        prior=None
        for N in range(len(a)):
            row=[mul_real(diffbox(a,k,N-k),comb(N,k)) for k in range(N+1)]
            total=(sum(x[0] for x in row),sum(x[1] for x in row))
            ck(contains(total,a[0]),"actual_deck_total_interval")
            if prior is not None:
                for k in range(N):
                    merged=add(mul_real(row[k],F(N-k,N)),mul_real(row[k+1],F(k+1,N)))
                    ck(overlap(merged,prior[k]),"actual_deletion_interval_overlap")
            prior=row
    ck(sum(actual_counts.values())==857 and new==637,"fresh_sparse_count")
    # Synthetic on-line bank and complex bank with exact K=5/4.
    pos=[(C(F(1,4)),C(F(1,4))),(C(F(3,4)),C(F(3,4)))]
    v=C(F(1,2),F(3,8)); vc=C(F(1,2),-F(3,8))
    mixed=[(v,v),(vc,vc),(C(F(1,4)),C(F(1,4)))]
    synthetic=[]
    for label,atoms in (("real",pos),("nonreal",mixed)):
        b0=sumc(w for v,w in atoms)[0]
        last=None;negative_degrees=0; trace=[]
        for N in range(0,37):
            d=deck(atoms,N)
            total=sum(d)
            V=sum(abs(x) for x in d)
            L=sum(max(F(0),-x) for x in d)
            ck(total==b0 and 2*L==V-b0,"exact_total_and_negative_mass")
            if last is not None:
                z=F(0)
                for k,prev in enumerate(last):
                    A=F(N-k,N)*d[k]; B=F(k+1,N)*d[k+1]
                    ck(A+B==prev,"exact_stochastic_deletion")
                    z+=abs(A)+abs(B)-abs(A+B)
                ck(z==V-sum(abs(x) for x in last)>=0,"exact_variation_ledger")
            if label=="real":
                ck(V==b0 and L==0,"real_deck_constant")
            else:
                K=F(5,4)
                ck(V <= F(3,2)*K**N,"ellipse_upper_bound")
                if L>0:
                    negative_degrees+=1
                    ck(V>b0,"negative_mass_nonzero")
                # Exact phase alignment for v; |v|=|1-v|=5/8.
                zeta=div(sub(O,v),v)
                ck(norm2(zeta)==1,"exact_alignment_phase")
                lam=add(sub(O,v),mul(zeta,v))
                ck(norm2(lam)==K*K,"ellipse_alignment")
                p=sumc(scale(power(zeta,k),value) for k,value in enumerate(d))
                direct=sumc(mul(w,power(add(sub(O,u),mul(zeta,u)),N)) for u,w in atoms)
                ck(p==direct and norm2(p)<=V*V,"phase_polynomial_exact")
                if N>=8:
                    ck(norm2(p)>=K**(2*N)/16,"modeled_exponential_lower")
            if N in (0,4,8,12,20,28,36):
                trace.append({"N":N,"V":str(V),"L":str(L)})
            last=d
        if label=="nonreal":
            ck(negative_degrees>0,"negative_model_eventual_negative")
        synthetic.append({"kind":label,"exact_trace":trace,"negative_degrees":negative_degrees})
    # Actual algebraic expressions, checked on declared rational modal fixtures.
    for a in map(F,("3249/4","900","1600","10000")):
        for gamma in map(F,("2","7","14","100","3000000000001")):
            for delta in map(F,("-2/5","-1/4","0","1/4","2/5")):
                mu=power(C(gamma,-delta),2)
                u=div(C(a),add(C(a),mu))
                H=a+gamma*gamma+delta*delta
                den=norm2(add(C(a),mu))
                K2=H*H/den
                ck(K2==1+4*a*delta*delta/den,"ellipse_radial_identity")
                ck(K2==1/(1-4*a*delta*delta/H**2),"lambda_cosh_squared")
                ck(1<=K2<=(1+2/a)**2,"moving_anchor_bound")
                if delta:
                    ck(K2>1,"negative_finite_anchor_nonzero")
                for t in map(F,("-2","-1/3","-1/100","0","1/100","1/3","2")):
                    # t=tan(phi/2) exactly; no transcendental numerical test
                    zeta=C((1-t*t)/(1+t*t),2*t/(1+t*t))
                    lam=add(sub(O,u),mul(zeta,u))
                    rhs=-2*(1-zeta[0])*(u[0]-norm2(u))-2*zeta[1]*u[1]
                    ck(norm2(lam)-1==rhs,"exact_phase_localization_identity")
                    if norm2(lam)>1:
                        ck(abs(t)<abs(mu[1])/mu[0],"active_arc_necessary")
    T=3*10**12
    ck(F(3249,4)/(2*T**4)<F(6,10**48),"inherited_height_rate_upper")
    # Explicit moving-anchor suppression test without setting delta=0.
    for N in (1,4,16,64,256,1024,4096):
        a=max(F(3249,4),F(N*N))
        mu=power(C(7,F(-1,4)),2)
        K2=(a+F(49)+F(1,16))**2/norm2(add(C(a),mu))
        ck(K2>1 and K2<=(1+2/a)**2,"negative_moving_anchor_masks_nonzero")
    # Exact arithmetic of exponents in the high-order wedge proof.
    for n in (1,2,3,5,8,16,31):
        beta=F(1,2*(2*n+1))
        alpha=(F(1,2*n+1)+(1-beta)/(2*n))/2
        ck(beta<alpha and alpha<F(1,2*n) and (2*n+1)*alpha>1 and 1-2*n*alpha>beta,"joint_wedge_exponent")
    return {"status":"PASS","scope":"Finite exact rational controls and fresh outward prime–Gamma intervals; no actual new zero, all-order positivity, infinite asymptotic or RH verification.",
            "actual_source_sha256":digest,"old_source_sha256":oldhash,
            "actual_sparse_checks_by_depth":actual_counts,"actual_sparse_total":sum(actual_counts.values()),
            "new_sparse_signs":new,"counts":dict(sorted(counts.items())),
            "total":sum(counts.values()),
            "negative_controls":sum(v for k,v in counts.items() if k.startswith("negative_")),
            "synthetic_model_traces":synthetic}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    p.add_argument("--fresh-source",action="store_true")
    args=p.parse_args()
    out=replay(args.fresh_source)
    path=Path(__file__).with_name("CERTIFICATE.json")
    if args.check:
        if json.loads(path.read_text())!=out:
            raise ValueError("certificate mismatch")
    else:
        path.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({k:out[k] for k in ("status","actual_sparse_total","new_sparse_signs","total","negative_controls","counts")},sort_keys=True))
