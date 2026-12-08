"""Exact projective mixed D-H cocycle in the H117/H122 reduced chart."""
import sympy as s

x=s.symbols('x',real=True)
f=s.Function('f')(x)
A,G,C,B,q,j=(s.Function(z)(x) for z in ('A','Gamma','C','B','q','j'))
g=s.symbols('g',positive=True)
dA=f*s.diff(A,x)+2*s.diff(f,x)*A
dG=f*s.diff(G,x)+2*s.diff(f,x)*G
dC=f*s.diff(C,x)+2*s.diff(f,x)*C
dB=f*s.diff(B,x)
dq=f*s.diff(q,x)
dj=f*s.diff(j,x)


def vary(F, fields):
    return s.expand(sum(s.diff(F,s.diff(field,x,n))*
                        s.diff(direction,x,n)
                        for field,direction in fields
                        for n in range(4)))


S=lambda a: s.diff(a,x,2)/(2*a)-5*s.diff(a,x)**2/(8*a**2)
W=s.diff(G,x,2)/(2*A)-s.diff(A,x,2)*G/(2*A**2)\
    -5*s.diff(A,x)*s.diff(G,x)/(4*A**2)\
    +5*s.diff(A,x)**2*G/(4*A**3)
T=A*(G/A-g)**3/(24*g)
Wtr=S(C)-S(A)
assert s.simplify(vary(S(A),[(A,dA)])-
                  f*s.diff(S(A),x)-2*s.diff(f,x)*S(A)-
                  s.diff(f,x,3))==0
for expr,fields in ((W,[(A,dA),(G,dG)]),
                    (T,[(A,dA),(G,dG)]),
                    (Wtr,[(A,dA),(C,dC)])):
    assert s.simplify(vary(expr,fields)-f*s.diff(expr,x)-
                      2*s.diff(f,x)*expr)==0
b,ct=s.symbols('b ct')
K=(-S(A)+b*W+T+ct*Wtr)/s.sqrt(A)
assert s.simplify(vary(K,[(A,dA),(G,dG),(C,dC)])-
                  s.diff(f*K,x)+s.diff(f,x,3)/s.sqrt(A))==0
KE=s.sqrt(A)*(B-1)*q
KJ=(B-1)*s.diff(j,x)
for expr,fields in ((KE,[(A,dA),(B,dB),(q,dq)]),
                    (KJ,[(B,dB),(j,dj)])):
    assert s.simplify(vary(expr,fields)-s.diff(f*expr,x))==0
print('delta_f K117 = (f K117)\' - f\'\'\'/sqrt(A)')
print('delta_f KE = (f KE)\'; delta_f KJ = (f KJ)\'')
print('mixed anomaly: {D[f],Ha[N]} - Ha[f N\'] = a integral N f\'\'\'/sqrt(A)')
