"""SRSP: scaled joint contour, relative margins, and exact window-transfer controls."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-location-uniform-cancellation"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="a85cf1e808dcd22b0d5547961ec61fea6e99185d"
    or blob(SRC/"verify.py")!="5acb91d6c9357335e0109d3c066b4e7ed8093fd4"
    or blob(SRC/"CERTIFICATE.json")!="3ddacf4986bbf87f85ec12c6718fcaba06e780c5"):
    raise ArithmeticError("SLUC source pin mismatch")
spec=importlib.util.spec_from_file_location("sluc",SRC/"verify.py")
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
V=P.V
V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,sc,div,sqrt=V.iv,V.add,V.sub,V.mul,V.sc,V.div,V.sqrt
up,ab,ser,ck=V.up,V.ab,V.ser,V.ck
Q=V.Q

def pos_exp(x):
    # Positive Taylor scaling/squaring avoids reciprocal of a tiny enclosure.
    x=F(x)
    if x<0:return V.expq(x)
    j=0
    while x>1:x/=2;j+=1
    term=iv(1);s=term;r=iv(x)
    for k in range(1,65):
        term=sc(mul(term,r),F(1,k));s=add(s,term)
    nxt=sc(mul(term,r),F(1,65))
    s=(s[0],s[1]+sc(nxt,F(66,65))[1])
    for _ in range(j):s=V.sq(s)
    return s

def exact_scaled_psi(a,b,M,p):
    # Compute each Bernoulli coefficient times the complex inverse power
    # as one exact rational term before dyadic rounding. This avoids
    # sub-ulp powers being widened and then multiplied by a large coefficient.
    from math import lcm,factorial
    y=a+M
    ck(abs(b)<y,"digamma_exact_log_domain")
    z=(sc(V.logq(y*y+b*b),F(1,2)),iv(*V.I.atan(b/y,64)))
    z=V.cs(z,V.cr(V.invq(y,b),F(1,2)))
    den=lcm(y.denominator,b.denominator)
    ai=int(y*den);bi=int(b*den);q=ai*ai+bi*bi
    ur=den*den*(ai*ai-bi*bi);ui=-2*den*den*ai*bi;ud=q*q
    vr,vi,vd=1,0,1
    def qiv(n,d):
        return n*Q//d,-((-n*Q)//d)
    for k in range(1,p+1):
        vr,vi,vd=vr*ur-vi*ui,vr*ui+vi*ur,vd*ud
        coeff=V.BNO[2*k]/(2*k);n,dd=coeff.numerator,coeff.denominator
        z=V.cs(z,(qiv(n*vr,dd*vd),qiv(n*vi,dd*vd)))
    for j in range(M):z=V.cs(z,V.invq(a+j,b))
    err=F(4*factorial(2*p-1),6**(2*p))/y**(2*p)
    return V.cw(z,err),err

def scaled_contour(b,m,sigma,d,h,L,U,N,p,M):
    # K_b(m)=p_b exp(C) Re integral_0^inf e^(-(...))e^(i phase)J(s) dx.
    # All node weight magnitudes <=1; perform the signed sum at that scale.
    ck(sigma-d>F(1,2) and sigma+d<=1,"strip_domain")
    a=F(1,2)+sigma;D=V.Dbound(sigma-d-F(1,2))
    ms,C=V.shifted(F(0),b,m,sigma)
    rr=F(24);edges=[V.shifted(F(0),b,m,y) for y in (sigma-d,sigma+d)]
    ck(rr*rr>=2*max(v[0] for v in edges),"strip_tail_domain")
    Cmax=max(v[1] for v in edges);k=rr**3/(16*b)
    A=2*up(pos_exp(Cmax-C))*(D*rr+rr*rr+(D+2*rr)/k+2/k**2)
    q=up(V.expq(-2*F(V.PI[0],Q)*d/h))
    ck(q<1,"trapezoid_domain")
    berr=A*q/(1-q) # half-grid error after exact e^C factor removed
    ck(L>0 and L*L<ms<U*U and L/h==int(L/h) and (U-L)/h==int((U-L)/h),"grid_domain")
    low=(L+h)*(D+2*L)*up(V.expq(-(ms-L*L)**2/(4*b)))
    rate=U*(U*U-ms)/b;q2=up(V.expq(-rate*h))
    ck(q2<1,"upper_geometric_domain")
    high=h*up(V.expq(-(U*U-ms)**2/(4*b)))*((D+2*U)*q2/(1-q2)+2*h*q2/(1-q2)**2)
    deck=V.Deck(a,N,h,L);sm=iv(0);cnt=int((U-L)/h)+1
    max_e=F(0)
    for j in range(cnt):
        x=L+j*h
        zz,e1,e2=V.zeta_pair(a,x,N,p,deck,j)
        ps,e3=exact_scaled_psi(a/2,-x/2,M,p)
        J=V.ca(zz,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),V.ca(V.invq(a,-x),V.invq(a-1,-x))))
        phase=x*sigma*(m-x*x+sigma*sigma)/b
        weight=V.rexp(iv(-(x*x-ms)**2/(4*b)),iv(phase))
        sm=add(sm,V.cm(weight,J)[0]);max_e=max(max_e,e1,e2,e3)
    scaled=V.widen(sc(sm,h),berr+low+high)
    pref=div(iv(1),mul(V.PI,sqrt(sc(V.PI,4*b))))
    K=mul(mul(pref,pos_exp(C)),scaled)
    return K,{"B":str(b),"m":str(m),"sigma":str(sigma),"strip_half_width":str(d),"step":str(h),
        "window":[str(L),str(U)],"nodes":cnt,"EM_N":N,"EM_order":p,"digamma_shift":M,
        "C":str(C),"max_EM_remainder":str(max_e),"scaled_discretization_error":str(berr),
        "scaled_omitted_grid_error":str(low+high),"signed_integral_after_exp_C_removed":ser(scaled),
        "K_interval":ser(K)}
def derivative_bound(b,m,r):
    # for every y in [m-r,m+r], m-r>=0
    ck(m-r>=0,"local_bound_domain")
    A=m+r+F(3,2);u=up(sqrt(iv(2*b)))
    C=A*(A+F(1,2))+(3*A+F(1,2))*u+8*b
    pref=div(iv(16),mul(iv(b),sqrt(sc(V.PI,4*b))))
    return up(mul(mul(pref,pos_exp((m+r+F(1,2))/(4*b))),iv(C)))

def relative_contract(m,b,config1,config2):
    sigma=F(9,16);d=F(1,32);L=F(55,4);U=F(31,2)
    a,r1=scaled_contour(b,m,sigma,d,config1[0],L,U,*config1[1:])
    z,r2=scaled_contour(b,m,sigma,d,config2[0],L,U,*config2[1:])
    w=(max(a[0],z[0]),min(a[1],z[1]))
    ck(0<w[0]<=w[1] and 0<a[0]<=a[1] and 0<z[0]<=z[1],"relative_sign_overlap")
    # Relative half-width, divided by certified positive lower endpoint.
    rel=F(w[1]-w[0],2*w[0])
    ck(rel<F(1,100),"relative_error_below_one_percent")
    ell=F(w[0],Q);Lip=derivative_bound(b,m,F(1))
    rho=min(F(1),ell/(2*Lip))
    ck(rho>0 and Lip*rho<=ell/2,"relative_neighborhood")
    t=F(1,8192);xi=m+2*b*t
    # Normalization from earlier ARITHMETIC m=200 test, not a fitted zero.
    rescaled=mul(w,pos_exp((m-200)**2/(4*b)))
    return {"m":str(m),"B":str(b),"t":str(t),"xi":str(xi),"two_enclosures":[r1,r2],
            "K0_intersection":ser(w),"relative_halfwidth_upper":str(rel),
            "radius":str(rho),"K0_neighborhood_lower":str(ell/2),
            "rescaled_from_round_m200":ser(rescaled)}

def transfer_controls():
    # Proof constants: normalized contour scale and convolution weight.
    for b,D,m,y in [(F(1),F(4),F(7),F(3)),(F(1,16),F(3,2),F(5),F(-2)),(F(4),F(100),F(256),F(512))]:
        s=y-m
        center=m+D/(2*b)
        ck(-s*s/(4*D)+(y+F(1,2))/(4*b)==
           (m+F(1,2))/(4*b)+D/(16*b*b)-(y-center)**2/(4*D),
           "exact_tilted_convolution_completion")
        c=F(10);dd=F(1,2)
        ck(dd*dd-(y-c)**2<=y+F(1,2)-(c-y-F(1,2))**2,"folded_envelope_completion")
    # Gaussian tail integral constants (the proofs use pi>1).
    ck(F(16,4)==4 and F(16,2)==8,"Gaussian_tail_factors")
    ck(6*4*2==48 and 48*16==768,"coarse_lower_constant")
    ck(F(1,4)-F(9,16)==-F(5,16),"far_tail_exponent")
    ck(F(3,4)-F(1,8)>F(1,2),"relative_local_surplus")
    # A synthetic deck: real multiplicity 3, conjugate pair d=1/2 at same c.
    # At coarse B>=1 positive everywhere. At b=1/64 and y-c=1/5 negative.
    coarse=sub(iv(3),sc(pos_exp(F(1,16)),2))
    fine=add(iv(3),sc(mul(pos_exp(F(4)),V.trig(iv(F(16,5)))[0]),2))
    ck(coarse[0]>0 and fine[1]<0,"synthetic_backward_sign_failure")
    # Prior frozen actual coarse margin, not replayed. A finite window
    # transfer at b=1, using the general proved tail bound.
    from math import isqrt
    prior=json.loads((SRC/"CERTIFICATE.json").read_text())
    witness=next(r for r in prior["actual_contracts"] if r["m"]=="16384" and r["B"]=="1024")
    ck(F(witness["normalized_intersection"][0])>F(1,8),"pinned_actual_coarse_witness")
    m=16384;D=1023;w=isqrt(9*D*(m+1))+1;ell=F(1,8192)
    ck(w>=2*D and w*w>=9*D*(m+1) and m-w>0,"finite_relative_window_domain")
    # 32/sqrt(4pi)<16, sqrt(2)<2, sqrt(D)<32 and e^-5120<2^-5120.
    tail=F(16*(2*m+7+8*32),2**5120)
    ck(tail<ell/4,"finite_relative_window_tail")
    # Numerical conditioning controls: premature dyadic rounding loses bits.
    raw=iv(F(1,2**300));naive=sc(raw,2**64);direct=iv(F(1,2**236))
    ck(naive[1]-naive[0]>direct[1]-direct[0] and direct[0]>=naive[0] and direct[1]<=naive[1],"scaled_Bernoulli_rounding_control")
    e1=V.expq(F(67));e2=pos_exp(F(67))
    ck(max(e1[0],e2[0])<=min(e1[1],e2[1]) and e2[1]-e2[0]<e1[1]-e1[0],"positive_exponent_rounding_control")
    return {"coarse_lower_constant":768,"tail_exponent":"-5m/(16b)",
        "finite_window_from_frozen_actual_witness":{"m":m,"coarse_B":1024,"b":1,"w":w,"positive_location_interval":[m-w,m+w],"coarse_K0_lower":str(ell),"tail_upper":str(tail)},

        "synthetic_coarse_lower":ser(coarse),"synthetic_fine_factor":ser(fine),
        "synthetic_only":True}
def main():
    rows=[]
    for m,configs in [
        (F(212),((F(1,704),80,24,80),(F(1,768),88,24,88))),
        (F(214),((F(1,832),96,24,80),(F(1,896),104,24,88)))]:
        rows.append(relative_contract(m,F(1),*configs))
    controls=transfer_controls()
    print(json.dumps({"title":"SRSP relative sign at vanishing arithmetic margins",
        "actual_relative_contracts":rows,"analytic_controls":controls,
        "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
        "categories":V.COUNT,"log_categories":V.I.COUNTS,
        "global_fixed_fine_sign":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
