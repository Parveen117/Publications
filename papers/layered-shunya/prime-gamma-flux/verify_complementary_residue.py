#!/usr/bin/env python3
"""SCR: exact bounds, fresh prime/Gamma mixed-curvature controls, synthetic shear.
Mathematical all-order argument in COMPLEMENTARY_RESIDUE.md.
"""
from fractions import Fraction as F
from math import factorial
from itertools import permutations
from pathlib import Path
import hashlib,json
import verify_generative_seam as gsc  # installs the 320-digit interval configuration
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
from verify_shear_damping import Z,add,sub,mul,div,conj,n2,zsum,polyval,pmul
T=3*10**12
TAU=F(1,10**21)
a=F(121,2)**2
ROOT=Path(__file__).resolve().parent

def constants():
    # Imported explicit zero count, not a zero catalogue.
    assert 2*a/(T*T)<TAU
    assert (1+a/T**2)**2+F(1,T*T)<F(1000,999)
    assert 2*a/T**2<1 and T>900
    d=3; C=300
    bands=[(F(1),F(21,20)),(F(6,5),F(5,4)),(F(33,20),F(17,10)),(F(3),F(61,20))]
    w=min(h-l for l,h in bands); M=max(h for l,h in bands)
    # log(V)>=1; log(endpoints)<=log(V)+2. Imported count error <=3log(V)+22.
    assert w*T/32>25
    assert T>22
    xs=[(F(999,1000)/h**2,1/l**2) for l,h in bands]
    C_interp=F(0)
    for i,(lo,hi) in enumerate(xs):
        v=F(1)
        for j,(l,h) in enumerate(xs):
            if i==j:continue
            gap=max(lo-h,l-hi);assert gap>0
            v*=(1+h)/gap
        C_interp+=v
    assert C_interp<C
    assert F(2*d+7,2*T)<F(1,4*C)
    assert F(3,4*C)**2-F(1,4*C)**2==F(1,2*C*C)
    z=F(1,32)
    assert 2*(z/(1-z)**2+2/(1-z))<5
    Cminus=(d+2)**2*2**(2*d+2)*(factorial(2*d+5)+5)
    Cplusden=18*M**4*81*2*C*C*32/w
    assert Cminus*Cplusden<T*T
    return {"root_threshold":str(TAU),"root_interval":[str(TAU),"1"],
            "arbitrary_signed_base_degree":d,"arbitrary_finite_word_length":True,
            "arbitrary_exceptional_real_cuts":d,"four_bands_relative_to_V":[[str(l),str(h)] for l,h in bands],
            "interpolation_constant_upper":C,
            "negative_constant":Cminus,"positive_inverse_constant":str(Cplusden),
            "negative_to_positive_upper":str(Cminus*Cplusden/(T*T)),
            "imported_height_and_zero_count":True}

def source():
    # Rebuild actual Q derivatives without consuming a computed zero list.
    s=61;n=15;cutoff=65536;S=pg.S
    gamma,_=pg.gamma_layers(s,2*n,shift=2048,terms=80)
    prime,_,np,npp=nc.prime_power_layers(s,2*n,cutoff)
    Q=[pg.I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1))))+gamma[k]+prime[k] for k in range(2*n+1)]
    assert Q[0].positive() and Q[0].hi<121*S
    _,B=nc.rows(s,n)
    D,BI=nc.integer_rows(B)
    m=[nc.enclosure(row,D,Q) for row in BI]
    # Direct Gram construction in the raw basis, no floating point.
    def reading(p,j):
        sq=pmul(p,p)
        return sum((m[k+j]*v for k,v in enumerate(sq)),pg.I(0))
    cuts=[TAU,2*TAU,F(1,10**15),F(1,10**8),F(1,8),F(1,4),F(3,8),F(1,2),F(3,4),F(1)]
    words=[[]]+[[t] for t in cuts]+[[x,y] for x in cuts for y in cuts]
    words += [cuts[:j] for j in range(3,len(cuts)+1)]
    words += [[TAU,F(1),TAU,F(1),TAU,F(1),TAU,F(1),TAU,F(1)],
              [F(1)]*10,[TAU]*10]
    checked=0;controls=0; orientation=0; leading=0; triple=0
    for word in words:
        p=[F(1)]
        for t in word:p=pmul(p,[-t,F(1)])
        v=[reading(p,j) for j in range(7)]
        for dim in range(1,5):
            det=pg.I(0)
            for perm in permutations(range(dim)):
                term=pg.I(1)
                for i,j in enumerate(perm):term*=v[i+j]
                sign=(-1)**sum(perm[i]>perm[j] for i in range(dim) for j in range(i+1,dim))
                det+=sign*term
            assert det.positive()
            leading+=1
        checked+=1
        # Extreme real residues including 0 and negative, exact insertion.
        for t in [F(-1),F(0),TAU/10,TAU,F(1,3),F(1),F(2)]:
            p1=pmul(p,[-t,F(1)])
            x=reading(p1,0)
            pred=v[2]-2*t*v[1]+t*t*v[0]
            assert x.positive() and x.overlaps(pred)
            assert reading([-c for c in p1],0).bounds()==x.bounds()
            controls+=1;orientation+=1
        for cuts3 in [(F(0),F(0),F(0)), (F(-1),TAU/10,F(2)),
                      (TAU/10,TAU/100,F(0)), (F(1),F(1,3),F(-1))]:
            p3=p
            for t in cuts3:p3=pmul(p3,[-t,F(1)])
            assert reading(p3,0).positive()
            assert reading([-c for c in p3],0).bounds()==reading(p3,0).bounds()
            triple+=1
    return {"anchor":s,"Q_order":2*n,"Q_sha256":hashlib.sha256(json.dumps([v.bounds() for v in Q],separators=(',',':')).encode()).hexdigest(),
        "precision_digits":pg.DIGITS,"prime_cutoff":cutoff,"primes":np,"prime_powers":npp,
        "word_gram_checks":checked,"leading_gram_determinants":leading,"mixed_insertions":controls,"orientation_reversal_checks":orientation,"triple_exceptional_insertions":triple,
        "maximum_test_word_degree":max(map(len,words)),
        "all_checks_exact_rational_intervals":True}

def synthetic():
    # 2 distinct dominant conjugate pairs; both have modulus 1/10.
    # Bigger real nodes are explicitly blinded. No model is a xi zero catalogue.
    r=F(1,10)
    z1=Z(r*F(99,101),r*F(20,101))
    z2=Z(r*F(399,401),r*F(40,401))
    assert n2(z1)==n2(z2)==r*r and z1!=z2
    us=[Z(F(3,4)),Z(F(1,2)),z1,conj(z1),z2,conj(z2),Z(F(1,20))]
    wsum=zsum(us)
    ks=[mul(div(u,wsum),mul(u,sub(Z(1),u))) for u in us]
    H=pmul([-F(3,4),F(1)],[-F(1,2),F(1)])
    assert polyval(H,us[0])==polyval(H,us[1])==Z()
    c=[mul(k,mul(polyval(H,u),polyval(H,u))) for k,u in zip(ks,us)]
    negative_dc=Z()
    for i,j in [(2,3),(4,5)]:
        d=sub(us[i],us[j]);negative_dc=add(negative_dc,mul(mul(c[i],c[j]),mul(d,d)))
    assert negative_dc[1]==0 and negative_dc[0]<0
    powers=[Z(1) for u in us];negative_at=[];checks=0
    for n in range(41):
        v=[mul(ci,pi) for ci,pi in zip(c,powers)]
        m0=zsum(v);m1=zsum(mul(vi,u) for vi,u in zip(v,us));m2=zsum(mul(vi,mul(u,u)) for vi,u in zip(v,us))
        det=sub(mul(m0,m2),mul(m1,m1))
        pair=zsum(mul(mul(v[i],v[j]),mul(sub(us[i],us[j]),sub(us[i],us[j]))) for i in range(len(us)) for j in range(i+1,len(us)))
        assert det==pair and det[1]==0
        if det[0]<0:negative_at.append(n)
        powers=[mul(p,mul(u,u)) for p,u in zip(powers,us)]
        checks+=1
    assert negative_at
    # Exact oriented residue law and a single nonreal pair's negative exterior term.
    D=sub(z1,conj(z1))
    assert mul(D,D)==Z(-4*z1[1]**2)
    return {"synthetic_not_xi":True,"blinded_real_nodes":2,"dominant_pairs":2,
            "determinant_pair_identity_checks":checks,"negative_determinant_depths":negative_at,
            "negative_constant_pair_component":str(negative_dc[0])}

def main():
    out={"status":"PASS_RESTRICTED_MIXED_CLOSURE_NOT_RH","analytic_constants":constants(),
         "actual_source_controls":source(),"synthetic_blind_shear":synthetic(),
         "universal_mixed_closure_proved":False,"off_diagonal_shear_zero_proved":False,"RH_proved":False}
    (ROOT/"COMPLEMENTARY_RESIDUE_CERTIFICATE.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
