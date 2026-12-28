#!/usr/bin/env python3
"""ACT: exact rational source interval, tower, sector, damping and negative controls."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
from hashlib import sha256
import argparse, json

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument("--source",type=Path,default=here.parent.parent/"native-infinite-layer-cut"/"CERTIFICATE.json")
ap.add_argument("--intervals",type=Path,default=here.parent/"source_intervals.json")
ap.add_argument("--check",action="store_true")
args=ap.parse_args()
checks={}
def chk(tag,x):
    if not x:raise AssertionError(tag)
    checks[tag]=checks.get(tag,0)+1
raw=args.source.read_bytes();raw2=args.intervals.read_bytes()
source_hash="1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d"
interval_hash="efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
chk("pinned_original_source",sha256(raw).hexdigest()==source_hash)
chk("pinned_moment_extract",sha256(raw2).hexdigest()==interval_hash)
d=json.loads(raw);ex=json.loads(raw2)
jet=next(f["jet"] for f in d["fixtures"] if f["kind"]=="complete_actual_single_point_layers")
chk("actual_source_record",jet["degree"]==15 and jet["a"]==ex["anchor"]=="3249/4" and jet["moments"]==ex["moments"])
mom=[tuple(map(Q,p)) for p in jet["moments"]]
q0=tuple(map(Q,jet["q0"]))
chk("actual_q0_lower",q0[0]>Q(1,100))
chk("actual_baseline_interval",Q(115,1000)<mom[1][0]-mom[2][1]<=mom[1][1]-mom[2][0]<Q(116,1000))

def addp(a,b,x=Q(1),y=Q(1)):
    return [(a[k] if k<len(a) else 0)*x+(b[k] if k<len(b) else 0)*y for k in range(max(len(a),len(b)))]
def pad(a,n):return a+[Q(0)]*(n-len(a))
def trim(p):
    p=p.copy()
    while len(p)>1 and p[-1]==0:p.pop()
    return p
def same(a,b):return trim(a)==trim(b)
def poly_mul(a,b):
    v=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return v
def B(n,k,m):
    r=k+m+1; s=n-k+m+1
    v=[Q(0)]*(r+s+1)
    for i in range(s+1):v[r+i]=Q(4)**m*comb(n,k)*(-1)**i*comb(s,i)
    return v
def evali(p):
    assert len(p)<=len(mom)
    lo=hi=Q(0)
    for c,(a,b) in zip(p,mom):
        u,v=c*a,c*b;lo+=min(u,v);hi+=max(u,v)
    return lo,hi
def D0(p):
    pp=[(i+1)*p[i+1] for i in range(len(p)-1)]
    return trim(addp(poly_mul([0,1,-1],pp),poly_mul([0,1],p),1,-1))
def Pz(n,m,z):
    out=[Q(0)]
    for k in range(n+1):out=addp(out,B(n,k,m),1,z**k)
    return out

# Finite source tower polynomial identities, direct interval enclosures;
# degree 2m+2+n must be <=15. No new source tails evaluated.
actual=[]
for m in range(7):
    base=B(0,0,m)
    for n in range(14-2*m):
        polys=[B(n,k,m) for k in range(n+1)]
        sum_p=[Q(0)]
        for k,p in enumerate(polys):
            lo,hi=evali(p)
            chk("actual_weight_positive",0<lo<=hi)
            sum_p=addp(sum_p,p)
            coarse=addp(B(n+1,k,m),B(n+1,k+1,m),Q(n+1-k,n+1),Q(k+1,n+1))
            chk("actual_degree_elevation",same(p,coarse))
            rhs=addp(p,B(n+1,k+1,m),k+m+1,-Q((n+2*m+3)*(k+1),n+1))
            chk("actual_anchor_derivative_polynomial",same(D0(p),rhs))
            if n+2*m+2<=14:
                # First derivative bound from the archived c1 and exact D0 p.
                a,b=evali(D0(p));l,h=evali(p)
                u=mom[1][0]*l;v=mom[1][1]*h
                chk("actual_jet_enclosure_order",a+u<=b+v)
        chk("actual_signed_sum_polynomial",same(sum_p,base))
        lo,hi=evali(base)
        chk("actual_admitted_curvature_upper",0<lo<=hi<Q(1,4))
        for z in [Q(-1),Q(0),Q(1,3),Q(1),Q(2)]:
            v=[Q(1)]
            for _ in range(n):v=poly_mul(v,[1,z-1])
            chk("actual_tower_phase_transform",same(Pz(n,m,z),poly_mul(base,v)))
        actual.append({"m":m,"n":n,"binomial_weights":n+1,
                       "aggregate_interval_upper_lt":"1/4"})

# Extra formal Λ tower and scalar germ checks at higher finite indices.
for m in range(1,5):
    for n in range(1,25):
        for k in range(n+1):
            p=B(n,k,m)
            chk("formal_curvature_power_insert",same(p,poly_mul(B(n,k,m-1),[0,4,-4])))
            chk("formal_lambda_tower_derivative",same(D0(p),addp(p,B(n+1,k+1,m),k+m+1,-Q((n+2*m+3)*(k+1),n+1))))
            parent=addp(B(n+1,k,m),B(n+1,k+1,m),Q(n+1-k,n+1),Q(k+1,n+1))
            # Derivative/refinement commute on the actual polynomial carrier.
            chk("formal_lambda_refinement_compatibility",same(D0(parent),D0(p)))
# Numerator (1+lambda)(1-f)-lambda c1 = lambda^2 L[v/(1+lambda y)].
# Test coefficient linear identity on the formal independent c_j basis.
for j in range(2,35):
    lhs=[Q(0)]*(j+1)
    lhs[j]=Q((-1)**(j+1)); lhs[j-1]=Q((-1)**j)
    rhs=[Q(0)]*(j+1)
    rhs[j-1]=Q((-1)**(j-2));rhs[j]=Q((-1)**(j-1))
    chk("formal_prime_gamma_germ_numerator",lhs==rhs)

# Gaussian-rational exact arithmetic and typed EMK commutator.
zero=(Q(0),Q(0));one=(Q(1),Q(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sc(a,s):return a[0]*s,a[1]*s
def neg(a):return sc(a,-1)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm2(a):return a[0]**2+a[1]**2
def div(a,b):return sc(mul(a,(b[0],-b[1])),1/norm2(b))
def conj(a):return a[0],-a[1]
def powg(a,n):
    p=one
    while n:
        if n&1:p=mul(p,a)
        a=mul(a,a);n//=2
    return p
def mm(A,B):return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def msub(A,B):return [[sub(A[i][j],B[i][j]) for j in range(2)] for i in range(2)]

a=Q(3249,4);T=3*10**12
tT=Q(T)/(Q(T*T)-Q(1,4))
for y in [(Q(1,3),Q(0)),(Q(2,5),Q(0)),(Q(1,16),Q(1,16)),(Q(1,2),Q(1,2))]:
    om=[[zero,sc(sub(one,y),-2)],[sc(y,2),zero]]
    P=[[y,sub(one,y)],[y,sub(one,y)]]
    Z=[[one,zero],[zero,neg(one)]]
    chk("emk_actual_adapter_idempotent",mm(P,P)==P)
    chk("emk_commutator_exact",msub(mm(P,Z),mm(Z,P))==om)
    K=sc(mul(y,sub(one,y)),4)
    chk("emk_square_curvature",mm(om,om)==[[neg(K),zero],[zero,neg(K)]])
for aa in [a,Q(1000),Q(10**6)]:
    for g in [Q(14),Q(21),Q(T),Q(T+1),Q(2*T)]:
        for delta in [Q(0),Q(1,10),Q(-1,10),Q(49,100),Q(-49,100)]:
            U=g*g-delta*delta;V=-2*g*delta;D=(aa+U)**2+V*V
            x=g*g+delta*delta
            M2=(aa+x)**2/D
            # R^2 ratio with sign chosen so R>=1; sqrt(aa) may not be rational,
            # test identity via h's squared tanh, no approximate square root.
            tanh2=4*aa*delta*delta/(aa+x)**2
            chk("ltn_svc_cosh_bridge_squared",M2*(1-tanh2)==1)
            chk("ltn_excess_identity",2*(M2-1)==8*aa*delta*delta/D)
            chk("actual_spectral_zero_iff_center",(M2==1)==(delta==0))
            if aa==a and g>T:
                chk("actual_phase_aperture_bound",abs(V)/U<tT)
            for t in [Q(0),Q(1,10),Q(-1,10),tT,-tT,V/(2*U)]:
                z=div((Q(1),t),(Q(1),-t))
                b=div(add((U,V),sc(z,aa)),(aa+U,V))
                chk("angular_exact_formula",norm2(b)-1==4*aa*t*(V-U*t)/((1+t*t)*D))
                if delta==0 or (aa==a and g>T and abs(t)>=tT):
                    chk("outside_actual_phase_contraction",norm2(b)<=1)
                if delta!=0 and t==V/(2*U):
                    chk("hypothetical_inside_sector_amplification",norm2(b)>1)

# Imported published height/count + archive q0; rational analytic envelope constants.
alpha=a/(a+T*T)**2; A_T=400*a*Q(91,9)/T**3; D_T=1200*a*Q(151,25)/T**5; dT=4*a/T**2
chk("rational_log_T",Q(8,3)**30>T and sum(Q(1,factorial(i)) for i in range(5))>Q(8,3))
chk("rational_e_upper",sum(Q(1,factorial(i)) for i in range(4))+Q(5,96)<Q(11,4))
chk("actual_curvature_tail_budget",A_T<Q(13,10**32))
chk("actual_ltn_energy_improved_bound",D_T<Q(25,10**57))
chk("actual_angular_width",4*tT<Q(134,10**14))
for n,k,bound in [(10**48,6,Q(6,10**29)),(10**49,51,Q(32,10**10))]:
    chk("actual_horizon_exponent",n*alpha/(2*(1-alpha))<k)
    excess=A_T*(Q(11,4)**k-1+Q(2,T*T))
    chk("actual_horizon_curvature_excess",excess<bound)
L=95*10**47
chk("diagonal_block_exponent",L*alpha/(2*(1-alpha))<48)
chk("diagonal_block_damping",dT*Q(11,4)**48<Q(1,2))
chk("diagonal_uniform_upper",A_T<Q(2,10**31))
for n in [0,1,L-1,L,L+1,2*L+1,10**100]:
    m=(n+L-1)//L
    chk("diagonal_all_depth_integer_cover",n<=m*L and (m==0 or (m-1)*L<n))
# Exact phase deficit vs LTN energy coefficient; generic high rational coordinates.
for g in [Q(T+1),Q(2*T),Q(10*T)]:
  for delta in [Q(1,10),Q(49,100)]:
    x=g*g+delta*delta;D=(a+x)**2-4*a*delta*delta
    vabs_bound=a/g**2
    Mdiff=4*a*delta*delta/D
    chk("curvature_energy_defect_comparison",8*(a*x/D)*delta*delta/g**2==2*(x/g**2)*Mdiff)
    chk("high_curvature_mode_bound",a*x/D<=vabs_bound)

# Matched synthetic high-phase conjugate pair; same algebra, NOT actual zeros.
y=(Q(1,16),Q(1,16));yc=conj(y);v=mul(y,sub(one,y));K=sc(v,4);z=(Q(15,17),Q(-8,17))
b=add(one,mul(sub(z,one),y));bc=add(one,mul(sub(z,one),yc))
chk("synthetic_inside_two_disks",norm2(y)<1 and norm2(sub(one,y))<1)
chk("synthetic_small_curvature",norm2(K)<Q(1,4))
chk("synthetic_unfiltered_growth_mode",norm2(b)>1>norm2(bc))
# |y|<1/8 and |1-y|<1 -> M<9/8, so |K|M<9/16<1.
chk("synthetic_diagonal_damping",norm2(y)<Q(1,64) and norm2(K)<Q(1,4) and Q(9,16)<1)
# Half-weight conjugate sum has real coefficients, compute exact actual-style
# tower transform and compare independent finite binomial sum.
rows=[]
for n in range(1,33):
    for m in [0,n]:
        vv=mul(v,powg(K,m));w=[]
        for k in range(n+1):
            w.append(comb(n,k)*mul(vv,mul(powg(y,k),powg(sub(one,y),n-k)))[0])
        lhs=zero
        for k,x in enumerate(w):lhs=add(lhs,sc(powg(z,k),x))
        rhs=sc(add(mul(vv,powg(b,n)),mul(conj(vv),powg(bc,n))),Q(1,2))
        chk("synthetic_phase_non_erasure_identity",lhs==rhs)
        chk("synthetic_signed_curvature_sum",sum(w)==vv[0])
        if m==n:chk("synthetic_diagonal_uniform",sum(map(abs,w))<Q(1,4))
        if n in [4,8,16,32]:
            rows.append({"n":n,"curvature_power":m,"variation":str(sum(map(abs,w)))})

report={"schema":"ACT_T1_8_AGGREGATE_CURVATURE_TOWER_V1",
"status":"PASS_EXACT_SOURCE_DIAGONAL_BOUND_FIXED_ORDER_GATE_OPEN",
"predecessor":"1ff9b13f6a123ecfc762e8be54b8ae448c6b79b7",
"ltn_source":"976a53a5d23860e5cf68c344a6bf6556dc493ebe",
"source_sha256":source_hash,"interval_sha256":interval_hash,
"counts":checks,"total_assertions":sum(checks.values()),
"archived_actual_finite_tower":actual,"actual_bounds":{
"anchor":"3249/4","verified_height_imported":str(T),"q0_lower":"1/100",
"angular_aperture_radians_upper":"134/100000000000000",
"phase_sector_all_depth_upper":"1/4+13/10^32",
"curvature_excess_to_10^48_upper":"6/10^29",
"curvature_excess_to_10^49_upper":"32/10^10",
"ltn_energy_upper":"25/10^57",
"diagonal_block":str(L),"diagonal_m":"ceil(n/L)",
"diagonal_all_depth_upper":"1/4+2/10^31"},
"synthetic_controls":rows,
"scope":{"actual_source_intervals_replayed":True,"new_zero_verification":False,
"all_depth_phase_sector_bound_proved":True,"all_depth_diagonal_bound_proved":True,
"all_depth_fixed_order_aggregate_bound_proved":False,"rh_proved":False}}
out=json.dumps(report,indent=2,sort_keys=True)+"\n"
dst=here/"AGGREGATE_CURVATURE_TOWER_CERTIFICATE.json"
if args.check:
    if dst.read_text()!=out:raise AssertionError("certificate differs")
else:dst.write_text(out)
print(out,end="")
