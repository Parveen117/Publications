"""Independent exact nonnull all-smear check for the three added channels."""
import sympy as s

x, eps=s.symbols('x eps',real=True)
k,p0,r0=s.symbols('k p0 r0',positive=True)
c,N,M=(s.Function(name)(x) for name in ('c','N','M'))
g=k*(2*p0-4*r0)
Q0=k*(4*p0*r0-p0**2)
B=1+eps*c
P=p0+r0*eps*c
Q=Q0+eps*(k*(p0**2-2*p0*r0+4*r0**2)*c-s.diff(c,x,2)/k)


def first_response(lapse):
    dA=lapse*k*(2*P/B-4*r0)
    dB=-2*k*lapse*P
    # On u=0, dQ=0 and j=-pi*u/A=0, while dj=-2Q N'-N Q'.
    dK0=dB*Q-(B-1)*Q*dA/2
    dj=-2*Q*s.diff(lapse,x)-lapse*s.diff(Q,x)
    dK1=(B-1)*s.diff(dj,x)
    dKp=dB*s.diff(B,x,2)+(B-1)*(
        s.diff(dB,x,2)-s.diff(dA,x)*s.diff(B,x)/2
        -dA*s.diff(B,x,2)/2)
    return [s.expand(s.diff(q,eps).subs(eps,0)) for q in
            (dK0,dK1,dKp)]


dM=first_response(M)
dN=first_response(N)
F=[s.simplify(N*a-M*b) for a,b in zip(dM,dN)]
W2=N*s.diff(M,x,2)-M*s.diff(N,x,2)
assert s.simplify(F[0])==0
assert s.simplify(F[1]+2*Q0*c*W2)==0
assert s.simplify(F[2]+2*k*p0*c*W2)==0
C=k*p0*(k*p0**2+6*p0-4*r0)/(6*(p0-2*r0))
c1=-k/(6*g)
lam=-(k*p0**2+7*p0-8*r0)/(12*(p0-2*r0))
assert s.simplify(-C-2*Q0*c1-2*k*p0*lam)==0
print('nonnull all-smear response: wave0 = 0; flux = -2Q0*c*W2; transverse = -2k*p0*c*W2')
print('joint lambda:',lam)
