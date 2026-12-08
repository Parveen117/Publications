"""First time curl of a covariant transverse response along the H93 null wave."""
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
    A, B, _, _ = frame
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
    for kind in ('transverse','wave0','wave1','wave2','wave3'):
        print(kind, ':',curl(kind),flush=True)
