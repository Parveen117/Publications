#!/usr/bin/env python3
"""Exact controls and inherited actual-source curvature bounds; not an RH proof.

The source extract is a prior complete prime-Gamma evaluation. We replay its
rational interval congruence, not the expensive prime-Gamma arithmetic itself.
Finite complex fixtures are synthetic, not zeta zeros.
"""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
from fractions import Fraction as F
import sympy as sp
from verify_flux_preconditioner import certify
from verify_prime_gamma_flux import strict_pow10

sys.set_int_max_str_digits(0)

def equal(a,b):
    assert sp.expand(a-b)==0, (a,b)

def fixture_controls():
    x=sp.symbols('x', real=True)
    z=sp.Rational(1,4)+sp.I/8
    points=[sp.Rational(1,2),z,sp.conjugate(z)]
    roots=[sp.Rational(1,2),(2+sp.I)/5,(2-sp.I)/5]
    # Synthetic nonzero curvature weights k=root**2.
    def observer(values):
        p=sp.expand(sp.interpolate(list(zip(points,values)),x))
        assert all(c.is_real for c in sp.Poly(p,x).all_coeffs())
        return p
    def reading(p):
        v=[sp.expand(r*p.subs(x,u)) for r,u in zip(roots,points)]
        P=sp.expand(sum(sp.re(t)**2 for t in v))
        N=sp.expand(sum(sp.im(t)**2 for t in v))
        M=sp.expand(sum(t*t for t in v));E=P+N
        equal(M,P-N)
        equal(E,sum(t*sp.conjugate(t) for t in v))
        return M,E,P,N
    rows={}
    for label,v,answer in [
        ('positive',[1,0,0],(1,1,1,0)),
        ('negative',[0,sp.I,-sp.I],(-2,2,0,2)),
        ('neutral_nonzero',[0,1+sp.I,1-sp.I],(0,4,2,2))]:
        p=observer([a/r for a,r in zip(v,roots)])
        result=reading(p);assert result==answer
        rows[label]={'polynomial':str(p),'M_E_P_N':list(map(str,result))}
    K=sp.Matrix(3,3,lambda i,j:sp.expand(sum(r*r*u**(i+j)
                              for r,u in zip(roots,points))))
    assert K.det()!=0
    # Nonzero radical is not necessary for a nonzero isotropic observer.
    # Test the actual source-style anchor law on a conjugate-symmetric fixture.
    mu=[sp.Integer(7),sp.Integer(3)+sp.I,sp.Integer(3)-sp.I]
    counts=[2,1,1]
    a=sp.Integer(5);b=sp.Integer(20);rho=b/a;kappa=1-1/rho
    def packet(a):
        d=[sp.cancel(n/(a+m)) for n,m in zip(counts,mu)]
        q=sp.simplify(sum(d));u=[sp.cancel(a/(a+m)) for m in mu]
        k=[sp.cancel(w/q*y*(1-y)) for w,y in zip(d,u)]
        return q,u,k
    q,u,k=packet(a);qp,up,kp=packet(b)
    f=qp/q
    for y,yp,j,jp in zip(u,up,k,kp):
        h=1-kappa*yp
        equal(sp.simplify(y-yp/(rho*h)),0)
        factor=1/(rho*h**3)
        equal(sp.simplify(j-f*jp*factor),0)
        equal(sp.simplify(j*sp.conjugate(j)-
                          f*f*jp*sp.conjugate(jp)*factor*sp.conjugate(factor)),0)
    return rows,str(K.det()),3

# Integer Laurent polynomials: scaled F_j=(z-z^-1)(2-z-z^-1)^j.
def mul(p,q):
    out={}
    for i,a in p.items():
        for j,b in q.items():out[i+j]=out.get(i+j,0)+a*b
    return {i:a for i,a in out.items() if a}
def rev(p):return {-i:a for i,a in p.items()}
def scale(p,c):return {i:c*a for i,a in p.items()}
def laurent_controls(n):
    y={0:2,1:-1,-1:-1};w={1:1,-1:-1}
    powers=[{0:1}]
    for _ in range(2*n-2):powers.append(mul(powers[-1],y))
    fs=[mul(w,powers[j]) for j in range(n)]
    count=0
    for j,p in enumerate(fs):
        assert max(p)==j+1 and p[j+1]==(-1)**j
        assert min(p)==-j-1
        assert sum(abs(v) for v in p)<=2*4**j
        count+=1
    for i in range(n):
        for j in range(i,n):
            assert mul(fs[i],rev(fs[j]))==mul(scale(mul(w,w),-1),powers[i+j])
            count+=1
    return count

def pow10(k):return F(10)**k

def cone_control():
    # Old S1--S2 constants. This rational comparison is degree-independent;
    # the positive-cone cross-index condition is proved in the note.
    R=F(5,2)*2**60/F(10**22)
    assert 0<R<1 and 2000*R<F(3,5)
    lower=(1-2000*R)/(1+2000*R)
    assert lower>F(1,4)
    eta=F(19,21); assert eta*eta>F(3,5)
    signed=(eta*eta-F(3,5))/(eta*eta+F(3,5))
    assert signed==F(241,1564)
    return {'R':str(R),'high_over_low_upper':str(2000*R),
            'signed_change_lower_from_constants':str(lower),
            'strict_uniform_cone_lower':'1/4','degree_cap':None,
            'mixed_sign_example_eta':str(eta),'mixed_sign_strict_lower':str(signed),
            'assumes_retained_S1_finite_height_theorem':True}

def main():
    root=Path(__file__).resolve().parent
    source=root/'PGF_SOURCE_EXTRACT.json'
    data=json.loads(source.read_text()); summary=json.loads((root/'PGF_SUMMARY.json').read_text())
    assert data['source_sha256']==summary['raw_sha256']
    controls,det,anchor_controls=fixture_controls()
    count=laurent_controls(31)
    results=[]
    for r in data['records']:
        rr=certify(r)
        assert rr['positive']==64 and rr['basis_sha256']==r['preconditioned_basis_sha256']
        assert rr['strict_det_power10']==r['strict_det_power10']
        assert rr['strict_pivot_power10']==r['strict_pivot_power10']
        rows=[]
        for n in range(1,32):
            m=2*n+1
            lo=F(rr['determinants'][m-1][0]);qhi=F(r['Q0'][1])
            D=lo/qhi**m
            # T_m trace=m. F_n coefficient map has a triangular n-row minor
            # of determinant magnitude 4^(-n(n+1)/2), and Frobenius^2<=n/4.
            Tfloor=D/F(m)**(m-1)
            Ffloor=F(4)**(-n*(n+1))*F(4,n)**(n-1)
            Mfloor=Tfloor*Ffloor
            eps=Mfloor/F(4*n)
            assert Mfloor>0 and 0<eps<=1
            rows.append({'dimension':n,'wave_order':m,
                         'normalized_det_lower_power10':strict_pow10(D),
                         'coefficient_curvature_lower_power10':strict_pow10(Mfloor),
                         'normalized_signed_change_lower_power10':strict_pow10(eps)})
        results.append({'s':r['s'],'replayed_positive_wave_pivots':rr['positive'],
                        'largest_curvature_bank':rows[-1],'bounds':rows})
    result={'status':'PASS_FINITE_CURVATURE_NOT_RH','source_extract_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'original_source_sha256':data['source_sha256'],'exact_laurent_checks':count,
            'synthetic_change_controls':controls,'synthetic_signed_gram_determinant':det,
            'synthetic_transport_atom_checks':anchor_controls,
            'actual_anchors':results,'unbounded_positive_cone':cone_control(),'fresh_prime_gamma_evaluation':False,
            'all_order_RH':False}
    (root/'CHANGE_SIGN_CERTIFICATE.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'controls':controls,'det':det,'laurent_checks':count,
                      'actual':[{'s':r['s'],**r['largest_curvature_bank']} for r in results],'cone':result['unbounded_positive_cone']},indent=2))
if __name__=='__main__':main()
