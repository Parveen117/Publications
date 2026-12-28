#!/usr/bin/env python3
"""GSC: exact source reconstruction, uniform generation seam certificate.
All acceptance tests rational/integer. Synthetic modes are not xi zeros.
General proofs in GENERATIVE_SEAM_CLOSURE.md.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import json,hashlib
import verify_prime_gamma_flux as pg

# Same high precision independent process as DGT wide profile.
pg.DIGITS=320;pg.S=10**320;pg.LOG_TERMS=420
@lru_cache(None)
def high_logpi():
    return pg.loginterval(16*pg.atan_inverse(5,280)-4*pg.atan_inverse(239,280))
pg.logpi=high_logpi
import verify_noncollapse_source as nc
from verify_shear_damping import Z,add,sub,mul,div,scale,conj,n2,zsum,polyval,pmul,lp_poly,cheb
T=3*10**12
ROOT=Path(__file__).resolve().parent
S=pg.S

def ceil(x,d=40):
    q=10**d;return F(-((-x.numerator*q)//x.denominator),q)
def floor(x,d=40):
    q=10**d;return F(x.numerator*q//x.denominator,q)

def reconstruct():
    s,n,C=61,68,65536
    gamma,_=pg.gamma_layers(s,2*n,shift=2048,terms=80)
    prime,_,np,npp=nc.prime_power_layers(s,2*n,C)
    pole=[pg.I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1)))) for k in range(2*n+1)]
    Q=[pole[k]+gamma[k]+prime[k] for k in range(2*n+1)]
    assert Q[0].positive()
    prior=json.loads((ROOT/"DGT_UNDAMPED_WIDE_CERTIFICATE.json").read_text())["record"]
    digest=hashlib.sha256(json.dumps([v.bounds() for v in Q],separators=(',',':')).encode()).hexdigest()
    assert digest==prior["Q_intervals_sha256"]
    _,B=nc.rows(s,n);D,BI=nc.integer_rows(B)
    hs=[nc.enclosure(row,D,Q) for row in BI]
    H=[[hs[i+j] for j in range(n)] for i in range(n)]
    R=nc.proposal(H)
    rhash=hashlib.sha256(json.dumps(R,separators=(',',':')).encode()).hexdigest()
    assert rhash==prior["basis_sha256"]
    assert all(R[i][i]==S and all(R[i][j]==0 for j in range(i+1,n)) for i in range(n))
    m=prior["certified_dimension"]
    assert m==67
    A=[[None]*m for _ in range(m)]
    for i in range(m):
        for j in range(i+1):
            row=[0]*(2*n-1)
            for k in range(i+1):
                for l in range(j+1):row[k+l]+=R[i][k]*R[j][l]
            coeff=[sum(v*BI[k][t] for k,v in enumerate(row) if v) for t in range(2*n+1)]
            A[i][j]=A[j][i]=nc.enclosure(coeff,D*S*S,Q)
    ds=[A[i][i].lo for i in range(m)]
    assert min(ds)>0
    assert all((2*m*A[i][j].maxabs())**2<ds[i]*ds[j] for i in range(m) for j in range(i))
    print(f"Verified pinned actual Q jet and basis, {m} positive dimensions, {m*(m-1)//2} relative controls",flush=True)
    return Q,R,ds,digest,rhash,np,npp

def rows_bound(Q,R,ds):
    a=F(121,2)**2;qhi=F(Q[0].hi,S)
    # Upward round each exact rational summand on fixed 10^100 grid.
    # Positive upper rounding avoids huge products of unlike denominators.
    @lru_cache(None)
    def tail(height,m):
        u=a/(a+height*height-F(1,4))
        n,d=u.numerator,u.denominator;p=[1];q=[1]
        for _ in range(m-1):p.append(p[-1]*n);q.append(q[-1]*d)
        grid=10**100;sum_grid=0
        for i in range(m):
            num=sum(abs(R[i][j])*p[j]*q[i-j] for j in range(i+1))
            den=S*q[i]*q[i]*ds[i]
            sum_grid+=-((-num*num*grid)//den)
        return 4*u*qhi*F(sum_grid,grid)
    r=a/(a+T*T-F(1,4))
    out=[]
    for m in [1,5,10,20,40,55,67]:
        # smallest integer height >=32 with the conservative B_U <=1/4.
        lo=31;hi=32
        while tail(hi,m)>F(1,4):lo=hi;hi*=2
        while hi-lo>1:
            mid=(lo+hi)//2
            if tail(mid,m)<=F(1,4):hi=mid
            else:lo=mid
        U=hi;assert U<T
        lo_u=a/(a+U*U)
        L=(lo_u-r)/3;assert L>0
        # Descend to an independently exact rational endpoint on 10^30 grid.
        L=floor(L,30);assert L>0
        theta=(L+r)/(lo_u-L)
        B_U=ceil(tail(U,m));B_T=ceil(tail(T,m))
        assert B_U<F(1,3) and B_T<1 and 0<theta<1
        alpha=B_T/(1-B_U)
        assert alpha<1
        rec={"base_dimension":m,"base_degree":m-1,"retained_positive_height_U":U,
             "seam_radius_L":str(L),"relative_tail_B_U_upper":str(B_U),
             "relative_tail_B_T_upper":str(B_T),"theta_squared_upper":str(ceil(theta**2)),
             "initial_relative_loss_alpha_upper":str(ceil(alpha)),
             "unbounded_rational_cut_word":True}
        out.append(rec)
        print(json.dumps(rec),flush=True)
    return out

def coarse_seam(Q):
    # Existing SE48 line zero disks; coarse rational enclosures suffice.
    b=F(121,2);a=b*b;qlo=F(Q[0].lo,S)/(2*b);qhi=F(Q[0].hi,S)/(2*b)
    R=a/(a+T*T-F(1,4));B=F(32,T)/qlo
    intervals=[(14,15),(21,22),(25,26),(30,31),(32,33)]
    xs=[(a/(a+hi*hi),a/(a+lo*lo)) for lo,hi in intervals]
    weights=[lo*lo*(1-hi)/(a*qhi) for lo,hi in xs]
    assert all(k>0 for k in weights)
    # Lagrange basis bound on |u| <= R, including all interval uncertainty.
    C=F(0)
    for i,(lo,hi) in enumerate(xs):
        v=F(1)
        for j,(l,h) in enumerate(xs):
            if j==i:continue
            gap=max(lo-h,l-hi,0);assert gap>0
            v*= (R+h)/gap
        C+=v*v/weights[i]
    L=F(3,8);xmin=min(lo for lo,hi in xs);theta=(L+R)/(xmin-L)
    alpha=2*R*B*C
    assert theta<1 and alpha<F(1,10**12)
    return {"five_actual_zero_disk_coarse_height_intervals":intervals,
            "arbitrary_signed_base_degree":4,"seam_radius_L":str(L),
            "Lagrange_energy_constant_upper":str(ceil(C,8)),
            "theta_squared_upper":str(ceil(theta**2)),
            "initial_relative_loss_alpha_upper":str(ceil(alpha)),
            "unbounded_cut_words":True}

def high_seam(Q):
    # Proof constants in GSC-T5. Exact rational inequalities only.
    a=F(121,2)**2;tau=F(1,4);qhi=F(Q[0].hi,S)/(121)
    assert 1<a<4000 and 0<qhi<1
    assert a/(tau*T*T)<F(1,2) and 2*a/(T*T)<1
    assert 3*F(1,T)+F(1,4)<F(1,2)
    assert 2*a/(tau*T*T)<1
    # e^(H/320) > (H/320)^20/20!, H>=T.
    assert 9216 * 320**20 * factorial(20) < T**12
    # Coarse explicit zero count at Y>=T²: F(2Y)-F(Y)>=Y logY/16,
    # error <=2 logY+21, and logY>=1.
    assert T*T>16*23
    return {"root_interval":["1/4","1"],"all_finite_word_lengths":True,
            "negative_tail_exponential_comparator":"9216*320^20*20! < T^12",
            "imported_explicit_zero_count":True,"new_zero_verification":False}

def synthetic():
    us=[Z(F(3,4)),Z(F(1,4),F(1,10)),Z(F(1,4),F(-1,10))]
    normal=zsum(us);ws=[div(u,normal) for u in us]
    ks=[mul(w,mul(u,sub(Z(1),u))) for w,u in zip(ws,us)]
    def M(p):return zsum(mul(k,mul(polyval(p,u),polyval(p,u))) for k,u in zip(ks,us))
    p1=[F(-3,4),F(1)];p2=[F(-1,4),F(1)]
    v1,v2,v12=M(p1),M(p2),M(pmul(p1,p2))
    assert v1[1]==v2[1]==v12[1]==0 and v1[0]>0 and v2[0]>0 and v12[0]<0
    # Real-rooted Chebyshev identity: exact source arithmetic, not root catalog.
    ts=[[F(1)],[F(-1),F(2)]]
    for k in range(2,21):
        p=pmul([F(-2),F(4)],ts[-1])
        for j,c in enumerate(ts[-2]):p[j]-=c
        ts.append(p)
    first=None;overlaps=0
    for n in range(1,11):
        m0=M(ts[n]);m2=zsum(mul(k,polyval(ts[2*n],u)) for k,u in zip(ks,us))
        assert scale(add(M([F(1)]),m2),F(1,2))==m0
        overlaps+=1
        if m0[0]<0 and first is None:first=n
    assert first is not None
    # A rational split-root witness for the same synthetic model above.
    return {"low_cut_M":str(v2[0]),"high_cut_M":str(v1[0]),"mixed_word_M":str(v12[0]),
            "Chebyshev_square_identity_checks":overlaps,"first_negative_Chebyshev_square":first,
            "all_controls_synthetic_not_xi":True}

def main():
    Q,R,ds,qhash,rhash,np,npp=reconstruct()
    data={"status":"PASS_RESTRICTED_UNIVERSAL_GENERATION_NOT_RH",
          "source_anchor_s":61,"prime_cutoff":65536,"retained_primes":np,
          "retained_prime_powers":npp,"grid_decimal_digits":320,
          "pinned_Q_hash":qhash,"pinned_basis_hash":rhash,
          "finite_base_positive_dimensions":67,"relative_diagonal_controls":2211,
          "arbitrary_signed_base_seams":rows_bound(Q,R,ds),
          "coarse_five_node_seam":coarse_seam(Q),"high_root_seam":high_seam(Q),
          "synthetic_mixed_controls":synthetic(),
          "universal_mixed_seam_closure_proved":False,"RH_proved":False}
    (ROOT/"GENERATIVE_SEAM_CLOSURE_CERTIFICATE.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2),flush=True)
if __name__=="__main__":main()
