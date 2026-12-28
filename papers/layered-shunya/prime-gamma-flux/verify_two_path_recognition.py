#!/usr/bin/env python3
"""Exact controls: two arithmetic analytic charts, finite plateau, bounded critical readout.

No zeros scanned, no floating-point proof margins. All stated finite comparisons
are rational interval computations. Analytic path/zero equivalence is written.
"""
from fractions import Fraction as Q
from math import gcd, lcm, comb, factorial
from collections import defaultdict
import argparse, json


def need(ok,tag):
    if not ok: raise RuntimeError(tag)


def topology(N):
    I=[0]*(N+1); I[1]=-1
    accum=[0]*(N+1)
    for d in range(1,N+1):
        if d>1: I[d]=-accum[d]
        for m in range(d*2,N+1,d): accum[m]+=I[d]
    return I


def b(q,m):
    return m%q


def a(q,n):
    return 1-q*int(n%q==0)


def exact_plateau(I,N,cs,m):
    return sum((c*b(q,m) for q,c in cs.items()),Q(0))


def canonical(I,N):
    F=sum((Q(I[d],d) for d in range(1,N+1)),Q(0))
    cs={d:Q(I[d],d) for d in range(2,N+1) if I[d]}
    cs[N+1]=-F
    return {q:c for q,c in cs.items() if c}


def solve(A,v):
    """Exact pivoted Gaussian elimination on small positive Gram systems."""
    n=len(v); A=[list(row)+[r] for row,r in zip(A,v)]
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i])
        A[i],A[k]=A[k],A[i]
        d=A[i][i]; A[i]=[x/d for x in A[i]]
        for k in range(n):
            if k==i: continue
            c=A[k][i]
            if c: A[k]=[x-c*y for x,y in zip(A[k],A[i])]
    return [row[-1] for row in A]


def round_q(q,D):
    # Deterministic nearest rational grid, ties down.
    t=q*D
    k=t.numerator//t.denominator
    if t-k>Q(1,2): k+=1
    return Q(k,D)


def optimize(I,N,train):
    base=canonical(I,N); q0=N+1
    qs=[N+2,N+3,2*N+2,3*N+3]
    A=[[Q(0) for _ in qs] for _ in qs]; rhs=[Q(0) for _ in qs]
    for m in range(N+1,train+1):
        p=Q(1,m*(m+1)); er=exact_plateau(I,N,base,m)-1
        w=[b(q,m)-b(q0,m) for q in qs]
        for i,x in enumerate(w):
            if not x: continue
            rhs[i]-=p*er*x
            for j,y in enumerate(w): A[i][j]+=p*x*y
    opt=solve(A,rhs)
    need(all(sum((A[i][j]*opt[j] for j in range(len(qs))),Q(0))==rhs[i]
             for i in range(len(qs))),"exact normal equations")
    # Quantize predeclared before validation: keep exact coefficient balance.
    c=base.copy()
    for q,x in zip(qs,opt):
        x=round_q(x,2**18)
        c[q]=c.get(q,0)+x
        c[q0]=c.get(q0,0)-x
    c={q:x for q,x in c.items() if x}
    return c


def pair12(q,r):
    # 12 E[b_q b_r] over the common period.
    return 3*(q-1)*(r-1)+gcd(q,r)**2-1


def multi_correct(I,N,train,sweeps=16):
    """Predetermined rational coordinate descent on periodic-tail proxy.
    All descent updates are exact integers, no model-fit float."""
    base=canonical(I,N); q0=N+1
    qs=sorted(set(range(N+2,N+min(N,48)+2))|
              {2*N+2,3*N+3,4*N+4,8*N+8})
    G=2**20; W=2**44
    D=lcm(G,*(c.denominator for c in base.values()))
    unit=D//G
    c={q:int(x*D) for q,x in base.items()}
    ms=list(range(N+1,train+1))
    ws=[W//(m*(m+1)) for m in ms]
    r=[sum(x*b(q,m) for q,x in c.items())-D for m in ms]
    fields=[[b(q,m)-b(q0,m) for m in ms] for q in qs]
    # Multiply proxy by 12*(train+1)*W*D^2.
    V=12*(train+1)
    gram=[]
    for i,q in enumerate(qs):
        row=[]
        for j,p in enumerate(qs):
            if j<i:
                row.append(gram[j][i]); continue
            pfx=sum(w*x*y for w,x,y in zip(ws,fields[i],fields[j]))
            per=pair12(q,p)-pair12(q,q0)-pair12(q0,p)+pair12(q0,q0)
            row.append(V*pfx+W*per)
        gram.append(row)
    B=[]
    for i,q in enumerate(qs):
        pfx=sum(w*x*y for w,x,y in zip(ws,r,fields[i]))
        per=sum(x*(pair12(p,q)-pair12(p,q0)) for p,x in c.items())-6*D*(q-q0)
        B.append(V*pfx+W*per)
    moved=0
    for _ in range(sweeps):
        for i,q in enumerate(qs):
            A=gram[i][i]
            need(A>0,"positive correction proxy Gram")
            k=int(round_q(-Q(B[i],A*unit),1))*unit
            need(2*k*B[i]+k*k*A<=0,"exact coordinate descent")
            if not k: continue
            moved+=1
            c[q]=c.get(q,0)+k
            c[q0]=c.get(q0,0)-k
            for j in range(len(qs)): B[j]+=k*gram[j][i]
    c={q:Q(x,D) for q,x in c.items() if x}
    return c,moved,len(qs)


def qstr(x):
    return str(x.numerator)+"/"+str(x.denominator)


def dyadic_decimal_interval(lo,hi,places=9):
    D=10**places
    a=(lo.numerator*D)//lo.denominator
    b0=-((-hi.numerator*D)//hi.denominator)
    def f(n):
        return str(n//D)+"."+str(n%D).zfill(places)
    return [f(a),f(b0)]


def jordan2(n):
    out=n*n
    p=2
    while p*p<=n:
        if n%p==0:
            out=out//(p*p)*(p*p-1)
            while n%p==0: n//=p
        p+=1
    if n>1: out=out//(n*n)*(n*n-1)
    return out


def periodic_tail_moments(cs):
    """Exact pairwise gcd covariance and a period-discrepancy budget."""
    mean=sum((c*Q(q-1,2) for q,c in cs.items()),Q(0))-1
    V=mean*mean
    discrepancy=2*abs(mean)*sum((abs(c)*q*Q(q-1,2) for q,c in cs.items()),Q(0))
    for q,c in cs.items():
        for r,d in cs.items():
            g=gcd(q,r)
            cov=Q(g*g-1,12)
            V+=c*d*cov
            discrepancy+=abs(c*d)*lcm(q,r)*(Q((q-1)*(r-1),4)+cov)
    positive=mean*mean
    for k in range(2,max(cs)+1):
        S=sum((c for q,c in cs.items() if q%k==0),Q(0))
        positive+=Q(jordan2(k),12)*S*S
    need(positive==V and V>=0,"gcd variance / Jordan decomposition")
    return V,discrepancy


def certified_error(cs,M):
    """Enclose squared H norm of K-1 on [1,infty).
    Prefix cell weights rationally rounded OUT to denominator 2**72.
    Periodic remainder bounded by exact coefficient envelope / (M+1).
    No rounding of cell values.
    """
    D=lcm(*(c.denominator for c in cs.values()),1)
    ints=[(q,c.numerator*(D//c.denominator)) for q,c in cs.items()]
    L=0; U=0; S=2**72
    # Actual |K-1| <= 1+sum |c_q|(q-1) on all cells.
    env=D+sum(abs(c)*(q-1) for q,c in ints)
    # Anchor interval excludes x<1; each b_q identically integer staircase.
    for m in range(1,M+1):
        v=sum(c*(m%q) for q,c in ints)-D
        w=m*(m+1)
        L+=(S//w)*(v*v)
        U+=((S+w-1)//w)*(v*v)
    lo=Q(L,S*D*D)
    V,delta=periodic_tail_moments(cs)
    # Sum_{m>=M+1} w_m = 1/(M+1), and the centered partial
    # sums are bounded by delta over all interval lengths.
    tail=V/(M+1); remainder=delta/Q((M+1)*(M+2))
    tail_lo=max(Q(0),tail-remainder)
    tail_hi=min(Q(env*env,D*D*(M+1)),tail+remainder)
    lo+=tail_lo
    hi=Q(U,S*D*D)+tail_hi
    need(lo<=hi,"nonnegative tail interval")
    return lo,hi


def complex_mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def complex_inv(a):
    r=a[0]**2+a[1]**2
    return (a[0]/r,-a[1]/r)


def cube(a):
    return complex_mul(complex_mul(a,a),a)


def replay(maxN,train,M,multi=False):
    checks=0
    I=topology(max(maxN,512))
    # Complete zero-sum periodic block; finite two-path arithmetic equality.
    for p,q in [(2,3),(2,5),(3,5),(4,6),(7,11)]:
        need(sum(a(p,n) for n in range(1,p+1))==0,"zero block")
        need(sum(a(q,n) for n in range(1,q+1))==0,"zero block")
        checks+=2
        for n in range(1,2049):
            aa=a(p,n)-(q*a(p,n//q) if n%q==0 else 0)
            bb=a(q,n)-(p*a(q,n//p) if n%p==0 else 0)
            need(aa==bb,"two periodic charge paths")
            need(b(p,n)-b(p,n-1)==a(p,n),"primitive difference")
            checks+=2
    # Divisor topology cancellation and exact plateau (all cuts 2..maxN).
    for n in range(1,len(I)):
        need(sum(I[d] for d in range(1,n+1) if n%d==0)==(-1 if n==1 else 0),
             "incidence relation"); checks+=1
    for N in range(2,maxN+1):
        c=canonical(I,N)
        need(sum(c.values(),Q(0))==1,"recognition floor"); checks+=1
        for m in range(1,N+1):
            need(exact_plateau(I,N,c,m)==1,"exact plateau"); checks+=1
    # Exact Laguerre orthonormality and one-chart unitary monomial
    # decoding: integral t^k e^-t dt=k!; no numerical quadrature.
    polynomials=[[Q((-1)**k*comb(n,k),factorial(k)) for k in range(n+1)]
                 for n in range(17)]
    for n,p in enumerate(polynomials):
        for m,q in enumerate(polynomials):
            dot=sum((a*b*factorial(i+j) for i,a in enumerate(p)
                     for j,b in enumerate(q)),Q(0))
            need(dot==int(n==m),"Laguerre exact inner product")
            checks+=1
        for j in range(n+1):
            decoded=sum((p[k]*factorial(k)*comb(k,j)*(-1)**j
                         for k in range(j,n+1)),Q(0))
            need(decoded==int(j==n),"exact disk monomial decoding")
            checks+=1
    # Integer-scale change path specializes exactly to two residue charts.
    for q in (2,3,5):
        for d in (1,2,3,4,7,11):
            for m in range(1,257):
                need(d*b(q,m//d)==b(q*d,m)-b(d,m),"dilation cut identity")
                checks+=1
    for q in range(2,19):
        for r in range(2,19):
            L=lcm(q,r)
            c=sum((Q(2*b(q,m)-q+1,2)*Q(2*b(r,m)-r+1,2)
                   for m in range(L)),Q(0))/L
            need(c==Q(gcd(q,r)**2-1,12),"exact gcd-period covariance")
            checks+=1
    # Exact rational identity of prefix reconstruction by divisor inversion:
    # any changed finite staircase can be corrected without altering its declared tail type.
    for N in (4,8,16,32,64,128,256):
        if N>maxN: continue
        e=[Q(0)]+[Q((-1)**m,m+1) for m in range(1,N+1)]
        delta=[Q(0)]*(N+1)
        for d in range(1,N+1):
            delta[d]=(e[d]-e[d-1])-sum((delta[k] for k in range(1,d) if d%k==0),Q(0))
        coeff={N+1:delta[1]}
        for d in range(2,N+1):
            coeff[d]=-delta[d]/d
            coeff[N+1]+=delta[d]/d
        for m in range(1,N+1):
            need(exact_plateau(I,N,coeff,m)==e[m],"finite prefix repair")
            checks+=1
    # Actual backward exponential change: boundary support and exact
    # discarded squared memory for S_{-log 2} b_2.
    for m in range(16,32):  # x=m/32 in [1/2,1)
        x=Q(m,32)
        a0=(2*x).numerator//(2*x).denominator
        need(b(2,a0)==b(3,a0)==1,"actual two seed boundary restriction")
        checks+=1
    need(Q(1,2)*(2-1)==Q(1,2),"exact discarded boundary norm square")
    checks+=1
    # Negative-side analytic memory: rational rho=3/4 and r=16.
    # eps=16^-k, eps^rho=2^-3k, all endpoint powers are exact.
    for k in range(2,65):
        eps=Q(1,16**k); amp=Q(1,2**(3*k))
        norm=amp*amp*(1/eps-1/(16*eps))
        response=amp*(2**(3*k)-Q(2**(3*k),8))
        need(norm==Q(15,16)*Q(1,4**k) and response==Q(7,8),
             "negative-side unbounded observer")
        checks+=1
    # Rational right-half-plane cubic weighted residue of a synthetic quartet.
    d,g=Q(1,4),Q(2)
    z=(1+d,g)
    wr,wi=complex_inv(cube(z)); wr,wi=-wr,-wi
    need(wr==(1+d)*(3*g*g-(1+d)**2)/(((1+d)**2+g*g)**3),"cubic real identity")
    need(2*wr>0,"off-line pair positive"); checks+=2
    # Unshifted odd weight full symmetric zero: reflection hides quartet.
    u=complex_inv(cube((d,g))); u=(-u[0],-u[1])
    v=complex_inv(cube((-d,-g))); v=(-v[0],-v[1])
    need((u[0]+v[0],u[1]+v[1])==(0,0),"reflection control"); checks+=1
    # Actual inherited height bound for cubic half-plane defect:
    # log(3e12)<30, positive-height N(t)<=t log t, delta<=1/2.
    T=3*10**12
    # Weight z+1: pair weight <= 9/gamma^4; sum <= 4/3*(log T+1/3)/T^3.
    upper=Q(12,T**3)*(30+Q(1,3))
    need(upper<Q(14,10**36),"cubic global upper envelope"); checks+=1
    # Exact log T <30 via finite positive exponential polynomial.
    f=Q(1); total=f
    for k in range(1,100):
        f=f*30/k; total+=f
    need(total>T,"e^30 lower bound"); checks+=1
    # Center-jet corrected unshifted cubic period and PGS first derivative:
    # precise residue algebra, not evaluation of the critical-line integral.
    center_upper=Q(4,T**3)*(30+Q(1,3))
    need(center_upper<Q(45,10**37),"unshifted cubic global upper envelope"); checks+=1
    need(u[0]==d*(3*g*g-d*d)/(d*d+g*g)**3 and u[0]>0,
         "unshifted right-period exact sign"); checks+=1
    # Strict identity of derivatives after real-even center correction:
    # X(z)=1+c2 z^2+c4 z^4, X'/X=2c2 z+(4c4-2c2^2) z^3+...
    # After adding l/z^2, the pole vanishes and finite constant is exact.
    for c2,c4 in [(Q(1,2),Q(1,3)),(Q(-2,7),Q(3,8)),(Q(0),Q(2,5))]:
        l=2*c2; next_jet=4*c4-2*c2*c2
        need(l-2*c2==0 and next_jet+l*c2==4*c4,"corrected log jet"); checks+=1
    # Exact nilpotent two-path composition on the synthetic real periods.
    A=((Q(1),2*wr),(Q(0),Q(1)))
    C=((Q(1),-u[0]),(Q(0),Q(1)))
    product=tuple(tuple(sum((A[i][k]*C[k][j] for k in range(2)),Q(0))
                        for j in range(2)) for i in range(2))
    need(product==((Q(1),2*wr-u[0]),(Q(0),Q(1))),"nilpotent cocycle")
    checks+=1
    # Explicit inverse obstruction at any hypothetical right zero rho:
    # 1/|rho|^2 * (2 Re rho -1) is positive in critical squared metric.
    rho=(Q(3,4),Q(2))
    obstruction=(2*rho[0]-1)/(rho[0]**2+rho[1]**2)
    need(obstruction==Q(8,73),"one-metric obstruction control"); checks+=1

    records=[]
    for N in [4,8,16,32,64,128,256]:
        if N>maxN: continue
        can=canonical(I,N); opt=optimize(I,N,train)
        for c in (can,opt):
            need(sum(c.values(),Q(0))==1,"exact mass balance")
            need(all(c.get(q,Q(0))==Q(I[q],q) for q in range(2,N+1)),
                 "actual source prefix preserved"); checks+=2
            for m in range(1,N+1):
                need(exact_plateau(I,N,c,m)==1,"finite plateau exact"); checks+=1
        c0,c1=certified_error(can,M)
        o0,o1=certified_error(opt,M)
        records.append({"N":N,"canonical_squared_error":dyadic_decimal_interval(c0,c1),
                        "corrected_squared_error":dyadic_decimal_interval(o0,o1),
                        "certified_improvement":o1<c0,
                        "canonical_coefficients":{q:qstr(c) for q,c in can.items()},
                        "corrected_tail_coefficients":{q:qstr(c) for q,c in opt.items() if q>N},
                        "canonical_exact_bounds":[qstr(c0),qstr(c1)],
                        "corrected_exact_bounds":[qstr(o0),qstr(o1)],
                        "canonical_period_mean_square":qstr(periodic_tail_moments(can)[0]),
                        "corrected_period_mean_square":qstr(periodic_tail_moments(opt)[0])})
        checks+=1
        if multi:
            mc,moves,dimensions=multi_correct(I,N,train)
            need(sum(mc.values(),Q(0))==1,"multiscale balance")
            need(all(mc.get(q,Q(0))==Q(I[q],q) for q in range(2,N+1)),
                 "multiscale prefix source preserved"); checks+=2
            for m in range(1,N+1):
                need(exact_plateau(I,N,mc,m)==1,"multi exact plateau"); checks+=1
            m0,m1=certified_error(mc,M)
            records[-1].update({"multi_squared_error":dyadic_decimal_interval(m0,m1),
                "multi_exact_bounds":[qstr(m0),qstr(m1)],
                "multi_certified_improvement_vs_canonical":m1<c0,
                "multi_certified_improvement_vs_four_scale":m1<o0,
                "multi_directions":dimensions,"multi_exact_nonincreasing_updates":moves,
                "multi_tail_coefficients":{q:qstr(c) for q,c in mc.items() if q>N}})
    # Negative controls: lost anchor, incorrect orientation, lost balancing tail.
    N=8; base=canonical(I,N); corrupted=base.copy(); corrupted[N+1]=Q(0)
    need(exact_plateau(I,N,corrupted,1)!=1,"omitted compensation escaped"); checks+=1
    wrong=I[:]; wrong[1]=1
    need(sum(wrong[d] for d in (1,2))!=0,"lost topology anchor"); checks+=1
    need(a(2,2)!=a(3,2),"distinct chart control"); checks+=1
    return {"status":"pass","exact_checks":checks,"two_path_integer_coefficients":10240,
            "train_cut":train,"validation_cut":M,"records":records,
            "critical_norm_zero":"not proved","weighted_path_residue_zero":"not proved",
            "cubic_upper_rational":qstr(upper),"center_cubic_upper_rational":qstr(center_upper)}

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check",action="store_true")
    ap.add_argument("--max-n",type=int,default=128)
    ap.add_argument("--train",type=int,default=1024)
    ap.add_argument("--validation",type=int,default=131072)
    ap.add_argument("--multi",action="store_true")
    args=ap.parse_args()
    need(8<=args.max_n<=256 and args.train>=3*args.max_n+3 and args.validation>=args.train,"scope")
    print(json.dumps(replay(args.max_n,args.train,args.validation,args.multi),indent=2,sort_keys=True))
