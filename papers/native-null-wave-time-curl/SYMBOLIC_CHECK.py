"""Exact (wave intensity, time, normal variation) jet check for QG-H121.

Bits 1, 2, 4 encode the three independent formal directions. Every
operation discards squared powers of an individual direction. The output
is the local H-H cross density after periodic/compact-support integration
by parts and after the null momentum relation p'(x) = -v(x).
"""
import sympy as s
x=s.symbols('x',real=True)
k=s.Integer(1);P0=s.Integer(1)
v=s.Function('v')(x)
p1=s.Function('p')(x)
class J:
    def __init__(self,v=0):
        self.a=[s.sympify(0) for _ in range(8)]
        if isinstance(v,list):
            self.a=[s.sympify(q) for q in v]
        else:self.a[0]=s.sympify(v)
    def __add__(self,y):
        y=jj(y);return J([self.a[i]+y.a[i] for i in range(8)])
    __radd__=__add__
    def __neg__(self):return J([-q for q in self.a])
    def __sub__(self,y):return self+(-jj(y))
    def __rsub__(self,y):return jj(y)-self
    def __mul__(self,y):
        y=jj(y);out=[s.Integer(0)]*8
        for i in range(8):
            if self.a[i]==0:continue
            for j in range(8):
                if (i&j)==0 and y.a[j]!=0:out[i|j]+=self.a[i]*y.a[j]
        return J(out)
    __rmul__=__mul__
    def __pow__(self,p):
        if p in (0,1,2,3,4): 
            v=J(1)
            for _ in range(p):v=v*self
            return v
        a=self.a[0]
        z=self*(1/a)-J(1)
        return a**p*(J(1)+p*z+s.binomial(p,2)*z*z+s.binomial(p,3)*z*z*z)
    def __truediv__(self,y):return self*jj(y)**(-1)
    def __rtruediv__(self,y):return jj(y)*self**(-1)
    def der(self,n=1):return J([s.diff(q,x,n) for q in self.a])
    def exp(self):
        a=self.a[0];z=self-J(a)
        return s.exp(a)*(J(1)+z+z*z/2+z*z*z/6)
def jj(v):return v if isinstance(v,J) else J(v)
def mk(items):
    v=J();v.a[:]=[s.sympify(q) for q in items];return v
d=s.symbols('d',real=True)
g=mk([1,d,0,0,0,0,0,0])
bb=-s.Rational(2,3)/g;ct=s.Rational(2,3)/g
def S(a):return a.der(2)/(2*a)-s.Rational(5,8)*a.der()*a.der()/a**2
A0=mk([1,0,k*P0,k*p1-2*v/P0,0,0,0,0])
B0=mk([1,0,-2*k*P0,-2*k*p1,0,0,0,0])
P0j=mk([P0,p1,-k*P0**2,-2*k*P0*p1+2*v,0,0,0,0])
R0j=mk([P0/4,p1/4+v/(2*k*P0),k*P0**2/2,k*P0*p1,0,0,0,0])
Q=mk([0,2*v,0,-2*s.diff(v,x),0,0,0,0])
def normal_flow(N):
    A,B,P,R=A0,B0,P0j,R0j
    dA=N*k*(2*A**s.Rational(3,2)*P/B-4*A**s.Rational(1,2)*R)
    dB=-2*k*N*A**s.Rational(1,2)*P
    dP=-N*k*(s.Rational(3,2)*A**s.Rational(1,2)*P**2/B-2*P*R/A**s.Rational(1,2))+N*Q/(2*A**s.Rational(3,2))-N*B.der()**2/(8*k*A**s.Rational(3,2)*B)-s.diff(N,x)*B.der()/(2*k*A**s.Rational(3,2))
    dR=N*k*A**s.Rational(3,2)*P**2/(2*B**2)-s.Rational(1,2)*((N/(k*A**s.Rational(1,2))).der(2)+N*B.der()**2/(4*k*A**s.Rational(1,2)*B**2)+(N*B.der()/(2*k*A**s.Rational(1,2)*B)).der()+(N*A.der()/(2*k*A**s.Rational(3,2))).der())
    return dA,dB,dP,dR
def Kcts(N):
    f=normal_flow(N)
    z=[]
    for v,dv in zip((A0,B0,P0j,R0j),f):
        v=J(v.a.copy())
        for i in range(4):v.a[i|4]=dv.a[i]
        z.append(v)
    A,B,P,R=z
    Gamma=k*(2*A**s.Rational(3,2)*P/B-4*A**s.Rational(1,2)*R)
    W1=Gamma.der(2)/(2*A)-A.der(2)*Gamma/(2*A**2)-s.Rational(5,4)*A.der()*Gamma.der()/A**2+s.Rational(5,4)*A.der()**2*Gamma/A**3
    T=A*(Gamma/A-g)**3/(24*g)
    C=A*(-k*P*A**s.Rational(1,2)*(B-1)).exp()
    correction=(-S(A)+bb*W1+T+ct*(S(C)-S(A)))/A**s.Rational(1,2)
    return correction.a[7]
M=s.Function('M')(x)
rM=Kcts(M)
r1=Kcts(s.Integer(1))
ms=s.symbols('m0:5');mder=[s.diff(M,x,j) for j in range(5)]
expr=s.Poly(s.expand(rM.xreplace(dict(zip(mder,ms)))),*ms)
coeffs=[s.cancel(expr.coeff_monomial(q)) for q in ms]
D=sum((-1)**j*s.diff(coeffs[j],x,j) for j in range(5))-r1
D=D.subs({s.diff(p1,x,j):-s.diff(v,x,j-1) for j in range(5,0,-1)})
expected=-(33*s.diff(v,x)+2*s.diff(v,x,2))/3
assert s.simplify(D-expected)==0
print('Local null-wave time-curl density:',expected)
