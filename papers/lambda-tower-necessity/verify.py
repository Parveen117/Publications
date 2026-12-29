#!/usr/bin/env python3
"""LTN exact replay. Python 3.12 standard library only; not an RH prover."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import hashlib, json, sys

HERE = Path(__file__).resolve().parent
counts = {}
def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1

@dataclass(frozen=True)
class P:
    c: tuple
    def __init__(self, x=0):
        if isinstance(x,P): v=x.c
        elif isinstance(x,(list,tuple)): v=tuple(F(z) for z in x)
        else: v=(F(x),)
        while len(v)>1 and v[-1]==0: v=v[:-1]
        object.__setattr__(self,"c",v or (F(0),))
    def __add__(self,x):
        b=P(x).c
        return P([(self.c[i] if i<len(self.c) else 0)+(b[i] if i<len(b) else 0)
                  for i in range(max(len(self.c),len(b)))])
    __radd__=__add__
    def __neg__(self): return P([-a for a in self.c])
    def __sub__(self,x): return self+-P(x)
    def __rsub__(self,x): return P(x)+-self
    def __mul__(self,x):
        b=P(x).c; v=[F(0)]*(len(self.c)+len(b)-1)
        for j,a in enumerate(self.c):
            for k,c in enumerate(b): v[j+k]+=a*c
        return P(v)
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0: raise ValueError(n)
        ans=P(1); a=self
        while n:
            if n%2: ans=ans*a
            a=a*a; n//=2
        return ans
    def derivative(self): return P([i*self.c[i] for i in range(1,len(self.c))])
    def at(self,x):
        out=0
        for a in reversed(self.c): out=out*x+a
        return out
    def coeff(self,i): return self.c[i] if i<len(self.c) else F(0)

def mm(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),0)
             for j in range(len(b[0]))] for i in range(len(a))]
def tr(a): return [list(z) for z in zip(*a)]
def add(a,b): return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,s): return [[x*s for x in r] for r in a]
def ident(n, one=F(1)): return [[one if i==j else one*0 for j in range(n)] for i in range(n)]
def det(a):
    a=[[F(x) for x in row] for row in a]; out=F(1); n=len(a)
    for j in range(n):
        k=next((k for k in range(j,n) if a[k][j]),None)
        if k is None: return F(0)
        if j!=k: a[j],a[k]=a[k],a[j];out=-out
        q=a[j][j];out*=q
        for k in range(j+1,n):
            u=a[k][j]/q
            for l in range(j+1,n): a[k][l]-=u*a[j][l]
    return out

y=P([0,1]); chi=y*(1-y); C=2*y-1
zero=P(0); one=P(1)
I=ident(2,one); Z=[[one,zero],[zero,-one]]
A=[[zero,-4*chi],[one,zero]]
W=add(scale(I,C),A); Wi=add(scale(I,C),scale(A,-1))
J=mm(W,Z); Pcut=scale(add(I,Z),F(1,2)); Qcut=scale(add(I,J),F(1,2))
G=[[one,zero],[zero,4*chi]]
for lhs,rhs in (
    (mm(W,Wi),I),(mm(Wi,W),I),(mm(J,J),I),(mm(Z,Z),I),
    (mm(Pcut,Pcut),Pcut),(mm(Qcut,Qcut),Qcut),
    (mm(tr(W),mm(G,W)),G),(mm(tr(J),G),mm(G,J)),
    (mm(tr(Z),G),mm(G,Z)),(mm(tr(A),G),scale(mm(G,A),-1)),
    (mm(A,A),scale(I,-4*chi)),(mm(Z,mm(A,Z)),scale(A,-1)),
    (mm(Pcut,mm(Qcut,Pcut)),scale(Pcut,y)),
    (mm(Z,mm(W,Z)),Wi)):
    check("symbolic_cut_algebra",lhs==rhs)

N=12
T=[one,C]; U=[one,2*C]
for k in range(2,2*N+1):
    T.append(2*C*T[-1]-T[-2]); U.append(2*C*U[-1]-U[-2])
wp={0:I}; wn={0:I}
for k in range(1,N+1):
    wp[k]=mm(wp[k-1],W);wn[k]=mm(wn[k-1],Wi)
    check("symbolic_word_normal_form",wp[k]==add(scale(I,T[k]),scale(A,U[k-1])))
    check("symbolic_word_normal_form",wn[k]==add(scale(I,T[k]),scale(A,-U[k-1])))
    check("symbolic_leading_coefficients",T[k].coeff(k)==2**(2*k-1))
    check("symbolic_leading_coefficients",U[k-1].coeff(k-1)==2**(2*k-2))
def word(k):
    m=wp[k] if k>=0 else wn[-k]
    return m[0][0],m[1][0]
for n in range(N+1):
    words=[word(k) for k in range(-n,n+1)]
    D=[[p.coeff(j) for p,q in words] for j in range(n+1)]+[
       [q.coeff(j) for p,q in words] for j in range(n)]
    check("word_basis_determinant",abs(det(D))==2**(2*n*n))
    for i,(p,q) in enumerate(words):
        for j,(r,s) in enumerate(words):
            check("symbolic_toeplitz_congruence",p*r+4*chi*q*s==T[abs(i-j)])

for r in range(13):
    for k in range(13-r):
        p=y**r*(1-y)**k
        op=lambda f: chi*f.derivative()-y*f
        check("differential_layer_recurrence",op(p)==r*p-(r+k+1)*y*p)
        check("refinement_derivative_commutes",op(p)==op(y*p)+op((1-y)*p))
        check("complementary_split",p==y*p+(1-y)*p)

@dataclass(frozen=True)
class Cx:
    a:F
    b:F
    def __init__(self,a=0,b=0):
        if isinstance(a,Cx): a,b=a.a,a.b
        object.__setattr__(self,"a",F(a));object.__setattr__(self,"b",F(b))
    def __add__(self,o):
        o=Cx(o);return Cx(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Cx(-self.a,-self.b)
    def __sub__(self,o):return self+-Cx(o)
    def __rsub__(self,o):return Cx(o)+-self
    def __mul__(self,o):
        o=Cx(o);return Cx(self.a*o.a-self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def conj(self):return Cx(self.a,-self.b)
    def norm2(self):return self.a*self.a+self.b*self.b
    def __truediv__(self,o):
        o=Cx(o);d=o.norm2();z=self*o.conj()
        return Cx(z.a/d,z.b/d)
    def __rtruediv__(self,o):return Cx(o)/self
    def __pow__(self,n):
        if n<0:return (1/self)**(-n)
        out=Cx(1);a=self
        while n:
            if n%2:out=out*a
            a=a*a;n//=2
        return out

# Finite rational comparison sources, not actual zeta zeros.
# Each conjugate pair has the actual resolvent weight shape.
b=F(3); a=b*b; gam=F(7); delta=F(1,4)
def mode(gamma,delta):
    mu=Cx(gamma,-delta)**2; u=a/(a+mu)
    omega=(b+Cx(delta,gamma))/(b-Cx(delta,gamma))
    return mu,u,omega
for gamma in [F(2),F(7),F(101)]:
    for d in [F(0),F(1,4),F(-1,4),F(1,100)]:
        mu,u,omega=mode(gamma,d)
        cc=2*u-1; ss=2*b*Cx(gamma,-d)/(a+mu)
        WM=[[cc,-ss],[ss,cc]]
        wt=[[Cx(1),Cx(0)],[Cx(0),Cx(1)]]
        check("gaussian_rational_eigenvalues",cc+Cx(0,1)*ss==omega)
        check("gaussian_rational_eigenvalues",cc-Cx(0,1)*ss==1/omega)
        check("gaussian_rational_one_step",cc.norm2()+ss.norm2()-1==8*a*d*d/(a+mu).norm2())
        check("gaussian_rational_one_step",(cc.norm2()+ss.norm2()==1)==(d==0))
        for n in range(1,13):
            wt=mm(wt,WM)
            half=(omega.norm2()**n+omega.norm2()**(-n))/2
            check("gaussian_rational_cosine_energy",wt[0][0].norm2()+wt[1][0].norm2()==half)
        # One-parameter source derivative: a d_a u=chi, a d_a(1/(a+mu))=-u/(a+mu).
        # Check exact derivative quotient formula independently.
        check("gaussian_rational_anchor_derivative",a*mu/(a+mu)**2==u*(1-u))

def fixture(spec):
    modes=[mode(g,d) for g,d in spec]
    qs=[1/(a+mu) for mu,u,om in modes]; norm=sum(qs)
    check("fixture_real_normalization",norm.b==0 and norm.a>0)
    ww=[q/norm for q in qs]
    def L(p):
        z=sum(w*p.at(u) for w,(_,u,_) in zip(ww,modes))
        check("fixture_real_pairing",z.b==0);return z.a
    return modes,ww,L
real_modes,real_weights,Lr=fixture([(F(2),F(0)),(F(3),F(0)),(F(7),F(0))])
complex_modes,complex_weights,Lc=fixture([(F(7),F(1,4)),(F(7),F(-1,4)),(F(2),F(0))])
for L0,mode_list in [(Lr,real_modes),(Lc,complex_modes)]:
    check("fixture_mass",L0(one)==1)
    H=[[L0(y**(i+j)) for j in range(3)] for i in range(3)]
    M=[[L0(chi*y**(i+j)) for j in range(3)] for i in range(3)]
    check("fixture_three_atom_full_rank",det(H)!=0 and det(M)!=0)
    for n in range(4):
        G0=[[L0(T[abs(i-j)]) for j in range(-n,n+1)] for i in range(-n,n+1)]
        h=[[L0(y**(i+j)) for j in range(n+1)] for i in range(n+1)]
        m=[[L0(chi*y**(i+j)) for j in range(n)] for i in range(n)]
        check("fixture_determinant_factor",det(G0)==2**(4*n*n+2*n)*det(h)*det(m))
    check("fixture_finite_dimension",det([[L0(y**(i+j)) for j in range(4)] for i in range(4)])==0)
    for r in range(5):
        for k in range(5):
            f=y**r*(1-y)**k
            check("fixture_signed_conservation",L0(f)==L0(y*f)+L0((1-y)*f))
    for p,q in [(one,zero),(y,one),(P([2,-3,1]),P([-4,2]))]:
        v=[ [p],[q] ]; v2=mm(W,v)
        check("fixture_signed_potential_preserved",L0(p*p+4*chi*q*q)==L0(v2[0][0]**2+4*chi*v2[1][0]**2))
# Positive fixture. Negative fixture: interpolate exact complex h values.
for k in range(1,4):
    check("positive_fixture",det([[Lr(y**(i+j)) for j in range(k)] for i in range(k)])>0)
    check("positive_fixture",det([[Lr(chi*y**(i+j)) for j in range(k)] for i in range(k)])>0)
# Real h(y)=(y-u_real)*(alpha+beta*y). Two-dimensional real Gram has negative determinant.
ur=complex_modes[2][1].a
v0=y-ur;v1=y*v0
g00=Lc(chi*v0*v0);g01=Lc(chi*v0*v1);g11=Lc(chi*v1*v1)
check("off_line_negative_gram",g00*g11-g01*g01<0)
# Find exact negative direction (no numerical eigensolver).
if g00<0: h=v0
elif g11<0: h=v1
elif g00>0: h=v1-(g01/g00)*v0
else: h=v1-(abs(g11)+1)/(2*g01)*v0
negative=Lc(chi*h*h)
check("off_line_negative_gram",negative<0)
# Same finite comparison source has reflection/moment symmetry yet grows.
growth=complex_modes[0][2].norm2()
check("off_line_growth",growth>1)
# Zero norm in an incorrect artificial unitary word metric says nothing about L;
# word basis construction makes W a shift even for the nonrational actual germ.
# Finite synthetic nonzero shear provides a strict per-mode defect.
def rational(x):return str(x)

# Outward fixed decimal grid interval arithmetic: integer floor/ceil after every
# operation; all endpoints are rational. No floating point or archived LDL pivots.
GRID=10**100
def fl(x): return F(x.numerator*GRID//x.denominator,GRID)
def ce(x): return -fl(-x)
@dataclass(frozen=True)
class IV:
    lo:F
    hi:F
    def __init__(self,l=0,h=None):
        if isinstance(l,IV): l,h=l.lo,l.hi
        else: l=F(l);h=l if h is None else F(h)
        if l>h:raise ValueError("reversed interval")
        object.__setattr__(self,"lo",fl(l));object.__setattr__(self,"hi",ce(h))
    def __add__(self,x):
        x=IV(x);return IV(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):return IV(-self.hi,-self.lo)
    def __sub__(self,x):return self+-IV(x)
    def __rsub__(self,x):return IV(x)+-self
    def __mul__(self,x):
        x=IV(x);v=[a*b for a in (self.lo,self.hi) for b in (x.lo,x.hi)]
        return IV(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=IV(x)
        if x.lo<=0<=x.hi:raise ZeroDivisionError("interval includes zero")
        return self*IV(1/x.hi,1/x.lo)
def ldl(A0,group):
    M0=[row[:] for row in A0];piv=[]
    for i in range(len(M0)):
        d=M0[i][i]
        check(group,d.lo>0)
        piv.append(d.lo)
        for j in range(i+1,len(M0)):
            for k in range(j,len(M0)):
                v=M0[j][k]-M0[j][i]*M0[k][i]/d
                M0[j][k]=M0[k][j]=v
    return piv
src=HERE/"ILC_SOURCE_INTERVALS.json"
data=json.loads(src.read_text())
# Pinned content hash of just the 16 intervals, with canonical compact JSON.
moment_bytes=json.dumps(data["moments"],separators=(",",":")).encode()
moment_hash=hashlib.sha256(moment_bytes).hexdigest()
expected="49808f64cc42ff2caa74f108a3537551d87361e29ebe1086bcbd494703918d0d"
check("actual_source_binding",moment_hash==expected)
check("actual_source_binding",data["anchor"]=="3249/4" and len(data["moments"])==16)
q0_lo,q0_hi=map(F,data["q0"])
q0_hash=hashlib.sha256(json.dumps(data["q0"],separators=(",",":")).encode()).hexdigest()
check("actual_source_binding",q0_hash=="7d14130bba841ce5867912dd092c6ecdbdb2be185195c5e17387b4126065589f")
check("actual_equilibrium_bounds",q0_lo>F(1,100) and q0_hi>=q0_lo)
height=3*10**12; ar=F(3249,4); br=F(57,2)
x=br/(ar+height**2)
check("actual_equilibrium_bounds",0<x<F(1,2))
check("actual_equilibrium_bounds",(1+2*x)**2*(1-x)>1+x)
check("actual_equilibrium_bounds",2*x<F(634,10**26))
# Strict real-log upper bounds from rational partial exponential sums.
check("actual_equilibrium_bounds",sum(F(30**n,factorial(n)) for n in range(61))>height)
check("actual_equilibrium_bounds",1+1+F(1,2)>2)
r=F(1,32)
tail=F(2,height**5)*(31/(1-r)+r/(1-r)**2)
delta_upper=2*ar/F(1,100)*tail
check("actual_equilibrium_bounds",delta_upper<F(429,10**58))
moms=[IV(*v) for v in data["moments"]]
def Li(p):return sum((IV(c)*moms[i] for i,c in enumerate(p.c)),IV(0))
H=[[moms[i+j] for j in range(8)] for i in range(8)]
M=[[moms[i+j+1]-moms[i+j+2] for j in range(7)] for i in range(7)]
hp=ldl(H,"actual_even_gram_pivots")
mp=ldl(M,"actual_odd_gram_pivots")
# Direct independent word Toeplitz arithmetic as well as exact congruence.
Gactual=[[Li(T[abs(i-j)]) for j in range(-7,8)] for i in range(-7,8)]
gp=ldl(Gactual,"actual_word_gram_pivots")
def power10_lower(q):
    k=0
    if q<=0:raise ValueError(q)
    while q<1:q*=10;k-=1
    while q>=10:q/=10;k+=1
    return k
report={
 "schema":"LTN_1_7_EXACT_REPLAY_V1",
 "status":"PASS_ALGEBRAIC_NECESSITY_AND_FINITE_SOURCE_NOT_RH",
 "counts":counts,"total_assertions":sum(counts.values()),
 "actual_source":{"anchor":"3249/4","s":29,"moments":16,"moment_sha256":moment_hash,
     "source_pinned_ref":data["ref"],"q0_sha256":q0_hash,
     "growth_factor_excess_strict_upper":"6.34e-24",
     "one_return_absolute_energy_excess_strict_upper":"4.29e-56",
     "growth_excess_rational_bound":str(2*x),
     "energy_excess_rational_bound":str(delta_upper),
     "imported_verified_height":height,
     "positive_even_pivots":len(hp),
     "positive_odd_pivots":len(mp),"positive_word_pivots":len(gp),
     "certified_word_radius":7,"certified_word_dimension":15,
     "lower_pivot_powers10":{"even":[power10_lower(z) for z in hp],
                             "odd":[power10_lower(z) for z in mp],
                             "direct_word":[power10_lower(z) for z in gp]},
     "fresh_prime_gamma_evaluation":False},
 "comparison_source":{"a":str(a),"gamma":str(gam),"delta":str(delta),
     "negative_polynomial_coefficients":[rational(i) for i in h.c],
     "negative_signed_curvature":rational(negative),
     "outer_eigenvalue_modulus_squared":rational(growth),
     "per_atom_first_step_excess":rational(8*a*delta*delta/(a+complex_modes[0][0]).norm2()),
     "not_actual_zeta_zeros":True},
 "scope":{"rh_proved":False,"all_order_actual_positivity_proved":False,
          "finite_replay_proves_universal_theorem":False,
          "independent_novelty_review":False}
}
encoded=json.dumps(report,indent=2,sort_keys=True)+"\n"
dst=HERE/"CERTIFICATE.json"
if "--check" in sys.argv:
    if dst.read_text()!=encoded:raise AssertionError("certificate changed")
else:dst.write_text(encoded)
print(json.dumps(report,indent=2,sort_keys=True))
