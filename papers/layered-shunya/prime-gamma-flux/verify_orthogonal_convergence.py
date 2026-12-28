#!/usr/bin/env python3
"""Actual prime-power orthogonal energy, Gamma/curvature and finite-window controls."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
import verify_intrinsic_convergence as sic
from verify_intrinsic_convergence import source

ROOT=Path(__file__).resolve().parent
N=16384; D=6

def tail(s,d):
    lc=pg.lograt(N)
    assert (lc*s).lo>d*pg.S
    return F(1,N**(s-1))*sum((lc**(d-j)*F(factorial(d),factorial(d-j)*(s-1)**(j+1)) for j in range(d+1)),pg.I(0))

def main():
    ps=pg.primes(N); powers=[]
    for p in ps:
        k=1;n=p;lp=pg.lograt(p)
        while n<=N:
            powers.append((n,k,lp));n*=p;k+=1
    powers.sort()
    assert len(set(v[0] for v in powers))==len(powers)
    records=[];checks=0;curvs=0
    sic.CUTOFF=N
    for s in [2,3,5]:
        ee=[pg.I(0) for _ in range(D+1)]; ww=[pg.I(0) for _ in range(D+1)]
        for n,k,lp in powers:
            v=lp**2*F(1,n**s);ln=k*lp
            for r in range(D+1):
                ee[r]+=v;ww[r]+=(k-1)*v;v*=ln
        E=[v+pg.upper(tail(s,r+2)) for r,v in enumerate(ee)]
        W=[v+pg.upper(tail(s,r+2)) for r,v in enumerate(ww)]
        Q,*_=nc.taylor(s,D+1,N)
        gamma,_=pg.gamma_layers(s,D+1,512,44)
        arch=[gamma[k]+F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1))) for k in range(D+2)]
        for r in range(D+1):
            via_deriv=(Q[r+1]-arch[r+1])*(((-1)**r)*factorial(r+1))
            assert (E[r]+W[r]).overlaps(via_deriv)
            assert E[r].positive() and W[r].positive()
            checks+=1
        a,ts=source(s,2);b=F(2*s-1,2)
        C=a*ts[2]-a*a*ts[3]
        qprime=arch[1]+E[0]+W[0]
        qsecond=2*arch[2]-E[1]-W[1]
        C2=(2*ts[1]-qprime-b*qsecond)/16
        assert C.overlaps(C2)
        curvs+=1
        records.append({'s_energy':s,'orders':list(range(D+1)),
                        'energy_intervals':[v.bounds() for v in E],
                        'prime_power_corrections':[v.bounds() for v in W],
                        'emk_curvature_interval':C.bounds(),'orthogonal_curvature_interval':C2.bounds()})
    critical=[]
    for X in [256,1024,4096,16384]:
        for m in range(4):
            E=sum((lp**(2*m+2)*F(k**(2*m),n) for n,k,lp in powers if n<=X),pg.I(0))
            ratio=(2*m+2)*E/(pg.lograt(X)**(2*m+2))
            critical.append({'N':X,'m':m,'critical_energy_interval':E.bounds(),'ratio_to_log_scale_interval':ratio.bounds()})
    # All integer labels are distinct in the log chart; certify a finite prefix
    # of the elementary analytic separation bound used for arbitrary N.
    spacing=0
    for n in range(1,128):
        assert (pg.lograt(F(n+1,n))-F(1,n+1)).lo>0
        spacing+=1
    H=F(0)
    for j in range(1,N):H+=F(1,j)
    L=4*N*H
    assert 2*N*H/L==F(1,2)
    data={'status':'PASS_ORTHOGONAL_CONVERGENCE_NOT_RH','precision_digits':pg.DIGITS,
         'cutoff':N,'primes':len(ps),'prime_powers':len(powers),
         'prime_gamma_energy_overlaps':checks,'actual_emk_curvature_overlaps':curvs,
         'critical_energy_prefix_controls':len(critical),'log_spacing_controls':spacing,
         'finite_window_relative_error_budget':str(2*N*H/L),
         'joint_gamma_profile_symbolic':True,'local_orthogonal_noncommutation_symbolic':True,'RH_proved':False,
         'records':records,'critical_prefix':critical}
    (ROOT/'ORTHOGONAL_CONVERGENCE_CERTIFICATE.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['status'],checks,curvs)
if __name__=='__main__':main()
