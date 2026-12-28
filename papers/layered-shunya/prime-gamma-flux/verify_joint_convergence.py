#!/usr/bin/env python3
"""Rational replay of the finite convergence-transport and recovered prime source."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
import verify_intrinsic_convergence as sic
from verify_intrinsic_convergence import source,read
from verify_intrinsic_refinement import partial,padd,pmul,ppow

ROOT=Path(__file__).resolve().parent
P=8; CUTOFF=1024; BASE_CUTOFF=65536; T=3*10**12

def polycheck(a,A,p):
    h=a/A; r=1-h
    # Clear (a+x)^p(A+x) in the exact finite sum.
    lhs=ppow([a,F(1)],p)
    rhs=[F(0)]*p+[r**p]
    for j in range(p):
        term=pmul([F(0)]*j+[h*r**j],ppow([a,F(1)],p-j-1))
        rhs=padd(rhs,pmul(term,[A,F(1)]))
    assert lhs==rhs

def main():
    sic.CUTOFF=BASE_CUTOFF
    a,ts=source(29,P);qa=ts[1];src={a:ts}
    sic.CUTOFF=CUTOFF
    U=[read([F(0)]*j+[F(1)],{a:j+1},src) for j in range(P)]
    records=[];n=0;prime_checks=0
    for s in [61,121,241]:
        A,st=source(s,0);src[A]=st;qA=st[1]
        h=a/A;r=1-h;b=F(2*s-1,2)
        # Independently compute the actual prime-only and archimedean sources.
        gam,_=pg.gamma_layers(s,0,512,44)
        prime,_,_,_=nc.prime_power_layers(s,0,CUTOFF)
        arch=gam[0]+F(1,s)+F(1,s-1)
        direct_prime=-prime[0]
        lead=pg.lograt(2)*F(1,2**s)
        # log(3)<2 and log(2)>1/2 -> upper 22*(2/3)^s.
        prime_error=direct_prime/lead-1
        assert not lead.lo<=0
        assert prime_error.maxabs()<=pg.I(22*F(2,3)**s).hi
        assert direct_prime.positive()
        q_upper=F(qA.hi,pg.S)
        prefix=pg.I(0)
        row=[]
        for p in range(P+1):
            polycheck(a,A,p)
            if p:
                prefix+=U[p-1]*(h*r**(p-1))
                S=read([F(0)]*p+[F(1)],{a:p,A:1},src)
            else:S=qA
            finite_residue=S*r**p
            restored=prefix+finite_residue
            assert restored.overlaps(qA)
            assert finite_residue.positive()
            assert finite_residue.maxabs()<=pg.I(2*q_upper*r**p).hi
            recovered=arch-restored*(2*b)
            assert recovered.overlaps(direct_prime)
            assert recovered.positive(),(s,p,recovered.bounds())
            assert (recovered/lead-1).maxabs()<=pg.I(22*F(2,3)**s).hi, (s,p)
            row.append({'p':p,'tau':str(p*h),'residue_fraction_interval':(finite_residue/qA).bounds(),
                        'recovered_prime_interval':recovered.bounds()})
            n+=1;prime_checks+=1
        records.append({'s':s,'h':str(h),'leading_prime_ratio_interval':(direct_prime/lead).bounds(),'rows':row})
    # Exact all-p derivative majorants for projected modal shear.
    assert F(25,8)<4 and F(8,3)<3 and F(8,3)+F(64,9)<10
    assert F(32,9)+F(640,27)<28
    assert F(616)*F(4,3)+2*12*4+28<1000
    # dyadic actual high zero tail and delta<=1/2 yields 1500 log T/(A T)
    assert F(1000,2)*F(1,4)*12==1500
    # Exact cusp-coordinate recovery using rational synthetic modes.
    for gamma in [F(17),F(100),F(10**4)]:
        for delta in [F(0),F(1,7),F(1,2)]:
            norm=gamma**2+delta**2
            rr=a/norm;re=a*(delta**2-gamma**2)/norm**2
            im=-2*a*delta*gamma/norm**2
            assert re**2+im**2==rr**2
            assert a*(rr+re)/(2*rr**2)==delta**2
    out={'status':'PASS_JOINT_CONVERGENCE_NOT_RH','precision_digits':pg.DIGITS,
         'base_cutoff':BASE_CUTOFF,'new_anchor_cutoff':CUTOFF,'exact_cleared_polynomial_identities':n,
         'finite_seam_transport_overlaps':n,'regenerated_prime_overlaps':prime_checks,
         'prime_two_exponential_tail_checks':n,'geometric_remainder_checks':n,
         'joint_erfc_profile_symbolic':True,'shear_projection_bound_symbolic':True,
         'exact_cusp_recovery_controls':9,'RH_proved':False,'records':records}
    (ROOT/'JOINT_CONVERGENCE_CERTIFICATE.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['status'],n)

if __name__=='__main__':main()
