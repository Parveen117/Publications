#!/usr/bin/env python3
"""PSC: exact arithmetic seam-flux and prime packet controls.
Proofs in PRIME_SEAM_COHERENCE.md. No zero list used.
"""
from fractions import Fraction as F
from math import isqrt,factorial
from bisect import bisect_right
from pathlib import Path
import hashlib,json
import verify_prime_gamma_flux as pg
pg.DIGITS=100;pg.S=10**100;pg.LOG_TERMS=120
import verify_noncollapse_source as nc
I=pg.I;S=pg.S
ROOT=Path(__file__).resolve().parent
C=65536; T=3*10**12

def sqrti(x):
    x=I(x);assert x.lo>=0
    lo=isqrt(x.lo*S);hi=isqrt(x.hi*S)
    if hi*hi<x.hi*S:hi+=1
    return I(lo,hi,raw=True)
def powlog(n):
    v=factorial(n);e=v.bit_length()-1
    return pg.atanh_log_unit(F(v,1<<e))+e*pg.atanh_log_unit(F(2))
def ceilq(x,d=12):
    z=10**d;return F(-((-x.numerator*z)//x.denominator),z)

def analytic():
    # Prime-only contour: c=1/2+1/(2m), 2c²m=m/2+1+1/(2m).
    for m in [1,2,3,10,100]:
        c=F(1,2)+F(1,2*m)
        assert 2*c*c*m==F(m,2)+1+F(1,2*m)
        assert c<=1
    # tail sum N(2^{j+1}T)/(2^j T)^2 <= 12 log T/T.
    x=F(1,2)
    assert 2*(x/(1-x)**2+2/(1-x))==12
    # both signs and seam numerator <=2 sqrt(v) give factor 48.
    tail=48*F(pg.lograt(T).hi,S)/T
    # Positive synthetic modulation, t0=20, delta=1/2:
    # poles at 1 +/- i*t0 have mu=(t0 +/- i/2)^2.
    b=F(20);lam=b*b-F(1,4)
    gain=(b*b+F(1,4))/lam
    assert gain>1 and lam>2
    # shifted high zeros |x|>=T-20; ratio x^2/lambda is enormous;
    # use exp(-q) <= 6/q³, q>=1, and |mu|<=2 Re mu.
    assert (T-20)**2-F(1,4)>16*lam
    assert F(36,16**2)<1
    # real nonzero phase: 2 atan(1/(2b)) < 1/b < b/lam < 1.
    assert 0<1/b<b/lam<1
    return {"direct_prime_packet_extra_base":"exp(1/(2*lambda))",
            "joint_refinement_lambda_ge_m":"line-scale times polynomial and sqrt(lambda)",
            "high_zero_flux_coefficient_times_sqrt_v_upper":str(ceilq(tail,18)),
            "synthetic_positive_prime_modulation_t0":str(b),
            "synthetic_heat_ray_lambda":str(lam),"synthetic_pole_gain":str(gain),
            "synthetic_is_not_zeta":True}

def prime_data():
    pp={};primes=pg.primes(C)
    # each p^k contributes log p exactly once; integer factorization controls.
    prod=[1]*(C+1)
    for p in primes:
        l=pg.lograt(p);v=p
        while v<=C:
            assert v not in pp;pp[v]=l
            for n in range(v,C+1,v):prod[n]*=p
            v*=p
    assert all(prod[n]==n for n in range(1,C+1))
    xs=sorted(pp)
    ps=[I(0)];weighted=[I(0)]
    for v in xs:
        ps.append(ps[-1]+pp[v])
        weighted.append(weighted[-1]+pp[v]/sqrti(v))
    def psi(x):return ps[bisect_right(xs,x)]
    def B(x):
        if x<=1:return I(0)
        j=bisect_right(xs,x);r=sqrti(x)
        return 2*(weighted[j]-(ps[j]+1)/r-r+2)
    # direct increment ∫ (psi+1-x)x^-3/2 on constant-psi pieces.
    def delta(u,v,P):
        r=sqrti(u);s=sqrti(v)
        return 2*(P+1)*(I(1)/r-I(1)/s)-2*(s-r)
    bound_records=[];seam_end_checks=0;critical=0;segments=0;seam_checks=0
    for j in range(0,16):
        u=2**j;v=2**(j+1)
        cuts=[u]+xs[bisect_right(xs,u):bisect_right(xs,v-1)]+[v]
        val=I(0);mx=0;lo=None
        for x,y in zip(cuts,cuts[1:]):
            P=psi(x)
            # any interior extremum lies at xcrit=psi+1; interval intersection
            c=P+1
            if c.hi>=x*S and c.lo<=y*S:
                crit=I(max(c.lo,x*S),min(c.hi,y*S),raw=True)
                ev=val+delta(x,crit,P);mx=max(mx,ev.maxabs());critical+=1
            val+=delta(x,y,P);mx=max(mx,val.maxabs());segments+=1
        assert val.overlaps(B(v)-B(u));seam_end_checks+=1
        mid=F(u+v,2)
        assert (B(mid)-B(u)+B(v)-B(mid)).overlaps(val);seam_checks+=1
        # actual finite seam bound, not certified asymptotic bound.
        bound_records.append({"j":j,"x_start":u,"x_end":v,
                              "signed_flux_end_interval":val.bounds(),
                              "whole_seam_sup_upper":str(ceilq(F(mx,S),9))})
    # Exact conservation sum psi(N/k) = log N! checked at dyadic endpoints.
    fact_checks=0
    for j in range(1,17):
        N=2**j
        conserved=sum((psi(N//k) for k in range(1,N+1)),I(0))
        actual=powlog(N)
        assert conserved.overlaps(actual);fact_checks+=1
    # Exact weighted dilation identity for finite seams: independently integrate
    # log floor(x)! + floor(x) - x H_floor(x).
    harmonic=F(0);faclog=I(0);G=[I(0),I(0)]
    for n in range(1,513):
        harmonic+=F(1,n);faclog+=pg.lograt(n)
        ru=sqrti(n);rv=sqrti(n+1)
        inc=2*(faclog+n)*(I(1)/ru-I(1)/rv)-2*harmonic*(rv-ru)
        G.append(G[-1]+inc)
    dilation=0
    for j in range(0,9):
        u=2**j;v=2*u
        val=sum(((B(F(v,k))-B(F(u,k)))/sqrti(k) for k in range(1,v+1)),I(0))
        assert val.overlaps(G[v]-G[u]);dilation+=1
    # Prime-Gamma readout check: D(s)= -zeta'/zeta(s)-1/(s-1)
    # s* integral_1^C E(x)x^(-s-1) dx from finite prime powers.
    records=[]
    for s in [3,5,29]:
        finite=sum((pp[n]*F(1,n**s) for n in xs),I(0))
        integrated=finite-F(1,s-1)+F(s,s-1)*F(1,C**(s-1))-(psi(C)+1)*F(1,C**s)
        # |E|<=x log x + x + 1; exact integral from C to inf.
        tail=F(s,C**(s-1))*(pg.lograt(C)/F(s-1)+F(1,(s-1)**2)+F(1,s-1))+F(1,C**s)
        enclosure=integrated+I(-F(tail.hi,S),F(tail.hi,S))
        Q,_,_,np,npp=nc.taylor(s,0,C)
        gamma,_=pg.gamma_layers(s,0,512,44)
        D=-(Q[0]-gamma[0]-F(1,s)-F(1,s-1))-F(1,s-1)
        assert enclosure.overlaps(D)
        records.append({"s":s,"D_interval":D.bounds(),"finite_seam_tail_upper":str(ceilq(F(tail.hi,S),100))})
    return {"prime_cutoff":C,"primes":len(primes),"prime_powers":len(xs),"precision_digits":pg.DIGITS,
            "exact_integer_factorization_checks":C-1,"factorial_conservation_checks":fact_checks,
            "integrated_dilation_overlaps":dilation,"complete_constant_psi_segments":segments,
            "possible_interior_extrema_enclosed":critical,"seam_endpoint_overlaps":seam_end_checks,
            "seam_refinement_additivity_overlaps":seam_checks,"prime_gamma_mellin_overlaps":records,
            "finite_dyadic_seam_bounds":bound_records}
def main():
    out={"status":"PASS_PRIME_SEAM_FLUX_REFINEMENT_NOT_RH","analytic_constants":analytic(),
         "exact_arithmetic":prime_data(),"bounded_seam_flux_equiv_RH_symbolic":True,
         "synthetic_positive_prime_weights_counterexample_symbolic":True,
         "uniform_seam_flux_bound_proved":False,"K_T_removed_at_all_fixed_rays":False,"RH_proved":False}
    (ROOT/"PRIME_SEAM_COHERENCE_CERTIFICATE.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
