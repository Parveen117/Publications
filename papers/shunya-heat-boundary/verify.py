"""SHBU: actual prime/Gamma Gaussian trace with rational enclosures.
Fresh arithmetic; no previous certificate execution or unknown zero evaluation.
"""
from fractions import Fraction as F
from hashlib import sha1
from math import isqrt, factorial, comb
from functools import lru_cache
from pathlib import Path
import importlib.util
import json
HERE=Path(__file__).resolve().parent
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
P=HERE.parent/"shunya-arithmetic-abel-inertia"/"verify.py"
if blob(P)!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(HERE.parent/"shunya-anchor-prefix"/"THEOREM.md")!="f154bf6005657c0ffbbcdd48b6cb41d4ff43301e":
    raise ArithmeticError("pinned source mismatch")
spec=importlib.util.spec_from_file_location("saai",P)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I);I.COUNTS.clear()
COUNT={}
def ck(test,key):
    if not test:raise ArithmeticError(key)
    COUNT[key]=COUNT.get(key,0)+1
# All fixed-point intervals are outward exact rational endpoints on a dyadic grid.
Q=2**112
def fl(x):
    x=F(x);return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
def iv(x,y=None):return fl(x),ce(x if y is None else y)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    q=[x*y for x in a for y in b];return min(q)//Q,-((-max(q))//Q)
def div(a,b):
    if b[0]<=0<=b[1]:raise ArithmeticError("interval zero denominator")
    q=[F(x,y) for x in a for y in b];return fl(min(q)),ce(max(q))
def scale(a,k):
    return mul(a,iv(k))
def sqrt(a):
    if a[0]<0:raise ArithmeticError("negative sqrt")
    l=isqrt(a[0]*Q);u=isqrt(a[1]*Q)
    return l,u+(u*u<a[1]*Q)
def clamp01(a):return max(0,a[0]),min(Q,a[1])
def serial(a):return [str(F(x,Q)) for x in a]
@lru_cache(maxsize=40000)
def expneg(x):
    x=F(x)
    if x<0:raise ArithmeticError("negative exponent parameter")
    if x>=112:return 0,1 # e>2
    j=0
    while x>1:x/=2;j+=1
    z=iv(x);term=iv(1);sm=iv(1)
    for k in range(1,33):
        term=scale(mul(term,z),F(1,k))
        sm=add(sm,term if k%2==0 else neg(term))
    nxt=scale(mul(term,z),F(1,33))
    # even partial sum upper, odd lower; interval rounding included
    a=clamp01((sub(sm,nxt)[0],sm[1]))
    for _ in range(j):a=clamp01(mul(a,a))
    return a
def expneg_interval(a):
    return expneg(F(a[1],Q))[0],expneg(F(a[0],Q))[1]
@lru_cache(maxsize=30000)
def gamma_g(y):
    return div(expneg(y/4),sub(iv(1),expneg(y)))
@lru_cache(maxsize=30000)
def gamma_derivatives(y):
    e=expneg(y);v=sub(iv(1),e);g=gamma_g(y)
    ratio=div(e,v)
    d1=mul(g,add(iv(F(1,4)),ratio))
    d2=mul(g,add(add(iv(F(1,16)),scale(ratio,F(1,2))),div(mul(e,add(iv(1),e)),mul(v,v))))
    return d1,d2
def gamma_f(y,t):
    return sub(iv(1),expneg(y*y/(16*t)))
def gamma_integral(t,N):
    start=F(1,2**16);Y=F(64);b=start;lo=0;hi=0
    # small-y integral bound: g*f <= (1+y)y/(16t)
    hi+=iv(0,(start**2/2+start**3/3)/(16*t))[1]
    while b<Y:
        h=b/N
        x=b;g0=gamma_g(x);f0=gamma_f(x,t)
        for j in range(1,N+1):
            z=b+j*h;g1=gamma_g(z);f1=gamma_f(z,t)
            # Monotone endpoint enclosure and independent trapezoidal error bound.
            ml=scale(mul(g1,f0),h)[0];mh=scale(mul(g0,f1),h)[1]
            G1,G2=gamma_derivatives(x)
            exp0=expneg(x*x/(16*t))
            fp=scale(exp0,z/(8*t))
            fpp=scale(exp0,F(1,8)/t+z*z/(64*t*t))
            upper=add(add(mul(G2,f1),scale(mul(G1,fp),2)),mul(g0,fpp))
            err=scale(upper,h**3/12)[1]
            trap=scale(add(mul(g0,f0),mul(g1,f1)),h/2)
            lo+=max(ml,trap[0]-err);hi+=min(mh,trap[1]+err)
            x=z;g0=g1;f0=f1
        b*=2
    tail=scale(gamma_g(Y),4)
    return lo,hi+tail[1]
def prime_gaussian(t,M):
    if not 0<t<=F(1,256):raise ArithmeticError("tail condition")
    z=iv(0);count=0
    for p in I.primes(M):
        n=p
        lp=iv(*I.logq(F(p)))
        while n<=M:
            logn=iv(*I.logq(F(n)))
            exponent=scale(mul(logn,logn),1/(4*t))
            weight=div(lp,sqrt(iv(n)))
            z=add(z,mul(weight,expneg_interval(exponent)));count+=1
            n*=p
    # log n>=1/2 for n>=2; t<=1/256 so exp(-log(n)^2/(4t))<=n^-32.
    # Lambda(n)<=n, giving tail <= sum n^-31 <= M^-30/30.
    tail=F(1,30*M**30)
    return add(z,iv(0,tail)),count
def H(t,N,M,psi,logpi,pi):
    J=gamma_integral(t,N)
    P,count=prime_gaussian(t,M)
    brace=sub(add(sub(psi,logpi),J),scale(P,2))
    normal=scale(sqrt(scale(pi,t)),4)
    E=div(iv(1),expneg(t/4))
    return add(E,div(brace,normal)),J,P,count
def det2(H):
    return sub(mul(H[0][0],H[1][1]),mul(H[0][1],H[1][0]))
def ldl(H):
    A=[r[:] for r in H];pv=[]
    for i in range(len(A)):
        p=A[i][i];pv.append(p)
        if p[0]<=0:break
        for j in range(i+1,len(A)):
            for k in range(j,len(A)):
                A[j][k]=sub(A[j][k],div(mul(A[j][i],A[i][k]),p));A[k][j]=A[j][k]
    return pv
def actual():
    ps1=scale(iv(*I.gamma_terms(F(1,2),128,1)[1]),2)
    ps2=scale(iv(*I.gamma_terms(F(1,2),256,1)[1]),2)
    psi=(max(ps1[0],ps2[0]),min(ps1[1],ps2[1]))
    ck(psi[0]<=psi[1],"actual_digamma_overlap")
    logpi=iv(*I.LOGPI);pi=iv(*I.PI)
    records=[];h={}
    for j in range(2,7):
        t=F(j,4096)
        a,J1,P1,n1=H(t,48,32,psi,logpi,pi)
        b,J2,P2,n2=H(t,96,64,psi,logpi,pi)
        z=(max(a[0],b[0]),min(a[1],b[1]))
        ck(0<z[0]<=z[1],"actual_heat_trace_positive_overlap")
        h[j]=z
        records.append({"t":str(t),"H_interval":serial(z),"quadrature_intervals":[serial(J1),serial(J2)],
                        "prime_intervals":[serial(P1),serial(P2)],"prime_power_counts":[n1,n2]})
    banks=[]
    for L,D in [(1,2),(2,2),(1,3)]:
        M=[[h[2*L+i+j] for j in range(D)] for i in range(D)]
        piv=ldl(M)
        good=next((i for i,p in enumerate(piv) if p[0]<=0),len(piv))
        ck(good==D,"actual_heat_bank_strict_positive")
        banks.append({"dyadic_step":"1/4096","L":L,"requested_D":D,"certified_positive_leading_degree":good,
                      "computed_pivots":list(map(serial,piv))})
    # Fresh finite arithmetic bound on actual summable folded source for rate.
    s=43;a=(F(s)-F(1,2))**2
    q1,*_=I.moments(s,128,96,1);q2,*_=I.moments(s,256,128,1)
    A=(max(q1[1][0],q2[1][0]),min(q1[1][1],q2[1][1]))
    ct=1-F(1,2*(3*10**12)**2)
    ck(0<A[0]<=A[1],"actual_anchor_A_positive")
    S=(1+F(1,2)/a)*A[1]/ct
    return {"t_values":records,"heat_banks":banks,"quadrature_panels_per_dyadic_band":[48,96],
            "cutoffs_prime_powers":[32,64],"psi_one_quarter_interval":serial(psi),
            "actual_anchor_s":s,"A_interval":list(map(str,A)),"S_upper":str(S)}
def cs(z,w):return (z[0]+w[0],z[1]+w[1])
def cp(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def cpower(z,n):
    r=F(1),F(0)
    while n:
        if n%2:r=cp(r,z)
        z=cp(z,z);n//=2
    return r
def inv(z):
    d=z[0]**2+z[1]**2;return z[0]/d,-z[1]/d
def cos_small(x):
    x=F(x)
    if abs(x)>1:raise ArithmeticError("cos interval range")
    q=iv(x*x);v=iv(1);sm=v
    for j in range(1,13):
        v=scale(mul(v,q),F(1,(2*j)*(2*j-1)))
        sm=add(sm,v if j%2==0 else neg(v))
    nxt=scale(mul(v,q),F(1,26*25))
    return sub(sm,nxt)[0],sm[1]
def C_rate(t0,t1):
    lam=t0/3
    def B(p):return sum(F(comb(p,j)*factorial(j))/lam**j for j in range(p+1))
    return 2*B(2)+t1*B(3)+F(144)/t0**2
def controls():
    # enlarged-angle finite rational bank: not actual zero data.
    marks=[((F(2),F(0)),1),((F(5),F(1,3)),1),((F(5),F(-1,3)),1)]
    t=F(1,2);S=sum(F(v,1+c[0]) for c,v in marks)
    Hsyn=add(expneg(2*t),scale(mul(expneg(5*t),cos_small(t/3)),2))
    rates=[];prev=None
    for a in (16,32,64,128):
        n=int(a*t);sm=(F(0),F(0))
        for z,nu in marks:
            u=inv((1+z[0]/a,z[1]/a))
            p=cpower(u,n);sm=cs(sm,(nu*p[0],nu*p[1]))
        ck(sm[1]==0,"synthetic_trace_real")
        err=sub(iv(sm[0]),Hsyn)
        upper=max(abs(err[0]),abs(err[1]))
        ck(F(upper,Q)<=C_rate(t,t)*S/a,"synthetic_uniform_rate")
        if prev is not None:ck(upper<prev,"synthetic_convergence_control")
        prev=upper
        rates.append({"anchor":a,"index":n,"abs_error_upper":str(F(upper,Q))})
    # dyadic phase alias: coarse exp(-eta*mu)=-r² (real), fine +/-i r.
    r=F(1,4);fine=[(F(0),r),(F(0),-r)]
    coarse=[cp(z,z) for z in fine]
    ck(coarse==[(-r*r,F(0))]*2,"coarse_real_alias")
    ck(sum(cpower(z,2)[0] for z in coarse)>0 and sum(cpower(z,2)[0] for z in fine)<0,"fine_exposes_nonreal_pair")
    # Exact binomial lower bound and eventual geometric dominance on a synthetic r.
    for n in range(1,80):
        bn=F(comb(2*n-2,n-1),4**(n-1))
        ck(bn>=F(1,2*n-1),"arcsine_elementary_lower")
    ck((2*79-1)*F(3,4)**78<F(1,10**6),"fixed_anchor_geometric_control")
    return {"synthetic_only":True,"heat_interval":serial(Hsyn),"convergence":rates,
            "alias_coarse_and_fine":True}
def main():
    data=actual();negcontrols=controls()
    print(json.dumps({"title":"SHBU actual Gaussian heat trace; double scaling and uniformity obstruction",
         "actual":data,"controls":negcontrols,"checks":sum(COUNT.values())+sum(I.COUNTS.values()),
         "check_categories":COUNT,"fresh_parent_interval_categories":I.COUNTS,
         "unknown_zero_count":"NOT EVALUATED","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
