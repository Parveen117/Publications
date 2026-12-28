#!/usr/bin/env python3
"""Exact controls for blind-ideal comparison and factorial-rate reductions.
Relies on the written analytic proof for the infinite-depth conclusion.
Synthetic nodes are deliberately not actual zeta zero data.
"""
from fractions import Fraction as F
from math import prod,factorial
from pathlib import Path
import json,hashlib
import sympy as sp
from verify_sparse_gap import CENTRES,RADIUS

def ceilgrid(x,scale=10**6):
    return F(-((-x.numerator*scale)//x.denominator),scale)

def actual_L(s):
    a=F(2*s-1,2)**2;hs=[(c-RADIUS,c+RADIUS) for c in CENTRES]
    xs=[(a/(a+hi*hi),a/(a+lo*lo)) for lo,hi in hs]
    assert (10+F(s,2))/F(2*s-1)<F(1,2)
    vals=[]
    for i,(lo,hi) in enumerate(xs):
        kmin=2*lo*(1-hi)/(a+hs[i][1]**2)
        B=F(1)
        for j,(jlo,jhi) in enumerate(xs):
            if i!=j:
                sep=max(lo-jhi,jlo-hi);assert sep>0
                B*=(1+jhi)/sep
        vals.append(B*B/kmin)
    L=ceilgrid(max(F(1),4*sum(vals)))
    return {'s':s,'cut_size':5,'L_upper':str(L),
            'loss_9L_upper':str(9*L),
            'blind_ideal_epsilon_lower_factor':str(1/(9*L))}

def positive(A):
    n=A.rows;L=sp.eye(n);d=[]
    for i in range(n):
        for j in range(i):
            L[i,j]=(A[i,j]-sum(L[i,k]*L[j,k]*d[k] for k in range(j)))/d[j]
        x=A[i,i]-sum(L[i,k]**2*d[k] for k in range(i))
        if x<=0:return False
        d.append(x)
    return True

def pair_banks(nodes,roots,n):
    z=[[sp.expand(r*u**j) for j in range(n)] for u,r in zip(nodes,roots)]
    E=sp.Matrix(n,n,lambda i,j:sp.simplify(sum(sp.re(q[i]*sp.conjugate(q[j])) for q in z)))
    P=sp.Matrix(n,n,lambda i,j:sp.simplify(sum(sp.re(q[i])*sp.re(q[j]) for q in z)))
    assert positive(E) and positive(P)
    return E,P

def comparison_controls():
    x=sp.symbols('x',real=True)
    real=[sp.Rational(1,j) for j in range(2,12)]
    z=sp.Rational(1,4)+sp.I/8
    nodes=real+[z,sp.conjugate(z)]
    roots=[sp.Rational(1,j) for j in range(2,12)]+[(2+sp.I)/5,(2-sp.I)/5]
    E,P=pair_banks(nodes,roots,8)
    Fcut=real[:2]
    b=sp.Poly(sp.prod(x-t for t in Fcut),x)
    L=sp.Integer(1)
    # Direct fixture interpolation bound: 4 is a valid total |k| budget.
    assert sum(r*sp.conjugate(r) for r in roots)<4
    L=max(L,4*sum((sp.prod((1+t)/abs(u-t) for t in Fcut if t!=u))**2/roots[i]**2 for i,u in enumerate(Fcut)))
    records=[]
    for m in range(1,7):
        n=m+2
        J=sp.Matrix(n,m,lambda i,j:b.nth(i-j) if i>=j else 0)
        Ee=E[:n,:n];Pp=P[:n,:n];EF=J.T*Ee*J;PF=J.T*Pp*J
        low=sp.Rational(0);hi=sp.Rational(2)
        for _ in range(48):
            mid=(low+hi)/2
            if positive(2*PF-mid*EF):low=mid
            else:hi=mid
        assert low>0 and positive(2*Pp-(low/(9*L))*Ee)
        records.append({'blind_width':m,'full_width':n,'blind_epsilon_lower':str(low),
                        'full_epsilon_lower_via_cut':str(low/(9*L))})
    ratios=[];prior_E=prior_P=sp.Integer(1);prod_r=sp.Integer(1)
    for n in range(1,9):
        dE=E[:n,:n].det();dP=P[:n,:n].det()
        r=(dP/prior_P)/(dE/prior_E)
        assert 0<r<=1
        prod_r*=r
        assert sp.cancel(prod_r-dP/dE)==0
        assert positive(2*P[:n,:n]-dP/dE*E[:n,:n]) # ε≥2D, conservative D test
        ratios.append(str(r));prior_E,prior_P=dE,dP
    return {'L':str(L),'blind_comparisons':records,'innovation_ratios':ratios}

def product_controls():
    # Synthetic infinite real nodes 1/(j+3)^2, weight 1/(j+3)^4.
    # A nonreal pair has k=1 each. The actual zeta support is not used here.
    v=sp.Rational(1,2)+sp.I/4;vb=sp.conjugate(v)
    x=sp.symbols('x',real=True);out=[]
    for m in (1,4,8,12,16):
        real=[sp.Rational(1,(j+3)**2) for j in range(1,m+1)]
        Av=sp.prod((x-t)/(v-t) for t in real)
        Ab=sp.prod((x-t)/(vb-t) for t in real)
        p=sp.Poly(sp.expand(sp.I*(x-vb)/(v-vb)*Av
                            -sp.I*(x-v)/(vb-v)*Ab),x)
        assert p.eval(v).expand()==sp.I and p.eval(vb).expand()==-sp.I
        assert all(p.eval(t)==0 for t in real)
        # For all remaining y, |y-t|<=t for y real in [0,t_min].
        # |v-t|>=1/2-1/16 =7/16; |v-vb|=1/2;
        # |y-vb|<1. Thus sup |p| <=4 (16/7)^m product(t).
        cap=4*sp.Rational(16,7)**m*sp.prod(real)
        # Product(t)=(3!/(m+3)!)², exactly.
        assert sp.prod(real)==sp.Rational(factorial(3),factorial(m+3))**2
        eta=sp.Rational(1,(m+4)**2)
        # Coefficient envelope may be looser than the product bound;
        # check direct values at three rational tail points.
        assert all(abs(p.eval(eta*f))<=cap for f in (0,sp.Rational(1,2),1))
        mass=sp.Rational(1,3*(m+3)**3)
        upper=cap**2*mass
        out.append({'depth':m+2,'epsilon_upper':str(upper),
                    'factorial_product':str(sp.prod(real))})
    return out

def main():
    root=Path(__file__).resolve().parent
    output={'status':'PASS_RATE_REDUCTIONS_NOT_RH',
            'actual_cut_bounds':[actual_L(s) for s in (29,31)],
            'synthetic_controls':comparison_controls(),
            'synthetic_factorial_isolation_controls':product_controls(),
            'asymptotic_count_constants_not_numerically_evaluated':True,
            'arbitrary_sign_exponential_bound_proved':False,
            'all_order_RH':False}
    (root/'NONCOLLAPSE_RATE_CERTIFICATE.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'status':output['status'],'actual_cut_bounds':output['actual_cut_bounds'],
                      'blind_controls':len(output['synthetic_controls']['blind_comparisons']),
                      'innovation_controls':len(output['synthetic_controls']['innovation_ratios']),
                      'factorial_controls':len(output['synthetic_factorial_isolation_controls'])},indent=2))
if __name__=='__main__':main()
