"""Exact collective orientation operations for ES-31–36.

Rows of z contain the two real coordinates of each role. Role indices start
at zero. Use trusted, finite, exact SymPy or integer inputs, with no floats.
"""
from itertools import combinations

import sympy as s


def _real(value):
    x = s.sympify(value)
    if (not isinstance(x, s.Expr) or x.free_symbols or x.has(s.Float)
            or x.is_real is not True or x.is_finite is not True):
        raise ValueError("finite exact real scalar required")
    return x


def _rows(z, least=2):
    z = s.Matrix(z)
    if z.cols != 2 or z.rows < least:
        raise ValueError("one two-coordinate row per role required")
    return z.applyfunc(_real)


def _zero(matrix):
    return all(s.simplify(x) == 0 for x in matrix)


def edge(m, a, b):
    """Orthoprojector onto the difference in role space."""
    if (any(type(j) is not int for j in (m,a,b)) or m < 2 or a == b
            or not 0 <= a < m or not 0 <= b < m):
        raise ValueError("distinct roles in range required")
    d = s.eye(m)[:, a] - s.eye(m)[:, b]
    return d*d.T/2


def contact(z, a, b, sign=1):
    """One IF-1 contact. Preserve the common record and turn the contrast."""
    z = _rows(z)
    if type(sign) is not int or sign not in (-1,1):
        raise ValueError("signed quarter-turn required")
    r = s.Matrix([[0,-1],[1,0]])
    return z + edge(z.rows,a,b)*z*(sign*r.T-s.eye(2))


def center(z):
    z = _rows(z)
    w = z - s.ones(z.rows,z.rows)*z/z.rows
    mass = s.simplify(s.trace(w.T*w))
    if mass.is_positive is not True:
        raise ValueError("a nonzero centered preparation is required")
    return w, mass


def plane(z):
    """Rank-one complex projector, equivalently a real oriented two-plane."""
    w, mass = center(z)
    x = w[:,0] + s.I*w[:,1]
    return (x*x.H/mass).applyfunc(s.simplify)


def align(marker, next_plane):
    """Normalize the projection of an incoming unit axis onto a ray."""
    v, p = s.Matrix(marker), s.Matrix(next_plane)
    if v.cols != 1 or v.rows < 1 or p.shape != (v.rows,v.rows):
        raise ValueError("incompatible axis and screen")
    if any(a.has(s.Float) or a.free_symbols or a.is_finite is not True
           for a in list(v)+list(p)):
        raise ValueError("finite exact entries required")
    if (not _zero(p-p.H) or not _zero(p*p-p) or s.simplify(s.trace(p)-1) != 0
            or s.simplify((v.H*v)[0]-1) != 0):
        raise ValueError("unit axis and orthogonal rank-one screen required")
    u = (p*v).applyfunc(s.simplify)
    gain2 = s.simplify((u.H*u)[0])
    if gain2.is_positive is not True:
        raise ValueError("no certified nonzero overlap")
    return (u/s.sqrt(gain2)).applyfunc(s.simplify)


def _gap(z,a,b):
    u = z[a,:]-z[b,:]
    return u.dot(u)


def observe(z):
    """Acquire (p,q,C) by two signed interventions on copies of one triple."""
    z = _rows(z)
    if z.rows != 3:
        raise ValueError("exactly three roles required")
    _, mass = center(z)
    gp, gm = (_gap(contact(z,0,1,sign),1,2) for sign in (1,-1))
    return tuple(map(s.simplify, (_gap(z,0,1)/(2*mass),
                                  _gap(z,1,2)/(2*mass), (gp-gm)/(4*mass))))


def _base(p):
    return (3-2*p)/4


def _reading(values):
    p,q,c = map(_real,values)
    if (p.is_nonnegative is not True or (1-p).is_nonnegative is not True
            or s.simplify((_base(p)-q)**2+c*c-3*p*(1-p)/4) != 0):
        raise ValueError("outside the exact three-role surface")
    return p,q,c


def advance(values, pair, sign=1):
    """Update only the three measured scalars. No source coordinates used."""
    p,q,c = _reading(values)
    if pair not in ("AB","BC") or type(sign) is not int or sign not in (-1,1):
        raise ValueError("use AB or BC and a sign")
    if pair == "AB":
        new = (p, _base(p)+sign*c, sign*(_base(p)-q))
    else:
        new = (_base(q)-sign*c, q, sign*(p-_base(q)))
    return tuple(map(s.simplify,new))


def recover_plane(values):
    """Recover the static screen in role coordinates, including both poles."""
    p,q,c = _reading(values)
    h = 2*(_base(p)-q+s.I*c)/s.sqrt(3)
    basis = s.Matrix.hstack(s.Matrix([1,1,-2])/s.sqrt(6), s.Matrix([1,-1,0])/s.sqrt(2))
    return (basis*s.Matrix([[1-p,s.conjugate(h)],[h,p]])*basis.T).applyfunc(s.simplify)


def carry(values, marker, pair, sign=1):
    """One operation using only a measured triple and an initialized axis."""
    v = s.Matrix(marker)
    p = recover_plane(values)
    if v.shape != (3,1) or not _zero(p*v-v):
        raise ValueError("axis must belong to the incoming plane")
    new = advance(values,pair,sign)
    return new, align(v,recover_plane(new))


def gap_bounds(positive, negative, plus_error=0, minus_error=0):
    """Enclose signed determinant and IF-10 potential from measured squared gaps."""
    gp,gm,ep,em = map(_real,(positive, negative, plus_error, minus_error))
    if any(x.is_nonnegative is not True for x in (ep,em,gp+ep,gm+em)):
        raise ValueError("inconsistent squared gap or uncertainty")
    d, rad = (gp-gm)/2, (ep+em)/2
    return ((d-rad,d+rad), (s.Max(0,abs(d)-rad)**2/2,(abs(d)+rad)**2/2))


def collective(z):
    """Sum one squared component per unordered triple and its Gram equivalent."""
    w, mass = center(_rows(z,3))
    total = s.S.Zero
    for i,j,k in combinations(range(w.rows),3):
        area = s.Matrix.vstack(w[i,:]-w[j,:],w[k,:]-w[j,:]).det()
        total += area**2
    return s.simplify(total/(4*mass**2)), s.simplify(w.rows*(w.T*w).det()/(4*mass**2))


def four_cut(p, sign=1):
    """Return (cosine,sine) of the closest-axis marker after four identical visits."""
    p = _real(p)
    if (p.is_nonnegative is not True or (1-p).is_nonnegative is not True
            or type(sign) is not int or sign not in (-1,1)):
        raise ValueError("contrast share in [0,1] and sign required")
    a,b = 1-p, -sign*p
    den = (a*a+b*b)**2
    return s.simplify((a**4-6*a*a*b*b+b**4)/den), s.simplify(4*a*b*(a*a-b*b)/den)
