"""SLUC: location-uniform signed Gaussian approximation and actual joint arithmetic."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-joint-prime-gamma"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if blob(SRC/"THEOREM.md")!="08c56edd632acfebf77dd4f358ba771727c8d3f4" or blob(SRC/"verify.py")!="63aaa71b1bc06bbfa617d332ac7707348c69ac23":
    raise ArithmeticError("SJPG source pin mismatch")
sp=importlib.util.spec_from_file_location("sjpg",SRC/"verify.py")
V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,sc,div,sqrt=V.iv,V.add,V.sub,V.mul,V.sc,V.div,V.sqrt
ck,ser,up,ab=V.ck,V.ser,V.up,V.ab

def overlap(a,b,label):
    v=(max(a[0],b[0]),min(a[1],b[1]))
    ck(v[0]<=v[1],label)
    return v

def joint_grid(R,lam,h,w,N,p,M):
    # Normalize out exactly exp(-t*xi+B*t²)*p_B*sqrt(pi*lambda).
    # Evaluate the inherited joint contour with t=0, xi=m; this arithmetic
    # identity is the exact recentering for every t>0.
    m=R*R;B=lam*m
    sigma=F(3,4);d=F(1,8);a=F(1,2)+sigma
    D=V.Dbound(sigma-d-F(1,2))
    L=R-w;U=R+w
    rr=2*R
    ns=[V.shifted(F(0),B,m,y) for y in (sigma-d,sigma+d)]
    ck(rr*rr>=2*max(v[0] for v in ns),"adaptive_strip_tail_domain")
    Cmax=max(v[1] for v in ns);k=rr**3/(16*B)
    A=2*up(V.expq(Cmax))*(D*rr+rr*rr+(D+2*rr)/k+2/k**2)
    q=up(V.expq(-2*F(V.PI[0],V.Q)*d/h))
    ck(q<1,"trapezoid_convergent")
    berr=A*q/(1-q) # half of full-line bound
    ms,C=V.shifted(F(0),B,m,sigma)
    ck(L>0 and L*L<ms<U*U and L/h==int(L/h) and (U-L)/h==int((U-L)/h),"adaptive_grid_domain")
    low=(L+h)*(D+2*L)*up(V.expq(C-(ms-L*L)**2/(4*B)))
    rate=U*(U*U-ms)/B;q2=up(V.expq(-rate*h))
    ck(q2<1,"grid_tail_convergent")
    high=h*up(V.expq(C-(U*U-ms)**2/(4*B)))*((D+2*U)*q2/(1-q2)+2*h*q2/(1-q2)**2)
    deck=V.Deck(a,N,h,L);sm=iv(0);cnt=int((U-L)/h)+1
    max_e=F(0)
    for j in range(cnt):
        x=L+j*h
        zz,e1,e2=V.zeta_pair(a,x,N,p,deck,j)
        ps,e3=V.psi(a/2,-x/2,M,p)
        J=V.ca(zz,V.ca(V.cr(V.cs(ps,(V.LOGPI,iv(0))),F(1,2)),
                            V.ca(V.invq(a,-x),V.invq(a-1,-x))))
        v=V.cm(V.weight(F(0),B,m,x,sigma),J)
        sm=add(sm,v[0]);max_e=max(max_e,e1,e2,e3)
    norm=sqrt(sc(V.PI,lam))
    val=div(V.widen(sc(sm,h),berr+low+high),norm)
    return val,{"step":str(h),"window":[str(L),str(U)],"nodes":cnt,"EM_N":N,
        "EM_order":p,"digamma_shift":M,"maximum_EM_remainder":str(max_e),
        "normalized_discretization_bound":str(up(div(iv(berr),norm))),
        "normalized_omitted_grid_bound":str(up(div(iv(low+high),norm))),
        "normalized_joint_interval":ser(val)}

def gaussian_prime(R,lam,N,shift):
    Z=iv(0);terms=0
    for p in V.I.primes(N):
        n=p;lp=V.logq(p)
        while n<=N:
            l=V.logq(n)
            phase=V.trig(sc(l,R))[0]
            amp=div(mul(lp,V.expiv(sc(V.sq(l),-lam/4))),sqrt(iv(n)))
            Z=add(Z,mul(amp,phase));terms+=1;n*=p
    # exp(-lambda*u^2/4) <= exp(shift^2/lambda-shift*u).
    delta=shift-F(1,2)
    ck(shift.denominator==1 and shift>=1,"Gaussian_prime_tail_domain")
    pref=V.expq(shift*shift/lam)
    den=sc(sqrt(iv(N)),N**(int(shift)-1))
    bound=up(div(mul(pref,add(sc(V.logq(N),1/delta),iv(1/delta**2))),den))
    return V.widen(Z,bound),{"N":N,"prime_powers":terms,"shift":str(shift),"tail":str(bound)}

def gamma_center(R,M,p):
    psi,err=V.psi(F(1,4),-R/2,M,p)
    return sc(sub(psi[0],V.LOGPI),F(1,2)),err

def constants():
    # Recentring and shifted quartic identity checked exactly as polynomials.
    def cm(a,b):
        return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def ca(a,b):return a[0]+b[0],a[1]+b[1]
    def scq(a,b):return a[0]*b,a[1]*b
    for R in (F(8),F(64),F(128)):
        for lam in (F(1),F(1,16)):
            B=lam*R*R;t=F(1,8192);xi=R*R+2*B*t
            for y in (F(-3,2),F(0),F(11,7)):
                for sig in (F(0),F(3,4)):
                    q=(y,sig);z=ca((R,F(0)),q);z2=cm(z,z)
                    d=ca((xi,F(0)),scq(z2,-1))
                    left=ca(scq(z2,-t),scq(cm(d,d),-1/(4*B)))
                    d0=ca((R*R,F(0)),scq(z2,-1))
                    right=ca((-t*xi+B*t*t,F(0)),scq(cm(d0,d0),-1/(4*B)))
                    ck(left==right,"exact_joint_recentering")
                    q2=cm(q,q);q3=cm(q2,q);q4=cm(q2,q2)
                    model=ca(scq(q2,-1/lam),ca(scq(q3,-1/(R*lam)),scq(q4,-1/(4*R*R*lam))))
                    ck(scq(cm(d0,d0),-1/(4*B))==model,"exact_two_peak_exponent")
    # Exact checks supporting analytic (not numerical grid) arguments.
    ck(8*(1+48)*6==2352 and 2352<2400,"Gaussian_moment_upper")
    ck(F(2400)*F(5,4)+F(1,2)<4096,"shifted_two_peak_error_constant")
    ck(F(33,2)+12<32,"real_weight_mass_error_constant")
    ck(F(4*16+32*6,2)==128 and F(4*2+32,2)==20,"Gamma_center_error_constant")
    ck(3*4*2==24 and 24*4**3==1536,"low_window_tail_constant")
    ck(F(768,1024)<1,"normalized_Gamma_loss")
    ck(F(33,31)<2,"shifted_mass_ratio")
    delta=F(1,8);sigma=F(5,8);alpha=2
    beta=alpha*sigma*sigma
    ck(beta==F(25,32) and beta<1,"explicit_location_exponent")
    D=1/delta**2+1/delta
    ck(8*4*D<2**12 and 56*(1-beta)>12,"explicit_log_threshold")
    # Existing location witness c0<=1024 and verified height H=T^2/2.
    T=V.P.V.T;C=T*T-1
    ck(C>4097 and F(192*(1+C)*128**3,C**3)<F(1,2),"recentred_local_tail_bound")
    ck(C>=4097 and F(C,2)>=2048+F(1,4),"recentred_local_exponent")
    ck(32*F(1+64**2//2,2**32)<1,"heat_count_negative_tail")
    ck(6*F(2,3)==4 and F(18,8*4)+F(15,4)+F(3,4)<8,"log_count_constant")
    # Gap length from pigeonhole bound and Gaussian-near-empty window.
    ck(8*F(3,2)*2==24 and 2*(24+1)==50,"gap_radius_constant")
    ck(8*50*50==20000,"gap_normalized_exponent_constant")
    return {"uniform_scale_alpha":"2","explicit_log_m_min":"2^56",
            "sigma":"5/8","beta":"25/32",
            "local_m_upper":str(F(C,2)-1),
            "local_B_interval":"(0,16]","RH_conditional_gap_exponent":"-X/(20000 B log(X)^2)"}

def main():
    rows=[]
    for R,lam,w,N,p,M in [(F(64),F(1),F(10),48,20,48),
                           (F(128),F(1,16),F(3),72,24,80)]:
        h=F(1,32) if lam==1 else F(1,64)
        x,a=joint_grid(R,lam,h,w,N,p,M)
        y,b=joint_grid(R,lam,4*h/5,w,N+8,p,M+8)
        v=overlap(x,y,"new_joint_grid_overlap")
        ck(x[0]>0 and y[0]>0 and v[0]>0,"new_actual_normalized_positive")
        t=F(1,8192);B=lam*R*R;xi=R*R+2*B*t
        row={"R":str(R),"lambda":str(lam),"m":str(R*R),"t":str(t),"B":str(B),"xi":str(xi),
            "two_enclosures":[a,b],"normalized_intersection":ser(v)}
        if lam==1:
            z,zr=gaussian_prime(R,lam,1024,F(4))
            zz,zrr=gaussian_prime(R,lam,2048,F(4))
            g,ge=gamma_center(R,M,16)
            zp=overlap(z,zz,"matched_Gaussian_prime_overlap")
            approx=sub(g,zp);gap=sub(v,approx)
            ck(approx[0]>0,"Gaussian_signed_model_positive")
            ck(ab(gap)<F(1,10),"finite_actual_Gaussian_joint_gap")
            row["matched_Gaussian_prime"]={"two_cutoffs":[zr,zrr],"signed_Z":ser(zp),
                "half_gamma_center":ser(g),"digamma_remainder":str(ge),
                "normalized_model_interval":ser(approx),"actual_minus_model":ser(gap)}
        rows.append(row)
    con=constants()
    print(json.dumps({"title":"SLUC location-uniform arithmetic cancellation",
        "actual_contracts":rows,"analytic_controls":con,
        "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
        "categories":V.COUNT,"log_categories":V.I.COUNTS,
        "global_fixed_resolution_sign":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
