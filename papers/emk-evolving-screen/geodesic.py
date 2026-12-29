"""ES-37–42. Exact relation paths, contact observables and deviation.

Use trusted Python integers and exact SymPy inputs. Raw records have two
real columns. Vectors in the centered carrier are complex columns, in an
orthonormal basis (the full centered embedding works as well).
"""
import importlib.util
from pathlib import Path

import sympy as s


def _load_source():
    spec = importlib.util.spec_from_file_location("orientation", Path(__file__).with_name("orientation.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


source = _load_source()


def _real(x):
    x = s.sympify(x)
    if (not isinstance(x,s.Expr) or x.has(s.Float) or x.free_symbols
            or x.is_real is not True or x.is_finite is not True):
        raise ValueError("finite exact real required")
    return x


def _nonnegative(x):
    x = s.simplify(x)
    if x.is_nonnegative is not True:
        raise ValueError("negative or unresolved comparison")
    return x


def _vector(x):
    x = s.Matrix(x)
    if x.cols != 1 or x.rows < 2 or any(t.has(s.Float) or t.free_symbols
                                      or t.is_finite is not True for t in x):
        raise ValueError("finite exact column required")
    return x


def _h(x,y):
    if x.shape != y.shape:
        raise ValueError("incompatible vectors")
    return s.simplify((x.H*y)[0])


def _unit(x):
    x = _vector(x)
    if _h(x,x) != 1:
        raise ValueError("unit vector required")
    return x


def _tangent(n,x):
    x = _vector(x)
    if _h(n,x) != 0:
        raise ValueError("horizontal vector required")
    return x


def lift(z):
    """Normalize and center the two-coordinate records of ES-31."""
    w,mass = source.center(z)
    return ((w[:,0]+s.I*w[:,1])/s.sqrt(mass)).applyfunc(s.simplify)


def overlap2(a,b):
    h = _h(_unit(a),_unit(b))
    return s.simplify(h*s.conjugate(h))


def arc(a,b):
    """Shortest ray length and initial unit direction. Return None at zero length."""
    a,b = _unit(a),_unit(b)
    h = _h(a,b)
    if h == 0:
        raise ValueError("orthogonal endpoints require a phase choice")
    c = s.sqrt(s.simplify(h*s.conjugate(h)))
    if c == 1:
        return s.S.Zero,None
    if c.is_positive is not True or (1-c).is_positive is not True:
        raise ValueError("cannot certify a unique short arc")
    target = b*s.conjugate(h)/c
    u = ((target-c*a)/s.sqrt(1-c*c)).applyfunc(s.simplify)
    return s.acos(c),_tangent(a,_unit(u))


def free(n,velocity,t):
    """Horizontal representative of the geodesic at affine parameter t."""
    n,t = _unit(n),_real(t)
    v = _tangent(n,velocity)
    speed = s.sqrt(_h(v,v))
    if speed == 0:
        return n
    if speed.is_positive is not True:
        raise ValueError("unresolved speed")
    return (n*s.cos(speed*t)+v*s.sin(speed*t)/speed).applyfunc(s.simplify)


def deviation(n,velocity,separation):
    """Return -R(W,T)T. Add the drive gradient separately for forced histories."""
    n = _unit(n)
    v,w = _tangent(n,velocity),_tangent(n,separation)
    return (-_h(v,v)*w+s.re(_h(w,v))*v-3*s.re(_h(w,s.I*v))*s.I*v).applyfunc(s.simplify)


def section(n,x,y):
    """Independent horizontal probe calculation for the canonical connection."""
    n = _unit(n)
    x,y = _tangent(n,x),_tangent(n,y)
    h = _h(x,y)
    delta = _nonnegative(_h(x,x)*_h(y,y)-s.re(h)**2)
    c = s.simplify(2*s.im(h))
    if delta == 0:
        return {"C":c,"delta":delta,"K":None,"contraction":s.S.Zero}
    if delta.is_positive is not True:
        raise ValueError("unresolved tangent rank")
    contraction = s.simplify(-s.re(_h(y,deviation(n,x,y))))
    return {"C":c,"delta":delta,"K":s.simplify(contraction/delta),
            "contraction":contraction}


def driven(z,i,j):
    """Initial unit representative, velocity, drive acceleration and contrast share."""
    n = lift(z)
    d = source.edge(n.rows,i,j)
    p = _real(_h(n,d*n))
    velocity = (s.I*(d*n-p*n)).applyfunc(s.simplify)
    return n,velocity,((1-2*p)*s.I*velocity).applyfunc(s.simplify),p


def acquire(z,i=0,j=1,k=2):
    """Obtain (p,q,q_plus,q_minus) from centered raw records. No AC intervention."""
    w,mass = source.center(z)
    if len({i,j,k}) < 3:
        raise ValueError("three distinct roles required")
    e,f = source.edge(w.rows,i,j),source.edge(w.rows,j,k)

    def share(x,d):
        return s.simplify(s.trace(x.T*d*x)/mass)

    return (share(w,e),share(w,f),share(source.contact(w,i,j,1),f),
            share(source.contact(w,i,j,-1),f))


def infer(roles,p,q,q_plus,q_minus):
    """Exact consistency, curvature and -g(Y,D²W) for initial X,Y in ES-41."""
    if type(roles) is not int or roles < 3:
        raise ValueError("at least three roles required")
    p,q,qp,qm = map(_real,(p,q,q_plus,q_minus))
    r,c = s.simplify(qp+qm-q),s.simplify((qp-qm)/2)
    for x in (p,q,r,qp,qm):
        _nonnegative(x)
        _nonnegative(1-x)
    outside = _nonnegative(1-2*(p+q+r)/3)
    if roles == 3 and outside != 0:
        raise ValueError("no centered complement with just three roles")
    if s.simplify(c*c-p*q+(p+q-r)**2/4) != 0:
        raise ValueError("incompatible signed area and squared gaps")
    delta = _nonnegative((c*c+3*p*q*outside)/4)
    response = s.simplify(delta+3*c*c/4)
    if delta != 0 and delta.is_positive is not True:
        raise ValueError("unresolved tangent rank")
    return {"r":r,"C":c,"outside":outside,"delta":delta,
            "K":None if delta == 0 else s.simplify(response/delta),
            "contraction":response}


def prepare(roles,p,q,q_plus,q_minus):
    """Realize one compatible centered input with M=1, using roles 0,1,2."""
    record = infer(roles,p,q,q_plus,q_minus)
    p,q = _real(p),_real(q)
    if p == 0:
        u,v = [0,0],[s.sqrt(2*q),0]
    elif p.is_positive is True:
        size = s.sqrt(2*p)
        u,v = [size,0],[(p+q-record["r"])/size,2*record["C"]/size]
    else:
        raise ValueError("unresolved AB gap")
    triple = s.Matrix([u,[0,0],v])
    z = s.zeros(roles,2)
    z[:3,:] = triple-s.ones(3)*triple/3
    if roles > 3:
        z[:4,0] += s.Matrix([1,1,1,-3])*s.sqrt(record["outside"]/12)
    return z.applyfunc(s.simplify)


def acceleration_bounds(f1,f2,eps1=0,eps2=0):
    """Sharp bounds on squared contact acceleration given overlap intervals."""
    f1,f2,e1,e2 = map(_real,(f1,f2,eps1,eps2))
    _nonnegative(e1)
    _nonnegative(e2)
    lo = s.Max(0,f2-e2,2*(f1-e1)-1)
    hi = s.Min(1,f2+e2,2*(f1+e1)-1)
    if s.simplify(hi-lo).is_nonnegative is not True:
        raise ValueError("no certified common contact interval")
    def cost(b):
        return b*(1-b)/4
    peak = s.Max(lo,s.Min(hi,s.Rational(1,2)))
    return s.Min(cost(lo),cost(hi)),cost(peak)
