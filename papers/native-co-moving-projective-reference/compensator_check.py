"""Canonical shift covariance and flat normal stationarity of the new frame."""
import sympy as s

x=s.symbols('x',real=True)
A,B,P,R,N,f=(s.Function(z)(x) for z in ('A','B','P','R','N','f'))
k=s.symbols('k',positive=True)
dA=f*s.diff(A,x)+2*s.diff(f,x)*A
dB=f*s.diff(B,x)
dP=f*s.diff(P,x)-s.diff(f,x)*P
dR=s.diff(f*R,x)
Gamma=k*(2*A**s.Rational(3,2)*P/B-4*s.sqrt(A)*R)
ratio=Gamma/(2*k*A**s.Rational(3,2)*P)


def vary(expr, fields):
    return sum(s.diff(expr,field)*delta for field,delta in fields)


fields=[(A,dA),(B,dB),(P,dP),(R,dR)]
assert s.simplify(vary(Gamma,fields)-f*s.diff(Gamma,x)-
                  2*s.diff(f,x)*Gamma)==0
assert s.simplify(vary(ratio,fields)-f*s.diff(ratio,x))==0
C=A*s.exp((B-1)*ratio)
dC=C*(dA/A+dB*ratio+(B-1)*vary(ratio,fields))
assert s.simplify(dC-f*s.diff(C,x)-2*s.diff(f,x)*C)==0
normal_A=N*Gamma
normal_B=-2*k*N*s.sqrt(A)*P
normal_log_C_at_flat=normal_A/A+normal_B*ratio.subs(B,1)
assert s.simplify(normal_log_C_at_flat.subs(B,1))==0
print('C_ref is a positive metric-like frame under compact spatial shifts')
print('delta_N C_ref = 0 on B=1 for arbitrary smooth A,P,R,N with P>0')
