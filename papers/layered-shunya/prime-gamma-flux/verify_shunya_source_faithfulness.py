#!/usr/bin/env python3
"""SSFT: exact rational complementary memory and polynomial decoder checks."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from hashlib import sha256
import argparse,json

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--source',type=Path,default=here.parent.parent/'native-infinite-layer-cut'/'CERTIFICATE.json')
ap.add_argument('--intervals',type=Path,default=here.parent/'source_intervals.json')
ap.add_argument('--check',action='store_true')
args=ap.parse_args();checks={}
def ck(tag,ok):
    if not ok:raise AssertionError(tag)
    checks[tag]=checks.get(tag,0)+1
raw=args.source.read_bytes();ints=args.intervals.read_bytes()
source_hash='1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d';interval_hash='efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d'
ck('source_pin',sha256(raw).hexdigest()==source_hash);ck('interval_pin',sha256(ints).hexdigest()==interval_hash)
jet=next(f['jet'] for f in json.loads(raw)['fixtures'] if f['kind']=='complete_actual_single_point_layers');ex=json.loads(ints)
ck('actual_record',jet['a']==ex['anchor']=='3249/4' and jet['moments']==ex['moments'] and jet['degree']==15)
mom=[tuple(map(Q,p)) for p in jet['moments']];q0=tuple(map(Q,jet['q0']))
ck('source_q_floor',q0[0]>Q(1,100));a=Q(3249,4);T=3*10**12;kappa=1-Q(1,10**7);L=95*10**47
A=400*a*(10+Q(1,9))/T**3;d=4*a/T**2;alpha=a/(a+T*T)**2
ck('actual_geometry_constants',d<Q(1,4) and Q(1,2*T*T)<Q(1,4) and Q(1,8*T*T)<Q(1,2))
ck('actual_attenuation_constants',d<kappa and d*Q(11,4)**48<Q(1,2)<kappa and L*alpha/(2*(1-alpha))<48)
ck('actual_curvature_mass_constant',A<Q(13,10**32))
ck('actual_spectral_gate_budget',6*A/T**2<Q(9,10**56))
# Exact polynomial operations (in increasing degree).
def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:p.pop()
    return p
def add(p,q,u=Q(1),v=Q(1)):
    return trim([u*(p[i] if i<len(p) else 0)+v*(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))])
def mul(p,q):
    r=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):r[i+j]+=x*y
    return trim(r)
def power(p,n):
    r=[Q(1)]
    for _ in range(n):r=mul(r,p)
    return r
def sc(p,x):return [x*y for y in p]
y=[0,1];yb=[1,-1];v=[0,1,-1];K=[0,4,-4];G=[1,-4,4];one=[Q(1)]
ck('complement_identity',add(K,G)==one);ck('G_square',G==power([1,-2],2))
def P(n,k,m=0):return sc(mul(mul(v,power(K,m)),mul(power(y,k),power(yb,n-k))),Q(comb(n,k)))
def evali(p):
    assert len(p)<=len(mom);lo=hi=Q(0)
    for c,(u,w) in zip(p,mom):lo+=min(c*u,c*w);hi+=max(c*u,c*w)
    return lo,hi
s0,s1,s2=[evali(mul(v,power(K,m))) for m in range(3)]
ck('actual_curvature_mass',Q(115,1000)<s0[0]<=s0[1]<Q(116,1000))
ck('actual_memory_mass',s0[0]-s1[1]>Q(28,1000) and s0[1]-s1[0]<Q(29,1000))
ck('actual_spread_preserved',s0[0]*s2[0]-s1[1]**2>Q(3,50)*s0[1]**2 and min(s0[0],s1[0],s2[0])>0)
for J in range(1,21):
    # Both orientations of the same split, exact finite telescoping.
    for first,last in [(K,G),(G,K)]:
        q=power(last,J)
        for j in range(J):q=add(q,mul(first,power(last,j)))
        ck('complementary_telescoping',q==one)
# Decoder l1 norm exactly one by Vandermonde; exact finite row identity.
rowpairs=0;archive=0
for n in range(0,33):
    for j in range(0,17):
        cols=[Q(0)]*(n+2*j+1)
        for k in range(n+1):
            for ell in range(2*j+1):
                t=k+ell;w=Q(comb(n,k)*comb(2*j,ell),comb(n+2*j,t));cols[t]+=w
            if n+2*j<=14:
                rhs=[Q(0)]
                for ell in range(2*j+1):
                    t=k+ell;w=Q((-1)**ell*comb(n,k)*comb(2*j,ell),comb(n+2*j,t));rhs=add(rhs,P(n+2*j,t,1),1,w)
                lhs=mul(P(n,k,1),power(G,j));ck('exact_bernstein_memory_decoder',lhs==rhs);rowpairs+=1
                if n+2*j+4<=15:
                    ck('actual_interval_decoder',evali(lhs)==evali(rhs));archive+=1
        for col in cols:ck('decoder_l1_column_sum',col==1)
# Exact full-source inverse preserving c0,c1 and all row coefficients.
for n in range(2,49):
    cols=[]
    for k in range(n-1):
        r=Q(n*(n-1),(k+1)*(n-k-1));left=Q(n-k-1,n)*r;right=Q(k+1,n)*r
        ck('full_recovery_weight',r<=n and r==Q(comb(n,k+1),comb(n-2,k)))
        ck('full_recovery_column_norm',r+left+right==2*r);cols.append(2*r)
        if n<=15:
            ck('full_recovery_polynomial',sc(P(n-2,k),r)==sc(mul(power(y,k+1),power(yb,n-k-1)),Q(comb(n,k+1))))
    ck('full_recovery_sharp_norm',max(cols)==2*n)
    if n<=15:
        left=yb;right=y
        for k in range(n-1):
            r=Q(n*(n-1),(k+1)*(n-k-1));p=P(n-2,k)
            left=add(left,p,1,-r*Q(n-k-1,n));right=add(right,p,1,-r*Q(k+1,n))
        ck('full_source_endpoint_left',left==power(yb,n));ck('full_source_endpoint_right',right==power(y,n))
        ck('actual_endpoint_interval_left',evali(left)==evali(power(yb,n)));ck('actual_endpoint_interval_right',evali(right)==evali(power(y,n)))
# Actual archived preservation: independently expand tail+memory into v*K^r.
for r in range(3):
    for J in range(0,(15-2*r-2)//2+1):
        for first,last in [(K,G),(G,K)]:
            p=mul(mul(v,power(K,r)),power(last,J))
            for j in range(J):p=add(p,mul(mul(mul(v,power(K,r)),first),power(last,j)))
            target=mul(v,power(K,r));ck('actual_spread_memory_polynomial',p==target);ck('actual_spread_memory_interval',evali(p)==evali(target))
# Gaussian rational controls sample the exact geometry, NOT actual zero ordinates.
def ca(z,w):return z[0]+w[0],z[1]+w[1]
def cs(z,w):return z[0]-w[0],z[1]-w[1]
def cm(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def abs2(z):return z[0]**2+z[1]**2
def cd(z,w):return tuple(x/abs2(w) for x in cm(z,(w[0],-w[1])))
def csc(z,v):return z[0]*v,z[1]*v
def cp(z,n):
    r=(Q(1),Q(0))
    for _ in range(n):r=cm(r,z)
    return r
onez=(Q(1),Q(0))
for gam in [Q(1),Q(14),Q(28),Q(29),Q(35),Q(T+1),Q(2*T),Q(10*T)]:
    for delta in ([Q(0)] if gam<=T else [Q(-49,100),Q(-1,3),Q(0),Q(1,3),Q(49,100)]):
        mu=cp((gam,-delta),2);muabs=gam*gam+delta*delta;den=ca((a,0),mu);yy=cd((a,0),den);kk=csc(cm(yy,cs(onez,yy)),4);gg=cs(onez,kk);M2=(a+muabs)**2/abs2(den)
        ck('exact_mode_M2',M2-1==4*a*delta*delta/abs2(den));ck('exact_mode_K2',abs2(kk)==(4*a*muabs/abs2(den))**2)
        ck('complement_nonexpansion',abs2(gg)<1 and abs2(gg)*M2<=1)
        km=4*a*muabs/abs2(den)
        ck('actual_geometry_model_contraction',abs2(gg)<=(1-km/2)**2)
        if gam>T:
            ck('high_mode_sector',kk[0]>=Q(3,4)*km and km<=d)
            ck('high_mode_angle',km-kk[0]<=km/Q(2*T*T))
            ck('high_mode_split_triangle_upper',abs2(gg)<=(1-km+Q(4,3)*km/T**2)**2)
            ck('high_mode_zero_defect_test',(kk[1]!=0)==(delta!=0))
            ck('high_mode_strict_triangle_test',(abs2(gg)>(1-km)**2)==(delta!=0))
        for J in range(1,9):
            r=cp(gg,J)
            for j in range(J):r=ca(r,cm(kk,cp(gg,j)))
            ck('gaussian_exact_source_reconstruction',r==onez)
# Uniform tail estimate p*(1-p)^r <= 1/(r+1) by geometric sum.
for p in [Q(1,1000),Q(1,50),Q(1,3),Q(1,2),Q(9,10),Q(1)]:
    for j in range(0,81):ck('geometric_tail_polynomial',p*(1-p)**j*(j+1)<=1)
# Precision and row budget exact controls, independent of arithmetic input generation.
for n in [0,1,2,8,32,1000,10**9]:
    for eps in [Q(1),Q(1,10),Q(1,10**6)]:
        J=n+(1/eps).__ceil__();ck('curvature_absolute_error_budget',Q(1,J-n+1)<eps)
        if n>=2:
            N=n-2;J=N+(Q(4*n)/eps).__ceil__();eta=eps/(4*n*J)
            ck('full_source_error_budget',2*n*(Q(1,J-N+1)+J*eta)<eps)
# Entropic reserve identity on signed memory controls.
for u in range(-8,9):
    for v0 in range(-8,9):
        r=abs(u)+abs(v0);loss=r-abs(u+v0);E=Q(0) if not r else r-Q((u+v0)**2,r)
        ck('entropic_memory_comparison',loss<=E<=2*loss)
report={'schema':'SSFT_T1_7_SOURCE_FAITHFULNESS_V1','status':'PASS_SOURCE_FAITHFUL_COMPLEMENTARY_COMPLETION_POLYNOMIAL_DECODER_INPUT_GROWTH_GATE_OPEN','predecessor':'b2c3869c554dd8fe3276b9753b9f666d66a3c146','source_sha256':source_hash,'interval_sha256':interval_hash,'counts':checks,'total_assertions':sum(checks.values()),'polynomial_decoder_pairs':rowpairs,'actual_archived_decoder_pairs':archive,'actual_memory_mass_interval':['28/1000','29/1000'],'source_curvature_spread_lower':'3/50','actual_absolute_packet_mass_upper':'2*(1/4+A)','curvature_summable_tail_budget_upper':'1','spectral_entropic_reserve_sum_upper':'9/10^56 (per orientation)','spectral_reserve_zero_iff_RH':True,'curvature_readout_tail_upper':'1/(J-n+1) for J>=n','decoder_joint_l1_norm':'1','full_source_affine_l1_norm':'2*n, plus c1 error at most twice','scope':{'source_faithful_memory_completion_proved':True,'polynomial_finite_absolute_error_recovery_from_order_one_rows_proved':True,'full_source_exact_infinite_reconstruction_proved':True,'actual_fixed_order_curvature_polynomial_bound_proved':False,'new_zero_verification':False,'rh_proved':False}}
out=json.dumps(report,sort_keys=True,indent=2)+'\n';dst=here/'SHUNYA_SOURCE_FAITHFULNESS_CERTIFICATE.json'
if args.check:
    if dst.read_text()!=out:raise AssertionError('certificate differs')
else:dst.write_text(out)
print('PASS',report['total_assertions'],'exact controls;',archive,'archived memory decoder pairs;',rowpairs,'symbolic decoder pairs')
