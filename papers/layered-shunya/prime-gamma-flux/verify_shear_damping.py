#!/usr/bin/env python3
"""DGT exact source arithmetic + rational synthetic controls.
General all-order damped theorem in DIAGONAL_GENERATOR_TRANSPORT.md.
No RH assumption, no fresh zero verification, no undamped positivity claim.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib,json,argparse
from verify_noncollapse_source import taylor
from verify_prime_gamma_flux import I,S,lograt

T=3*10**12

def Z(x=0,y=0):return (F(x),F(y))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def scale(a,k):return (a[0]*k,a[1]*k)
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def n2(a):return a[0]**2+a[1]**2
def inv(a):return scale(conj(a),1/n2(a))
def div(a,b):return mul(a,inv(b))
def zsum(xs):
    s=Z()
    for v in xs:s=add(s,v)
    return s
def polyval(p,z):
    x=Z()
    for c in reversed(p):x=add(mul(x,z),Z(c))
    return x
def pmul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def lp_mul(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=c.get(i+j,F(0))+x*y
    return {k:v for k,v in c.items() if v}
def lp_poly(p):
    # u=(2+z+z^-1)/4
    u={0:F(1,2),1:F(1,4),-1:F(1,4)}
    a={}
    for c in reversed(p):
        a=lp_mul(a,u);a[0]=a.get(0,F(0))+c
    return a
def cauchy_geometry(b,r):
    a=b*b;center=b*(1+r*r)/(1-r*r);L=2*b*r/(1-r*r)
    assert center*center-L*L==a
    return center,L
def rho_safe(b,height):
    L0=b*b+height*height-F(1,4);r=1-b/L0
    assert 0<r<1
    center,L=cauchy_geometry(b,r);assert L<L0
    return r,center,L,L0
def ceil_grid(v,d=30):
    q=10**d;return F(-((-v.numerator*q)//v.denominator),q)
def floor_grid(v,d=30):
    q=10**d;return F(v.numerator*q//v.denominator,q)

def actual(anchor,cutoff,prior):
    # Direct complete prime-power / Gamma Taylor arithmetic.
    Q,_,_,np,npp=taylor(anchor,8,cutoff)
    b=F(2*anchor-1,2);a=b*b
    qlo,qhi=F(Q[0].lo,S)/(2*b),F(Q[0].hi,S)/(2*b)
    assert qlo>0
    # Q(T+1/2)<16 from digamma Jensen, negative Euler term and log(T+1)<30.
    assert lograt(T+1).hi<30*S
    tail=F(32,T)/qlo
    assert tail< F(1,10**8)
    r,center,L,L0=rho_safe(b,T)
    eta=(1-tail)*(1-r)/(1+r)
    assert eta>F(15,10**25) # 1.5e-24 on all requested anchors.
    # Independently check old raw actual waves when present.
    overlaps=0
    if prior is not None:
        for k in range(len(Q)):
            raw=Q[0] if k==0 else sum((Q[j]*((2*anchor-1)**j*comb(k-1,j-1)) for j in range(1,k+1)),I(0))/2
            assert raw.overlaps(I(*map(F,prior["raw_wave"][k])))
            overlaps+=1
    return {"s":anchor,"prime_cutoff":cutoff,"retained_primes":np,
      "retained_prime_powers":npp,"fresh_Q_jet_count":len(Q),
      "Q_jet_sha256":hashlib.sha256(json.dumps([x.bounds() for x in Q],separators=(",",":")).encode()).hexdigest(),
      "Q0_lower":str(floor_grid(F(Q[0].lo,S))),
      "Q0_upper":str(ceil_grid(F(Q[0].hi,S))),
      "verified_height_input":str(T),
      "prior_wave_overlaps":overlaps,
      "exact_r":str(r),"one_minus_r":str(1-r),
      "high_source_abs_mass_upper":str(ceil_grid(tail)),
      "all_order_Toeplitz_eta_lower":str(floor_grid(eta,36)),
      "arc_curvature_monic_schur_floor":"eta/(8*16^n)",
      "blind_ideal_monic_floor":"eta/(8*16^(n+d))"}

def cheb(z,n):
    t=[Z(1)]
    if n:t.append(z)
    while len(t)<=n:t.append(sub(scale(mul(z,t[-1]),2),t[-2]))
    return t

def synthetic():
    # A line atom at gamma=10 and an off-line pair at gamma=30.
    # Synthetic comparison, NOT actual zeros of xi.
    b=F(29);a=b*b;d=F(2,5);g=F(30);height=F(20)
    w=Z(d,g);mu=neg(mul(w,w))
    u0=F(a,a+100);v=div(Z(a),add(Z(a),mu))
    us=[Z(u0),v,conj(v)];normal=zsum(us)
    assert normal[1]==0 and normal[0]>0
    weights=[div(u,normal) for u in us]
    r,c,L,L0=rho_safe(b,height)
    assert a+g*g-d*d>2*L*d
    # Source wave moments of the synthetic complete three-atom source.
    waves=[]
    for i in range(15):
        q=zsum(mul(wt,cheb(sub(scale(u,2),Z(1)),i)[-1]) for u,wt in zip(us,weights))
        assert q[1]==0;waves.append(q[0])
    # Exact signed blind polynomial vanishes on known line point,
    # reads i and -i at the off-line pair.
    value=div(Z(0,1),sub(v,Z(u0)))
    A=value[1]/v[1];B=value[0]-A*v[0]
    p=pmul([-u0,F(1)],[B,A])
    assert polyval(p,Z(u0))==Z() and polyval(p,v)==Z(0,1)
    assert polyval(p,conj(v))==Z(0,-1)
    kappas=[mul(wt,mul(u,sub(Z(1),u))) for u,wt in zip(us,weights)]
    M=zsum(mul(k,mul(polyval(p,u),polyval(p,u))) for k,u in zip(kappas,us))
    assert M[1]==0 and M[0]<0
    phi=lp_poly(pmul([F(0),F(1),F(-1)],pmul(p,p)))
    def sample(r0):return sum(coef*r0**abs(k)*waves[abs(k)] for k,coef in phi.items())
    assert sample(F(1))==M[0]
    assert sample(r)>0
    # The actual (synthetic) absolute denominator is bounded rationally,
    # while the regulated numerator remains distinct.
    Eupper=sum((abs(k[0])+abs(k[1]))*n2(polyval(p,u)) for k,u in zip(kappas,us))
    eta=weights[0][0]*(1-r)/(1+r)
    n=len(p)-1
    assert Eupper>0
    assert sample(r)>=eta*phi[0]
    assert sample(r)/Eupper>=eta*r**(2*n)/(32*(n+1)**3)
    # Exact Laurent U_j identity on each complex source mode.
    luc=0
    for mode_w in [Z(0,10),w,Z(-d,g)]:
        omega=div(add(Z(b),mode_w),sub(Z(b),mode_w))
        x=scale(add(omega,inv(omega)),F(1,2))
        prev,cur=Z(),Z(1)
        for j in range(13):
            # Sum of omega^(j), omega^(j-2), ..., omega^(-j).
            power=Z(1)
            for _ in range(j):power=mul(power,omega)
            explicit=Z();step=mul(inv(omega),inv(omega))
            for _ in range(j+1):
                explicit=add(explicit,power);power=mul(power,step)
            assert cur==explicit and n2(cur)<=(j+1)**2*r**(-2*j)
            prev,cur=cur,sub(scale(mul(x,cur),2),prev);luc+=1
    # Compensated regulated readings: exact binomial Fourier multiplier.
    # Every individual synthetic damped source is positive, but the
    # complementary extrapolation converges to the original negative witness.
    def compensated(k):
        return sum(coef*(1-(1-r**abs(l))**k)*waves[abs(l)] for l,coef in phi.items())
    assert compensated(1)==sample(r)>0
    first=None
    for k in range(1,80):
        value=compensated(k)
        error=2*phi[0]*sum(r**(-l)*(1-r**l)**k for l in range(1,max(map(abs,phi))+1))
        assert abs(M[0]-value)<=error
        if k<=5:
            assert value==sum((-1)**(j+1)*comb(k,j)*sample(r**j) for j in range(1,k+1))
            assert all(sample(r**j)>0 for j in range(1,k+1))
        if value<0:first=k;break
    assert first is not None and first>1 and all(sample(r**j)>0 for j in range(1,first+1))
    # Rational Toeplitz LDL verifies finite fixtures; general positivity is written.
    Tm=[[r**abs(i-j)*waves[abs(i-j)] for j in range(12)] for i in range(12)]
    piv=[]
    for i in range(12):
        v0=Tm[i][i];assert v0>0;piv.append(v0)
        for k in range(i+1,12):
            for j in range(i+1,12):Tm[k][j]-=Tm[k][i]*Tm[i][j]/v0
    # Direct negative real logarithmic derivative inside first-pole disk.
    rp2=n2(div(sub(Z(b),w),add(Z(b),w)))
    c=b*(1+rp2)/(1-rp2)
    slope=(c-d)/g+1
    zeros=[Z(0,10),Z(0,-10),Z(d,g),Z(-d,g),Z(d,-g),Z(-d,-g)]
    for k in range(1,120):
        eps=F(1,2**k);point=sub(w,Z(eps,slope*eps))
        if point[0]<=0:continue
        rho2=n2(div(sub(Z(b),point),add(Z(b),point)))
        if rho2>=rp2:continue
        Q=zsum(inv(sub(point,zero)) for zero in zeros)
        if Q[0]<0:
            assert r*r<rho2<rp2
            break
    else:raise AssertionError("synthetic negative region not found")
    # Smearing leakage from a single exactly blinded critical-line atom.
    p0=[-u0,F(1)];phi0=lp_poly(pmul([F(0),F(1),F(-1)],pmul(p0,p0)))
    linewaves=[x[0] for x in cheb(Z(2*u0-1),max(map(abs,phi0)))]
    assert sum(coef*linewaves[abs(k)] for k,coef in phi0.items())==0
    leakage=-sum(abs(k)*coef*linewaves[abs(k)] for k,coef in phi0.items())
    assert leakage>0
    # Independent integer-grid positive leakage; no derivative numerical fit used.
    for j in [2,10,100,1000]:
        rr=1-F(1,j)
        assert sum(coef*rr**abs(k)*linewaves[abs(k)] for k,coef in phi0.items())>0
    # Radius clearance identity for any hypothetical pair.
    safe_L=(a+g*g-d*d)/(2*d)
    pole_L2=((a+g*g+d*d)**2-4*a*d*d)/(4*d*d)
    assert pole_L2-safe_L*safe_L==g*g
    return {"synthetic_safe_r":str(r),"positive_damped_pivots":len(piv),
      "blind_polynomial_original_M_negative":True,"blind_polynomial_damped_M_positive":True,
      "regulated_relative_original_E_control":True,"Laurent_U_complex_controls":luc,
      "first_negative_compensated_order_synthetic":first,
      "negative_real_Q_before_first_pole":True,"negative_point_epsilon":str(eps),
      "negative_point_radius_squared":str(rho2),"first_pole_radius_squared":str(rp2),
      "blinded_line_leakage_first_coefficient":str(leakage),
      "clearance_squared_difference_identity":True}

def arcsine_controls():
    # exact uniform-circle Fourier constant equals integral
    # u(1-u) * (4^-n U_n(2u-1))² = 1/(8*16^n).
    U0=[F(1)];U1=[F(-2),F(4)]
    us=[U0,U1]
    for n in range(2,13):
        a=pmul([F(-2),F(4)],us[-1])
        for j,c in enumerate(us[-2]):a[j]-=c
        us.append(a)
    for n,u in enumerate(us):
        monic=[c/F(4**n) for c in u];assert monic[-1]==1
        phi=lp_poly(pmul([F(0),F(1),F(-1)],pmul(monic,monic)))
        assert phi[0]==F(1,8*16**n)
        # Orthogonality against every lower monomial.
        for k in range(n):
            prod=lp_poly(pmul([F(0),F(1),F(-1)],pmul(monic,[F(0)]*k+[F(1)])))
            assert prod.get(0,F(0))==0
    return {"monic_norms":len(us),"orthogonality_checks":sum(range(len(us)))}

def main():
    p=argparse.ArgumentParser();p.add_argument("--cutoff",type=int,default=32768);p.add_argument("--anchors",nargs="+",type=int,default=[29,31,61]);args=p.parse_args()
    root=Path(__file__).resolve().parent;src=root/"PGF_SOURCE_EXTRACT.json"
    raw=src.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    assert digest=="baf11b6ff424c54a35258dd6988e0c4f484874b4177468f5d6292edc70c97d71"
    prior={z["s"]:z for z in json.loads(raw)["records"]}
    records=[]
    for s in args.anchors:
        out=actual(s,args.cutoff,prior.get(s));records.append(out);print(json.dumps(out,indent=2),flush=True)
    result={"status":"PASS_ALL_ORDER_DAMPED_NOT_RH","source_extract_sha256":digest,
      "records":records,"synthetic_controls":synthetic(),"arcsine_controls":arcsine_controls(),
      "fresh_complete_prime_gamma_jets":True,"fresh_zero_verification":False,
      "undamped_real_shear_zero_proved":False,"RH_proved":False}
    (root/"DIAGONAL_GENERATOR_TRANSPORT_CERTIFICATE.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
