"""Finite exact SDIM identities; no actual zero evaluation or Q computation."""
from fractions import Fraction as F
from collections import Counter
from math import isqrt, comb
from pathlib import Path
import argparse
import json

counts = Counter()
def check(test, group):
    if not test:
        raise ValueError(f"failed {group}: {counts[group]}")
    counts[group] += 1

def mu(n):
    result = 1
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            result = -result
        p += 1
    return -result if n > 1 else result

def primes(limit):
    return [p for p in range(2,limit+1)
            if all(p%d for d in range(2,isqrt(p)+1))]

def loss(t):
    return (t-1)/(t+1)

def w(n,m):
    return int(1 <= m%n <= n//2)

def mobius_inverse(n,m):
    return sum(mu(d)*(int((m//d)%n==1)-int((m//d)%n==n//2+1))
               for d in range(1,m+1) if m%d==0)

def b(d,m):
    return m%d

def evaluate(X,m):
    return sum(F(mu(d),d)*(b(X+1,m)-b(d,m)) for d in range(1,X+1))

def poly_mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def poly_at(a,z):
    ans=(F(0),F(0))
    for c in reversed(a):
        x,y=ans
        ans=(x*z[0]-y*z[1]+c,x*z[1]+y*z[0])
    return ans

def replay():
    # x=b^(2k), sigma=(k+j)/(2k), both responses rational.
    for base in (F(3,2),F(2),F(5,2),F(3),F(5)):
        for k in range(1,10):
            x=base**(2*k)
            for j in range(-k,k+1):
                U,V=base**(k+j),base**(k-j)
                I=2*base**k/(U+V)
                d=(U-V)/(U+V)
                check(U*V==x,"invariant_product")
                check(I*I+d*d==1,"balance_identity")
                check((I==1)==(j==0) and I<=1,"unique_maximum")
                check(d==loss(base**(2*j)),"signed_loss")
                if j>=0:
                    check((1+d)/(1-d)==base**(2*j),"tail_gain_cayley")
                for l in range(-4,5):
                    d2=loss(base**(2*l))
                    check(loss(base**(2*(j+l)))==(d+d2)/(1+d*d2),
                          "refinement_composition")
    # Rational local radii r, t, constrained by actual p.
    for p in primes(97):
        for den in range(2,20):
            for num in range(1,den):
                r=F(num,den)
                t=1/(p*r)
                if not 0<t<1:
                    continue
                D=((r-t)/(r+t))**2
                L=(r-t)**2/(1-F(1,p))**2
                O=(1-r*r)*(1-t*t)/(1-r*t)**2
                check(L+O==1,"prime_overlap")
                check(L==4*p*D/((p-1)**2*(1-D)),"prime_diagonal_bridge")
                check(0<=L<1 and (L==0)==(r==t),"prime_range")
                if D:
                    check(L!=4*p*D/(p-1)**2,"negative_drop_denominator")
    # Source-preserving primitive depths and exact actual Möbius repairs.
    for X in range(2,25):
        first=2**(2*X-1).bit_length()
        for n in (first,2*first):
            for d in range(1,X+1):
                check(mobius_inverse(n,d)==mu(d),"same_actual_coefficients")
            for m in range(1,6*X+1):
                K=evaluate(X,m)
                if m<=X:
                    check(K==w(n,m)==1,"common_exact_prefix")
                re=1-K
                rn=w(n,m)-K
                check(rn-re==w(n,m)-1,"same_repair_difference")
            # exact finite tail enclosure via telescoping positive weights
            end=4*n
            mass=sum(F((1-w(n,m))**2,m*(m+1)) for m in range(1,end+1))
            check(mass+F(1,end+1)<=F(1,n//2+1),"depth_norm_enclosure")
    # Pure rational scalar contraction with complement (3/5,4/5).
    for q in (F(-2),F(-1,3),F(0),F(1,7),F(5)):
        x=q
        ledger=q*q
        for _ in range(1,21):
            y=F(5,3)*x
            leak=F(4,5)*y
            check(F(3,5)*y==x,"modeled_backward_recursion")
            check(y*y-x*x==leak*leak,"modeled_energy_ledger")
            ledger+=leak*leak
            check(ledger==y*y,"modeled_telescoping")
            if q:
                check(y*y>x*x and y*y!=x*x-leak*leak,
                      "negative_forward_backward_confusion")
            x=y
    # Leibniz jet formula tested with exact exponential jet coefficients
    # (factor e^(a(rho-1/2)) removed). h approximates constant in jet.
    for a in range(1,21):
        for k in range(0,8):
            for eps in (F(0),F(1,3),F(-1,7)):
                deriv=[1+eps]+[eps*F((-1)**j,j+1) for j in range(1,k+1)]
                expjet=[F(a**j,1) for j in range(k+1)]
                factorial=[1]
                for j in range(1,k+1):
                    factorial.append(factorial[-1]*j)
                P=[expjet[j]/factorial[j] for j in range(k+1)]
                H=[deriv[j]/factorial[j] for j in range(k+1)]
                direct=poly_mul(P,H)[k]*factorial[k]
                check(direct==sum(comb(k,j)*a**(k-j)*deriv[j] for j in range(k+1)),
                      "multiplicity_jet_product")
                if eps==0:
                    check(direct==a**k,"constant_source_jet")
    # Exact four off-diagonal zero control in shifted s coordinate.
    for delta in (F(1,10),F(1,4),F(2,5)):
        for gamma in (F(1),F(2),F(3,2)):
            P=poly_mul([delta**2+gamma**2,-2*delta,F(1)],
                       [delta**2+gamma**2,2*delta,F(1)])
            check(all(P[j]==0 for j in (1,3)),"negative_reflection_symmetry")
            for side in (-1,1):
                for height in (-1,1):
                    z=(side*delta,height*gamma)
                    check(poly_at(P,z)==(0,0) and z[0]!=0,
                          "negative_off_diagonal_zero")
    check(w(8,5)!=1 and mobius_inverse(8,5)!=mu(5),
          "negative_prefix_hypothesis")
    check(loss(F(4))==-loss(F(1,4)) and loss(F(4))**2==loss(F(1,4))**2,
          "negative_unmarked_side_loss")
    # One-seed inherited strict lower coefficient rational comparison.
    check(F(107,128)/14==F(107,1792),"inherited_cutoff_constant")
    return {"scope":"Finite exact rational/integer identities and models only; actual Q, actual zero locations, infinite estimates and RH are not evaluated.",
            "status":"PASS","counts":dict(sorted(counts.items())),
            "total":sum(counts.values()),
            "negative_controls":sum(v for k,v in counts.items() if k.startswith("negative_"))}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    result=replay()
    path=Path(__file__).with_name("CERTIFICATE.json")
    if args.check:
        if json.loads(path.read_text())!=result:
            raise ValueError("certificate mismatch")
    else:
        path.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True))
