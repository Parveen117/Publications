#!/usr/bin/env python3
"""SII: exact projective refinement, native cut closure, prime/Gamma readout.
Symbolic all-order bounds are in INTRINSIC_REFINEMENT.md.
"""
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import hashlib,json
import verify_generative_seam as gsc
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc
from verify_shear_damping import Z,add,sub,mul,div,conj,n2,zsum,polyval,pmul,scale
ROOT=Path(__file__).resolve().parent
T=3*10**12
A0=F(121,2)**2
G=pg.S

def ceiling(x):return -((-x.numerator)//x.denominator)
def constants():
    assert F(1,4*T*T)<F(1,100) and F(1,4*T*T)+F(1,8)<F(13,100)
    assert 4*F(99,100)>3*F(113,100)**2
    assert F(2)*F(8,7)<3 and 2*(F(8,7)+1)<5
    assert (1+(A0-F(1,4))/T**2)**2+F(1,T*T)<F(1000,999)
    assert (1-F(1,4*T*T))/((1+F(1,4*T*T))**2)>F(999,1000)
    assert T>22
    r=F(1,32);assert 2*(r/(1-r)**2+2/(1-r))<5
    def band_bounds(starts,w,C,d,mode):
        bands=[(l,l+w) for l in starts];M=max(h for l,h in bands)
        assert w*T/32>25 and M<6
        xs=[(F(999,1000)/h**2,1/l**2) for l,h in bands]
        ci=F(0)
        for i,(lo,hi) in enumerate(xs):
            v=F(1)
            for j,(l,h) in enumerate(xs):
                if i==j:continue
                gap=max(lo-h,l-hi);assert gap>0
                v*=(1+h)/gap
            ci+=v
        assert ci<C
        if mode=="quartic":
            assert F(2*d+9,2*T)<F(1,4*C)
            cm=(d+3)**2*2**(2*d+2)*(F(factorial(2*d+5),3**(2*d+5))+5)
        else:
            assert F(4*d+9,2*T)<F(1,4*C)
            cm=(d+3)**2*4*(F(factorial(5),3**5)+5)
        cp=18*M**4*243*2*C*C*32/w
        assert cp*cm<T*T
        return {"dimension_or_exception_count":d,"band_starts":[str(x) for x in starts],
                "band_width":str(w),"interpolation_constant_upper":C,
                "negative_constant":str(cm),"positive_inverse_constant":str(cp),
                "negative_to_positive_upper":str(cp*cm/(T*T))}
    q=band_bounds([F(1),F(8,7),F(7,5),F(2),F(4)],F(1,20),2000,4,"quartic")
    e=band_bounds(list(map(F,["1","5123/5000","1381/1250","12631/10000","15557/10000","4257/2000","33799/10000","5"])),F(1,100),250000,7,"exception")
    return {"native_parameter_upper":str(F(T*T,8)),"arbitrary_word_length":True,
            "signed_quartic":q,"seven_arbitrary_native_exceptional_cuts":e}

def fresh(s,n):
    # Some rows beyond n are inexpensive and used for independently bounded transport overlaps.
    depth=2*n;cutoff=65536
    gamma,_=pg.gamma_layers(s,depth,shift=2048,terms=80)
    prime,_,np,npp=nc.prime_power_layers(s,depth,cutoff)
    Q=[pg.I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1))))+gamma[k]+prime[k] for k in range(depth+1)]
    assert Q[0].positive()
    c,B=nc.rows(s,n)
    D,BI=nc.integer_rows(B)
    b=F(2*s-1,2);a=b*b
    moments=[nc.enclosure(row,D,Q)/(2*b) for row in BI]  # q(a)M_a[X^j]
    DC,CI=nc.integer_rows(c)
    St=[nc.enclosure(row,DC,Q)/(2*b*a**j) for j,row in enumerate(CI)] # sum nu/(a+mu)^(j+1)
    rec={"s":s,"Q_order":depth,"Q_sha256":hashlib.sha256(json.dumps([v.bounds() for v in Q],separators=(',',':')).encode()).hexdigest(),"primes":np,"prime_powers":npp}
    print("fresh source",s,depth,flush=True)
    return a,St,moments,F(Q[0].hi,G)/(2*b),rec

def ppow(p,n):
    out=[F(1)]
    for _ in range(n):out=pmul(out,p)
    return out
def padd(p,q):
    r=[F(0)]*max(len(p),len(q))
    for i,x in enumerate(p):r[i]+=x
    for i,x in enumerate(q):r[i]+=x
    while len(r)>1 and r[-1]==0:r.pop()
    return r
def pscale(p,c):return [c*x for x in p]
def tshift(p,c,N):
    return [sum((p[j]*comb(j,k)*c**(j-k) for j in range(k,len(p))),F(0)) for k in range(N)]
def truncmul(p,q,N):
    r=pmul(p,q)[:N]
    return r+[F(0)]*(N-len(r))

def partial(num,poles):
    # Exact partial fraction decomposition of a proper rational kernel.
    assert len(num)-1<sum(poles.values())
    coeff={}
    for a,m in poles.items():
        jet=tshift(num,-a,m)
        for b,n in poles.items():
            if b==a:continue
            d=b-a
            jet=truncmul(jet,[F((-1)**j*comb(n+j-1,j))/d**(n+j) for j in range(m)],m)
        coeff[a]=[jet[m-k] for k in range(1,m+1)]
    # Reconstruct the complete numerator as an exact polynomial identity.
    reconstruct=[F(0)]
    for a,cs in coeff.items():
        for k,c in enumerate(cs,1):
            term=[c]
            for b,n in poles.items():term=pmul(term,ppow([b,F(1)],n-k if a==b else n))
            reconstruct=padd(reconstruct,term)
    assert reconstruct==num
    return coeff

def read_native(a,j,etas,source):
    num=[F(0),a**(j+1)];poles={a:3+j}
    for e in etas:
        num=pmul(num,ppow([-e,F(1)],2));poles[e]=poles.get(e,0)+2
    part=partial(num,poles)
    ans=pg.I(0)
    for b,cs in part.items():
        for k,c in enumerate(cs):ans+=source[b][0][k]*c
    return ans

def actual():
    src={};records=[]
    for s,n in [(29,13),(31,13),(59,21),(61,22)]:
        a,St,mom,qhi,rec=fresh(s,n);src[a]=(St,mom,qhi);records.append(rec)
    # Actual rational native words: read through partial fractions using independent anchors.
    grid=list(src)
    words=[[]]+[[x] for x in grid]+[[x,y] for x in grid for y in grid]+[grid,grid[::-1],[grid[0]]*5,[grid[-1]]*5]
    checks=0;positive=0;overlaps=0
    for word in words:
        vs=[read_native(A0,j,word,src) for j in range(9)]
        if not word:
            assert all(v.overlaps(src[A0][1][j]) for j,v in enumerate(vs));overlaps+=9
        # Test all leading principal minors (Sylvester). Interval determinant via elimination.
        H=[[vs[i+j] for j in range(5)] for i in range(5)]
        for k in range(5):
            d=H[k][k];assert d.positive();positive+=1
            for i in range(k+1,5):
                for j in range(k+1,5):H[i][j]=H[i][j]-H[i][k]*H[k][j]/d
        checks+=9
    # Independent anchor transport: use only source jets at the new anchor for the
    # convergent expansion of the transported q-curvature, bound the omitted series.
    comparison=0; tails=[]
    for a,A in [(grid[0],grid[1]),(grid[1],grid[0]),(grid[2],grid[3]),(grid[3],grid[2])]:
        lam=A/a;r=1-1/lam
        _,ma,qa=src[a];_,mA,qA=src[A]
        for j in range(9):
            N=min(16,len(mA)-j)
            m=3+j
            rho=abs(r)*F(m+N,N+1);assert rho<1
            tail=4*qA*lam**(-1-j)*F(comb(m+N-1,N))*abs(r)**N/(1-rho)
            value=sum((mA[j+k]*(lam**(-1-j)*comb(m+k-1,k)*r**k) for k in range(N)),pg.I(0))
            value=value+pg.I(-tail,tail)
            assert value.overlaps(ma[j])
            tails.append(tail);comparison+=1
    return {"source_records":records,"native_word_count":len(words),"partial_fraction_identity_checks":checks,
            "positive_leading_gram_pivots":positive,"empty_word_moment_overlaps":overlaps,
            "independent_anchor_transport_overlaps":comparison,
            "largest_transport_tail_upper":str(gsc.ceil(max(tails),40))}

def synthetic():
    mus=[Z(F(1,3)),Z(F(71,29),F(40,29)),Z(F(71,29),F(-40,29))]
    # Equivalent to the earlier synthetic nodes 3/4, 1/4±i/10.
    a=F(1);us=[div(Z(a),add(Z(a),m)) for m in mus]
    wsum=zsum(us);ks=[mul(div(u,wsum),mul(u,sub(Z(1),u))) for u in us]
    triples=0
    def native(m,e):return div(sub(Z(e),m),add(Z(e),m))
    for m,u in zip(mus,us):
        for A in map(F,["1/7","1/2","1","3","17"]):
            lam=A/a;d=add(Z(1),scale(u,lam-1));v=div(scale(u,lam),d)
            assert v==div(Z(A),add(Z(A),m))
            # Intrinsic shear squared; no square root/floating point.
            assert u[1]**2/(n2(u)*n2(sub(Z(1),u)))==v[1]**2/(n2(v)*n2(sub(Z(1),v)))
            ka=div(scale(m,a),mul(mul(add(Z(a),m),add(Z(a),m)),add(Z(a),m)))
            kA=div(scale(m,A),mul(mul(add(Z(A),m),add(Z(A),m)),add(Z(A),m)))
            assert mul(kA,scale(mul(mul(d,d),d),1/lam))==ka
            for e in map(F,["1/3","3","5","100"]):
                t=A/(A+e);f=div(sub(v,Z(t)),sub(add(v,Z(t)),scale(v,2*t)))
                assert f==native(m,e) and n2(f)<1
                triples+=1
    def M(es):
        v=[]
        for k,m in zip(ks,mus):
            p=Z(1)
            for e in es:p=mul(p,native(m,e))
            v.append(mul(k,mul(p,p)))
        return zsum(v)
    one,two,both=M([F(1,3)]),M([F(3)]),M([F(1,3),F(3)])
    assert one[1]==two[1]==both[1]==0 and one[0]>0 and two[0]>0 and both[0]<0
    finite_heat=M([F(1,3)]+[F(10)]*3)
    assert finite_heat[1]==0 and finite_heat[0]<0
    # Quantitative log-tail comparison at |mu|/L <= 1/2: for t=3/5,
    # L=2m/t, the bound is 8m(|mu|/L)^3/3.
    assert all(n2(m)<25 for m in mus)
    return {"exact_native_transport_checks":triples,"one_cut_M":[str(one[0]),str(two[0])],
            "mixed_native_M":str(both[0]),"finite_blind_repeated_native_M":str(finite_heat[0]),"synthetic_not_xi":True}

def main():
    out={"status":"PASS_INTRINSIC_REFINEMENT_AND_RESTRICTED_NATIVE_GENERATION_NOT_RH","constants":constants(),
         "actual_prime_gamma":actual(),"synthetic_controls":synthetic(),
         "native_word_RH_equivalence_symbolic":True,"all_native_cut_positions_proved":False,"RH_proved":False}
    (ROOT/"INTRINSIC_REFINEMENT_CERTIFICATE.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
