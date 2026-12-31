"""SJPG exact dyadic contour arithmetic. No zero data, no historical receipt replay."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
from math import factorial,prod
from functools import lru_cache
import importlib.util,json
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-arithmetic-sign-preservation"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if blob(SRC/"THEOREM.md")!="3ae59aa093bb7b9c2a7a91ad16f072166d5779a3" or blob(SRC/"verify.py")!="b97a4f8d14b587d140ec865cac36357b5b53984b":
    raise ArithmeticError("SASP-SIGN source pin mismatch")
spec=importlib.util.spec_from_file_location("sasp_sign",SRC/"verify.py")
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
I=P.V.I
I.COUNTS.clear()
COUNT={}
def ck(x,k):
    if not x:raise ArithmeticError(k)
    COUNT[k]=COUNT.get(k,0)+1
# Standalone outward fixed-point intervals; no mutation of ancestor verifier.
BITS=224;Q=2**BITS
def fl(x):
    x=F(x);return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
def iv(x,y=None):return fl(x),ce(x if y is None else y)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    z=[x*y for x in a for y in b];return min(z)//Q,-((-max(z))//Q)
def sc(a,x):
    x=F(x);n,d=x.numerator,x.denominator
    l,h=sorted((a[0]*n,a[1]*n))
    return l//d,-((-h)//d)
def div(a,b):
    if b[0]<=0<=b[1]:raise ArithmeticError("zero divisor")
    z=[F(x,y) for x in a for y in b]
    return fl(min(z)),ce(max(z))
def sq(a):
    l,h=a
    return (0 if l<=0<=h else min(l*l,h*h)//Q,-((-max(l*l,h*h))//Q))
def sqrt(a):
    from math import isqrt
    if a[0]<0:raise ArithmeticError("sqrt domain")
    l=isqrt(a[0]*Q);u=isqrt(a[1]*Q)
    return l,u+(u*u<a[1]*Q)
def widen(a,e):return add(a,iv(-e,e))
def up(a):return F(a[1],Q)
def ab(a):return F(max(abs(a[0]),abs(a[1])),Q)
def ser(a):return [str(F(x,Q)) for x in a]
def clamp(a,l,h):return max(l,a[0]),min(h,a[1])
@lru_cache(maxsize=5000)
def eneg(x):
    x=F(x)
    if x<0:raise ArithmeticError("eneg domain")
    if x>=BITS:return 0,1
    j=0
    while x>1:x/=2;j+=1
    term=iv(1);z=term
    for k in range(1,65):
        term=sc(mul(term,iv(x)),F(1,k))
        z=add(z,term if k%2==0 else neg(term))
    nxt=sc(mul(term,iv(x)),F(1,65))
    z=clamp((sub(z,nxt)[0],z[1]),0,Q)
    for _ in range(j):z=clamp(mul(z,z),0,Q)
    return z
def epoint(x):return eneg(-x) if x<=0 else div(iv(1),eneg(x))
def expiv(a):return epoint(F(a[0],Q))[0],epoint(F(a[1],Q))[1]
def expq(x):return expiv(iv(x))
def trigpoint(x):
    j=0
    while abs(x)>1:x/=2;j+=1
    r=iv(x);rr=sq(r);ct=iv(1);st=r;c=ct;s=st
    for k in range(1,37):
        ct=sc(mul(ct,rr),-F(1,(2*k)*(2*k-1)))
        st=sc(mul(st,rr),-F(1,(2*k+1)*(2*k)))
        c=add(c,ct);s=add(s,st)
    c=widen(c,F(1,factorial(73)));s=widen(s,F(1,factorial(74)))
    for _ in range(j):c,s=clamp(sub(sq(c),sq(s)),-Q,Q),clamp(sc(mul(c,s),2),-Q,Q)
    return c,s
def trig(a):
    x=F(a[0]+a[1],2*Q);e=F(a[1]-a[0],2*Q)
    c,s=trigpoint(x)
    return clamp(widen(c,e),-Q,Q),clamp(widen(s,e),-Q,Q)
def c(x,y=0):return iv(x),iv(y)
def ca(a,b):return add(a[0],b[0]),add(a[1],b[1])
def cn(a):return neg(a[0]),neg(a[1])
def cs(a,b):return ca(a,cn(b))
def cm(a,b):return sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))
def cr(a,b):return sc(a[0],b),sc(a[1],b)
def ci(a):
    n=add(sq(a[0]),sq(a[1]))
    return div(a[0],n),div(neg(a[1]),n)
def cd(a,b):return cm(a,ci(b))
def cw(a,e):return widen(a[0],e),widen(a[1],e)
def rexp(a,b):
    m=expiv(a);u,v=trig(b)
    return mul(m,u),mul(m,v)
def con(a):return a[0],neg(a[1])
def invq(a,b):return c(a/(a*a+b*b),-b/(a*a+b*b))
@lru_cache(maxsize=None)
def logq(x):return iv(*I.logq(F(x)))
PI=iv(*I.PI);LOGPI=iv(*I.LOGPI)
BNO=I.bernoulli(48)
# For psi(z) shifted to z+M, Bernoulli remainder with 4/6^(2p).
def psi(a,b,M,p):
    y=a+M
    # principal log: arctan |b/y|<1 for every evaluated node.
    ck(abs(b)<y,"digamma_log_domain")
    z=(sc(logq(y*y+b*b),F(1,2)),iv(*I.atan(b/y,64)))
    u=invq(y,b)
    z=cs(z,cr(u,F(1,2)))
    u2=cm(u,u);v=u2
    for k in range(1,p+1):
        z=cs(z,cr(v,BNO[2*k]/(2*k)))
        v=cm(v,u2)
    for j in range(M):z=cs(z,invq(a+j,b))
    err=F(4*factorial(2*p-1),6**(2*p))/y**(2*p)
    return cw(z,err),err

class Deck:
    def __init__(self,a,N,h,start):
        self.a,self.N,self.h,self.start=a,N,h,start
        self.logs=[logq(n) for n in range(1,N+1)]
        self.mags=[expiv(sc(l,-a)) for l in self.logs]
        self.steps=[trig(sc(l,h)) for l in self.logs]
        self.phases=None
    def powers(self,j):
        x=self.start+j*self.h
        if j%8==0:self.phases=[trig(sc(l,x)) for l in self.logs]
        else:self.phases=[cm(u,v) for u,v in zip(self.phases,self.steps)]
        return [(mul(m,u[0]),mul(m,u[1])) for m,u in zip(self.mags,self.phases)]

def zeta_pair(a,x,N,p,deck,j):
    # Euler-Maclaurin at s=a-ix, and differentiated remainder.
    s=c(a,-x);powers=deck.powers(j)
    z=c(0);zp=c(0)
    for u,l in zip(powers[:-1],deck.logs[:-1]):
        z=ca(z,u);zp=cs(zp,(mul(l,u[0]),mul(l,u[1])))
    u=powers[-1];l=(deck.logs[-1],iv(0))
    inv=invq(a-1,-x)
    A=cr(cm(u,inv),N)
    z=ca(z,ca(A,cr(u,F(1,2))))
    zp=cs(zp,ca(cm(A,ca(l,inv)),cr(cm(u,l),F(1,2))))
    r,rp=c(1),c(0)
    for k in range(1,2*p):
        v=ca(s,c(k-1));r,rp=cm(r,v),ca(cm(rp,v),r)
        if k%2==1:
            m=(k+1)//2
            fac=BNO[2*m]/(factorial(2*m)*N**k)
            z=ca(z,cr(cm(u,r),fac))
            zp=ca(zp,cr(cm(u,cs(rp,cm(r,l))),fac))
    # |(s)_(2p)| <= product(a+j+|x|); derivative via sum 1/(a+j).
    q=2*p;prod_bound=prod(a+k+abs(x) for k in range(q))
    der=prod_bound*sum(F(1)/(a+k) for k in range(q))
    d=a+q-1
    # a>1: N^(1-a-q) <= N^-q, valid looser rational bound.
    C=F(4,6**q*N**q)
    err=C*prod_bound/d
    errp=C*(der/d+prod_bound*(up(deck.logs[-1])/d+1/d**2))
    z=cw(z,err);zp=cw(zp,errp)
    ck(add(sq(z[0]),sq(z[1]))[0]>0,"zeta_denominator_excluded_zero")
    return cd(zp,z),err,errp

def shifted(t,B,xi,y):
    m=xi+3*y*y-2*B*t
    C=t*y*y+(m*m-(xi+y*y)**2)/(4*B)
    return m,C
def Dbound(delta):
    return 1/delta**2+2/delta+4
def weight(t,B,xi,x,sigma):
    m,C=shifted(t,B,xi,sigma)
    # imag[-tz²-(xi-z²)²/(4B)] = -2t*x*sigma+x*sigma*(xi-x²+sigma²)/B
    return rexp(iv(C-(x*x-m)**2/(4*B)),iv(-2*t*x*sigma+x*sigma*(xi-x*x+sigma*sigma)/B))
def contour_integrate(t,B,xi,sigma,d,h,L,U,N,p,M):
    ck(sigma-d>F(1,2) and sigma+d<=1,"analytic_strip_domain")
    a=F(1,2)+sigma;delta=sigma-d-F(1,2);D=Dbound(delta)
    m,C=shifted(t,B,xi,sigma)
    # Strip L1 bound on both edges.
    rr=F(24);ms=[shifted(t,B,xi,y) for y in (sigma-d,sigma+d)]
    ck(rr*rr>=2*max(v[0] for v in ms) and rr>=1,"strip_tail_domain")
    Cmax=max(v[1] for v in ms);k=rr**3/(16*B)
    A=2*up(expq(Cmax))*(D*rr+rr*rr+(D+2*rr)/k+2/k**2)
    # full-line quadrature <= 2*A/(exp(2pi*d/h)-1). Avoid huge positive exp.
    q=up(expq(-2*F(PI[0],Q)*d/h))
    ck(q<1,"trapezoid_exponential")
    berr=2*A*q/(1-q)
    ck(L>0 and L*L<m<U*U and (U-L)/h==int((U-L)/h) and L/h==int(L/h),"grid_window_domain")
    # omitted half-line nodes below L; each value bounded by worst at L.
    low=(L+h)*(D+2*L)*up(expq(C-(m-L*L)**2/(4*B)))
    # omitted half-line nodes above U.
    rate=U*(U*U-m)/B
    q2=up(expq(-rate*h))
    ck(q2<1,"geometric_tail")
    high=h*up(expq(C-(U*U-m)**2/(4*B)))*((D+2*U)*q2/(1-q2)+2*h*q2/(1-q2)**2)
    deck=Deck(a,N,h,L)
    sm=iv(0);ez=F(0);ezp=F(0);epsi=F(0);cnt=int((U-L)/h)+1
    for j in range(cnt):
        x=L+j*h
        zz,e1,e2=zeta_pair(a,x,N,p,deck,j)
        ps,e3=psi(a/2,-x/2,M,p)
        J=ca(zz,ca(cr(cs(ps,(LOGPI,iv(0))),F(1,2)),ca(invq(a,-x),invq(a-1,-x))))
        v=cm(weight(t,B,xi,x,sigma),J)
        sm=add(sm,v[0]);ez=max(ez,e1);ezp=max(ezp,e2);epsi=max(epsi,e3)
    f=div(iv(1),mul(PI,sqrt(sc(PI,4*B))))
    val=mul(f,widen(sc(sm,h),berr/2+low+high))
    return val,{"sigma":str(sigma),"strip_half_width":str(d),"step":str(h),"window":[str(L),str(U)],
                "nodes":cnt,"EM_N":N,"EM_order":p,"digamma_shift":M,
                "max_zeta_remainder":str(ez),"max_zeta_derivative_remainder":str(ezp),"max_digamma_remainder":str(epsi),
                "scaled_discretization_bound":str(up(mul(f,iv(berr/2)))),
                "scaled_omitted_grid_bound":str(up(mul(f,iv(low+high)))),
                "K_interval":ser(val)}
def controls():
    rows=[]
    # Matched actual-prime Euler-product baseline at safe a>1, independent of zeta EM.
    a=F(5,2);N=128;d=a-1
    for x in (F(0),F(3)):
        deck=Deck(a,24,F(1),x)
        z,_,_=zeta_pair(a,x,24,12,deck,0)
        v=c(0)
        for prime in I.primes(N):
            n=prime
            while n<=N:
                l=logq(n)
                w=rexp(sc(l,-a),sc(l,x))
                lp=logq(prime)
                v=ca(v,(mul(lp,w[0]),mul(lp,w[1])))
                n*=prime
        tail=up(div(add(sc(logq(N),1/d),iv(1/d**2)),sc(sqrt(iv(N)),N)))
        v=cw(v,tail)
        minus=cn(z)
        ck(all(max(i[0],j[0])<=min(i[1],j[1]) for i,j in zip(v,minus)),"actual_prime_Euler_product_match")
        if x==0:ck(v[0][0]>0 and minus[0][0]>0 and v[1][0]<=0<=v[1][1],"prime_sign_control")
        rows.append({"a":str(a),"x":str(x),"cutoff":N,"tail":str(tail),
                     "prime":[ser(i) for i in v],"minus_zeta_log_derivative":[ser(i) for i in minus]})
    # Pole-crossing sign: ds/dz=-i, residue of 1/(s-1)=+i.
    ck(cm(c(0,-1),c(0,1))==c(1),"pole_residue_sign")
    # Scope controls for the inherited height argument.
    T=P.V.T;H=T*T//2
    ck(H>4*1024 and H>=147,"inherited_height_domain")
    ck(F(1024**2,32*16)==2*1024,"witness_tail_exponent")
    ck(32*1025*F(1,2**2048)<F(1,100),"no_low_mark_contradiction_bound")
    ck(F(7*H,64*16)>=1 and F(192*(1+H),H**3)<F(1,2),"uniform_high_tail_relative_bound")
    ck(F(9,16)-F(1,32)>F(1,2),"strip_does_not_cross_zero_domain")
    return {"actual_Euler_product_baselines":rows,"inherited_T":T,
            "fine_sign_location_interval":["0",str(F(H,4))],"B_interval":"(0,16]",
            "no_zero_position_or_new_height":True}
def main():
    rows=[]
    for B,h,L,U,p,N,M in [
        (F(16),F(1,128),F(11),F(17),12,24,24),
        (F(4),F(1,256),F(13),F(16),16,32,32),
        (F(1),F(1,512),F(53,4),F(15),24,48,40)]:
        t=F(1,8192);xi=F(200);sigma=F(9,16);d=F(1,32)
        a,r1=contour_integrate(t,B,xi,sigma,d,h,L,U,N,p,M)
        b,r2=contour_integrate(t,B,xi,sigma,d,4*h/5,L,U,N+8,p,M+8)
        v=(max(a[0],b[0]),min(a[1],b[1]))
        ck(0<a[0]<=a[1] and 0<b[0]<=b[1] and 0<v[0]<=v[1],"joint_actual_positive")
        ck(B<1/(4*t),"below_vertical_absolute_domain")
        rows.append({"t":str(t),"B":str(B),"xi":str(xi),"two_enclosures":[r1,r2],"intersection":ser(v)})
    ck(F(rows[0]["intersection"][0])>F(1,100),"low_real_mark_witness_from_actual_arithmetic")
    ctrl=controls()
    print(json.dumps({"title":"SJPG joint prime–Gamma arithmetic contour positivity","precision_bits":BITS,"actual_positive_samples":rows,"controls":ctrl,
        "checks":sum(COUNT.values())+sum(I.COUNTS.values()),"categories":COUNT,"log_categories":I.COUNTS,
        "fine_resolution_global_sign":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
