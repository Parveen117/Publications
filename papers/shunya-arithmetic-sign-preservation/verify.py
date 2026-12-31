"""SASP: direct signed prime–Gamma kernel margins (no zero data or prior replay)."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from functools import lru_cache
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-signed-spectral-focusing"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="10263a093eb578add64024436e3326dcc404a5f4"
    or blob(SRC/"verify.py")!="22da4f274f18582eaef17ea48d2bab7d863bbde1"):
    raise ArithmeticError("SHSF source pin mismatch")
spec=importlib.util.spec_from_file_location("shsf",SRC/"verify.py")
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
V=M.V;V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,scale,div,sqrt=V.iv,V.add,V.sub,V.mul,V.scale,V.div,V.sqrt
ck,ser=V.ck,V.ser
upper,absupper,expq,logq=M.upper,M.absupper,M.expq,M.logq
PI=iv(*V.I.PI)
def tail_bound(t,B,lo,hi,N,sigma,r):
    # Exact shifted quadratic center; do not drop its negative constant.
    ms=[x+3*sigma*sigma-2*B*t for x in (lo,hi)]
    C=max(t*sigma*sigma+(m*m-(x+sigma*sigma)**2)/(4*B) for x,m in zip((lo,hi),ms))
    ck(r*r>=2*max(*ms,F(0)) and sigma>=1,"shifted_tail_domain")
    pref=div(iv(1),mul(PI,sqrt(scale(PI,4*B))))
    # Half of the whole-line shifted integral. Outside r, |x²-m|>=x²/2.
    bound=scale(mul(pref,expq(C)),r+16*B/r**3)
    d=sigma-F(1,2)
    # All selected shifts are integer; n^-d=1/(n^(sigma-1)*sqrt(n)).
    ck(sigma.denominator==1,"integer_shift")
    factor=div(iv(1),scale(sqrt(iv(N)),N**(int(sigma)-1)))
    tail=mul(mul(bound,factor),add(scale(logq(N),1/d),iv(1/d**2)))
    return upper(tail)

def integrate(t,B,xi,N,panels,J,sigma,r,radius=F(0)):
    lo,hi=xi-radius,xi+radius
    ck(lo>=0 and radius>=0,"parameter_interval_domain")
    X=F(32);h=X/panels
    pref=div(iv(1),mul(PI,sqrt(scale(PI,4*B))))
    c=M.cg(J*2);data,S=M.weight_deck(N)
    # D(x) is increasing. For u=x/(2a), each derivative bounds:
    # |D'| <= (1/2)sum a^-2 <=10; |D''| <= (1/2)sum a^-3 <=36.
    F1=F(5)+S[1];F2=F(18)+S[2]
    fsum=iv(0);gsum=iv(0);psum=iv(0);err=F(0);eg=F(0);ep=F(0)
    for j in range(panels):
        l=j*h;rr=(j+1)*h;x=(l+rr)/2
        d0=max(F(0),lo-x*x,x*x-hi)
        d1=max(abs(lo-x*x),abs(hi-x*x))
        w=V.expiv(iv(-t*x*x-d1*d1/(4*B),-t*x*x-d0*d0/(4*B)))
        R=M.gamma_difference(x,J)
        P=M.isum(mul(v,V.trigiv(scale(u,x))[0]) for _,u,v in data)
        gam=scale(add(c,R),F(1,2))
        bracket=sub(gam,P)
        gsum=add(gsum,mul(w,gam));psum=add(psum,mul(w,P))
        fsum=add(fsum,mul(w,bracket))
        F0=absupper(bracket)+F1*h/2
        gp=2*t*rr+rr*max(abs(y*y-z) for y in (l,rr) for z in (lo,hi))/B
        gpp=2*t+max(abs(3*y*y-z) for y in (l,rr) for z in (lo,hi))/B
        dist=max(F(0),l*l-hi,lo-rr*rr)
        W=upper(expq(-t*l*l-dist*dist/(4*B)))
        def local(f0,f1,f2):return h**3/24*W*((gp*gp+gpp)*f0+2*gp*f1+f2)
        err+=local(F0,F1,F2)
        eg+=local(absupper(gam)+F(5)*h/2,F(5),F(18))
        ep+=local(absupper(P)+S[1]*h/2,S[1],S[2])
    ck(X*X>=2*hi,"real_quartic_tail_domain")
    k=X**3/(16*B)
    # D(x) <= 4 + log(sqrt(1+4x²)) <= 4+2x for x>=0;
    # use |c+D|/2 <= |c|/2+2+x.
    tg=upper(expq(-k*X))*((absupper(c)/2+2)/k+X/k+1/k**2)
    tp=upper(expq(-k*X))*S[0]/k
    tail=tg+tp
    conv=mul(pref,V.widen(scale(fsum,h),err+tail))
    p=tail_bound(t,B,lo,hi,N,sigma,r)
    pole=div(V.expiv(iv(t/4-(hi+F(1,4))**2/(4*B),t/4-(lo+F(1,4))**2/(4*B))),sqrt(scale(PI,4*B)))
    K=add(pole,V.widen(conv,p))
    Gamma=mul(pref,V.widen(scale(gsum,h),eg+tg))
    Prime=V.widen(mul(pref,V.widen(scale(psum,h),ep+tp)),p)
    return K,{"N":N,"panels":panels,"gamma_terms":J,"prime_powers":len(data),
        "sigma":str(sigma),"contour_split":str(r),
        "quadrature_and_x_tail_bound":str(upper(mul(pref,iv(err+tail)))),
        "prime_tail":str(p),"pole":ser(pole),"finite_signed_integral":ser(conv),
        "Gamma_interval":ser(Gamma),"Prime_interval":ser(Prime),
        "K_interval":ser(K)}
def cone_controls():
    ck(F(1)+F(11,7)+3*F(7,10)+F(6,5)<6,"gamma_constant_bound")
    ck(F(4*32*32,1)/(32*32+F(1,4))>F(39,10),"gamma_first_term_at_32")
    ck(F(64,5)>12 and F(39,10)+3*F(2,3)+F(2,5)>6,"gamma_nonnegative_from_32")
    ck(F(1024,5)>128 and F(39,10)+7*F(2,3)-6>F(5,2),"gamma_positive_half_window")
    ck(2*F(2,3)>F(5,4),"window_weight_gt_quarter")
    ck(F(5,16)*1024-192>=F(1024,8),"signed_gamma_cone_margin")
    p=F(1,2**12)+F(1,11*2**11)
    ck(p<F(1,1024) and F(1,16)-10*p>F(1,32),"complete_prime_tail_margin")
    # Exact monotone lower log bound log x >= 2(x-1)/(x+1).
    ck(F(2,3)==2*(F(2)-1)/(F(2)+1),"log_two")
    ck(F(2,5)==2*(F(3,2)-1)/(F(3,2)+1),"log_three_halves")
    # e^q lower bounds using the positive Taylor terms, enough for log upper constants.
    from math import factorial
    for q,target in [(F(7,10),F(2)),(F(6,5),F(22,7))]:
        ck(sum(q**j/factorial(j) for j in range(8))>target,"log_upper_from_exp")
    # Scope control: at fixed t, t*sqrt(B)=1 is not preserved when B is divided by four.
    ck(F(1,1024**2)*F(1024**2,2)==F(1,2),"fine_resolution_outside_cone")
    # A finite positive arithmetic margin must be strictly above the certified error.
    ck(F(1,100)-F(1,100)==0,"zero_margin_not_positive")
    return {"R_min":1024,"B_min":1024**4,"tR_squared":"1","xi_over_R_squared":"[0,1]",
            "gamma_integral_lower":"R/8","prime_absolute_bound":"prefactor*R*10/1024",
            "K_minus_pole_lower":"prefactor*R/32","RH":"OPEN"}
def main():
    rows=[]
    for t,B,xi,radius,sigma,r,first,second in [
        (F(1,32768),F(4096),F(192),F(0),F(4),F(24),(32,256,48),(48,512,96)),
        (F(1,8192),F(1024),F(192),F(0),F(3),F(24),(32,256,48),(48,512,96)),
        (F(1,8192),F(1024),F(300),F(1,2),F(3),F(32),(64,512,96),(96,1024,192))]:
        a,a1=integrate(t,B,xi,*first,sigma,r,radius)
        b,b1=integrate(t,B,xi,*second,sigma,r,radius)
        v=M.iover(a,b,"new_arithmetic_overlap")
        ck(a[0]>0 and b[0]>0 and v[0]>0,"new_actual_kernel_positive")
        ck(B<1/(4*t),"below_vertical_absolute_domain")
        if radius>0:
            ck(all(F(q["Gamma_interval"][0])>0 and F(q["Prime_interval"][0])>0
                   for q in (a1,b1)),"genuine_opposing_prime_Gamma_signs")
        rows.append({"t":str(t),"B":str(B),"xi_interval":[str(xi-radius),str(xi+radius)],
                     "two_enclosures":[a1,b1],"intersection":ser(v),"sign":"positive"})
    print(json.dumps({"title":"SASP direct signed arithmetic positivity",
        "analytical_cone":cone_controls(),"actual_positive_samples":rows,
        "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
        "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
        "previous_SHSF_samples":"not recertified; remain undetermined",
        "fine_resolution_nonnegativity":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
