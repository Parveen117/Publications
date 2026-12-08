"""Exact arbitrary-smooth-profile second-time response in the reduced chart.

The symbolic function p(x) is arbitrary and v(x)=-p'(x). Independent
nilpotent directions are wave intensity eta, physical time t (through
degree two) and canonical normal variation s. No finite-grid or
polynomial-profile fit enters the asserted functional identity.
"""
import sympy as S
x,t,eta,d=S.symbols('x t eta d',real=True)
M=S.Function('M')(x)
p=S.Function('p')(x)
v=-S.diff(p,x)

def trunc(expr,order=4):
    return S.Poly(S.series(expr,t,0,order).removeO(),t)

Bexact=1-2*t*(1+eta*p)-eta*t**3*S.diff(p,x,2)/3
Aexact=(1+eta*(2*t*S.diff(p,x)+t**3*S.diff(p,x,3)/3))*Bexact**(-S.Rational(1,2))
A0=trunc(Aexact.subs(eta,0))
A1=trunc(S.diff(Aexact,eta).subs(eta,0))
B0=trunc(Bexact.subs(eta,0))
B1=trunc(S.diff(Bexact,eta).subs(eta,0))
Pexact=(1+eta*(p+t**2*S.diff(p,x,2)/2))/Aexact
Rexact=Aexact*Pexact/(2*Bexact)-S.diff(Aexact,t)/(4*Aexact)
P0=trunc(Pexact.subs(eta,0),3)
P1=trunc(S.diff(Pexact,eta).subs(eta,0),3)
R0=trunc(Rexact.subs(eta,0),3)
R1=trunc(S.diff(Rexact,eta).subs(eta,0),3)

class J:
    def __init__(self,a=None):
        self.a={} if a is None else {k:S.sympify(v) for k,v in a.items() if v!=0}
    @staticmethod
    def c(value):return J({(0,0,0):S.sympify(value)})
    def add(self,other):
        other=jj(other)
        out=self.a.copy()
        for k,v in other.a.items():out[k]=out.get(k,0)+v
        return J(out)
    __add__=add
    __radd__=add
    def __neg__(self):return J({k:-v for k,v in self.a.items()})
    def __sub__(self,other):return self+(-jj(other))
    def __rsub__(self,other):return jj(other)-self
    def __mul__(self,other):
        other=jj(other);out={}
        for (e1,t1,s1),v1 in self.a.items():
            for (e2,t2,s2),v2 in other.a.items():
                key=(e1+e2,t1+t2,s1+s2)
                if key[0]<=1 and key[1]<=2 and key[2]<=1:
                    out[key]=out.get(key,0)+v1*v2
        return J(out)
    __rmul__=__mul__
    def __pow__(self,pow):
        if isinstance(pow,int) and 0<=pow<=4:
            z=J.c(1)
            for _ in range(pow):z=z*self
            return z
        base=self.a[(0,0,0)]
        z=self*(1/base)-J.c(1)
        total=J.c(1);power=J.c(1)
        for n in range(1,5):
            power=power*z
            total=total+S.binomial(pow,n)*power
        return base**pow*total
    def __truediv__(self,other):return self*jj(other)**(-1)
    def __rtruediv__(self,other):return jj(other)*self**(-1)
    def der(self,n=1):return J({k:S.diff(v,x,n) for k,v in self.a.items()})
    def exp(self):
        base=self.a.get((0,0,0),0)
        z=self-J.c(base)
        total=J.c(1);power=J.c(1)
        for n in range(1,5):
            power=power*z
            total=total+power/S.factorial(n)
        return S.exp(base)*total
    def at(self,e,t,s):return self.a.get((e,t,s),S.Integer(0))
def jj(value):return value if isinstance(value,J) else J.c(value)
def frompoly(z0,z1):
    a={}
    for e,z in enumerate((z0,z1)):
        for power in range(3):
            a[(e,power,0)]=z.coeff_monomial(t**power)
    return J(a)

A=frompoly(A0,A1);B=frompoly(B0,B1)
P=frompoly(P0,P1);R=frompoly(R0,R1)
Q=J({(1,0,0):2*v,(1,1,0):-2*S.diff(v,x),
     (1,2,0):S.diff(v,x,2)})
g=J({(0,0,0):1,(1,0,0):d})
b=-S.Rational(2,3)/g
ct=S.Rational(2,3)/g
cE=-(4*g+33)/24
cJ=-1/(6*g)
lam,muE,muJ,mu2,mu3=S.symbols('lambda muE muJ mu2 mu3',real=True)

def sch(a):return a.der(2)/(2*a)-S.Rational(5,8)*a.der()**2/a**2

def flow(N):
    dA=N*(2*A**S.Rational(3,2)*P/B-4*A**S.Rational(1,2)*R)
    dB=-2*N*A**S.Rational(1,2)*P
    dP=-N*(S.Rational(3,2)*A**S.Rational(1,2)*P**2/B-
           2*P*R/A**S.Rational(1,2))+N*Q/(2*A**S.Rational(3,2))\
       -N*B.der()**2/(8*A**S.Rational(3,2)*B)\
       -S.diff(N,x)*B.der()/(2*A**S.Rational(3,2))
    dR=N*A**S.Rational(3,2)*P**2/(2*B**2)-S.Rational(1,2)*(\
        (N/A**S.Rational(1,2)).der(2)\
        +N*B.der()**2/(4*A**S.Rational(1,2)*B**2)\
        +(N*B.der()/(2*A**S.Rational(1,2)*B)).der()\
        +(N*A.der()/(2*A**S.Rational(3,2))).der())
    dQ=-2*(S.diff(N,x)*Q+N*Q.der()/2)/A**S.Rational(1,2)\
        +N*Q*A.der()/A**S.Rational(3,2)
    return dA,dB,dP,dR,dQ

def vary(N):
    base=(A,B,P,R,Q)
    delta=flow(N)
    frame=[]
    for z,dz in zip(base,delta):
        a=z.a.copy()
        for (e,time,bit),coeff in dz.a.items():
            if bit==0:a[(e,time,1)]=coeff
        frame.append(J(a))
    a,bb,pp,rr,qq=frame
    gamma=2*a**S.Rational(3,2)*pp/bb-4*a**S.Rational(1,2)*rr
    W1=gamma.der(2)/(2*a)-a.der(2)*gamma/(2*a**2)\
        -S.Rational(5,4)*a.der()*gamma.der()/a**2\
        +S.Rational(5,4)*a.der()**2*gamma/a**3
    Ctr=a*(-pp*a**S.Rational(1,2)*(bb-1)).exp()
    T=a*(gamma/a-g)**3/(24*g)
    old=(-sch(a)+b*W1+T+ct*(sch(Ctr)-sch(a)))/a**S.Rational(1,2)
    Cref=a*((bb-1)*gamma/(2*a**S.Rational(3,2)*pp)).exp()
    q=qq/a
    KE=a**S.Rational(1,2)*(bb-1)*q
    KJ=(bb-1)*q.der() # on the preserved H93 null branch j=q
    Kperp=(bb-1)/a**S.Rational(1,2)*(bb.der(2)-a.der()*bb.der()/(2*a))
    VE=a**S.Rational(1,2)*(bb-1)**2*q
    VJ=(bb-1)**2*q.der()
    V2=(bb-1)**2/a**S.Rational(1,2)*(
        q.der(2)-a.der()*q.der()/(2*a))
    deltaq=q.der(2)/a-a.der()*q.der()/(2*a**2)
    V3=(bb-1)**2*deltaq.der()
    return (old+sch(Cref)/a**S.Rational(1,2)+cE*KE+cJ*KJ+
            lam*Kperp+muE*VE+muJ*VJ+mu2*V2+mu3*V3).at(1,2,1)

if __name__=='__main__':
    rM=S.expand(vary(M))
    r1=vary(S.Integer(1))
    mvars=S.symbols('m0:7')
    poly=S.Poly(rM.xreplace(dict(zip(
        [S.diff(M,x,i) for i in range(7)],mvars))),*mvars)
    co=[S.cancel(poly.coeff_monomial(z)) for z in mvars]
    density=S.simplify(sum((-1)**i*S.diff(co[i],x,i)
                           for i in range(7))-r1)
    print('exact generic coefficient:',S.collect(S.factor(density),
          [S.diff(p,x,n) for n in range(2,6)]),flush=True)
    repaired=S.factor(density.subs({
        muE:S.Rational(83,48),muJ:lam/2+S.Rational(9,8),
        mu2:-S.Rational(1,4),mu3:S.Rational(1,8)}))
    assert repaired==0
    assert S.simplify(S.diff(density,d))==0
    print('eta*t^2 arbitrary smooth-profile residual:',repaired,flush=True)
