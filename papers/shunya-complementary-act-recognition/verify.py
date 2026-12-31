#!/usr/bin/env python3
"""SCAR frozen-cut act controls and fresh prime-Gamma interval factors.
No actual unknown-radius contour or off-line zero is numerically evaluated.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
T=3*10**12
COUNT=Counter()
SOURCES=[
    "papers/shunya-universal-cut-identity/THEOREM.md",
    "papers/shunya-diagonal-information/THEOREM.md",
    "papers/shunya-recognition-act-exactness/THEOREM.md",
    "papers/shunya-recognition-act-exactness/CERTIFICATE.json",
    "papers/shunya-continuous-self-recognition/THEOREM.md",
    "papers/shunya-dynamic-relational-exactness/THEOREM.md",
    "papers/native-infinite-layer-cut/source_layers.cjs",
    "papers/native-common-cone-limit/native_engine/native_operator.cjs",
    "papers/native-prime-observation-closure/observation_adapter.cjs",
    "papers/native-prime-innovation-window/full_source.cjs",
    "papers/native-prime-observer-sectors/observer_adapter.cjs",
]
def ck(ok,key):
    if not ok: raise AssertionError(key)
    COUNT[key]+=1

def B(p):
    return F(p,T**(p-1))*(F(30,p-1)+F(1,(p-1)**2))

def box(x):
    return tuple(map(F,x))

def intersect(x,y):
    z=max(x[0],y[0]),min(x[1],y[1])
    ck(0<z[0]<=z[1],"actual_outward_positive_intersection")
    return z

def new_source():
    js="""
const S=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const iv=x=>[x.lo.toString(),x.hi.toString()];
const all=[];
for(const cutoff of [1024,2048]){
 const j=S.sourceLayers(37,3,{cutoff});
 all.push({s:j.s,a:j.a.toString(),degree:j.degree,q:iv(j.q0),
   moments:j.moments.map(iv),cutoff:j.components.euler.cutoff,
   count:j.components.euler.retained_prime_count,last:j.components.euler.last_retained_prime,
   protocol:j.protocol});
}
console.log(JSON.stringify(all));
"""
    return json.loads(subprocess.run(["node","-e",js],cwd=ROOT,check=True,
                               capture_output=True,text=True).stdout)

def actual():
    old=json.loads((ROOT/SOURCES[3]).read_text())
    ck(old["schema"]=="SRAE-1-7/v1" and old["RH"]=="OPEN" and
       old["actual_arithmetic"]["actual_G_and_I"]=="NOT EVALUATED",
       "frozen_SRAE_scope")
    previous=old["actual_arithmetic"]["V_envelopes"]["s35"]
    a0=F(previous["a"]);q0=box(previous["q_interval"])
    a=F(5329,4);h=a-a0
    ck(a0==F(4761,4) and h==142 and q0[1]>=q0[0]>0,
       "actual_fixed_inherited_anchor")
    data=new_source()
    ck([d["cutoff"] for d in data]==[1024,2048],
       "fresh_actual_cutoffs")
    for d in data:
        primes=[p for p in range(2,d["cutoff"]+1)
                if all(p%i for i in range(2,isqrt(p)+1))]
        ck(d["s"]==37 and F(d["a"])==a and d["degree"]==3
           and len(d["moments"])==4,"fresh_actual_anchor_degree")
        ck(d["count"]==len(primes) and d["last"]==primes[-1],
           "actual_independent_prime_count")
        ck(d["protocol"]["rounding_decimal_places"]==110
           and d["protocol"]["source"]=="complete xi; all source tails retained; no assumed zero measure",
           "actual_outward_full_tail_scope")
    ck([d["count"] for d in data]==[172,309],"actual_prime_counts")
    q=intersect(box(data[0]["q"]),box(data[1]["q"]))
    c=[intersect(box(x),box(y)) for x,y in zip(data[0]["moments"],data[1]["moments"])]
    ck(c[0][0]<=1<=c[0][1],"actual_unit_moment")
    qp=(q[0]*c[1][0]/a,q[1]*c[1][1]/a)
    ck(qp[1]>=qp[0]>0,"actual_minus_qprime_factor")
    V=a*B(6)/q[0]
    I=h*B(2)/2
    slope=F(1,2*T*T)
    radius=a0+T*T-F(1,4)
    ck(0<V<F(1,10**55),"actual_V_upper")
    ck(I==F(2201,1500000000000) and I<F(15,10**10),
       "actual_tangent_crescent_area_upper")
    ck(slope==F(1,18000000000000000000000000) and slope<F(6,10**26),
       "actual_relative_width_upper")
    ck(radius==F(9000000000000000000001190) and
       radius>T*T,"actual_exact_silent_window")
    ck(B(2)/2==F(31,T) and h*B(2)/2==I,"actual_tail_factor")
    return {
        "new_s37_source":[{"cutoff":d["cutoff"],"primes":d["count"],"last":d["last"],
           "source_sha256":hashlib.sha256(json.dumps(d,sort_keys=True,separators=(",",":")).encode()).hexdigest()}
           for d in data],
        "s37_a":str(a),
        "s37_q_interval":list(map(str,q)),
        "s37_minus_qprime_interval":list(map(str,qp)),
        "s37_V_nonnegative_upper":str(V),
        "s35_to_s37_shift":str(h),
        "s35_to_s37_I_nonnegative_upper":str(I),
        "relative_width_strict_upper":str(slope),
        "G_s35_exact_zero_for_R_up_to":str(radius),
        "tail_G_and_I":"NOT EVALUATED",
        "actual_off_line_integer_count":"NOT EVALUATED",
        "RH":"OPEN",
    }

def unit(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)

def N(rows,R):
    return sum(n for r,n in rows if r<=R)

def profile(laws,x):
    return sum(n for l,n in laws if F(0)<x<l)

def tiny_controls():
    # Rational radii at fixed actual-like anchors for arbitrarily tiny
    # synthetic off-line pairs, never asserted actual zeta zeros.
    a=F(4761,4);h=F(142);M=10**24;r=F(M-1,M)
    ck(h*r/(1-r)-a>T*T,"synthetic_high_mark_limit")
    last=None
    for k in (40,55,70,90):
        t=F(1,10**k);t2=r*t
        f=lambda t:(1-t*t)/(2*t)
        d=h/(f(t2)-f(t));x1=d*f(t);x2=d*f(t2)
        R1=d*(1+t*t)/(2*t);R2=d*(1+t2*t2)/(2*t2)
        c=x1-a
        ck(c>T*T and 0<d*d<c,"synthetic_high_tiny_transverse_mark")
        ck(x2-x1==h and R1*R1==x1*x1+d*d and
           R2*R2==x2*x2+d*d,"synthetic_two_rational_radii")
        gap=h+R1-R2;width=gap/h
        ck(0<gap<h and 0<width<F(1,2*T*T),"synthetic_positive_tiny_width")
        ck(0<2*gap<F(1,10**(k-28)),"synthetic_tiny_area")
        if last is not None:
            ck(gap<last,"synthetic_arbitrarily_shrinking_area")
        last=gap
        initial=[(R1,2)]
        off_next=[(R2,2)]
        line_next=[(R1+h,2)]
        # Same initial radius count for real-only and conjugate pair.
        for p,expected in [(R1-gap*2,0),(R1-gap,2),
                           (R1-gap/2,2),(R1,0),(R1+gap/2,0)]:
            ck(N(off_next,p+h)-N(initial,p)==expected,
               "synthetic_exact_crescent_count")
            ck(N(line_next,p+h)-N(initial,p)==0,
               "synthetic_real_line_crescent_empty")
        ck(N(off_next,R1+h)-N(initial,R1)==0 and
           N(off_next,R1-gap/4+h)-N(initial,R1-gap/4)==2,
           "negative_zero_point_loses_one_sided_integer")
        ell=1-x1/R1
        ck(ell==d*d/(R1*(R1+x1)) and ell>0,
           "synthetic_exact_relative_velocity")
        ck(2*d*d==(2*ell-ell*ell)*2*R1*R1,
           "synthetic_exact_residual_curvature")
        # A real or nonreal mark winding contributes multiplicity; scalar
        # reversal does not affect membership. The conjugate signs cancel.
        ck(d+(-d)==0 and d*d+(-d)**2>0,
           "negative_signed_returns_not_placement")

def microscope_collision():
    a=F(2);R=F(100)
    laws=[];bank=[]
    for t,n in [(F(0),3),(F(1,500),4),(-F(1,500),4),
                (F(1,300),2),(-F(1,300),2)]:
        co,si=unit(t);c=R*co-a;d=R*si;ell=1-co
        ck((a+c)**2+d*d==R*R and c>0,"synthetic_common_original_radius")
        ck(c==R*(1-ell)-a and d*d==R*R*(2*ell-ell*ell),
           "synthetic_microscopic_inverse")
        laws.append((ell,n));bank.append((c,d,n))
    distinct=sorted(set(l for l,n in laws if l>0))
    ck(len(distinct)==2,"synthetic_distinct_colliding_widths")
    jumps={}
    cuts=[F(0),*distinct,F(1)]
    I0=I1=F(0)
    for lo,hi in zip(cuts,cuts[1:]):
        v=profile(laws,(lo+hi)/2)
        ck(v>=0 and v%2==0,"synthetic_positive_even_profile")
        I0+=v*(hi-lo)
        I1+=v*(2*(hi-lo)-(hi*hi-lo*lo))
    ck(I0==sum(m*l for l,m in laws),"synthetic_profile_first_moment")
    ck(I1==sum(m*(2*l-l*l) for l,m in laws),
       "synthetic_profile_second_moment")
    for j,l in enumerate(distinct):
        lo=(cuts[j]+l)/2;hi=(l+cuts[j+2])/2
        jump=profile(laws,lo)-profile(laws,hi);jumps[l]=jump
        ck(jump==sum(n for u,n in laws if u==l) and jump%2==0,
           "synthetic_colliding_marks_recovered")
    count=profile(laws,distinct[0]/2)
    ck(count==12 and sum(m for c,d,m in bank)-count==3 and profile(laws,0)==0,
       "synthetic_one_sided_integer_and_seam_multiplicity")
    q=sum(m*(a+c)/R**2 for c,d,m in bank)
    V=sum(m*(a*d/R**2)**2 for c,d,m in bank)/(a*q)
    ck(V==a*I1/(q*R**2)>0,"synthetic_old_variance_from_act_profile")

def path_act_controls():
    # Exact discrete contour periods via rational ray-crossing index.
    def winding(poly,z):
        out=0
        for A,Bb in zip(poly,poly[1:]+poly[:1]):
            x,y=A[0]-z[0],A[1]-z[1]
            X,Y=Bb[0]-z[0],Bb[1]-z[1]
            if y<=0<Y or Y<=0<y:
                absc=x+(X-x)*(-y)/(Y-y)
                if absc>0:out+=1 if Y>y else -1
        return out
    bank=[((F(-2),F(0)),3),((F(-4),F(1,5)),2),
          ((F(-4),-F(1,5)),2)]
    for z,n in bank:
        r=F(1,30);x,y=z
        poly=[(x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r)]
        period=sum(m*winding(poly,p) for p,m in bank)
        rev=sum(m*winding(poly[::-1],p) for p,m in bank)
        ck(period==n and rev==-n and period+rev==0,
           "synthetic_complementary_path_act_and_integer_period")

def run():
    COUNT.clear()
    result=actual();tiny_controls();microscope_collision();path_act_controls()
    return {
        "schema":"SCAR-1-7/v1","status":"PASS",
        "remote_base":"50b35bd1ae7c0a364ff98f7edf2c79db7a957aa0",
        "new_assertions":sum(COUNT.values()),
        "check_counts":dict(sorted(COUNT.items())),
        "actual_arithmetic":result,
        "frozen_sources_sha256":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in SOURCES},
        "definition_freeze_sha256":hashlib.sha256((HERE/"DYNAMIC_CUT_DEFINITION.md").read_bytes()).hexdigest(),
        "RH":"OPEN","new_foundational_assumptions":0,
        "scope":"Derived complementary path acts and local integer transport detector; fresh actual prime-Gamma factors, inherited height window and exact finite synthetic controls. No actual unknown crescent count or all-tail closure."
    }

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    args=p.parse_args();s=run();enc=json.dumps(s,sort_keys=True,indent=2)+"\n"
    target=HERE/"CERTIFICATE.json"
    if args.write: target.write_text(enc)
    elif target.read_text()!=enc: raise SystemExit("certificate mismatch")
    a=s["actual_arithmetic"]
    print(json.dumps({"status":s["status"],"new_assertions":s["new_assertions"],
                      "actual_silent_radius":a["G_s35_exact_zero_for_R_up_to"],
                      "relative_width_upper":a["relative_width_strict_upper"],
                      "I_upper":a["s35_to_s37_I_nonnegative_upper"],"RH":s["RH"]},sort_keys=True))
