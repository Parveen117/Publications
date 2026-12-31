"""SHSF: finite actual prime–Gamma signed kernel enclosures and exact controls.
No unknown zero data; no fine-resolution positivity certificate.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util
import json

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/"shunya-absolute-information"
def blob(p):
    b=p.read_bytes()
    return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if (blob(SRC/"THEOREM.md")!="673eb038a82833014a742898cb2df0eedb2b9fd0"
    or blob(SRC/"verify.py")!="fa631f1b0715fff573466024c85b9b3fa19d1872"):
    raise ArithmeticError("SHAI source pin mismatch")
spec=importlib.util.spec_from_file_location("shai",SRC/"verify.py")
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
V=A.V;D=A.D;V.COUNT.clear();V.I.COUNTS.clear()
iv,add,sub,mul,scale,div,sqrt=V.iv,V.add,V.sub,V.mul,V.scale,V.div,V.sqrt
ck,ser=V.ck,V.ser
isum,iover=D.isum,D.iover
Q=V.Q

def upper(a):return F(a[1],Q)
def absupper(a):return F(max(abs(a[0]),abs(a[1])),Q)
def expq(x):return V.expiv(iv(x))
def logq(x):return iv(*V.I.logq(F(x)))
def cg(N):
    p=V.I.gamma_terms(F(1,2),N,1)[1]
    return sub(scale(iv(*p),2),iv(*V.I.LOGPI))

def weight_deck(N):
    data=[]
    for p in V.I.primes(N):
        n=p;lp=logq(p)
        while n<=N:
            data.append((n,logq(n),div(lp,sqrt(iv(n)))));n*=p
    sums=[F(0),F(0),F(0)]
    for n,u,w in data:
        for j in range(3):sums[j]+=upper(w)*upper(u)**j
    return data,sums

def gamma_difference(x,J):
    q=x*x/4
    s=iv(0)
    for j in range(J):
        a=F(j)+F(1,4)
        s=add(s,iv(q/(a*(a*a+q))))
    w=F(J)+F(1,4)
    tail=q*(1/w**3+1/(2*w*w))
    return add(s,iv(0,tail))

def prime_tail(t,B,xi,N):
    sigma=F(2);r=F(4)
    Ap=max(F(0),(xi+3*sigma*sigma)/(2*B)-t)
    pi=iv(*V.I.PI)
    pref=div(scale(expq(t*sigma*sigma+2*B*Ap*Ap),2*r+16*B/r**3),
             mul(scale(pi,2),sqrt(scale(pi,4*B))))
    # N^(1/2-sigma)=1/(N sqrt N) for sigma=2.
    tail=div(mul(pref,add(scale(logq(N),F(2,3)),iv(F(4,9)))),
             scale(sqrt(iv(N)),N))
    return upper(tail)

def integrate(t,B,xi,N,panels,J):
    X=F(8);h=X/panels
    PI=iv(*V.I.PI)
    pref=div(iv(1),mul(PI,sqrt(scale(PI,4*B))))
    c=cg(J*2);data,S=weight_deck(N)
    fsum=iv(0);err=F(0)
    # Integrate the full finite arithmetic bracket, including Gamma.
    # The difference series is positive and has a rational tail.
    for j in range(panels):
        l=j*h;r=(j+1)*h;x=(l+r)/2
        g=t*x*x+(xi-x*x)**2/(4*B)
        R=gamma_difference(x,J)
        P=isum(mul(w,V.trigiv(scale(u,x))[0]) for _,u,w in data)
        bracket=sub(scale(add(c,R),F(1,2)),P)
        fsum=add(fsum,mul(expq(-g),bracket))
        # Rigorous local midpoint second-derivative envelope.
        gp=2*t*r+r*(r*r+abs(xi))/B
        gpp=2*t+(3*r*r+abs(xi))/B
        F0=absupper(c)/2+F(257,16)*r*r+S[0]
        F1=F(257,8)*r+S[1]
        F2=F(257,8)+S[2]
        dist=max(F(0),l*l-xi,xi-r*r)
        Fmax=upper(expq(-t*l*l-dist*dist/(4*B)))
        err+=h**3/24*Fmax*((gp*gp+gpp)*F0+2*gp*F1+F2)
    # For x>=X, x²-xi>=x²/2; exp[-(xi-x²)²/(4B)]
    # <= exp[-X³*x/(16B)]. Bound the whole bracket by C0+C2*x².
    ck(X*X>=2*abs(xi),"quartic_tail_domain")
    k=X**3/(16*B);C0=absupper(c)/2+S[0];C2=F(257,16)
    tail=upper(expq(-k*X))*(C0/k+C2*(X*X/k+2*X/k**2+2/k**3))
    conv=mul(pref,V.widen(scale(fsum,h),err+tail))
    p=prime_tail(t,B,xi,N)
    pole=div(expq(t/4-(xi+F(1,4))**2/(4*B)),sqrt(scale(PI,4*B)))
    K=add(pole,V.widen(conv,p))
    return K,{"N":N,"panels":panels,"gamma_terms":J,
        "prime_powers":len(data),"quadrature_error_before_prefactor":str(err),
        "x_tail_before_prefactor":str(tail),"prime_tail":str(p),
        "c_g":ser(c),"pole":ser(pole),"finite_convolution":ser(conv),"K_interval":ser(K)}

def arithmetic():
    out=[]
    for t,B,xi in ((F(1,128),F(16),F(0)),(F(1,2),F(16),F(1))):
        one,r1=integrate(t,B,xi,16,64,24)
        two,r2=integrate(t,B,xi,32,128,48)
        v=iover(one,two,"actual_signed_kernel_enclosure_overlap")
        out.append({"t":str(t),"B":str(B),"xi":str(xi),
           "vertical_absolute_integral_admitted":B>1/(4*t),
           "independent_enclosures":[r1,r2],"overlap":ser(v),
           "sign_certified": "positive" if v[0]>0 else "negative" if v[1]<0 else "undetermined"})
    ck(out[0]["vertical_absolute_integral_admitted"] is False,
       "direct_kernel_sample_below_initial_vertical_domain")
    return out

def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def controls():
    T=V.T;c=F(T*T+1);d=F(1,2)
    # Normalize away the common nonzero exp(-tc) with t*d=pi/2.
    w1=(F(0),F(-1));w2=(F(0),F(1))
    a=cmul((0,d),w1);b=cmul((0,-d),w2)
    ck(tuple(x+y for x,y in zip(w1,w2))==(0,0),
       "synthetic_equal_square_first_channel_cancelled")
    ck(tuple(x+y for x,y in zip(a,b))==(2*d,0),
       "synthetic_derivative_channel_recovers_pair")
    ck(c>T*T and d*d<c,"synthetic_strip_height")
    rows=[]
    for B in (F(1,16),F(1,64),F(1,256)):
        for x in (F(1),F(7)):
            a0=(F(0),d)
            left=tuple(-v/(4*B) for v in cmul((-2*B*x,d),(-2*B*x,d)))
            right0=tuple(-v/(4*B) for v in cmul(a0,a0))
            right=(right0[0]-B*x*x,right0[1]+d*x)
            ck(left==right,"exact_localized_gaussian_expansion")
            # t=1, xi0=c; divide by positive common exp(-tc+d²/(4B)).
            sign=scale(mul(expq(-B*x*x),V.trigiv(iv(d*x-d))[0]),2)
            ck(sign[0]>0 if x==1 else sign[1]<0,"synthetic_normalized_local_sign")
            rows.append({"B":str(B),"x":str(x),"normalized_kernel":ser(sign)})
        ck(2*B*(7-1)==12*B,"synthetic_sign_separation")
    return {"pair":[str(c),str(d)],"synthetic_only":True,"localized_signs":rows}

def main():
    data=arithmetic();neg=controls()
    print(json.dumps({"title":"SHSF direct prime–Gamma signed focusing",
        "actual_kernel_enclosures":data,"synthetic_controls":neg,
        "checks":sum(V.COUNT.values())+sum(V.I.COUNTS.values()),
        "categories":V.COUNT,"prime_interval_categories":V.I.COUNTS,
        "fine_resolution_nonnegativity":"OPEN","actual_displacement_caps":"NOT EVALUATED",
        "RH":"OPEN"},indent=2))
if __name__=="__main__":main()
