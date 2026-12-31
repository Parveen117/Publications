#!/usr/bin/env python3
"""SRAE exact rational controls + fresh outward prime–Gamma source at s=35.
Finite controls are not a numerical evaluation of the unlimited act record.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from math import comb, isqrt
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COUNT = Counter()
T = 3 * 10**12
SOURCES = [
    "papers/shunya-dynamic-relational-exactness/THEOREM.md",
    "papers/shunya-dynamic-relational-exactness/CERTIFICATE.json",
    "papers/shunya-continuous-self-recognition/THEOREM.md",
    "papers/native-infinite-layer-cut/source_layers.cjs",
    "papers/native-common-cone-limit/native_engine/native_operator.cjs",
    "papers/native-prime-observation-closure/observation_adapter.cjs",
    "papers/native-prime-innovation-window/full_source.cjs",
    "papers/native-prime-observer-sectors/observer_adapter.cjs",
]

def ck(ok, key):
    if not ok:
        raise AssertionError(key)
    COUNT[key] += 1

def B(p):
    return F(p, T**(p-1)) * (F(30, p-1) + F(1, (p-1)**2))

def strict_power(x):
    if not 0 < x < 1:
        raise ValueError("requires a positive fraction below one")
    k = 0
    while x < F(1, 10**(k+1)):
        k += 1
    return f"1e-{k}"

def box(x):
    return tuple(map(F, x))

def intersect(b1, b2):
    out = max(b1[0], b2[0]), min(b1[1], b2[1])
    ck(0 < out[0] <= out[1], "actual_positive_outward_overlap")
    return out

def fresh():
    js = """
const S=require('./papers/native-infinite-layer-cut/source_layers.cjs');
const iv=x=>[x.lo.toString(),x.hi.toString()];
const out=[];
for(const cutoff of [1024,2048]){
  const j=S.sourceLayers(35,3,{cutoff});
  out.push({s:j.s,a:j.a.toString(),degree:j.degree,q:iv(j.q0),
    moments:j.moments.map(iv),cutoff:j.components.euler.cutoff,
    count:j.components.euler.retained_prime_count,
    last:j.components.euler.last_retained_prime,protocol:j.protocol});
}
console.log(JSON.stringify(out));
"""
    return json.loads(subprocess.run(["node","-e",js],cwd=ROOT,
                                check=True,capture_output=True,text=True).stdout)

def actual():
    data=fresh()
    ck([d["cutoff"] for d in data]==[1024,2048],"actual_two_fresh_cutoffs")
    a=F(4761,4)
    for row in data:
        primes=[n for n in range(2,row["cutoff"]+1)
                if all(n%i for i in range(2,isqrt(n)+1))]
        ck(row["s"]==35 and F(row["a"])==a and row["degree"]==3
           and len(row["moments"])==4,"actual_new_anchor_degree")
        ck(len(primes)==row["count"] and primes[-1]==row["last"],
           "actual_independent_prime_enumeration")
        ck(row["protocol"]["rounding_decimal_places"]==110
           and row["protocol"]["source"]=="complete xi; all source tails retained; no assumed zero measure",
           "actual_frozen_outward_adapter_scope")
    ck([d["count"] for d in data]==[172,309],"actual_prime_counts")
    q=intersect(box(data[0]["q"]),box(data[1]["q"]))
    moment=[intersect(box(x),box(y)) for x,y in zip(data[0]["moments"],data[1]["moments"])]
    ck(moment[0][0]<=1<=moment[0][1],"actual_c0_includes_exact_unit")
    c1=moment[1]
    minus_qprime=(q[0]*c1[0]/a,q[1]*c1[1]/a)
    S2=(a*q[0]*c1[0],a*q[1]*c1[1])
    ck(0<minus_qprime[0]<=minus_qprime[1] and
       tuple(t*a*a for t in minus_qprime)==S2,"actual_prime_derivative_factor")
    H=(minus_qprime[0],minus_qprime[1]+2*B(6))
    ck(H[1]>H[0]>0 and H[1]-minus_qprime[1]==2*B(6),
       "actual_circular_mean_integral_envelope")
    prev=json.loads((ROOT/SOURCES[1]).read_text())
    ck(prev["schema"]=="SDRE-1-8/v1" and prev["RH"]=="OPEN" and
       prev["actual_dynamic_curvature_record"]=="NOT NUMERICALLY EVALUATED",
       "frozen_SDRE_scope")
    out={key:(F(rec["a"]),box(rec["q_interval"]))
         for key,rec in prev["actual_arithmetic_envelopes"].items()}
    out["s35"]=(a,q)
    bounds={}
    for name,(b,qi) in sorted(out.items()):
        bound=b*B(6)/qi[0]
        ck(qi[0]>0 and qi[1]>=qi[0] and 0<bound<F(1,10**55),
           "actual_V_envelope")
        bounds[name]={"a":str(b),"q_interval":list(map(str,qi)),
                      "V_nonnegative_upper":str(bound),
                      "strict_decimal_upper":strict_power(bound)}
    h=a-out["s33"][0]
    ck(h==134,"actual_anchor_step")
    I=h*B(2)/2
    ck(0<I<F(2,10**9),"actual_two_anchor_excess_bound")
    return {
        "fresh_s35_source": [
            {"cutoff":d["cutoff"],"count":d["count"],"last":d["last"],
             "source_sha256":hashlib.sha256(json.dumps(d,sort_keys=True,
                       separators=(",",":")).encode()).hexdigest()} for d in data],
        "s35_minus_qprime_interval":list(map(str,minus_qprime)),
        "s35_S2_interval":list(map(str,S2)),
        "s35_circular_mean_H_envelope":list(map(str,H)),
        "H_minus_minus_qprime_upper":str(2*B(6)),
        "V_envelopes":bounds,
        "s33_to_s35_anchor_step":str(h),
        "s33_to_s35_excess_nonnegative_upper":str(I),
        "s33_to_s35_excess_strict_decimal_upper":"2e-9",
        "actual_G_and_I":"NOT EVALUATED",
        "actual_H":"BOUNDED, NOT EVALUATED",
        "actual_V_zero":"NOT ESTABLISHED",
    }

def unit(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)

def radius_records(a,R,ts):
    # Each record (c,d,nu) has rational radius R at the initial anchor.
    bank=[]
    for t,nu in ts:
        x,s=unit(t)
        c=R*x-a;d=R*s
        ck(c>0 and (a+c)**2+d*d==R*R,"synthetic_radius_identity")
        bank.append((c,d,nu))
    return bank

def at(a,bank,j):
    out=Counter()
    for c,d,nu in bank:
        y=2*a*c+c*c+d*d
        out[y]+=nu*(2*c)**j
    return dict(out)

def signed_dict(terms):
    z=Counter()
    for key,val in terms:
        z[key]+=val
    return {k:v for k,v in z.items() if v}

def primitive(dist):
    out=[]
    for (y,order),value in dist.items():
        if order<1:
            raise ValueError("this control only integrates delta derivatives")
        out.append(((y,order-1),value))
    return signed_dict(out)

def collision_controls():
    a=F(2);R=F(100)
    # Mixed collision: row with real mark and two conjugate pairs.
    bank=radius_records(a,R,[(F(0),2),(F(1,500),3),(-F(1,500),3),
                           (F(1,300),1),(-F(1,300),1)])
    y=R*R-a*a
    m=[at(a,bank,j)[y] for j in range(5)]
    ck(m[0]==10 and len(at(a,bank,0))==1,"synthetic_actual_collision")
    # Distribution derivatives D_a delta_y=-v delta_y', D_a²=v² delta_y''.
    u= signed_dict([((y,1),-nu*2*c) for c,d,nu in bank])
    v= signed_dict([((y,2),nu*(2*c)**2) for c,d,nu in bank])
    ck(primitive(u)=={(y,0):-m[1]},"synthetic_first_jet_primitive")
    ck(primitive(primitive(v))=={(y,0):m[2]},"synthetic_second_jet_primitive")
    for k in range(1,10):
        # Exact coefficients of <K_{a+h}, y^k>; j! coefficients
        # checked against distribution pairing, across all collision rows.
        for j in range(min(k,4)+1):
            coeff=sum(nu*comb(k,j)*(2*c)**j*y**(k-j)
                      for c,d,nu in bank)
            ck(coeff==comb(k,j)*m[j]*y**(k-j),"synthetic_polynomial_anchor_jet")
    D1=2*(R-a)*m[0]-m[1]
    D2=y*m[0]-a*m[1]-m[2]/4
    ck(D1==sum(2*nu*(R-a-c) for c,d,nu in bank)>0,
       "synthetic_positive_first_defect")
    ck(D2==sum(nu*d*d for c,d,nu in bank)>0,
       "synthetic_positive_second_defect")
    for c,d,nu in bank:
        ck(2*(R-a-c)>=0 and
           (2*(R-a-c)==0)==(d==0),"synthetic_first_defect_iff_line")
        ck(d*d==(R-a-c)*(R+a+c),"synthetic_pointwise_curvature")
    real=[(R-a,F(0),m[0])]
    ck(at(a,bank,0)==at(a,real,0) and at(a,bank,1)!=at(a,real,1),
       "negative_same_snapshot_not_same_act_jet")
    ck(2*(R-a)*at(a,real,0)[y]-at(a,real,1)[y]==0 and
       y*m[0]-a*at(a,real,1)[y]-at(a,real,2)[y]/4==0,
       "synthetic_line_first_and_second_defect_zero")
    q=sum(nu*(a+c)/R**2 for c,d,nu in bank)
    qp=sum(nu*(d*d-(a+c)**2)/R**4 for c,d,nu in bank)
    H=m[0]/R**2
    V=sum(nu*(a*d/R**2)**2 for c,d,nu in bank)/(a*q)
    ck(sum(nu*d for c,d,nu in bank)==0 and V>0,
       "negative_signed_cancel_positive_defect")
    ck(V==a*D2/(q*R**4)==a*(qp+H)/(2*q),
       "synthetic_exact_V_act_and_source_identity")
    ck(H+qp==2*D2/R**4 and H>-qp,
       "synthetic_strict_source_inequality")
    # Jensen kernel integral: int_r^inf log(R/r)/R^3 = 1/(4r²).
    # The rational boundary coefficient and derivative identity are exact;
    # analytic integration is in the proof, not a numerical quadrature.
    # Differentiate A log(R/r)/R² + B/R² symbolically; its
    # derivative has log coefficient -2A and constant A-2B.
    A,Bb=-F(1,2),-F(1,4)
    ck(-2*A==1 and A-2*Bb==0,"synthetic_Jensen_antiderivative_coefficients")
    for rad in [F(1,2),F(3),R,F(201,7)]:
        ck(-Bb/(rad*rad)==F(1)/(4*rad*rad),"synthetic_Jensen_lower_endpoint")

def two_anchor_controls():
    a=F(1);d=F(1,10)
    # Pythagorean parameterization for the same d at two rational anchors.
    t1,t2=F(1,1000),F(1,1200)
    x=lambda t:d*(1-t*t)/(2*t)
    rr=lambda t:d*(1+t*t)/(2*t)
    x1,x2=x(t1),x(t2);R1,R2=rr(t1),rr(t2)
    c=x1-a;h=x2-x1
    ck(c>0 and h>0 and x1*x1+d*d==R1*R1 and x2*x2+d*d==R2*R2,
       "synthetic_two_exact_rational_radii")
    # One conjugate pair versus two real marks with same initial radius.
    # Include a common unrelated line threshold with multiplicity 3.
    common=F(11);pair=[(R1,1),(R1,1),(common,3)]
    transported=[(R2,1),(R2,1),(common+h,3)]
    line_transported=[(R1+h,2),(common+h,3)]
    gap=h+R1-R2
    ck(0<gap<h,"synthetic_strict_nonreal_transport_gap")
    ck(R2-h>0,"synthetic_gap_support_positive")
    events=sorted({F(0),R1,R2-h,common,R1+1})
    N=lambda bank,r:sum(n for R,n in bank if R<=r)
    for lo,hi in zip(events,events[1:]):
        p=(lo+hi)/2
        exp=2 if R2-h<=p<R1 else 0
        ck(N(transported,p+h)-N(pair,p)==exp and exp>=0,
           "synthetic_one_sided_count_excess")
        ck(N(line_transported,p+h)==N(pair,p),
           "synthetic_real_transport_exact")
    area=sum((hi-lo)*(N(transported,(lo+hi)/2+h)-N(pair,(lo+hi)/2))
              for lo,hi in zip(events,events[1:]))
    ck(area==2*gap>0,"synthetic_area_equals_positive_interval_lengths")
    # Rational algebra for 1-R' at the two certified synthetic radii.
    for X,R in [(x1,R1),(x2,R2)]:
        ck(0<1-X/R==d*d/(R*(R+X))<1,"synthetic_exact_velocity_defect")
    ck(N(transported,R2)==5 and N(transported,(common+h+R2)/2)==3,
       "synthetic_right_derivative_boundary_count")

def local_act_controls():
    # Synthetic polynomial divisors with rational Gaussian marks.
    bank=[((F(-2),F(0)),3),((F(-4),F(1,5)),2),
          ((F(-4),-F(1,5)),2)]
    for z,expected in [(bank[0][0],3),(bank[1][0],2),(bank[2][0],2),
                       ((F(-4),F(0)),0),((F(1),F(1)),0)]:
        for r in (F(1,100),F(1,50)):
            for lam in (F(2),F(3)):
                ds=[((p[0]-z[0])**2+(p[1]-z[1])**2,m) for p,m in bank]
                ck(all(v==0 or v>(lam*r)**2 for v,m in ds),
                   "synthetic_isolated_annular_neighborhood")
                # Each enclosed center factor contributes exactly m
                # log(lambda); exterior factors have constant harmonic mean.
                ck(sum(m for v,m in ds if v==0)==expected,
                   "synthetic_local_act_multiplicity")

def run():
    COUNT.clear()
    result=actual()
    collision_controls()
    two_anchor_controls()
    local_act_controls()
    return {
        "schema":"SRAE-1-7/v1","status":"PASS",
        "remote_base":"9b5248e1a12918110862729b33b3d291f2cc9bdd",
        "new_assertions":sum(COUNT.values()),"check_counts":dict(sorted(COUNT.items())),
        "actual_arithmetic":result,
        "frozen_sources_sha256":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in SOURCES},
        "RH":"OPEN","GRH":"NOT CLAIMED","new_foundational_assumptions":0,
        "scope":"Analytic act/pointwise and positive transport identities; fresh actual outward prime-Gamma factors and inherited certified anchors; finite synthetic controls, no actual new zero positions or vanishing calculation."
    }

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    s=run()
    enc=json.dumps(s,indent=2,sort_keys=True)+"\n"
    target=HERE/"CERTIFICATE.json"
    if args.write:
        target.write_text(enc)
    elif target.read_text()!=enc:
        raise SystemExit("certificate mismatch")
    print(json.dumps({"status":s["status"],"new_assertions":s["new_assertions"],
                      "actual_bounds":{k:v["strict_decimal_upper"] for k,v in
                        s["actual_arithmetic"]["V_envelopes"].items()},
                      "actual_two_anchor_excess_upper":s["actual_arithmetic"]["s33_to_s35_excess_nonnegative_upper"],
                      "RH":s["RH"]},sort_keys=True))
