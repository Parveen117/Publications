#!/usr/bin/env python3
"""SCS: conserved complementary split, cancellation increment, actual source.
Proofs and all-order restricted sector arguments in COMPLEMENTARY_SPLIT.md.
"""
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import hashlib,json
import verify_generative_seam as gsc
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
from verify_shear_damping import Z,add,sub,mul,div,conj,n2,zsum
T=3*10**12
a=F(121,2)**2
ROOT=Path(__file__).resolve().parent

def constants():
    R=a/(a+T*T-F(1,4))
    xmin=a/(a+F(T*T,4));xmax=a/(a+F(T*T,16))
    L=(1/(2*xmax)).numerator//(1/(2*xmax)).denominator
    cmin=xmin*xmin*(1-xmax)/a
    assert xmin>3*R and L>0 and L*xmax<=F(1,2)
    assert 4*F(2,3)**512<cmin
    assert F(3+511,T)+2*a*L*511/T**3<F(1,2)
    assert F(3,T)+F(1,8)+F(1,8)<F(1,2)
    # Endpoint and far one-sided branch survival. m=8k+20,
    # H >= 12(80m)^2. Exponential series and m! <= m^m
    # reduce the all-k constant comparison to these base inequalities.
    assert 9216*80**20*factorial(20)<T**12
    assert 12**12*(80*20)**4>9216
    assert 12*12*12>1
    assert F(3,T)+F(1,8)+F(1,4)<F(1,2)
    assert 12*(80*20)**2>8
    # Bound S_eta^2-1 <= a/[(a+T²)²-a], from explicit height theorem.
    gain2minus=a/((a+T*T)**2-a)
    assert gain2minus>0
    return {"reference_anchor":61,"height_input":T,"wedge_l_le_L_times_k":L,
            "wedge_k_min":1,"warmup_k_threshold":512,
            "phase_rectangle_k_max":T//8,"phase_rectangle_l_max":(F(T**3,16)/a).numerator//(F(T**3,16)/a).denominator,
            "endpoint_k_zero_all_l":True,
            "other_unbounded_sector":"8*a*l >= max(T,12*(80*(8*k+20))^2)^3",
            "capacity_squared_excess_upper":str(gain2minus),
            "peak_any_eta_capacity_squared_excess_upper":str(F(1,4*T*T))}

def fresh():
    s=61;n=20;S=pg.S;cutoff=65536
    gamma,_=pg.gamma_layers(s,2*n,shift=2048,terms=80)
    prime,_,np,npp=nc.prime_power_layers(s,2*n,cutoff)
    Q=[pg.I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1))))+gamma[k]+prime[k] for k in range(2*n+1)]
    assert Q[0].positive() and Q[0].hi<121*S
    c,B=nc.rows(s,n);D,BI=nc.integer_rows(B);DC,CI=nc.integer_rows(c)
    # Raw q-weighted EMK moments and raw Q*w moments; latter /121 gives q*w.
    mom=[nc.enclosure(row,D,Q)/121 for row in BI]
    wm=[nc.enclosure(row,DC,Q)/121 for row in CI]
    N=36;rowchecks=0;links=0;totalchecks=0;positive=0
    def moment(k,l,offset=0):
        return sum((mom[k+i]*((-1)**i*comb(l,i)) for i in range(l+1)),pg.I(0))
    def old(k,l):
        return sum((wm[k+i]*((-1)**i*comb(l,i)) for i in range(l+1)),pg.I(0))
    prev=None
    for n in range(N+1):
        row=[moment(k,n-k) for k in range(n+1)]
        assert all(x.positive() for x in row);positive+=len(row)
        for k,v in enumerate(row):
            # q k = q w u(1-u); interior child of the archived ILC partition.
            assert v.overlaps(old(k+1,n-k+1));links+=1
        total=sum((comb(n,k)*v for k,v in enumerate(row)),pg.I(0))
        assert total.overlaps(mom[0]);totalchecks+=1
        if prev is not None:
            for k,v in enumerate(prev):
                assert v.overlaps(row[k]+row[k+1]);rowchecks+=1
        prev=row
    return {"anchor":s,"Q_order":2*20,"Q_sha256":hashlib.sha256(json.dumps([v.bounds() for v in Q],separators=(',',':')).encode()).hexdigest(),
            "precision_digits":pg.DIGITS,"prime_cutoff":cutoff,"primes":np,"prime_powers":npp,
            "maximum_checked_split_depth":N,"positive_branch_intervals":positive,"local_conservation_overlaps":rowchecks,
            "row_total_overlaps":totalchecks,"ILC_EMK_interior_overlaps":links}

def fixture():
    # Same canonical-style synthetic nodes as SCR/SII, not xi.
    us=[Z(F(3,4)),Z(F(1,4),F(1,10)),Z(F(1,4),F(-1,10))]
    wsum=zsum(us);cs=[mul(div(u,wsum),mul(u,sub(Z(1),u))) for u in us]
    qs=[sub(Z(1),u) for u in us]
    def zp(x,n):
        r=Z(1)
        for _ in range(n):r=mul(r,x)
        return r
    prev=None;oldV=None;V0=None;first=None;local=0;deltas=0;exc=0;last=None
    for n in range(41):
        row=[]
        for k in range(n+1):
            v=zsum(mul(c,mul(zp(u,k),zp(q,n-k))) for c,u,q in zip(cs,us,qs))
            assert v[1]==0;row.append(v[0])
        V=sum(comb(n,k)*abs(x) for k,x in enumerate(row))
        mass=sum(comb(n,k)*x for k,x in enumerate(row))
        if V0 is None:V0=mass
        assert mass==V0 and V>=mass
        if V>mass and first is None:first=n
        if prev is not None:
            assert all(prev[k]==row[k]+row[k+1] for k in range(n));local+=n
            rhs=sum(2*comb(n-1,k)*min(abs(row[k]),abs(row[k+1])) for k in range(n) if row[k]*row[k+1]<0)
            assert V-oldV==rhs>=0
            if rhs>0:exc+=1
            deltas+=1
        prev,oldV,last=row,V,V
    assert first is not None and exc>0
    return {"synthetic_not_xi":True,"conserved_mass":str(V0),"first_negative_branch_depth":first,
            "local_split_identity_checks":local,"cancellation_increment_checks":deltas,
            "strict_increment_count":exc,"last_variation":str(last)}
def main():
    data={"status":"PASS_CONSERVED_SPLIT_AND_RESTRICTED_SIGN_NOT_RH","analytic_constants":constants(),
          "actual_prime_gamma":fresh(),"synthetic":fixture(),"observable_split_growth_equivalence_symbolic":True,
          "all_splits_sign_coherent_proved":False,"RH_proved":False}
    (ROOT/"COMPLEMENTARY_SPLIT_CERTIFICATE.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))
if __name__=="__main__": main()
