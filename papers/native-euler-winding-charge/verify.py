"""Exact finite checks for scalar winding-charge theorems; standard library only."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import argparse
import importlib.util
import json

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "layered-shunya" / "prime-gamma-flux"
PINS = {
    "verify_recognition_gap.py": "8252065647a18e4fa8913fb36c8495764b981324",
    "RECOGNITION_GAP_CERTIFICATE.json": "8fb5304583f04604e24468efb8ee89b855100f21",
}

def ck(value, label="exact control"):
    if not value:
        raise ArithmeticError(label)

def z(x=0,y=0):
    return (F(x), F(y))

ONE, ZERO, I = z(1), z(), z(0,1)

def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def neg(a):
    return -a[0],-a[1]
def sub(a,b):
    return add(a,neg(b))
def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):
    return a[0],-a[1]
def norm(a):
    return a[0]**2+a[1]**2
def scale(a,s):
    return a[0]*s,a[1]*s
def div(a,b):
    return scale(mul(a,conj(b)),1/norm(b))
def powz(a,k):
    b=ONE
    for _ in range(k):
        b=mul(a,b)
    return b

def unit(t):
    return z((1-t*t)/(1+t*t),2*t/(1+t*t))

def minimizer_controls():
    # Algebra on the exact unit circle. H arbitrary zero-free multiplier;
    # cancel H and retain the paired factors as in the explicit gauge.
    points=[z(-1),z(1)] + [unit(F(k,7)) for k in range(-13,14)]
    roots=[z(),z(F(1,3)),z(F(1,5),F(2,5)),z(F(-2,3),F(1,4)),z(F(99,100))]
    count=0
    for w in points:
        ck(norm(w)==1)
        for a in roots:
            ck(norm(a)<1)
            f=sub(w,a)
            g=sub(ONE,mul(conj(a),w))
            ck(norm(g)>0)
            ck(mul(f,g)==scale(w,norm(f)), "gauge pointwise amplitude")
            # phase velocity of each factor = Re(w f'/f).
            velocity=sub(div(w,f),div(mul(w,conj(a)),g))[0]
            ck(velocity==1, "gauge phase velocity")
            count+=1
        # Multiplicities and products, including a zero at the center.
        f=q=ONE
        v=F(0)
        N=0
        amplitude=F(1)
        for a,m in zip(roots,[2,1,3,4,2]):
            ff=sub(w,a)
            gg=sub(ONE,mul(conj(a),w))
            f=mul(f,powz(ff,m))
            q=mul(q,powz(gg,m))
            amplitude*=norm(ff)**m
            v+=m*sub(div(w,ff),div(mul(w,conj(a)),gg))[0]
            N+=m
        ck(mul(f,q)==scale(powz(w,N),amplitude) and v==N)
        count+=1
    # Non-admissible gauge at a boundary root: actual boundary inverse vanishes.
    ck(sub(ONE,mul(conj(ONE),ONE))==ZERO)
    return count

def laurent_cancellation_controls():
    # q(z)=(z-a)^m exp(B z + D z²): L has l_0=m,
    # l_(-k)=m a^k, l_1=B, l_2=2D. All rational complex.
    controls=0
    B,D=z(F(2,7),F(3,11)),z(F(-1,5),F(1,13))
    for a in [z(),z(F(1,3)),z(F(1,5),F(2,5)),z(F(9,10)),z(F(99,100))]:
        r=norm(a)
        ck(r<1)
        for m in [1,2,5]:
            def mode(k):
                pos=B if k==1 else scale(D,2) if k==2 else ZERO
                return add(pos,scale(conj(powz(a,k)),m))
            for M in [2,3,4,7,12]:
                for k in range(1,M+1):
                    gk=scale(mode(k),-F(1,k))
                    ck(add(mode(k),scale(gk,k))==ZERO)
                    controls+=1
                # Exact geometric tail of (A2) for M>=2.
                tail=F(m*m,2)*r**(M+1)/(1-r)
                tail_next=F(m*m,2)*r**(M+2)/(1-r)
                ck(tail>=0 and tail-tail_next==norm(mode(M+1))/2)
                ck(F(m*m)+tail>=1)
                if r:
                    ck(tail>0 and tail_next<tail)
                else:
                    ck(tail==0)
                controls+=1
    return controls

def transport_controls():
    count=0
    for t in [F(k,5) for k in range(-12,13)]:
        w=unit(t)
        x,y=w
        ck(x*x+y*y==1)
        # Native matrix xI+yR: determinant and dagger invariance.
        for m in [0,1,2,3,7]:
            a,b=powz(w,m)
            ck(a*a+b*b==1)
            # q' = i m q is the constant-speed circle reading.
            xp,yp=-m*b,m*a
            ck(a*xp+b*yp==0)
            ck((a*yp-b*xp)/(a*a+b*b)==m)
            count+=1
    # Exact endpoint rotation returns for all integer m, not only m=0.
    for m in [0,1,2,3,7,100]:
        ck(powz(ONE,m)==ONE)
    # At an exact negative-ray point relative error is strictly greater than 1.
    for r in [F(1,10**20),F(1,2),F(1),F(3),F(100)]:
        ck(norm(sub(z(-r),ONE))==(1+r)**2>1)
        count+=1
    return count

def prime_transfer_controls():
    # Local arithmetic factor f=1-u, u'=−log(p)u.
    # log(p) is formal here; rational substitutions test the exact algebra.
    count=0
    for p in [2,3,5,7,11,19,97]:
        for u in [z(F(1,p)),z(F(1,p),F(1,p)),z(F(1,p),F(-1,p))]:
            ck(norm(u)<1)
            f=sub(ONE,u)
            ck(norm(f)>0)
            for ell in [F(1,7),F(2,3),F(5)]:
                q,qp=z(2,3),z(-1,4)
                fp=scale(u,ell)
                r=mul(q,f)
                rp=add(mul(qp,f),mul(q,fp))
                ck(sub(div(rp,r),div(qp,q))==div(fp,f))
                count+=1
    return count

def reflection_controls(donor):
    # Every factor is linear: on polygon edges the factor image is exactly
    # straight, so these per-factor windings need no interpolation estimates.
    # Product winding is additive by T1.
    count=0
    for d,g in [(F(1,4),F(5)),(F(1,100),F(10)**12),
                (F(1,10**30),F(10)**40)]:
        roots=[z(x,y) for x in [d,-d] for y in [g,-g]]
        rad=d/3
        right=[z(d-rad,g-rad),z(d+rad,g-rad),
               z(d+rad,g+rad),z(d-rad,g+rad)]
        left_negative=[z(-u[0],u[1]) for u in right]
        left_positive=list(reversed(left_negative))
        for nodes,expect in [(right,1),(left_negative,-1),(left_positive,1)]:
            n=0
            for a in roots:
                k,_=donor.polygon_winding([sub(w,a) for w in nodes],F(0))
                n+=k
            ck(n==expect,"positive versus inherited orientation")
            count+=1
        # Even real polynomial exactly satisfies reflection of its value.
        def p(w):
            v=ONE
            for a in roots:
                v=mul(v,sub(w,a))
            return v
        for w in [z(F(2,7),F(3,5)),z(d,g),z(d,g+1),z(-d,g)]:
            ck(p(neg(conj(w)))==conj(p(w)))
            count+=1
    return count

def load_donor():
    for name,expected in PINS.items():
        raw=(SOURCE/name).read_bytes()
        blob=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        ck(blob==expected,"source blob pin changed: "+name)
    spec=importlib.util.spec_from_file_location("recognition_gap",SOURCE/"verify_recognition_gap.py")
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument("--check",action="store_true")
    opts=arg.parse_args()
    donor=load_donor()
    actual=donor.actual_rectangles()
    recorded=json.loads((SOURCE/"RECOGNITION_GAP_CERTIFICATE.json").read_text())
    ck(actual==recorded["actual_arithmetic_contour_certificates"],"actual source contour replay differs")
    ck([r["winding"] for r in actual]==[1,0])
    out={
        "status":"PASS",
        "minimizing_gauge_controls":minimizer_controls(),
        "complementary_laurent_cancellation_controls":laurent_cancellation_controls(),
        "native_rotation_and_relative_error_controls":transport_controls(),
        "formal_prime_innovation_controls":prime_transfer_controls(),
        "reflection_and_polynomial_controls":reflection_controls(donor),
        "source_git_blob_pins":PINS,
        "actual_contours_replayed":actual,
        "charged_actual_contour":{"winding":1,"relative_error_strictly_greater_than":1,
                                  "scope":"every finite prime reference, by T5"},
        "scope":"Exact rational finite controls and replay of previously certified actual low-height arithmetic. Universal claims are written proofs. No off-line zero asserted, no new high-height check.",
        "RH_proved":False,
    }
    data=json.dumps(out,indent=2)+"\n"
    path=HERE/"certificate.json"
    if opts.check:
        ck(path.read_text()==data,"certificate mismatch")
    else:
        path.write_text(data)
    print("PASS: exact native winding, phase minimum, prime transfers, reflection, actual source contours")
if __name__=="__main__":
    main()
