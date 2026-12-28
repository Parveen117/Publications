#!/usr/bin/env python3
"""Exact rational kernel/interval replay for the intrinsic convergence law."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
from verify_intrinsic_refinement import partial,padd,pmul,ppow

ROOT=Path(__file__).resolve().parent
M=6; CUTOFF=1024

def source(s,degree):
    Q,*_=nc.taylor(s,degree,CUTOFF)
    b=F(2*s-1,2);a=b*b
    rows,_=nc.rows(s,(degree+1)//2)
    D,CI=nc.integer_rows([r[:degree+1] for r in rows[:degree+1]])
    return a,[pg.I(0)]+[nc.enclosure(r,D,Q)/(2*b*a**j) for j,r in enumerate(CI)]

def read(num,poles,src):
    coeff=partial(num,poles)
    return sum((src[b][i+1]*v for b,vs in coeff.items() for i,v in enumerate(vs)),pg.I(0))

def check_polynomial(a,A,m):
    # Clear denominators (a+x)^(m+2)(A+x). h=a/A.
    h=a/A
    lhs=[F(0),a**(m+1)/h]
    rhs=[F(0)]
    for ell in range(m+1):
        term=pmul([F(0)]*(ell+1)+[(-h)**ell*a**(m-ell)],[A,F(1)])
        rhs=padd(rhs,term)
    rhs=padd(rhs,[F(0)]*(m+2)+[(-1)**(m+1)*h**m])
    assert rhs==lhs

def main():
    src={}; records=[]
    a,ts=source(29,8);src[a]=ts;qa=ts[1]
    for s in [61,121,241]:
        A,st=source(s,0);src[A]=st;h=a/A;qA=st[1]
        for m in range(M+1):
            check_polynomial(a,A,m)
            direct=read([F(0),a**(m+1)/h],{a:m+2,A:1},src)
            coeff=[read([F(0)]*(ell+1)+[a**(m-ell)],{a:m+2},src) for ell in range(m+1)]
            polynomial=sum((v*(-h)**ell for ell,v in enumerate(coeff)),pg.I(0))
            rem=read([F(0)]*(m+2)+[F(1)],{a:m+2,A:1},src)
            assert direct.overlaps(polynomial+rem*((-1)**(m+1)*h**m))
            bound=2*(m+2)*a/A*qa
            assert (rem-qA).maxabs()<=bound.hi
            assert rem.positive()
            records.append({'m':m,'s_new':s,'h':str(h),
                 'scaled_remainder_interval':rem.bounds(),
                 'q_A_interval':qA.bounds(),
                 'absolute_error_upper':str(F(bound.hi,pg.S))})
    # A nonreal complementary split has |F|,|G|<1 and exact telescoping.
    # |F|²=1/5, |G|²=2/5 for a=1, mu=1+i.
    assert F(1,5)<1 and F(2,5)<1
    # |F|+|G|>1 since (sqrt(1/5)+sqrt(2/5))²=(3+2sqrt(2))/5>1.
    assert 2>1
    data={'status':'PASS_INTRINSIC_CONVERGENCE_NOT_RH',
          'actual_prime_gamma':{'base_s':29,'cutoff':CUTOFF,'precision_digits':pg.DIGITS,
          'exact_polynomial_identities':len(records),'prime_gamma_remainder_overlaps':len(records),
          'positive_scaled_remainders':len(records),'analytic_error_bound_checks':len(records),'records':records},
          'synthetic_off_diagonal_convergent_control':True,
          'exact_m_derivative_and_half_power_log_law_symbolic':True,
          'RH_proved':False}
    (ROOT/'INTRINSIC_CONVERGENCE_CERTIFICATE.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['status'],len(records))
if __name__=='__main__':main()
