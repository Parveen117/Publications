#!/usr/bin/env python3
"""Rational source-tail bounds for arbitrary signed sparse Lambda powers.

Five retained actual SE48 disks and S1 verified height are inputs.
The all-exponent inequality uses the classical Schur alternant identity
in SIGNED_GAP.md; finite rational fixtures only check its specialization.
"""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import json, sympy as sp
T=3*10**12
CENTRES=list(map(F,["14.134725141735","21.022039638772","25.010857580146",
                    "30.424876126791","32.935061722570"]))
RADIUS=F(1,10**6)

def ceilgrid(x,scale=10**24):
    return F(-((-x.numerator*scale)//x.denominator),scale)

def actual(s):
    a=F(2*s-1,2)**2
    uT=a/(a+T*T-F(1,4))
    assert (10+F(s,2))/F(2*s-1)<F(1,2)
    heights=[(c-RADIUS,c+RADIUS) for c in CENTRES]
    xs=[(a/(a+hi*hi),a/(a+lo*lo)) for lo,hi in heights]
    assert all(0<uT<lo<=hi<1 for lo,hi in xs)
    Cs=[]
    for i,(lo,hi) in enumerate(xs):
        kmin=2*lo*(1-hi)/(a+heights[i][1]**2)
        Bi=F(1)
        for j,(jlo,jhi) in enumerate(xs):
            if j!=i:
                sep=max(lo-jhi,jlo-hi)
                assert sep>0
                Bi*=(uT+jhi)/sep
        Cs.append(Bi*Bi/kmin)
    beta=2*uT*sum(Cs)
    defect=2*beta/(1+beta)
    assert defect<F(2,10**12)
    return {'s':s,'max_monomial_terms':5,'max_coefficient_sign_changes':4,
            'term_cap_for_sign_change_gate':None,'exponent_cap':None,
            'tail_over_protected_low_upper':str(ceilgrid(beta)),
            'one_minus_kappa_upper':str(ceilgrid(defect))}

def controls():
    xs=list(map(sp.Rational,['1/5','1/3','1/2','2/3','4/5']))
    y=sp.Rational(1,100)+sp.I/200;radius=sp.Rational(1,50)
    assert sp.expand(y*sp.conjugate(y))<radius**2
    count=0
    for exps in ((0,1,2,3,4),(0,1,7,13,19),(3,5,9,20,31),(0,3,17,101,500)):
        A=sp.Matrix([[t**j for j in exps] for t in xs])
        assert A.det()>0
        # Rational complex row replacement via inverse; exact cardinal values.
        sparse=(sp.Matrix([[sp.expand(y**j) for j in exps]])*A.inv())
        for i,t in enumerate(xs):
            B=sp.prod((radius+z)/abs(t-z) for j,z in enumerate(xs) if i!=j)
            w=sp.expand(sparse[i])
            q=sp.expand(w*sp.conjugate(w))
            assert q<=B*B
            # Cardinal coefficient envelope, stronger than one complex evaluation.
            l1=sum(abs(A.inv()[j,i])*radius**e for j,e in enumerate(exps))
            assert l1<=B
            count+=2
        for j,e in enumerate(exps):
            assert sp.expand(sum(sparse[i]*t**e for i,t in enumerate(xs))-y**e)==0
            count+=1
    # Dense signed coefficients, up to four reversals. Synthetic only.
    Bs=[sp.prod((radius+z)/abs(t-z) for j,z in enumerate(xs) if i!=j)
        for i,t in enumerate(xs)]
    dense=0
    for signs in ([1]*12,[1]*3+[-1]*3+[1]*2+[-1]*2+[1]*2,
                  [-1]*6+[1]*6):
        coeff=[sp.Rational(sig*(j+1),j+2) for j,sig in enumerate(signs)]
        vals=[sum(c*t**(2*j) for j,c in enumerate(coeff)) for t in xs]
        env=sum(abs(c)*radius**(2*j) for j,c in enumerate(coeff))
        assert env<=sum(abs(v)*B for v,B in zip(vals,Bs))
        dense+=1
    # Negative control: five reversals annihilate the five real samples.
    x=sp.symbols('x');p=sp.Poly(sp.prod(x-t for t in xs),x)
    cs=p.all_coeffs()
    assert sum(1 for a,b in zip(cs,cs[1:]) if a*b<0)==5
    assert all(p.eval(t)==0 for t in xs) and p.eval(0)!=0
    return {'sparse_and_cardinal_controls':count,'dense_sign_change_controls':dense,
            'blind_annihilator_negative_control':1}
def main():
    rows=[actual(s) for s in (29,31)]
    n=controls()
    result={'status':'PASS_UNBOUNDED_EXPONENTS_BOUNDED_SIGN_REVERSALS_NOT_RH',
            'source_input':'Publications/papers/native-prime-observation-closure/sources/SE48.md Section 5',
            'centre_ordinates':list(map(str,CENTRES)),'disk_radius':str(RADIUS),
            'verified_height':T,'synthetic_exact_checks':n,'actual_bounds':rows,'all_order_RH':False}
    (Path(__file__).resolve().parent/'SPARSE_GAP_CERTIFICATE.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
