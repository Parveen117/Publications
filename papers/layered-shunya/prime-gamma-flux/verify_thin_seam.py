#!/usr/bin/env python3
"""Thin-seam closure attempt: exact Poisson algebra and actual prime-Gamma bounds."""
from fractions import Fraction as F
from pathlib import Path
import json
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
# Use a shared precision setting before building source intervals.
import verify_intrinsic_convergence as sic

ROOT=Path(__file__).resolve().parent
T=3*10**12

def k(c,y):
    if c==0:
        assert y!=0
        return F(0)
    return c/(c*c+y*y)

def propagated(b,c,y):
    assert c!=0
    return (1 if c>0 else -1)*k(b+abs(c),y)

def main():
    # Synthetic reflection-symmetric quartet controls, no actual zeros sampled.
    poisson=0;logs=0;rates=0
    for d in [F(1,8),F(1,4),F(1,2)]:
        for g in map(F,[17,101,10000]):
            for b in [F(1,1000),F(1,16),F(1,2),F(1),F(57,2)]:
                for x in [F(0),d/2,(d+1)/2,F(3,4)]:
                    for t in [F(0),g,g+1]:
                        total=F(0);expected=F(0)
                        for y in [t-g,t+g]:
                            # No denominator with zero width and zero ordinate.
                            if x+b==d and y==0: break
                            for z in [d,-d]:
                                total+=k(x+b-z,y)-propagated(b,x-z,y)
                            if x<d:
                                expected+=k(b-(d-x),y)+k(b+(d-x),y)
                        else:
                            assert total==expected
                            if x+b>d:assert total>=0
                            poisson+=1
                ratio=((b+d)**2+g*g)/((b-d)**2+g*g)
                h=pg.lograt(ratio)/2
                assert h.positive()
                assert (ratio-1)/(ratio+1)==2*b*d/(b*b+d*d+g*g)
                assert (h/b).hi<=pg.I(2*d/g**2).hi
                logs+=1
                # Exact finite error for normalized defect against its b=0 rate
                # using mean-value integrals: k_c derivative <=1/g²; compare
                # h(b)/b = (1/b) integral_(-b)^b k_(d+u)(g) du.
                rate=F(2*d,d*d+g*g)
                assert (h/b-rate).maxabs()<=pg.I(b/g**2).hi
                rates+=1
    # Imported explicit zero count: |N(Y)-N0(Y)| <= log Y+10 for Y>=T.
    pi=16*pg.atan_inverse(5)-4*pg.atan_inverse(239)
    lt=pg.lograt(T)
    tail=(lt-pg.lograt(2)-pg.logpi()+1)/(2*pi*T)+(2*lt+F(41,2))/T**2
    assert tail.hi<pg.I(F(3,2*10**12)).lo
    # Also derive a coarser independent bound from the actual real Q at s=T+1/2.
    s=F(2*T+1,2)
    gam,_=pg.gamma_layers(s,0,512,44)
    # sum log(n)n^-s <= 2^-1024 sum log(n)n^-2 <= 2*2^-1024
    # monotone for n>=2; sum <= log(2)/4 + (log(2)+1)/2 < 2.
    assert s>1026 and pg.lograt(2).hi<pg.S
    Q=gam[0]+1/s+1/(s-1)+pg.I(-F(2,2**1024),0)
    qT=Q/(2*T)
    assert qT.positive()
    actual_tail=(2+F(1,T*T))*qT
    assert tail.hi<actual_tail.lo
    rows=[]
    for anchor in [29,61]:
        b=F(2*anchor-1,2)
        vals,*_=nc.taylor(anchor,2,1024)
        Qb=vals[0]
        # Thin-seam trace P_b*u_0 differs from exact Q by D_b(0), nonnegative.
        gap=2*b*tail
        trace=Qb+pg.I(-F(gap.hi,pg.S),0)
        assert trace.positive()
        rows.append({'s':anchor,'Q_interval':Qb.bounds(),
          'boundary_trace_interval':trace.bounds(),
          'defect_upper':str(F(gap.hi,pg.S))})
    out={'status':'PASS_THIN_SEAM_CLOSURE_AUDIT_RH_OPEN',
         'precision_digits':pg.DIGITS,'synthetic_poisson_algebra_checks':poisson,
         'synthetic_shear_log_checks':logs,'synthetic_thin_rate_checks':rates,
         'T_imported':T,'normalized_shear_budget_upper':str(F(tail.hi,pg.S)),
         'independent_actual_prime_gamma_q_T_squared_interval':qT.bounds(),
         'independent_q_tail_upper':str(F(actual_tail.hi,pg.S)),
         'actual_prime_gamma_boundary_enclosures':rows,
         'thin_trace_theorem_symbolic':True,'normalized_shear_zero_proved':False,
         'fixed_ray_K_T_removed':False,'RH_proved':False}
    (ROOT/'THIN_SEAM_CERTIFICATE.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['status'],poisson,logs,rates,out['normalized_shear_budget_upper'])
if __name__=='__main__':main()
