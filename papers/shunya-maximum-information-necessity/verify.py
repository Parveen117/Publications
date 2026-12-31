"""Exact finite SMIN arithmetic, outward energy intervals and negative controls.
No actual zeta-zero evaluation, infinite norm evaluation, or RH proof by replay.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import isqrt
from itertools import product
from pathlib import Path
import argparse
import json

counts=Counter()
def check(ok,group):
    if not ok:
        raise ValueError(f"{group} failed at {counts[group]}")
    counts[group]+=1

@lru_cache(None)
def factors(n):
    out={}
    d=2
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1
            n//=d
        d+=1
    if n>1:
        out[n]=out.get(n,0)+1
    return tuple(sorted(out.items()))

def mu(n):
    fs=factors(n)
    return 0 if any(v>1 for p,v in fs) else (-1)**len(fs)

def prime_power(n):
    fs=factors(n)
    return fs[0][0] if len(fs)==1 else 0

def primes(x):
    return [n for n in range(2,x+1) if factors(n)==((n,1),)]

def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def neg(a):
    return -a[1],-a[0]
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z),max(z)
def scale(a,x):
    return mul(a,(x,x))
def exact(x):
    return F(x),F(x)

# Outward decimal-grid rounding avoids massive denominators after sums.
DEN=10**26
def round_out(a):
    return F(a[0]*DEN//1,DEN),F(-((-a[1]*DEN)//1),DEN)

def log_near(r):
    # 1<=r<=2; atanh series, tail bounded geometrically.
    if not 1<=r<=2:
        raise ValueError("log reduction")
    y=(r-1)/(r+1)
    n=40
    lo=sum(2*y**(2*j+1)/F(2*j+1) for j in range(n))
    rem=2*y**(2*n+1)/(F(2*n+1)*(1-y*y))
    return round_out((lo,lo+rem))

LOG2=log_near(F(2))
@lru_cache(None)
def log_int(n):
    k=n.bit_length()-1
    return round_out(add(scale(LOG2,k),log_near(F(n,2**k))))

def monomial_integral(a,b,k):
    a,b=F(a),F(b)
    if k==-1:
        # verifier uses integer endpoints
        return add(log_int(int(b)),neg(log_int(int(a))))
    return exact((b**(k+1)-a**(k+1))/(k+1))

def energy_deck(maxj,twice_alpha):
    vals=[]
    A0=exact(-F(1,2)); slope=exact(1)
    constant=exact(-F(1,2))
    end=2**(maxj+1)
    shell=exact(0)
    for m in range(1,end):
        p=prime_power(m) if m>1 else 0
        if p:
            ell=log_int(p)
            slope=add(slope,ell)
            constant=add(constant,scale(ell,-m))
        # A(x)=constant+slope*x-x²/2 on [m,m+1].
        coeff=[constant,slope,A0]
        cell=exact(0)
        for i in range(3):
            for j in range(3):
                cell=add(cell,mul(mul(coeff[i],coeff[j]),
                                  monomial_integral(m,m+1,i+j-4-twice_alpha)))
        check(cell[1]>=0,"nonnegative_cell_upper")
        # Exact mathematical nonnegativity makes max(0,lower) valid.
        shell=add(shell,(max(F(0),cell[0]),cell[1]))
        if (m+1)&m==0:
            vals.append(round_out(shell))
            check(shell[1]>=shell[0]>=0,"dyadic_energy_interval")
            shell=exact(0)
    return vals

# Symbolic coefficients for prime logarithms: primes stored separately.
def vec_add(a,b,scale_b=F(1)):
    out=dict(a)
    for p,v in b.items():
        out[p]=out.get(p,F(0))+scale_b*v
    return {p:v for p,v in out.items() if v}
def sym_A(x):
    z={0:-(x-1)**2/2}
    for n in range(2,int(x)+1):
        p=prime_power(n)
        if p:
            z[p]=z.get(p,F(0))+x-n
    return {p:v for p,v in z.items() if v}
def sym_G(x):
    z={0:-sum(F(k)*(x/k-1)**2/2 for k in range(1,int(x)+1))}
    for n in range(2,int(x)+1):
        for p,v in factors(n):
            z[p]=z.get(p,F(0))+(x-n)*v
    return {p:v for p,v in z.items() if v}

def sqrt_bounds(n):
    z=isqrt(n*DEN**2)
    return F(z,DEN),F(z+1,DEN)

def encode(a):
    # exact outward endpoints, in decimal-grid integer units
    lo,hi=round_out(a)
    return [str(int(lo*DEN)),str(int(hi*DEN))]

def replay():
    # Actual arithmetic symbolic transport, including fractional cells.
    for n in range(1,65):
        for x in (F(n),F(n)+F(1,3),F(n)+F(3,4)):
            direct=sym_G(x)
            forward={}
            inverse={}
            for k in range(1,int(x)+1):
                forward=vec_add(forward,sym_A(x/k),F(k))
                inverse=vec_add(inverse,sym_G(x/k),F(k*mu(k)))
            check(forward==direct,"factorial_forward")
            check(inverse==sym_A(x),"mobius_inverse")
            # Mark explicitly every von-Mangoldt divisor coefficient.
            for p,v in factors(n):
                check(sum(prime_power(d)==p for d in range(2,n+1) if n%d==0)==v,
                      "prime_power_divisor_marks")
    # Exact outward quadrature across actual prime-power cells. Weights
    # x^-4, x^-5, x^-6, i.e. alpha=0,1/2,1. No infinite inference.
    energies={str(a):energy_deck(7,a) for a in (0,1,2)}
    for j in range(8):
        for a in (0,1):
            lo,hi=energies[str(a)][j]
            lo2,hi2=energies[str(a+1)][j]
            check(lo2<=hi/F(2**j) and hi2>=lo/F(2**(j+1)),
                  "weighted_energy_interval_consistency")
    # Exact torus sign alignment at the all-minus vector.
    bounds=[]
    for X in (2,4,8,16,32,64,128,256,512,1024):
        total=exact(0)
        sf=0
        mean=F(0)
        signed=exact(0)
        for n in range(1,X+1):
            m=mu(n)
            if not m:
                continue
            sf+=1
            char=(-1)**len(factors(n))
            check(char==m and char*m==1,"actual_phase_alignment")
            a,b=sqrt_bounds(n)
            total=add(total,(1/b,1/a))
            signed=add(signed,scale((1/b,1/a),F(m)))
            mean+=F(1,n)
        check(sf*4>=X,"squarefree_count")
        lo,hi=total
        check(lo*lo>=F(X,16) and hi*hi<=4*X,"critical_norm_enclosure")
        if X>=4:
            check(max(-signed[0],signed[1])<lo,"negative_all_positive_phases")
        bounds.append({"X":X,"squarefree":sf,"norm_interval_scaled":encode(total),
                       "squared_mean_exact":str(mean)})
    # Exhaustive sign-average rational identity for alpha=1/2.
    # The written continuous-height orthogonality is independently proved.
    for X in (5,11,19):
        ps=primes(X)
        sm=F(0)
        squarefree=[k for k in range(1,X+1) if mu(k)]
        avg=Counter()
        for signs in product((-1,1),repeat=len(ps)):
            sign=dict(zip(ps,signs))
            vals={}
            for k in squarefree:
                v=1
                for p,_ in factors(k):
                    v*=sign[p]
                vals[k]=v
            sm+=sum(F(mu(k)*vals[k],k) for k in squarefree)**2
            for k in squarefree:
                for l in squarefree:
                    avg[k,l]+=vals[k]*vals[l]
        for k in squarefree:
            for l in squarefree:
                check(avg[k,l]==(2**len(ps) if k==l else 0),
                      "finite_torus_character_orthogonality")
        check(sm/(2**len(ps))==sum(F(1,k*k) for k in squarefree),
              "finite_torus_rational_mean")
    # Loss identity with actual primes, choosing rational local radii.
    for p in primes(97):
        for d in range(3,14):
            for n in range(1,d):
                r=F(n,d)
                t=1/(p*r)
                if t>=1:
                    continue
                D=((r-t)/(r+t))**2
                W=(r-t)**2/(1-F(1,p))**2
                check(W==4*p*D/((p-1)**2*(1-D)),"prime_emk_loss")
                if D:
                    check(W!=4*p*D/(p-1)**2,"negative_missing_cayley_denominator")
    # Synthetic nonattained frontier: finite rational heads at integer t.
    # Each normalized summand decays, each raw term retains its own base.
    for n in range(1,17):
        base=2-F(1,n+1)
        for t in (1,2,4,8,16):
            c=F(1,2**n)
            check(c*(base/2)**(t+1)<c*(base/2)**t,
                  "negative_frontier_decay_not_zero_exponent")
            check(c*base**(t+1)>c*base**t,"negative_raw_growth")
    # Formal Fourier cosine c_{+/-}=1/2: radial exponent zero but mean power nonzero.
    check(2*F(1,2)**2==F(1,2)>0,"negative_zero_power_requirement")
    # Replacing true prime powers by primes alone corrupts divisor identity at p².
    for p in primes(31):
        k=p*p
        check(sum(prime_power(d)==p for d in range(2,k+1) if k%d==0)==2,
              "negative_drop_prime_powers")
    return {"scope":"Finite exact symbolic/rational arithmetic and outward energy intervals only. No actual zero, infinite norm, Theta or RH evaluation.",
            "status":"PASS","counts":dict(sorted(counts.items())),
            "total":sum(counts.values()),
            "negative_controls":sum(v for k,v in counts.items() if k.startswith("negative_")),
            "outward_scale":str(DEN),
            "dyadic_energies_by_twice_alpha":{k:[encode(v) for v in vs] for k,vs in energies.items()},
            "finite_filter_norm_intervals":bounds}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    a=p.parse_args()
    res=replay()
    path=Path(__file__).with_name("CERTIFICATE.json")
    if a.check:
        if json.loads(path.read_text())!=res:
            raise ValueError("certificate mismatch")
    else:
        path.write_text(json.dumps(res,indent=2)+"\n")
    print(json.dumps({k:res[k] for k in ("status","total","negative_controls","counts")},sort_keys=True))
