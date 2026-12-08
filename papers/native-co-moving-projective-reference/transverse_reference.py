"""Exact first transverse shape of the co-moving projective reference."""
import importlib.util
from pathlib import Path
import sympy as s

source=(Path(__file__).resolve().parents[1]/'qg_h121'/'SYMBOLIC_CHECK.py')
if not source.exists():
    source=(Path(__file__).resolve().parents[1]/
            'native-null-wave-time-curl'/'SYMBOLIC_CHECK.py')
spec=importlib.util.spec_from_file_location('h121_reference',source)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
x=h.x
k,p0,r0=s.symbols('k p0 r0',positive=True)
c=s.Function('c')(x)
N=s.Function('N')(x);M=s.Function('M')(x)
Q0=k*(4*p0*r0-p0**2)
Q1=k*(p0**2-2*p0*r0+4*r0**2)*c-s.diff(c,x,2)/k
h.k=k
h.A0=h.mk([1,0,0,0,0,0,0,0])
h.B0=h.mk([1,c,0,0,0,0,0,0])
h.P0j=h.mk([p0,r0*c,0,0,0,0,0,0])
h.R0j=h.mk([r0,0,0,0,0,0,0,0])
h.Q=h.mk([Q0,Q1,0,0,0,0,0,0])


def reference_variation(lapse):
    frames=[]
    for value, delta in zip((h.A0,h.B0,h.P0j,h.R0j),
                            h.normal_flow(lapse)):
        z=h.J(value.a.copy())
        for bit in (0,1):z.a[bit|4]=delta.a[bit]
        frames.append(z)
    A,B,P,R=frames
    Gamma=k*(2*A**s.Rational(3,2)*P/B-4*A**s.Rational(1,2)*R)
    C=A*((B-1)*Gamma/(2*k*A**s.Rational(3,2)*P)).exp()
    return (h.S(C)/A**s.Rational(1,2)).a[5]


if __name__=='__main__':
    response=s.expand(N*reference_variation(M)-
                      M*reference_variation(N))
    # The integrand is linear in c and its derivatives. Its Euler derivative
    # is the unique all-smear coefficient modulo a total x-derivative.
    coeffs=[s.cancel(s.diff(response,s.diff(c,x,j))) for j in range(5)]
    Euler=s.simplify(sum((-1)**j*s.diff(coeffs[j],x,j)
                         for j in range(5)))
    W2=N*s.diff(M,x,2)-M*s.diff(N,x,2)
    assert s.simplify(Euler+k*p0*W2/2)==0
    g=k*(2*p0-4*r0)
    C0=k*p0*(k*p0**2+6*p0-4*r0)/(6*(p0-2*r0))
    Q0=k*(4*p0*r0-p0**2)
    cJ=-k/(6*g)
    lam=-(k*p0**2+10*p0-14*r0)/(12*(p0-2*r0))
    assert s.simplify(-C0*W2-2*Q0*cJ*W2-
                      2*k*p0*lam*W2+Euler)==0
    print('Euler profile response:',s.factor(Euler),flush=True)
    print('covariant joint transverse all-smear curl: 0; lambda:',lam)
