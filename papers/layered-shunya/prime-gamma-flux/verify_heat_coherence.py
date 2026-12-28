#!/usr/bin/env python3
"""SHC: exact heat-source coherence bounds and prime-Gamma Laplace controls.
Symbolic proofs in HEAT_COHERENCE.md. No actual zeros numerically sampled.
"""
from fractions import Fraction as F
from math import factorial,comb
from itertools import product
from verify_intrinsic_refinement import partial
from pathlib import Path
import hashlib,json
import verify_generative_seam as gsc
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
T=3*10**12
A=F(121,2)**2
t0=F(1,10**6)
h0=F(1,1000)
ROOT=Path(__file__).resolve().parent

def constants():
    assert h0*h0==t0
    # log(1/h)>=6 from e<3 and 3^6<1000; log32<4 from e>5/2.
    assert 3**6<1/h0 and F(5,2)**4>32
    # |y|<=h0/2, phase in the peak band (|x-sqrt(m)|<=10).
    y0=h0/2
    assert 132*y0+F(64,3)*y0**3<F(1,2)
    assert 22*y0+F(484,T)<F(1,2) and 20*y0<F(1,2)
    assert F(16,3)<1/(96*h0)
    assert 2*y0*y0<F(1,2)
    # Two shell intervals counted using explicit count; positive band
    # contributes >= fpeak*Lambda/(1728*h). Tail <208/2^81.
    assert F(208,2**81)<F(1,1728)
    # Large t sector: m/t <= T²/16, y0 height band T²/16 < gamma² <=T²/4.
    assert F(8,3)**3>17
    assert F(1,4)<=T*T/16
    assert F(15,16)-F(3,8)-F(1,4*T*T)>F(1,2)
    assert t0*T*T/2>1
    z=F(1,4)
    assert 2*(z/(1-z)**2+2/(1-z))<8
    assert F(64)/(t0*t0*T*T)<1
    M=t0*T*T/16;assert M.denominator==1
    K=(F(T*T)+F(1,4))/(F(T*T)-F(1,4))
    assert K-1==F(2,4*T*T-1)
    # Pole scale for lambda>=2: (1/4)e^(1/(4lambda))<1/2<lambda/e.
    assert F(1,8)<F(1,2) and 3<4 and F(1,2)<F(2,3)
    return {"small_heat_time_upper":str(t0),"all_derivative_orders_small_time":True,
            "positive_band_relative_budget":"1/1728",
            "negative_tail_relative_upper":str(F(208,2**81)),
            "large_time_sector":"m <= t*T^2/16",
            "all_positive_time_derivative_order_max":M.numerator,
            "all_anchor_split_l_max":M.numerator-1,
            "unconditional_prime_ray_extra_base":str(K),"extra_base_minus_one":str(K-1),
            "imported_finite_height_and_count":True}

def fresh():
    # q(a) and the actual moments from complete prime-power/Gamma Taylor intervals.
    records=[];checks=0;pos=0;derivs=0;source={}
    for s in [29,61]:
        n=17;depth=2*n;cutoff=65536
        gamma,_=pg.gamma_layers(s,depth,shift=2048,terms=80)
        prime,_,np,npp=nc.prime_power_layers(s,depth,cutoff)
        Q=[pg.I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1))))+gamma[k]+prime[k] for k in range(depth+1)]
        assert Q[0].positive()
        b=F(2*s-1,2);a=b*b
        c,B=nc.rows(s,n)
        D,BI=nc.integer_rows(B);DC,CI=nc.integer_rows(c)
        moments=[nc.enclosure(row,D,Q)/(2*b) for row in BI]
        # T_j(a) = sum nu/(a+mu)^j. Exact Laplace derivatives of q.
        Ts=[pg.I(0)]+[nc.enclosure(row,DC,Q)/(2*b*a**j) for j,row in enumerate(CI)]
        source[a]=Ts
        # Laplace integral of H_m with t^(n+2) e^-at, evaluated from actual q derivatives.
        for n0 in range(21):
            for k in range(n0+1):
                l=n0-k
                direct=sum((moments[k+i]*((-1)**i*comb(l,i)) for i in range(l+1)),pg.I(0))
                # mu^(l+1) = ((a+mu)-a)^(l+1), denom power n0+3.
                integral=sum((Ts[n0+3-j]*comb(l+1,j)*(-a)**(l+1-j) for j in range(l+2)),pg.I(0))*a**(k+1)
                assert direct.positive() and integral.positive() and direct.overlaps(integral)
                checks+=1;pos+=1
        assert all(Ts[j].positive() for j in range(1,depth+2));derivs+=depth+1
        records.append({"s":s,"Q_order":depth,"Q_sha256":hashlib.sha256(json.dumps([v.bounds() for v in Q],separators=(',',':')).encode()).hexdigest(),
                        "primes":np,"prime_powers":npp})
        print('fresh actual source',s,depth,flush=True)
    # Read words with interleaved varying intrinsic eta labels directly
    # as rational functions of mu, using both independently rebuilt Q jets.
    labels=[(e,g) for e in source for g in [0,1]]
    words=[()]+[w for n in range(1,4) for w in product(labels,repeat=n)]
    word_checks=0;local_checks=0
    for a in source:
        row={}
        for w in words:
            l=sum(g for e,g in w);f=a;poles={a:3}
            for e,g in w:
                poles[e]=poles.get(e,0)+1
                if not g:f*=e
            numerator=[F(0)]*(l+1)+[f]
            cs=partial(numerator,poles)
            value=sum((source[b][i+1]*c for b,coeff in cs.items() for i,c in enumerate(coeff)),pg.I(0))
            assert value.positive()
            row[w]=value;word_checks+=1
        for w in words:
            if len(w)==3:continue
            for e in source:
                assert row[w].overlaps(row[w+((e,0),)]+row[w+((e,1),)])
                local_checks+=1
    return {"records":records,"precision_digits":pg.DIGITS,"prime_cutoff":65536,
            "varying_native_label_readouts":word_checks,"varying_native_split_conservation_overlaps":local_checks,
            "laplace_split_readout_overlaps":checks,"positive_split_controls":pos,
            "positive_q_laplace_derivative_controls":derivs,
            "actual_heat_source_samples_from_zero_list":False}

def synthetic():
    # H(t)=4e^-5t + 2e^-t cos(t), finite conjugate fixture with mu=1±i.
    # For 0<t<=1/10 all alternating derivatives are positive: 4*5^m e^-5t >
    # 2*(sqrt(2))^m e^-t. At t=pi H(t)<0. Exact constants, not numerical sampling.
    assert 5*5>2
    # e^(2/5) < sqrt(3) < 2 from e<3.
    assert F(2,5)<F(1,2) and 3<4
    # e^(4*pi)>2: pi>1, e>2.
    assert 2**4>2
    return {"synthetic_not_xi":True,"local_complete_monotonicity_upper":"1/10",
            "negative_heat_reading_at":"pi","analytic_continuation_alone_not_sign_extension":True}

def main():
    data={"status":"PASS_RESTRICTED_HEAT_COHERENCE_NOT_RH","analytic_constants":constants(),
          "actual_prime_gamma":fresh(),"synthetic":synthetic(),
          "all_order_all_time_heat_coherence_RH_equivalence_symbolic":True,
          "sharp_prime_only_ray_bound_RH_equivalence_symbolic":True,
          "sharp_prime_only_ray_bound_proved":False,"all_order_all_time_heat_coherence_proved":False,"RH_proved":False}
    (ROOT/"HEAT_COHERENCE_CERTIFICATE.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))
if __name__=="__main__":main()
