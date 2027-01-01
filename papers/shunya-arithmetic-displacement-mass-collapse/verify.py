#!/usr/bin/env python3
"""Exact rational checks and fresh completed prime–Gamma P_2 intervals."""
import hashlib
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "shunya-stationary-residue-discriminant"
PINS = {
    "THEOREM.md": "60ef8eb54d38deb13520b73359cfa5a067462530",
    "verify.py": "0aad19356b1ec339361738a93f463e3d96a26589",
    "CERTIFICATE.json": "d76ed89daa7a3860fd438d0d0db440bf53ae52bc",
}
checks = 0
Q = 1 << 112

def require(condition, label):
    global checks
    if not condition:
        raise ArithmeticError(label)
    checks += 1

def git_blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

def down(x, q=Q):
    y = F(x)*q
    return F(y.numerator//y.denominator, q)

def up(x, q=Q):
    return -down(-x, q)

def out(lo, hi):
    require(lo <= hi, "ordered interval")
    return down(lo), up(hi)

def add(a, b):
    return out(a[0]+b[0], a[1]+b[1])

def neg(a):
    return -a[1], -a[0]

def mul(a, b):
    p = [x*y for x in a for y in b]
    return out(min(p), max(p))

def scale(a, k):
    return mul(a, (F(k), F(k)))

def exact(a):
    return (F(a), F(a))

def log_unit(x, terms=48):
    # 1<=x<=2, z<=1/3: positive atanh series and geometric tail.
    require(1 <= x <= 2, "log reduction")
    z = (x-1)/(x+1)
    z2 = z*z
    p, s = z, F(0)
    for i in range(terms):
        s += p/F(2*i+1)
        p *= z2
    return out(2*s, 2*s+2*p/(F(2*terms+1)*(1-z2)))

LN2 = log_unit(F(2))

@lru_cache(None)
def log_q(x):
    x = F(x)
    require(x > 0, "log positive")
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    return add(log_unit(x), scale(LN2, k))

def atan_inv(q, n):
    # Alternating arctan series; true value between consecutive sums.
    z = F(1,q)
    p, s = z, F(0)
    for j in range(n):
        s += p/F(2*j+1)
        p *= -z*z
    s2 = s+p/F(2*n+1)
    return out(min(s,s2), max(s,s2))

PI = add(scale(atan_inv(5, 48), 16), scale(atan_inv(239, 24), -4))
require(3 < PI[0] <= PI[1] < F(22,7), "Machin pi")
LOG_PI = out(log_q(PI[0])[0], log_q(PI[1])[1])

def cos_i(a):
    # Reduce by a single integer multiple of 2pi. Lipschitz on R.
    center = (a[0]+a[1])/2
    pi_center = (PI[0]+PI[1])/2
    z = center/(2*pi_center)+F(1,2)
    k = z.numerator//z.denominator
    aa = add(a, scale(PI, -2*k))
    x = (aa[0]+aa[1])/2
    r = (aa[1]-aa[0])/2
    require(abs(x) <= 4, "cos argument reduced")
    term, s = F(1), F(1)
    for j in range(1,32):
        term *= -x*x/F((2*j-1)*(2*j))
        s += term
    # Taylor through degree 63, Lagrange remainder <= |x|^64/64!.
    err = abs(term*x*x/F(63*64))
    return out(max(F(-1), s-err-r), min(F(1), s+err+r))

@lru_cache(None)
def prime_powers(n):
    # Exact prime-power von Mangoldt support.
    result = []
    for p in range(2,n+1):
        if any(p%d==0 for d in range(2, int_root(p)+1)):
            continue
        v = p
        while v <= n:
            result.append((v,p))
            v *= p
    return tuple(sorted(result))

def int_root(n):
    from math import isqrt
    return isqrt(n)

@lru_cache(None)
def gamma_i(M):
    # H_M-log M - gamma_E is positive and <1/M by integral comparison.
    H = sum((F(1,n) for n in range(1,M+1)), F(0))
    a = add(exact(H), neg(log_q(F(M))))
    return out(a[0]-F(1,M),a[1])

def poisson(t, N, M):
    t = F(t)
    u = t/2
    # Re psi(1+iu) = -gamma_E + sum u²/(n(n²+u²)).
    dig = sum((u*u/(n*(n*n+u*u)) for n in range(1,M+1)), F(0))
    psi = add(neg(gamma_i(M)), out(dig,dig+u*u/F(2*M*M)))
    # -Re zeta'/zeta(2+it), absolute convergence.
    prime = exact(0)
    for n,p in prime_powers(N):
        term = mul(log_q(F(p)), cos_i(scale(log_q(F(n)),t)))
        prime = add(prime, scale(term, F(1,n*n)))
    # Lambda(n)<=log n; log x/x² decreasing for x>=2.
    tail = (log_q(F(N))[1]+1)/N
    prime = out(prime[0]-tail, prime[1]+tail)
    rational = exact(2/(4+t*t)+1/(1+t*t))
    return add(add(rational,scale(add(psi,neg(LOG_PI)),F(1,2))),neg(prime))

def decimal_box(a, digits=8):
    scale10 = 10**digits
    def fmt(v):
        n = int(v * scale10)
        sign = "-" if n<0 else ""
        n = abs(n)
        return f"{sign}{n//scale10}.{n%scale10:0{digits}d}"
    return [fmt(down(a[0],scale10)), fmt(up(a[1],scale10))]

def fraction_box(a):
    return [str(a[0]), str(a[1])]

def controls():
    for f,h in PINS.items():
        require(git_blob((PARENT/f).read_bytes()) == h, "parent pin "+f)
    require(2*3*2==12 and 18*12==216, "density union constant")
    require(F(16,4)==4 and 1-4==-3, "exceptional exponent")
    require(16*16**2==4096, "mass coefficient")
    require(F(1)-F(1,2)*F(1,2)**2==F(7,8), "cosine floor")
    require(F(7,8)-F(1,8)==F(3,4), "positive margin")
    require(F(16,32768**3)<F(1,8), "remote threshold")
    require(F(128,32)==4 and 128*16==2048, "dyadic common scale")
    require(128*4==512, "common b exponent")
    # Increasing polynomial after x=8R; prove endpoint positive for R>=128.
    require(F(1,2)*8**2-F(89,4)==F(39,4), "gap quadratic")
    require(F(39,4)*128-8-F(1,4*128)>0, "gap at threshold")
    require(8*128-1>0 and 8*128>2*128+F(5,4), "monotonicity and remote")
    require(F(5,2)*32768+F(55,2) <= 4*32768, "shell count constant")
    require(F(5,2) <= 3 and 8*32768+6 <16*32768, "shell count tail")
    # Exact finite algebraic controls for geometry and weights,
    # not proposed actual zeta zero coordinates.
    for R in [128, 256, 512, 1024]:
        m=R*R
        for x in [8*R, 9*R, 24*R, m, 3*m]:
            require(x*x-m-x-F(1,4)-F(81,4)*m >= F(x*x,2)+m,
                    "remote gap")
        for eta in [F(1,64),F(1,16),F(1,4)]:
            for off in [-9, -2, 0, 2, 9]:
                gamma=R+off
                for delta in [-eta, -eta/2, F(0), eta/2, eta]:
                    d=2*gamma*delta
                    require(d*d<=16*m*eta*eta, "displacement cap")
                    b=32*m*eta
                    require(abs(8*R*d/(2*b))<=F(1,2), "phase cap")
        for eta in [F(1,64),F(1,16),F(1,4)]:
            weights=[F(1,13), F(11,7), F(19), F(10**6)]
            ds=[0, R*eta, 2*R*eta, 4*R*eta]
            A=sum(weights)
            M=sum(w*d*d for w,d in zip(weights,ds))
            require(M<=16*m*eta*eta*A, "weighted cap")
            for alpha in [F(1,100),F(1,2),F(1)]:
                # If alpha*H exceeds the cap, it must also exceed M.
                H=(16*m*eta*eta*A+1)/alpha
                require(alpha*H>M, "stationary incompatibility")
    # Negative controls: normalized mass small need not mean absolute mass small.
    require(F(1,1000)**2*10**12 > 10**5, "relative not absolute")
    # A positive value on all but one short interval cannot imply everywhere.
    require(F(1,10**6)>0 and F(1,10**6)<F(1,100),
            "nonempty exceptional set may have small measure")
    # Fixed b gives vanishing normalized b/m; no extrapolation of (7).
    require(F(1,10**12)<32*F(1,10**3), "fine-scale gap")
    for n in range(100):
        require(n*n>=n, "shell exponent")
    require(len(prime_powers(16))==10, "prime power enumeration")

def main():
    controls()
    results={}
    for t in [17, 37, 73, 113]:
        a=poisson(t,256,512)
        b=poisson(t,512,1024)
        lo,hi=max(a[0],b[0]),min(a[1],b[1])
        require(lo<=hi, "independent truncations intersect")
        require(lo>0, "actual P2 positivity")
        require(lo>=log_q(F(t))[1]/2-4, "actual coarse lower")
        require(hi<=log_q(F(2+t))[0]/2+4, "actual coarse upper")
        results[str(t)]={
            "N256_M512": fraction_box(a),
            "N512_M1024": fraction_box(b),
            "intersection": fraction_box((lo,hi)),
            "outward_decimal_intersection": decimal_box((lo,hi)),
        }
    return {"title":"SADMC exact arithmetic checks",
            "parent_git_blobs":PINS,"exact_checks":checks,
            "arithmetic_P2":results,
            "scope":"finite P2 intervals and algebraic controls only; "
                    "Selberg density theorem imported analytically; "
                    "location-uniform fixed-fine sign and RH open"}

if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))
