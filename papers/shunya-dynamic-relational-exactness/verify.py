#!/usr/bin/env python3
"""SDRE: exact local collision recovery; fresh actual prime–Gamma intervals."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import factorial,isqrt
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE=ROOT/"papers/shunya-continuous-self-recognition"
spec=importlib.util.spec_from_file_location("scsr_exact",BASE/"verify.py")
scsr=importlib.util.module_from_spec(spec);spec.loader.exec_module(scsr)
C,add,sub,mul,div,conj,norm2,powc,scale,sumc=(getattr(scsr,k) for k in
    ["C","add","sub","mul","div","conj","norm2","powc","scale","sumc"])
COUNT=Counter()
def ck(ok,key):
    if not ok:raise AssertionError(key)
    COUNT[key]+=1
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def B(p,T):return scsr.B(p,T)
def upper(x):return scsr.upper(x)
def box(x):return tuple(map(F,x))
def overlap(x,y):return max(x[0],y[0])<=min(x[1],y[1])

def fresh():
    js="""
const S=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const iv=x=>[x.lo.toString(),x.hi.toString()];
const out=[];
for(const cutoff of [1024,2048]){
  const j=S.sourceLayers(33,7,{cutoff});
  out.push({s:j.s,a:j.a.toString(),degree:j.degree,q:iv(j.q0),moments:j.moments.map(iv),
    cutoff:j.components.euler.cutoff,count:j.components.euler.retained_prime_count,
    last:j.components.euler.last_retained_prime,protocol:j.protocol});
}
console.log(JSON.stringify(out));
"""
    return json.loads(subprocess.run(["node","-e",js],cwd=ROOT,check=True,
               capture_output=True,text=True).stdout)

def actual():
    old=scsr.run()
    ck(old==json.loads((BASE/"CERTIFICATE.json").read_text()),"frozen_SCSR_full_replay")
    T=3*10**12;data=fresh();a=F(4225,4)
    ck([r["cutoff"] for r in data]==[1024,2048],"actual_two_cutoffs")
    for d in data:
        p=[n for n in range(2,d["cutoff"]+1) if all(n%i for i in range(2,isqrt(n)+1))]
        ck(d["s"]==33 and F(d["a"])==a and d["degree"]==7 and len(d["moments"])==8,
           "new_actual_anchor_degree")
        ck(len(p)==d["count"] and p[-1]==d["last"],"new_actual_prime_enumeration")
        ck(d["protocol"]["rounding_decimal_places"]==110,"actual_outward_precision")
    ck(data[0]["count"]==172 and data[1]["count"]==309,"actual_cutoff_prime_counts")
    q0,q1=map(lambda d:box(d["q"]),data)
    ck(overlap(q0,q1) and min(q0[0],q1[0])>0,"actual_new_q_overlap")
    for x,y in zip(data[0]["moments"],data[1]["moments"]):
        ck(overlap(box(x),box(y)) and min(box(x)[0],box(y)[0])>0,"actual_new_moment_overlap")
    # Every interval is outward; using the intersection is allowed by proven overlap.
    anchors={"s33":(a,(max(q0[0],q1[0]),min(q0[1],q1[1])))}
    for s,x in old["actual_fresh_baseline_and_envelopes"].items():
        anchors[s]=(F((2*int(s[1:])-1)**2,4),box(x["q_interval"]))
    out={}
    for name,(b,q) in sorted(anchors.items()):
        Llo=b*(q[0]-B(2,T));Lhi=b*q[1]
        rlo=b*q[0];rhi=b*q[1]+b*B(4,T)/2
        ck(0<Llo<=Lhi and 0<rlo<=rhi,"actual_positive_seam_and_total_bounds")
        ck(Llo>F(1) and q[0]-B(2,T)>0,"actual_seam_nonzero_mass")
        off=b*B(2,T);e=b*B(4,T)/2
        ck(off<F(1,10**7) and e<F(1,10**33),"actual_offline_mass_and_excess")
        angles={};vels={}
        for j in range(1,5):
            A=b*B(2+j,T);V=b*B(2+3*j,T)
            ck(0<A<1 and 0<V<1,"actual_phase_velocity_envelope")
            angles[str(j)]=upper(A);vels[str(j)]=upper(V)
        out[name]={"a":str(b),"q_interval":list(map(str,q)),
            "seam_mass_interval":[str(Llo),str(Lhi)],"total_curvature_mass_interval":[str(rlo),str(rhi)],
            "off_line_mass_strict_upper":upper(off),"q_minus_line_strict_upper":upper(B(2,T)),
            "total_minus_S1_strict_upper":upper(e),
            "phase_moment_strict_upper":angles,"ordinary_angle_velocity_moment_strict_upper":vels}
    return old,out,[{"cutoff":d["cutoff"],"count":d["count"],"last":d["last"],
        "source_sha256":hashlib.sha256(json.dumps(d,sort_keys=True,separators=(",",":")).encode()).hexdigest()}
        for d in data]

def rank(A):
    A=[list(map(F,r)) for r in A];i=0;m=len(A);n=len(A[0])
    for j in range(n):
        pivot=next((k for k in range(i,m) if A[k][j]),None)
        if pivot is None:continue
        A[i],A[pivot]=A[pivot],A[i];p=A[i][j];A[i]=[x/p for x in A[i]]
        for k in range(i+1,m):
            p=A[k][j]
            if p:A[k]=[x-p*y for x,y in zip(A[k],A[i])]
        i+=1
        if i==m:break
    return i
def solve(A,b):
    A=[list(map(F,r))+[F(v)] for r,v in zip(A,b)];n=len(A)
    for i in range(n):
        pivot=next(k for k in range(i,n) if A[k][i])
        A[i],A[pivot]=A[pivot],A[i];p=A[i][i];A[i]=[x/p for x in A[i]]
        for k in range(n):
            if k==i:continue
            p=A[k][i];A[k]=[x-p*y for x,y in zip(A[k],A[i])]
    return [r[-1] for r in A]
def reconstruct(vels,weights,key):
    N=len(vels);m=[sum(w*v**j for v,w in zip(vels,weights)) for j in range(2*N+1)]
    def H(l):return [[m[i+j] for j in range(l)] for i in range(l)]
    for l in range(1,N+2):
        ck(rank(H(l))==min(l,N),key+"_hankel_rank")
    p=solve(H(N),[-m[N+i] for i in range(N)])+[F(1)]
    ck(all(sum(x*v**j for j,x in enumerate(p))==0 for v in vels),key+"_roots")
    recovered=solve([[v**j for v in vels] for j in range(N)],m[:N])
    ck(recovered==weights,key+"_weights")
    return m

def poly_mul(a,b,N):
    z=[F(0)]*(N+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<=N:z[i+j]+=x*y
    return z

def weight_series(a,c,d,nu,r,N):
    # r(a+h)/r(a) via exact binomial coefficients, no floating square roots.
    D=(a+c)**2+d*d
    z=[F(0),2*(a+c)/D,F(1,D)]
    v=[F(1)]+[F(0)]*N;term=[F(1)]+[F(0)]*N;b=F(1)
    for j in range(1,N+1):
        b*=(-F(1,2)-(j-1))/j;term=poly_mul(term,z,N)
        v=[x+b*y for x,y in zip(v,term)]
    w=[nu*r*x for x in poly_mul(v,[F(1),1/a],N)]
    p=poly_mul(poly_mul(w,w,N),[D,2*(a+c),F(1)],N)
    expected=[nu*nu*a*a,2*a*nu*nu,nu*nu]+[F(0)]*(N-2)
    ck(p==expected,"synthetic_exact_weight_series")
    return w

def collision_controls():
    a=F(3249,4);t=F(1,20);phase=C((1-t*t)/(1+t*t),2*t/(1+t*t))
    ck(norm2(phase)==1 and phase[0]>0 and phase[1]>0,"synthetic_rational_phase")
    cases=[]
    for radii,nus in [([F(1,4)],[2]),([F(1,5),F(1,7)],[2,1]),
                      ([F(1,5),F(1,7),F(1,11)],[2,3,1]),
                      ([F(1,5),F(1,7),F(1,11),F(1,13)],[1,2,3,4])]:
        N=len(radii);vels=[];weights=[];marks=[];x0=phase[0]/phase[1];series=[]
        for r,nu in zip(radii,nus):
            u=scale(conj(phase),r);mu=sub(div(C(a),u),C(a));c,d=mu
            v=1/d;w=nu*r
            ck((a+c)/d==x0 and c>0 and d!=0,"synthetic_exact_phase_collision")
            for h in [F(-2),F(0),F(1,3),F(7)]:
                x=(a+h+c)/d
                ck(x==x0+h*v and (x/v-(a+h),1/v)==mu,"synthetic_affine_inverse")
                ck(((a+h+c)/(-d),1/(-d))==(-x,-v),"synthetic_reflection_covariance")
            ck((x0/v-a,1/v)==mu and norm2(u)==r*r and w/r==nu,"synthetic_mark_and_multiplicity")
            series.append(weight_series(a,c,d,nu,r,2*N))
            marks.append(mu);vels.append(v);weights.append(w)
        ck(len(set(vels))==N,"synthetic_collision_distinct_velocities")
        m=reconstruct(vels,weights,"synthetic_collision")
        for j in range(2*N+1):
            # f_j(x)= (x-x0)^j/j!, on local support where chi=1.
            obs=[F(0)]*(2*N+1)
            for v,w in zip(vels,series):
                coeff=poly_mul(w,[F(0)]*j+[v**j/F(factorial(j))],2*N)
                obs=[x+y for x,y in zip(obs,coeff)]
            ck(all(obs[i]==0 for i in range(j)) and factorial(j)*obs[j]==m[j],
               "synthetic_local_jet_no_weight_contamination")
        cases.append({"colliding_distinct_marks":N,"local_jet_through":2*N,"recovered":True})
    # Match an entire instantaneous phase profile, incl. conjugate pair
    # masses, with different pointwise marks. Not an actual source ambiguity.
    r1,r2=F(1,5),F(1,7);r3=r1+r2
    def vel(r):
        mu=sub(div(C(a),scale(conj(phase),r)),C(a));return 1/mu[1]
    ck(r1+r2==r3 and r3<1,"synthetic_identical_snapshot_mass")
    ck(r1*vel(r1)+r2*vel(r2)!=r3*vel(r3),"synthetic_first_jet_distinguishes_snapshot")
    return cases

def seam_controls():
    a=F(3249,4);cs=[F(196),F(900),F(1369)];nus=[F(1),F(3),F(2)]
    nodes=[1/(a+c) for c in cs];weights=[v*x for v,x in zip(nus,nodes)]
    m=reconstruct(nodes,weights,"synthetic_stationary_seam")
    for j in range(len(m)):
        ck(m[j]==sum(v/(a+c)**(j+1) for v,c in zip(nus,cs)),"synthetic_line_germ_derivatives")
    for x,w,c,v in zip(nodes,weights,cs,nus):
        ck(1/x-a==c and w/x==v,"synthetic_line_poles_and_residues")
    # Both off-real pair signed sum and reciprocal cycle close without fixedness.
    x=F(20);v=F(1,3);w=F(2)
    J=lambda rec:(-rec[0],-rec[1],rec[2])
    Z=(x,v,w)
    ck(J(J(Z))==Z and J(Z)!=Z and Z[0]+J(Z)[0]==0,"synthetic_cycle_not_fixedness")

def winding_controls():
    # Exact positive-real-axis crossing index on a translated polygon.
    def winding(poly,p):
        z=[sub(C(*v),p) for v in poly];n=0
        for A,Bb in zip(z,z[1:]+z[:1]):
            if (A[1]<=0<Bb[1]) or (Bb[1]<=0<A[1]):
                q=A[0]+(Bb[0]-A[0])*(-A[1])/(Bb[1]-A[1])
                if q>0:n+=1 if A[1]<Bb[1] else -1
        return n
    marks=[(C(-2,0),2),(C(-4,1),3),(C(-4,-1),3)]
    for poly,expected in [
        ([(-3,-1),(-1,-1),(-1,1),(-3,1)],2),
        ([(-5,F(1,2)),(-3,F(1,2)),(-3,F(3,2)),(-5,F(3,2))],3),
        ([(-6,-2),(0,-2),(0,2),(-6,2)],8),
        ([(1,1),(2,1),(2,2),(1,2)],0)]:
        W=sum(n*winding(poly,p) for p,n in marks)
        ck(W==expected,"synthetic_exact_polygon_winding")
        ck(sum(n*winding(poly[::-1],p) for p,n in marks)==-W,"synthetic_winding_orientation")
    # An exact displaced pole's individual positive winding survives.
    ck(winding([(-5,F(1,2)),(-3,F(1,2)),(-3,F(3,2)),(-5,F(3,2))],marks[1][0])==1,
       "synthetic_displaced_cut_has_local_winding")

SOURCES=[
 "papers/shunya-continuous-self-recognition/THEOREM.md",
 "papers/shunya-continuous-self-recognition/verify.py",
 "papers/shunya-continuous-self-recognition/CERTIFICATE.json",
 "papers/shunya-mixed-moment-cancellation/THEOREM.md",
 "papers/native-infinite-layer-cut/source_layers.cjs",
 "papers/native-prime-innovation-window/full_source.cjs",
 "papers/native-prime-observation-closure/observation_adapter.cjs",
]
def run():
    old,bounds,new=actual();cases=collision_controls();seam_controls();winding_controls()
    return {"schema":"SDRE-1-8/v1","status":"PASS","remote_base":"73a314b5b8ab426d0327faec007afe1dd3e7e27c",
        "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
        "SCSR_replayed_assertions":old["new_assertions"],
        **{k:old[k] for k in ["SMMC_replayed_assertions","SREX_replayed_assertions",
        "SEG_replayed_assertions","SUCG_replayed_assertions","SCC_replayed_assertions",
        "SIDA_replayed_assertions","SIMA_actual_replayed_assertions"]},
        "actual_new_s33_source_replay":new,"actual_arithmetic_envelopes":bounds,
        "synthetic_collision_recovery":cases,"actual_dynamic_curvature_record":"NOT NUMERICALLY EVALUATED",
        "RH":"OPEN","radial_source_closure":"OPEN","new_foundational_assumptions":0,
        "frozen_sources_sha256":{p:sha(ROOT/p) for p in SOURCES},
        "scope":"Analytic faithful full-record representation; fresh actual prime–Gamma at s33 and inherited s29/s31; finite collision, seam and winding controls synthetic."}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    r=run();s=json.dumps(r,indent=2,sort_keys=True)+"\n";target=HERE/"CERTIFICATE.json"
    if a.write:target.write_text(s)
    elif target.read_text()!=s:raise SystemExit("certificate mismatch")
    print(json.dumps({"status":r["status"],"new_assertions":r["new_assertions"],
      "fresh_s33":r["actual_new_s33_source_replay"],
      "actual_bounds":{k:{f:v for f,v in b.items() if f not in ["q_interval","seam_mass_interval","total_curvature_mass_interval"]} for k,b in r["actual_arithmetic_envelopes"].items()},
      "synthetic_collisions":r["synthetic_collision_recovery"]}))
