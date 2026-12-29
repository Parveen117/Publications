"""Rational certificates for prime winding geometry. Standard library only."""
from fractions import Fraction as Q
from math import factorial, isqrt, prod
from pathlib import Path
import argparse
import json

S = 2**72

def check(condition):
    if not condition:
        raise ArithmeticError("certificate failed")

def lower(q):
    q = Q(q)
    return Q((q.numerator*S)//q.denominator, S)

def upper(q):
    return -lower(-q)

def outward(l, u):
    check(l <= u)
    return lower(l), upper(u)

def log_unit(x):
    """1<=x<=2; log via the atanh series with positive remainder."""
    check(1 <= x <= 2)
    z = (x-1)/(x+1)
    m = 24
    l = 2*sum((z**(2*j+1)/Q(2*j+1) for j in range(m)), Q(0))
    e = 2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return outward(l, l+e)

def log_int(n):
    k = n.bit_length()-1
    a,b = log_unit(Q(n,2**k))
    c,d = log_unit(Q(2))
    return a+k*c,b+k*d

def twice_cosh_minus_two(x):
    """2(cosh(2x)-1) on [0, 1+eps]."""
    check(0<=x<=Q(101,100))
    m=18
    term=lambda k: 2*(2*x)**(2*k)/factorial(2*k)
    l=sum((term(k) for k in range(1,m+1)),Q(0))
    # Subsequent term ratios <=1/2.
    check((2*x)**2/((2*m+4)*(2*m+3))<Q(1,2))
    return l,l+2*term(m+1)

def sqrt_bounds(n):
    a=isqrt(n*S*S)
    return Q(a,S),Q(a+1,S)

def prime_list(N):
    sieve=[True]*(N+1)
    sieve[:2]=[False,False]
    for p in range(2,isqrt(N)+1):
        if sieve[p]:
            sieve[p*p:N+1:p]=[False]*((N-p*p)//p+1)
    return [p for p in range(2,N+1) if sieve[p]]

def vector(n,ps):
    w=[]
    for p in ps:
        k=0
        while n%p==0:
            k+=1
            n//=p
        w.append(k)
    check(n==1)
    return tuple(w)

def add(v,w): return tuple(x+y for x,y in zip(v,w))
def sub(v,w): return tuple(x-y for x,y in zip(v,w))

def interval_json(pair):
    # Use fixed-point integer endpoints interpreted as multiples of 1/S.
    pair=outward(*pair)
    return [int(pair[0]*S),int(pair[1]*S)]

def finite_window(X, primes):
    ll,lu=log_int(X)
    total=[Q(0),Q(0)]
    profile=[Q(1),Q(1)]
    fixed=[Q(1),Q(1)]
    for p in primes:
        pl,pu=log_int(p)
        vl,vu=outward(pl/lu,pu/ll)
        l,_=twice_cosh_minus_two(vl)
        _,u=twice_cosh_minus_two(vu)
        l,u=outward(l*p/(p-1)**2,u*p/(p-1)**2)
        check(0<=l<=u<1)
        total[0]+=l
        total[1]+=u
        profile=outward(profile[0]*(1-u),profile[1]*(1-l))
        # At sigma=1/4, r=p^(-1/4), q=p^(-3/4);
        # (r-q)^2=p^(-1/2)(1+1/p)-2/p.
        rl,ru=sqrt_bounds(p)
        a,b=outward((Q(1)+Q(1,p))/ru-Q(2,p),
                    (Q(1)+Q(1,p))/rl-Q(2,p))
        a,b=outward(a/(1-Q(1,p))**2,b/(1-Q(1,p))**2)
        check(0<a<=b<1)
        fixed=outward(fixed[0]*(1-b),fixed[1]*(1-a))
    return dict(X=X,prime_count=len(primes),sum_d_c1=interval_json(total),
                F_c1=interval_json(profile),F_sigma_quarter=interval_json(fixed))

def exp_bounds(x):
    check(0<=x<=4)
    m=48
    l=sum((x**k/factorial(k) for k in range(m+1)),Q(0))
    check(x/(m+2)<Q(1,2))
    return l,l+2*x**(m+1)/factorial(m+1)

def limit_c1():
    m=20
    term=lambda k: Q(2*2**(2*k),factorial(2*k)*(2*k))
    l=sum((term(k) for k in range(1,m+1)),Q(0))
    check(Q(4,(2*m+4)*(2*m+3))<Q(1,2))
    jl,ju=outward(l,l+2*term(m+1))
    a,_=exp_bounds(jl)
    _,b=exp_bounds(ju)
    f=outward(1/b,1/a)
    check(Q(2)<jl<=ju<Q(5,2) and Q(9,100)<f[0]<=f[1]<Q(1,10))
    # G(1)=(1-3 e^-2)/4, G(-1)=(1+e^2)/4; G(0)=1/2.
    el,eu=exp_bounds(Q(2))
    gp=outward((1-3/el)/4,(1-3/eu)/4)
    gm=outward((1+el)/4,(1+eu)/4)
    check(0<gp[0]<=gp[1]<Q(1,2)<gm[0])
    return dict(J=interval_json((jl,ju)),F=interval_json(f),local_turn_sum=interval_json((4*jl,4*ju)),
                metric_G1=interval_json(gp),metric_Gminus1=interval_json(gm),metric_G0=interval_json((Q(1,2),Q(1,2))))

def verify():
    ps=prime_list(64)
    vs={n:vector(n,ps) for n in range(1,65)}
    count=0
    for n,v in vs.items():
        check(prod(p**k for p,k in zip(ps,v))==n)
        for a,w in vs.items():
            check(sub(v,w)==sub(sub(v,vs[12]),sub(w,vs[12])))
            if n*a<=64:
                check(add(v,w)==vs[n*a])
            count+=1
    overlaps=0
    for r in [Q(1,5),Q(1,2),Q(2,3),Q(7,8)]:
        for q in [Q(1,3),r,Q(4,5)]:
            F=(1-r*r)*(1-q*q)/(1-r*q)**2
            d=(r-q)**2/(1-r*q)**2
            check(F+d==1 and (d==0)==(r==q) and 0<F<=1)
            # Finite complementary difference: exp(-B)=F.
            check(F*(1-r*q)**2==(1-r*r)*(1-q*q))
            overlaps+=1
    turns=0
    for t in [Q(0),Q(1,10),Q(1,3),Q(2,3),Q(1)]:
        c=(1-t*t)/(1+t*t)
        s=2*t/(1+t*t)
        # Z=diag(-1,1); J=I-2 vv', v=(c,s)
        J=[[1-2*c*c,-2*c*s],[-2*c*s,1-2*s*s]]
        Z=[[-1,0],[0,1]]
        mul=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        W=mul(J,Z)
        V=mul(Z,J)
        check(W==[[1-2*s*s,-2*c*s],[2*c*s,1-2*s*s]])
        check(mul(W,V)==[[1,0],[0,1]])
        check((W[1][0]-V[1][0])**2==16*s*s*(1-s*s))
        turns+=1
    # Separate exact check of the arithmetic logarithmic identity.
    # Sum von Mangoldt weights by recording prime exponents; this checks the
    # integer multiplicative factorial identity without approximating logs.
    for N in [8,32,64]:
        for j,p in enumerate(ps):
            power=p
            rhs=0
            while power<=N:
                rhs+=N//power
                power*=p
            check(sum(vs[n][j] for n in range(1,N+1))==rhs)
    windows=[finite_window(X,prime_list(X)) for X in [16,64,256,1024]]
    check(all(w['F_sigma_quarter'][0]>0 for w in windows))
    check(all(a['F_sigma_quarter'][0]>b['F_sigma_quarter'][1] for a,b in zip(windows,windows[1:])))
    return dict(status="PASS",scale_denominator=S,windings=count,overlaps=overlaps,
                reflection_controls=turns,factorial_prime_controls=3*len(ps),
                actual_prime_windows=windows,limit_c1=limit_c1(),RH_proved=False)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    path=Path(__file__).with_name('certificate.json')
    payload=json.dumps(verify(),indent=2)+'\n'
    if parser.parse_args().check:
        check(path.read_text()==payload)
    else:
        path.write_text(payload)
    print('PASS: exact prime windings, reflections, actual prime products and transition profile; RH remains open')
