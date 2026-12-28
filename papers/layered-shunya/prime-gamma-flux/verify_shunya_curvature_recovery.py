#!/usr/bin/env python3
"""Exact rational recovery and actual spectral-gap certificate; no float or zero table."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from pathlib import Path
from hashlib import sha256
import argparse, json

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--source',type=Path,default=here.parent.parent/'native-infinite-layer-cut'/'CERTIFICATE.json')
ap.add_argument('--intervals',type=Path,default=here.parent/'source_intervals.json')
ap.add_argument('--check',action='store_true')
args=ap.parse_args(); checks={}
def ck(tag,ok):
    if not ok:raise AssertionError(tag)
    checks[tag]=checks.get(tag,0)+1
raw=args.source.read_bytes();ints=args.intervals.read_bytes()
source_hash='1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d'
interval_hash='efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d'
ck('source_hash',sha256(raw).hexdigest()==source_hash);ck('interval_hash',sha256(ints).hexdigest()==interval_hash)
jet=next(f['jet'] for f in json.loads(raw)['fixtures'] if f['kind']=='complete_actual_single_point_layers')
ex=json.loads(ints);ck('actual_record',jet['a']==ex['anchor']=='3249/4' and jet['moments']==ex['moments'] and jet['degree']==15)
mom=[tuple(map(Q,p)) for p in jet['moments']];q0=tuple(map(Q,jet['q0']))
ck('source_q_floor',q0[0]>Q(1,100));ck('source_C0_interval',Q(115,1000)<mom[1][0]-mom[2][1]<=mom[1][1]-mom[2][0]<Q(116,1000))
a=Q(3249,4);T=3*10**12;L=95*10**47
A=400*a*(10+Q(1,9))/T**3;d=4*a/T**2;alpha=a/(a+T*T)**2
b=Q(3,4);rho=Q(3,5);kappa=1-Q(1,10**7)
# Actual first three curvature-power signed moments; all degree <= 6.
def curv_interval(m):
    lo=hi=Q(0)
    for j in range(m+2):
        c=Q(4)**m*(-1)**j*comb(m+1,j);u,v=mom[m+1+j]
        lo+=min(c*u,c*v);hi+=max(c*u,c*v)
    return lo,hi
s0,s1,s2=[curv_interval(j) for j in range(3)]
ck('actual_positive_curvature_moments',min(s0[0],s1[0],s2[0])>0)
ck('actual_nonzero_curvature_variance',s0[0]*s2[0]-s1[1]**2>Q(3,50)*s0[1]**2)
ck('tail_A',A<Q(13,10**32));ck('actual_low_mass_floor',s0[0]-A>Q(115,1000))
ck('actual_low_curvature_mean_floor',(s1[0]-A*d)>b*(s0[1]+A))
ck('ACT_block_exponent',L*alpha/(2*(1-alpha))<48)
ck('exponential_elementary_upper',Q(11,4)>sum(Q(1,factorial(i)) for i in range(6))+Q(1,600)) # tail after 5 <= 7/(6*720) < 1/600? check below
ck('normalized_damping_ratio',d*Q(11,4)**48/b<rho)
ck('raw_damping_ratio',d*Q(11,4)**48<Q(1,2)<kappa)
ck('normalized_mass_floor',A<Q(5,1000) and d<b)
ck('normalized_excess_constant',2*A/Q(11,100)<Q(3,10**30))
ck('raw_ratio_prefactor',mom[1][0]-mom[2][1]>Q(2,5)*(Q(1,4)+A))

# Outward-rounded rational real intervals, at 96 dyadic bits. Every operation
# rounds OUT, including exact rational inputs; Taylor tails are added explicitly.
S=2**96
def rd(lo,hi):
    lo,hi=Q(lo),Q(hi);assert lo<=hi
    return Q((lo*S).__floor__(),S),Q((hi*S).__ceil__(),S)
def I(x):return rd(x,x)
def add(x,y):return rd(x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[1],-x[0])
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    p=[u*v for u in x for v in y];return rd(min(p),max(p))
def div(x,y):
    assert not y[0]<=0<=y[1]
    return mul(x,rd(1/y[1],1/y[0]))
def widen(x,e):return rd(x[0]-e,x[1]+e)
def cadd(z,w):return add(z[0],w[0]),add(z[1],w[1])
def cmul(z,w):return sub(mul(z[0],w[0]),mul(z[1],w[1])),add(mul(z[0],w[1]),mul(z[1],w[0]))
def cscale(z,r):return mul(z[0],r),mul(z[1],r)
def cdiv(z,w):
    den=add(mul(w[0],w[0]),mul(w[1],w[1]));out=cmul(z,(w[0],neg(w[1])))
    return div(out[0],den),div(out[1],den)
def logsmall(x):
    assert 1<=x<=2
    r=(x-1)/(x+1);assert 0<=r<=Q(1,3)
    p=2*sum((r**(2*j+1)/Q(2*j+1) for j in range(40)),Q(0))
    tail=2*r**81/(81*(1-r*r))
    return rd(p,p+tail)
log2=logsmall(Q(2)); logs={}
for k in range(1,65):
    h=k.bit_length()-1;logs[k]=add(mul(I(h),log2),logsmall(Q(k,2**h)))
    ck('log_bound',0<=logs[k][0]<=logs[k][1]<5)
def invsqrt(k):
    u=isqrt(k*S*S);return div(I(1),rd(Q(u,S),Q(u+1,S)))
def cis(x):
    x=mul(x,I(Q(1,256)));assert max(map(abs,x))<1
    z=(I(0),x);term=(I(1),I(0));v=term
    for j in range(1,21):
        term=cscale(cmul(term,z),I(Q(1,j)));v=cadd(v,term)
    e=Q(1,factorial(21));v=tuple(widen(t,e) for t in v)
    for _ in range(8):v=cmul(v,v)
    return v
# For every t in [28.49,28.51], the phase differs from t0 by <= |dt| log k.
t0=Q(57,2);dt=Q(1,100);t=rd(t0-dt,t0+dt);s=(I(Q(1,2)),t)
terms=[]
for k in range(1,65):
    z=cis(mul(I(-t0),logs[k]));phase_err=dt*logs[k][1]
    z=tuple(widen(u,phase_err) for u in z)
    terms.append(cscale(z,invsqrt(k)))
N=64;z=(I(0),I(0))
for v in terms[:-1]:z=cadd(z,v)
fn=terms[-1]
z=cadd(z,cscale(fn,I(Q(1,2))))
z=cadd(z,cdiv(cscale(fn,I(N)),(I(Q(-1,2)),t)))
z=cadd(z,cscale(cmul(s,fn),I(Q(1,12*N))))
p3=cmul(cmul(s,(I(Q(3,2)),t)),(I(Q(5,2)),t))
z=cadd(z,cscale(cmul(p3,fn),I(Q(-1,720*N**3))))
# Euler--Maclaurin B4 remainder: |(s)_4| <= 30^4, max |B4|=1/30.
ck('EM_modulus',Q(7,2)**2+(t0+dt)**2<30**2)
R=Q(30**4,720)*Q(2,7)/N**3/8
ck('EM_remainder_small',R<Q(1,1000));z=tuple(widen(u,R) for u in z)
ck('actual_zero_free_interval',z[0][0]>1)
# For the verified-height real modes outside that interval, K <= 1 - 1e-7.
for g in [t0-dt,t0+dt]:ck('actual_maxK_gap',((a-g*g)/(a+g*g))**2>1-kappa)

# Bernstein block extraction, polynomial ratio optimal among diagonal maps.
def poly(n,k,m=0):
    r=k+m+1;u=n-k+m+1;p=[Q(0)]*(r+u+1)
    for j in range(u+1):p[r+j]=Q(4)**m*comb(n,k)*(-1)**j*comb(u,j)
    return p
def evali(p):
    lo=hi=Q(0)
    for c,(l,h) in zip(p,mom):lo+=min(c*l,c*h);hi+=max(c*l,c*h)
    assert len(p)<=len(mom);return lo,hi
actual_pairs=0
for n in range(65):
    for m in range(n//2+1):
        max_r=Q(comb(n,m),4**m)
        for k in range(m,n-m+1):
            r=Q(comb(n,k),4**m*comb(n-2*m,k-m))
            ck('exact_recovery_multiplier',r<=max_r)
            if k in (m,n-m):ck('sharp_edge_multiplier',r==max_r)
            if n<=24:ck('source_independent_polynomial_recovery',poly(n,k)==[r*c for c in poly(n-2*m,k-m,m)])
            if n<=13:
                lo,hi=evali(poly(n,k));lo2,hi2=evali(poly(n-2*m,k-m,m));ck('actual_archived_recovery',lo==r*lo2 and hi==r*hi2 and lo>0);actual_pairs+=1
# Factorial readout identity at arbitrary rational test points.
for n in range(1,18):
    for j in range(n+1):
        for y in (Q(0),Q(1,7),Q(2,5),Q(1)):
            val=sum(Q(comb(k,j),comb(n,j))*comb(n,k)*y**k*(1-y)**(n-k) for k in range(j,n+1))
            ck('factorial_source_readout',val==y**j)
# Square-root lift inequality with exact rational roots.
for i in range(17):
    for j in range(17):
        u=Q(i,11);v=Q(j,11);ck('recognition_root_lift_contraction',(u-v)**2<=abs(u*u-v*v))
# Worst-case cancellation reserve.
for u in range(-8,9):
    for v in range(-8,9):
        r=abs(u)+abs(v);loss=r-abs(u+v);E=Q(0) if not r else r-Q((u+v)**2,r)
        ck('entropic_loss_comparison',loss<=E<=2*loss)
# Positive finite source: increasing insertion can erase a genuine source
# channel even without signed cancellation. Equal maximum-K modes retained.
ys=[Q(1,5),Q(2,5),Q(3,5)];weights=[Q(1,3)]*3
vs=[y*(1-y) for y in ys];Ks=[4*v for v in vs];km=max(Ks)
ck('positive_control_K_tie',Ks[1]==Ks[2]==km>Ks[0])
rows=[]
for m in range(1,25):
    n=m+2;raw=[sum(w*v*K**m*comb(n,k)*y**k*(1-y)**(n-k) for y,w,v,K in zip(ys,weights,vs,Ks)) for k in range(n+1)]
    norm=sum(raw);p=[x/norm for x in raw]
    star=[Q(1,2)*comb(n,k)*sum(y**k*(1-y)**(n-k) for y in ys[1:]) for k in range(n+1)]
    lost=weights[0]*vs[0]*Ks[0]**m/norm
    ck('positive_control_tilt_exact_mass',sum(p)==sum(star)==1)
    ck('positive_control_tilt_TV_bound',sum(abs(u-v) for u,v in zip(p,star))<=2*lost)
    ck('positive_control_original_mass_not_restored',sum(weights[i]*vs[i] for i in range(3))>norm)
    if m in [1,4,12,24]:rows.append({'m':m,'lost_channel_fraction':str(lost),'raw_mass':str(norm)})
report={'schema':'SCRE_T1_7_SHUNYA_CURVATURE_RECOVERY_V1','status':'PASS_RAW_POLYNOMIAL_RECOVERY_IMPOSSIBLE_NORMALIZED_DIAGONAL_COMPLETION_ORIGINAL_GATE_OPEN','predecessor':'88697696587809703324161cf2c47be3a6b9a423','source_sha256':source_hash,'interval_sha256':interval_hash,'counts':checks,'total_assertions':sum(checks.values()),'actual_archived_recovery_pairs':actual_pairs,'actual_zero_free_t_interval':[str(t0-dt),str(t0+dt)],'actual_zeta_real_interval':[str(x) for x in z[0]],'actual_zeta_imag_interval':[str(x) for x in z[1]],'EM_remainder':str(R),'K_upper':str(kappa),'normalization_floor_b':str(b),'diagonal_block':str(L),'normalized_damping_ratio_upper':str(rho),'normalized_excess_upper':'3/10^30 * (3/5)^m','original_K_variance_lower':'3/50','normalized_original_mismatch_proved':True,'positive_tilt_controls':rows,'scope':{'actual_local_zero_exclusion':True,'new_zero_height_verification':False,'raw_relative_polynomial_recovery_disproved':True,'fixed_insertion_polynomial_recovery_proved':True,'normalized_diagonal_completion_proved':True,'original_source_polynomial_bound_proved':False,'rh_proved':False}}
out=json.dumps(report,sort_keys=True,indent=2)+'\n';dst=here/'SHUNYA_CURVATURE_RECOVERY_CERTIFICATE.json'
if args.check:
    if dst.read_text()!=out:raise AssertionError('certificate differs')
else:dst.write_text(out)
print('PASS',report['total_assertions'],'exact assertions; actual Re zeta enclosure',z[0],'; actual recovery pairs',actual_pairs)
