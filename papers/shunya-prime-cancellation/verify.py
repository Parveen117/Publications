"""SHPC: exact outward complex Gaussian prime discrepancy intervals.
Finite checks support the analytical vertical-growth theorem, not RH closure.
"""
from fractions import Fraction as F
from math import isqrt, factorial, comb
from pathlib import Path
from hashlib import sha1
from functools import lru_cache
import importlib.util,json
HERE=Path(__file__).resolve().parent
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=HERE.parent/"shunya-arithmetic-abel-inertia"/"verify.py"
if blob(p)!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(HERE.parent/"shunya-discrete-curvature"/"THEOREM.md")!="90d522c54ffdbc4d797e373a2374f8a7741869ee":
    raise ArithmeticError("source pin mismatch")
spec=importlib.util.spec_from_file_location("saai",p)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I);I.COUNTS.clear()
COUNT={}
def ck(x,k):
    if not x:raise ArithmeticError(k)
    COUNT[k]=COUNT.get(k,0)+1
Q=2**112
def fl(x):
    x=F(x);return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
def iv(x,y=None):return fl(x),ce(x if y is None else y)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    z=[x*y for x in a for y in b];return min(z)//Q,-((-max(z))//Q)
def scale(a,x):return mul(a,iv(x))
def div(a,b):
    if b[0]<=0<=b[1]:raise ArithmeticError("zero denominator")
    z=[F(x,y) for x in a for y in b];return fl(min(z)),ce(max(z))
def sqrt(a):
    if a[0]<0:raise ArithmeticError("negative sqrt")
    l=isqrt(a[0]*Q);u=isqrt(a[1]*Q)
    return l,u+(u*u<a[1]*Q)
def clamp(a,l,h):return max(l,a[0]),min(h,a[1])
def ser(a):return [str(F(x,Q)) for x in a]
def inter(a,b):return max(a[0],b[0]),min(a[1],b[1])
def widen(a,e):return add(a,iv(-e,e))
@lru_cache(maxsize=6000)
def eneg(x):
    x=F(x)
    if x<0:raise ArithmeticError("negative exponent")
    if x>=112:return 0,1
    j=0
    while x>1:x/=2;j+=1
    term=iv(1);z=term
    for k in range(1,33):
        term=scale(mul(term,iv(x)),F(1,k));z=add(z,term if k%2==0 else neg(term))
    nxt=scale(mul(term,iv(x)),F(1,33))
    z=clamp((sub(z,nxt)[0],z[1]),0,Q)
    for _ in range(j):z=clamp(mul(z,z),0,Q)
    return z
def epoint(x):
    return eneg(-x) if x<=0 else div(iv(1),eneg(x))
def expiv(a):return epoint(F(a[0],Q))[0],epoint(F(a[1],Q))[1]
def trig_point(x):
    j=0
    while abs(x)>1:x/=2;j+=1
    r=iv(x);rr=mul(r,r);ct=iv(1);st=r;c=ct;s=st
    for k in range(1,12):
        ct=scale(mul(ct,rr),-F(1,(2*k)*(2*k-1)))
        st=scale(mul(st,rr),-F(1,(2*k+1)*(2*k)))
        c=add(c,ct);s=add(s,st)
    # Taylor through degree 22 (cos) / 23 (sin): real argument |x|<=1.
    c=widen(c,F(1,factorial(23)));s=widen(s,F(1,factorial(24)))
    for _ in range(j):
        c,s=clamp(sub(mul(c,c),mul(s,s)),-Q,Q),clamp(scale(mul(c,s),2),-Q,Q)
    return c,s
def trigiv(a):
    x=F(a[0]+a[1],2*Q);e=F(a[1]-a[0],2*Q)
    c,s=trig_point(x)
    return clamp(widen(c,e),-Q,Q),clamp(widen(s,e),-Q,Q)
def cexp(re,im):
    mag=expiv(re);c,s=trigiv(im)
    return mul(mag,c),mul(mag,s)
def cadd(a,b):return add(a[0],b[0]),add(a[1],b[1])
def csub(a,b):return sub(a[0],b[0]),sub(a[1],b[1])
def cscale(a,s):return scale(a[0],s),scale(a[1],s)
def cser(a):return {"real":ser(a[0]),"imag":ser(a[1])}
T=3*10**12;t0=F(1,512)
def prime_sum(a,b,N):
    P=(iv(0),iv(0));count=0
    for p in I.primes(N):
        n=p;lp=iv(*I.logq(F(p)))
        while n<=N:
            l=iv(*I.logq(F(n)));l2=mul(l,l)
            z=cexp(scale(l2,-a),scale(l2,b));w=div(lp,sqrt(iv(n)))
            P=cadd(P,(mul(w,z[0]),mul(w,z[1])));count+=1;n*=p
    # a log n >= a log 2 >16, Lambda(n)<=n, hence absolute tail <= sum n^-15.
    ck(a*I.LOG2[0]>16,"actual_complex_prime_tail_exponent")
    tail=F(1,14*N**14)
    return (widen(P[0],tail),widen(P[1],tail)),count,tail
def continuum(a,b,N):
    # Exact midpoint sum on [0,1], plus analytic complex remainder.
    Z=(iv(0),iv(0));v=a+abs(b)
    ck(a>=1,"continuum_Gaussian_envelope")
    # |f''| <= 2(1/4+4v+8v^2/a) using u<=1 and
    # |f|<=2e^(-a u^2/2), u^2 e^(-a u^2/2)<=2/a.
    M=2*(F(1,4)+4*v+8*v*v/a)
    err=M/(24*N*N)
    for j in range(N):
        u=F(2*j+1,2*N)
        Z=cadd(Z,cexp(iv(u/2-a*u*u),iv(b*u*u)))
    Z=cscale(Z,F(1,N))
    k=a-F(1,2);tail=F(1,2**(k.numerator//k.denominator))/k
    return (widen(Z[0],err+tail),widen(Z[1],err+tail)),err,tail
def actual():
    records=[]
    for j in (1,2):
        y=j*t0;a=t0/(4*(t0*t0+y*y));b=y/(4*(t0*t0+y*y))
        p1,n1,pt1=prime_sum(a,b,32);p2,n2,pt2=prime_sum(a,b,64)
        p=tuple(inter(x,z) for x,z in zip(p1,p2))
        c1,e1,ct=continuum(a,b,256);c2,e2,ct2=continuum(a,b,512)
        c=tuple(inter(x,z) for x,z in zip(c1,c2))
        ck(all(l<=u for l,u in p+c),"complex_arithmetic_overlap")
        E=csub(p,c)
        ck(E[0][1]<0 and E[1][1]<0,"finite_actual_discrepancy_quadrant")
        records.append({"z_real":str(t0),"z_imag":str(y),"a":str(a),"b":str(b),
          "prime_power_cutoffs":[32,64],"prime_power_counts":[n1,n2],
          "prime_intervals":[cser(p1),cser(p2)],"prime_tail_bounds":list(map(str,(pt1,pt2))),
          "continuum_panels":[256,512],"continuum_intervals":[cser(c1),cser(c2)],
          "continuum_midpoint_errors":list(map(str,(e1,e2))),"continuum_tail":str(ct),
          "E_interval":cser(E)})
    vals=[]
    ct=1-F(1,2*T*T)
    for s in (45,47):
        h1,*_=I.moments(s,128,256,1)
        h2,*_=I.moments(s,256,320,1)
        A=(max(h1[1][0],h2[1][0]),min(h1[1][1],h2[1][1]))
        a=(F(s)-F(1,2))**2;S=(1+F(1,2)/a)*A[1]/ct
        ck(0<A[0]<=A[1] and S<32,"fresh_actual_source_S")
        vals.append({"s":s,"h1_interval":list(map(str,A)),"S_upper":str(S)})
    return {"complex_discrepancy_samples":records,"fresh_prime_Gamma_anchors":vals}
def controls():
    # Integer Chebyshev control: central binomial divides product p^floor(log_p(2m)).
    # Analytic proof for all m in theorem, not a finite extrapolation.
    for m in (8,16,32,64,128,256):
        n=2*m;prod=1
        for p in I.primes(n):
            v=p
            while v<=n:prod*=p;v*=p
        ck(prod%comb(n,m)==0,"Chebyshev_integer_control")
        ck(comb(n,m)*(n+1)>=2**n,"central_binomial_lower")
    # Synthetic high pair vs equal real doublet, matching/correct budget distinction.
    c0=T*T+1;d=F(1,2**64);Y=2**20
    u=d*(Y+t0)
    ck(c0>T*T and d*d<c0 and u<F(1,2**43),"synthetic_window_constants")
    # 2e^(-tc)|cosh(d(y-it))-1| <= u² exp(u) <=2u².
    eu=2*u*u
    ck(eu<F(1,2**85),"synthetic_uniform_finite_window_blindness")
    # Their growth exponent differs by d; no attempt to materialize e^(-t*c0).
    return {"synthetic_only":True,"pair_real_part":c0,"pair_imag":str(d),
            "Y":Y,"uniform_difference_upper":str(eu),"real_deck_growth":"0","pair_deck_growth":str(d)}
def main():
    data=actual();neg=controls()
    print(json.dumps({"title":"SHPC scalar prime discrepancy and vertical growth",
      "actual":data,"negative_controls":neg,"checks":sum(COUNT.values())+sum(I.COUNTS.values()),
      "categories":COUNT,"prime_interval_categories":I.COUNTS,
      "growth_rate":"NOT EVALUATED FOR ACTUAL SOURCE","inherited_height_reverified":False,"RH":"OPEN"},indent=2))
if __name__=="__main__":main()
