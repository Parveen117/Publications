"""Exact general-branch first time curl with a co-moving projective reference."""
import importlib.util
from pathlib import Path
import sympy as s

source = (Path(__file__).resolve().parents[1] /
          'native-null-wave-time-curl' / 'SYMBOLIC_CHECK.py')
if not source.exists():
    source = Path(__file__).resolve().parents[1] / 'qg_h121' / 'SYMBOLIC_CHECK.py'
spec = importlib.util.spec_from_file_location('h121_check', source)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
x, v, p = h.x, h.v, h.p1
M = s.Function('M')(x)


def variation(N, kind='transverse'):
    frame = []
    for item, delta in zip((h.A0, h.B0, h.P0j, h.R0j), h.normal_flow(N)):
        expanded = h.J(item.a.copy())
        for i in range(4):
            expanded.a[i | 4] = delta.a[i]
        frame.append(expanded)
    A, B, P, R = frame
    Q = h.J(h.Q.a.copy())
    dQ = (-2*(s.diff(N,x)*h.Q + N*h.Q.der()/2)/
          h.A0**s.Rational(1,2) + N*h.Q*h.A0.der()/
          h.A0**s.Rational(3,2))
    for i in range(4):
        Q.a[i | 4] = dQ.a[i]
    q = Q/A
    if kind == 'transverse':
        k = (B-1)/A**s.Rational(1, 2) * (
            B.der(2) - A.der()*B.der()/(2*A)
        )
    elif kind == 'wave0':
        k = A**s.Rational(1,2)*(B-1)*q
    elif kind == 'wave1':
        k = (B-1)*q.der()
    elif kind == 'wave2':
        k = (B-1)/A**s.Rational(1,2)*(
            q.der(2)-A.der()*q.der()/(2*A))
    elif kind == 'wave3':
        k = (B-1)**2*q.der()
    elif kind == 'reference':
        Gamma = h.k*(2*A**s.Rational(3,2)*P/B-
                     4*A**s.Rational(1,2)*R)
        cref=A*((B-1)*Gamma/(2*h.k*A**s.Rational(3,2)*P)).exp()
        k = h.S(cref)/A**s.Rational(1,2)
    else:
        raise ValueError(kind)
    return k.a[7]


def curl(kind):
    response = variation(M,kind)
    constant = variation(s.Integer(1),kind)
    ms = s.symbols('m0:6')
    polynomial = s.Poly(s.expand(response.xreplace(dict(zip(
        [s.diff(M, x, i) for i in range(6)], ms
    )))), *ms)
    coeffs = [s.cancel(polynomial.coeff_monomial(m)) for m in ms]
    density = sum((-1)**i*s.diff(coeffs[i],x,i) for i in range(6)) - constant
    density = density.subs({s.diff(p,x,j):-s.diff(v,x,j-1)
                            for j in range(6,0,-1)})
    return s.simplify(density)


if __name__ == '__main__':
    k,P0=s.symbols('k P0',positive=True)
    d=s.symbols('d')
    h.k,h.P0=k,P0
    h.g=h.mk([k*P0,k*d,0,0,0,0,0,0])
    h.bb=-s.Rational(2,3)/h.g
    h.ct=s.Rational(2,3)/h.g
    h.A0=h.mk([1,0,k*P0,k*p-2*v/P0,0,0,0,0])
    h.B0=h.mk([1,0,-2*k*P0,-2*k*p,0,0,0,0])
    h.P0j=h.mk([P0,p,-k*P0**2,-2*k*P0*p+2*v,0,0,0,0])
    h.R0j=h.mk([P0/4,p/4+v/(2*k*P0),k*P0**2/2,k*P0*p,0,0,0,0])
    reference=curl('reference')
    energy=curl('wave0')
    flux_on_null=curl('wave1')
    transverse=curl('transverse')
    assert s.simplify(reference+2*P0*k**2*s.diff(v,x))==0
    assert s.simplify(energy+8*P0*k*s.diff(v,x))==0
    assert s.simplify(flux_on_null+4*P0*k*(
        P0*k*s.diff(v,x)+s.diff(v,x,2)))==0
    assert transverse==0
    old=-k*((4*P0**2*k**2+29*P0*k)*s.diff(v,x)+
            2*s.diff(v,x,2))/3
    cE=-k*(4*k*P0+33)/24
    cJ=-1/(6*P0)
    assert s.simplify(old+reference+cE*energy+cJ*flux_on_null)==0
    print('reference first-time density:',reference,flush=True)
    print('covariant joint first-time null curl: 0',flush=True)
