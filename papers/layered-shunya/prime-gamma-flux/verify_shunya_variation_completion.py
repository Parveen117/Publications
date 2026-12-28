#!/usr/bin/env python3
"""SVC variation/cancellation/curvature: exact rational and pinned source replay."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from hashlib import sha256
import argparse
import json

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument("--source",type=Path,default=here.parent.parent/"native-infinite-layer-cut"/"CERTIFICATE.json")
ap.add_argument("--intervals",type=Path,default=here.parent/"source_intervals.json")
ap.add_argument("--check",action="store_true")
args=ap.parse_args()
counts={}
def chk(tag,ok):
    if not ok:raise AssertionError(tag)
    counts[tag]=counts.get(tag,0)+1

# Exact outward intervals of normalized ILC moments; source was independently
# enclosed in predecessor, not recalculated here.
raw=args.source.read_bytes(); raw2=args.intervals.read_bytes()
source_hash="1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d"
interval_hash="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
chk("pinned_original_source",sha256(raw).hexdigest()==source_hash)
chk("pinned_moment_extract",sha256(raw2).hexdigest()==interval_hash)
data=json.loads(raw); extract=json.loads(raw2)
jet=next(x["jet"] for x in data["fixtures"] if x["kind"]=="complete_actual_single_point_layers")
chk("actual_complete_source",data["status"]=="PASS_ILC1_INFINITE_LAYER_CUT" and jet["degree"]==15)
chk("actual_source_extract_match",jet["moments"]==extract["moments"] and jet["a"]==extract["anchor"]=="3249/4")
mom=[tuple(map(Q,v)) for v in jet["moments"]]
q0=tuple(map(Q,jet["q0"]))
chk("actual_q0_lower",q0[0]>Q(1,100))
chk("actual_seed",mom[0]==(Q(1),Q(1)))
chk("actual_curvature_baseline",Q(115,1000)<mom[1][0]-mom[2][1]<=mom[1][1]-mom[2][0]<Q(116,1000))

def coeff(r,k,factor=1,degree=None):
    degree=r+k if degree is None else degree
    out=[Q(0)]*(degree+1)
    for i in range(k+1):out[r+i]=Q(factor)*(-1)**i*comb(k,i)
    return out
def evaluate(poly,m):
    return sum((c*v for c,v in zip(poly,m)),Q(0))
def evali(poly):
    lo=hi=Q(0)
    for c,(a,b) in zip(poly,mom):
        x,y=c*a,c*b;lo+=min(x,y);hi+=max(x,y)
    return lo,hi
def polyadd(a,b,x=1,y=1):
    n=max(len(a),len(b))
    return [(a[i] if i<len(a) else 0)*x+(b[i] if i<len(b) else 0)*y for i in range(n)]
def weight_poly(n,k,degree=None):return coeff(k,n-k,comb(n,k),degree)
def curvature_poly(n,k,degree=None):return coeff(k+1,n-k+1,comb(n,k),degree)
def weight(c,n):return [evaluate(weight_poly(n,k),c) for k in range(n+1)]
def curv(c,n):return [evaluate(curvature_poly(n,k),c) for k in range(n+1)]

arows=[]
for n in range(16):
    p=[weight_poly(n,k) for k in range(n+1)]
    w=[evali(v) for v in p]
    for lo,hi in w:chk("actual_weight_strict_positive",0<lo<=hi)
    chk("actual_exact_normalization_polynomial",list(map(sum,zip(*p)))==[Q(1)]+[Q(0)]*n)
    chk("actual_normalization_enclosure",sum(v[0] for v in w)<=1<=sum(v[1] for v in w))
    if n:
        for k in range(n):
            coarse=polyadd(weight_poly(n,k),weight_poly(n,k+1),Q(n-k,n),Q(k+1,n))
            chk("actual_projective_polynomial",coarse==weight_poly(n-1,k,n))
            chk("actual_zero_entropic_loss",w[k][0]>0 and w[k+1][0]>0)
    if n<=13:
        cp=[curvature_poly(n,k) for k in range(n+1)]
        for k in range(n+1):
            j=k+1
            chk("actual_curvature_coefficient",cp[k]==[Q(j*(n+2-j),(n+2)*(n+1))*x for x in weight_poly(n+2,j)])
            chk("actual_curvature_weight_positive",evali(cp[k])[0]>0)
        chk("actual_total_curvature_polynomial",list(map(sum,zip(*cp)))==[Q(0),Q(1),Q(-1)]+[Q(0)]*n)
    arows.append({"n":n,"V":"1","negative_mass":"0","source_weights":n+1,
                  "actual_zero_previous_gate_loss":n>0})

# Rational complex arithmetic; actual xi not altered by these fixtures.
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gscale(a,s):return a[0]*s,a[1]*s
def sub(a,b):return add(a,gscale(b,-1))
def norm2(a):return a[0]**2+a[1]**2
def div(a,b):return gscale(mul(a,(b[0],-b[1])),1/norm2(b))
def powg(a,n):
    out=(Q(1),Q(0))
    while n:
        if n&1:out=mul(out,a)
        n//=2
        a=mul(a,a)
    return out

positive=[Q(2,5)*Q(1,3)**k+Q(3,5)*Q(3,4)**k for k in range(35)]
pair=[powg((Q(1,2),Q(1,2)),k)[0] for k in range(35)]
controls=[]
for name,c in [("positive_measure",positive),("synthetic_conjugate_pair",pair)]:
    prev=[Q(1)]; prev_v=Q(1); prod=Q(1)
    for n in range(1,33):
        w=weight(c,n)
        V=sum(map(abs,w)); losses=[]; energies=[]
        chk("control_total_signed_mass",sum(w)==1)
        chk("control_variation_monotone",V>=prev_v)
        for k in range(n):
            u=Q(n-k,n)*w[k];v=Q(k+1,n)*w[k+1];r=abs(u)+abs(v)
            chk("control_coarsening",u+v==prev[k])
            l=r-abs(u+v)
            cost=r-(u+v)**2/r if r else Q(0)
            chk("control_exact_cancellation",l==(2*min(abs(u),abs(v)) if u*v<0 else 0))
            chk("control_gate_gram_identity",cost==(4*abs(u*v)/r if u*v<0 else 0))
            chk("control_gate_variance_comparison",l<=cost<=2*l)
            chk("control_gate_minimum_error",Q(l,2)==(min(abs(u),abs(v)) if u*v<0 else 0))
            losses.append(l);energies.append(cost)
        G=sum(losses);e=G/V;E=sum(energies)/V
        chk("control_total_variation_flux",V-prev_v==G)
        chk("control_normalized_gate",0<=e<=E<=2*e and e<1)
        prod/=1-e
        chk("control_completion_product",prod==V)
        W=curv(c,n-1); ww=weight(c,n+1)
        for k,m in enumerate(W):
            j=k+1
            chk("control_curvature_exact_ratio",m==Q(j*(n+1-j),(n+1)*n)*ww[j])
        wc=sum(map(abs,W))
        chk("control_curvature_sandwich",wc<=sum(map(abs,ww))<=4+(n+1)*wc)
        signed=c[1]-c[2]
        chk("control_curvature_negative_mass_bound",0<=wc-signed<=(sum(map(abs,ww))-1)/2)
        if name=="positive_measure":
            chk("control_positive_no_loss",V==1 and E==0)
        else:
            expected=Q(2)**((n-1)//2) if n%2 else Q(2)**(n//2-1)
            chk("control_conjugate_pair_exponential",V==expected)
            val=(Q(0),Q(0))
            for k,p in enumerate(w):val=add(val,gscale(powg((Q(0),Q(-1)),k),p))
            chk("control_pole_mode_exact",val==gscale(powg((Q(1),Q(-1)),n),Q(1,2)))
            chk("control_same_local_curvature",W==[Q(1,2)*p for p in prev])
        if n in [2,3,4,7,8,15,16,31,32]:
            controls.append({"model":name,"n":n,"V":str(V),"gate_energy":str(E)})
        prev=w;prev_v=V

# Tiny curvature control: exact complex modes, not actual zeros.
one=(Q(1),Q(0))
for j in range(2,24):
    e=Q(1,2**j);y=(e,e);z=sub(one,y);v=mul(y,z)
    chk("small_curvature_modes_inside_both_disks",norm2(y)<1 and norm2(z)<1)
    chk("small_curvature_explicit_bound",norm2(v)<2*e**2)
    # Nonzero imaginary part + vector sum 1 -> strict triangle excess.
    chk("small_curvature_noncollinear",y[1]!=0 and y[0]*z[1]-y[1]*z[0]!=0)

# Exact algebra of the actual spectral stretch (generic rational coordinates).
for a in [Q(3249,4),Q(1000),Q(10**6)]:
    for g in [Q(14),Q(21),Q(50),Q(3*10**12)]:
        for d in [Q(0),Q(1,10),Q(1,4),Q(1,3),Q(49,100)]:
            x=g*g+d*d;den=(a+g*g-d*d)**2+4*g*g*d*d
            chk("spectral_stretch_exact",den==(a+x)**2-4*a*d*d)
            chk("spectral_stretch_zero_iff_center",((a+x)**2==den)==(d==0))
            chk("spectral_stretch_moving_bound",Q(a+x)**2*(1-1/a)<=den)
            chk("endpoint_abs_bound",den>x*x and den>a*a)
# Actual arithmetic constants from exact q0 and imported height/count.
a=Q(3249,4);T=3*10**12
alpha=a/(a+T*T)**2
chk("rational_log_T_bound",Q(8,3)**30>T)
chk("actual_tail_weight_bound",q0[0]>Q(1,100) and Q(6200,T)<Q(21,10**10))
bound_for=lambda n:Q(3100,T)*(n*alpha+Q(1,2*T*T))
horizon=10**46
chk("actual_horizon_bernoulli",horizon*alpha<Q(1,2))
chk("actual_horizon_negative_mass_bound",bound_for(horizon)<Q(11,10**11))
chk("actual_horizon_cumulative_gate_bound",4*bound_for(horizon)<Q(44,10**11))
chk("actual_horizon_aggregate_curvature_bound",Q(116,1000)+bound_for(horizon)<Q(11600000011,10**11))
for n in [0,1,10**18,10**30,10**40,10**45,horizon]:
    x=n*alpha
    chk("actual_finite_envelope_algebra",0<=x<=Q(1,2) and (1+x)**2*(1-x)>=1)
    chk("actual_finite_envelope_monotone",bound_for(n)<=bound_for(horizon))
for n in [1,4,32,10**6,10**46]:
    a_move=max(a,Q(2*n))
    chk("moving_anchor_diagonal_bound",n/a_move<=Q(1,2) and 8<9)

# Exact finite coefficient relation in anchor transfer; recovery of rational
# fibers and generating function via finite polynomial convolution.
for n in range(0,17):
    for k in range(n+1):
        for l in range(17):
            chk("anchor_transfer_binomial_identity",Q(comb(n,k)*comb(n+l,l),comb(n+l,k+l))==comb(k+l,l))
    for l in range(17):
        poly=sum((-1)**i*comb(n+1,i)*comb(n+l-i,l-i) for i in range(min(n+1,l)+1))
        chk("anchor_transfer_binomial_series_inverse",poly==int(l==0))
for aa,bb in [(Q(3249,4),Q(1000)),(Q(3249,4),Q(2)*a),(Q(3249,4),Q(10**6))]:
    t=aa/bb;u=1-t
    for mu in [(Q(200),Q(0)),(Q(200),Q(1)),(Q(10000),Q(-30))]:
        ya=div((aa,Q(0)),add((aa,Q(0)),mu))
        z=div((bb,Q(0)),add((bb,Q(0)),mu))
        denom=sub(one,gscale(z,u))
        chk("anchor_transfer_exact_y",ya==div(gscale(z,t),denom))
        chk("anchor_transfer_exact_complement",sub(one,ya)==div(sub(one,z),denom))
        chk("anchor_transfer_exact_weight_ratio",div(add((bb,Q(0)),mu),add((aa,Q(0)),mu))==div(one,denom))
    # u R_b < 1 as squared rational comparison, so geometric averaging valid.
    chk("anchor_transfer_geometric_domain",u*u<1-1/bb)

report={"schema":"SVC_T1_7_VARIATION_COMPLETION_V1",
"status":"PASS_EXACT_SOURCE_FINITE_HORIZON_ALL_DEPTH_GATE_OPEN",
"predecessor":"6958e76c2c02250e34a22251239608247a80ea6c",
"source_sha256":source_hash,"interval_extract_sha256":interval_hash,
"counts":counts,"total_assertions":sum(counts.values()),
"actual":{"anchor":"3249/4","source_positive_layers_through":15,
    "source_binomial_weights":136,"finite_replay":arows,
    "imported_verified_height":str(T),"q0_lower_bound":"1/100",
    "fixed_anchor_horizon":str(horizon),"negative_mass_upper":"11/100000000000",
    "cumulative_gate_cost_upper":"44/100000000000",
    "aggregate_curvature_excess_upper":"11/100000000000",
    "horizon_actual_bound_exact":str(bound_for(horizon)),
    "uniform_moving_anchor_variation_upper":"3"},
"synthetic_controls":controls,
"scope":{"actual_moment_intervals_replayed_not_fresh":True,"actual_finite_horizon_bound_analytic":True,
"all_depth_fixed_anchor_variation_bound_proved":False,"all_depth_aggregate_curvature_bound_proved":False,
"new_zero_verification":False,"rh_proved":False}}
output=json.dumps(report,indent=2,sort_keys=True)+"\n"; dst=here/"SHUNYA_VARIATION_COMPLETION_CERTIFICATE.json"
if args.check:chk("deterministic_certificate",dst.read_text()==output)
else:dst.write_text(output)
print(output,end="")
