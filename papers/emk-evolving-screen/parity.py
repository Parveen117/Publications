"""Exact finite designs for ES-25–30. Use trusted SymPy inputs.

Columns are physical vectors, rows are receiver coordinates. Exact spectral
calculations can be expensive. Unsupported sign or equality tests fail closed.
"""
import sympy as s


def operators(m):
    """m active doublets, positive axes followed by their negative partners."""
    if type(m) is not int or m <= 0:
        raise ValueError("a positive integer multiplicity is required")
    eye = s.eye(m)
    k = s.diag(eye, -eye)
    l = s.zeros(2*m)
    l[m:, :m] = l[:m, m:] = eye
    return k, l, l*k


def _zero(mat):
    return all(s.simplify(x) == 0 for x in mat)


def _frame(x):
    x = s.Matrix(x)
    if not x.rows or x.rows % 2 or not 0 < x.cols <= x.rows:
        raise ValueError("use a nonempty frame in an even-dimensional space")
    if any(a.has(s.Float) or a.free_symbols or a.is_real is not True
           or a.is_finite is not True for a in x):
        raise ValueError("exact finite real entries required")
    if not _zero(x.T*x-s.eye(x.cols)):
        raise ValueError("columns must be orthonormal")
    return x


def losses(x):
    """ES-25–26 squared leakage and both components of the conjugation average."""
    x = _frame(x)
    p = x*x.T
    k, l, r = operators(x.rows//2)
    pk, pl, pr = (u*p*u.T for u in (k, l, r))
    q = (p+pk+pl+pr)/4
    w = (p-pk-pl+pr)/4
    ell = []
    for u in (k, l, r):
        b = (s.eye(x.rows)-p)*u*x
        ell.append(s.simplify(s.trace(b.T*b)))
    return (*ell, q.applyfunc(s.simplify), w.applyfunc(s.simplify))


def menu(turns, epsilon):
    """ES-29 optimal odd design. Angles are rational multiples of pi.

    Returns (largest gap / pi, line angle / pi, gain, worst error).
    A decoder needs the actual signed setting even after menu reduction.
    """
    turns = list(turns)
    if not turns or any(type(t) is not int and not isinstance(t, s.Rational)
                        for t in turns):
        raise ValueError("provide rational multiples of pi")
    if type(epsilon) is not int and not isinstance(epsilon, s.Rational):
        raise ValueError("provide a rational noise radius")
    if epsilon < 0:
        raise ValueError("negative noise radius")
    a = sorted({s.Rational(t) % 1 for t in turns})
    gap, start = max((b-u, u) for u, b in zip(a, a[1:]+[a[0]+1]))
    angle = (start+gap/2-s.Rational(1, 2))/2
    gain = s.sin(s.pi*gap/2)
    return gap, angle, gain, s.Min(1, epsilon/gain)


def _unit(v):
    size = s.simplify(v.dot(v))
    if size.is_positive is not True:
        raise ValueError("cannot certify a positive squared norm")
    return (v/s.sqrt(size)).applyfunc(s.simplify)


def _adapt(a):
    """Block diagonalize the real skew compression in coordinates of H."""
    pairs, kernel = [], []
    for val, multiplicity, vectors in (-a*a).eigenvects():
        if multiplicity != len(vectors):
            raise ValueError("incomplete eigenspace")
        basis = []
        for z in vectors:
            for b in basis:
                z = z - b*b.dot(z)
            if _zero(z):
                continue
            u = _unit(z)
            basis.append(u)
            if val == 0:
                kernel.append(u)
                continue
            if val.is_positive is not True:
                raise ValueError("unresolved spectral sign")
            c = s.sqrt(val)
            v = (a*u/c).applyfunc(s.simplify)
            basis.append(v)
            pairs.append((u, v, c))
        if len(basis) != multiplicity:
            raise ValueError("incomplete orthogonalization")
    if not kernel or len(kernel) % 2 == 0:
        raise ValueError("odd kernel required")
    d = kernel.pop()
    pairs.extend((u, v, s.S.Zero) for u, v in zip(kernel[::2], kernel[1::2]))
    frame = s.Matrix.hstack(*(z for u, v, c in pairs for z in (u, v)), d)
    if frame.cols != a.rows or not _zero(frame.T*frame-s.eye(a.rows)):
        raise ValueError("unresolved adapted frame")
    if not _zero(a*d) or any(not _zero(a*u-c*v) or not _zero(a*v+c*u)
                             for u, v, c in pairs):
        raise ValueError("unresolved skew block")
    return pairs, d


def receiver(x):
    """ES-30. Return the k+1 by 2m fixed encoder for an odd orthonormal frame."""
    x = _frame(x)
    if x.cols % 2 == 0:
        raise ValueError("the one-output extension requires odd rank")
    k, _, r = operators(x.rows//2)
    h = k*x
    a = (h.T*r*h).applyfunc(s.simplify)
    pairs, d = _adapt(a)
    rows = []
    for u, v, c in pairs:
        w = ((h*u-r*h*v)/s.sqrt(2+2*c)).applyfunc(s.simplify)
        rows.extend((w, r*w))
    rows.extend((h*d, r*h*d))
    f = s.Matrix.hstack(*rows).T.applyfunc(s.simplify)
    if not _zero(f*f.T-s.eye(x.cols+1)) or not _zero(f.T*f*r-r*f.T*f):
        raise ValueError("unresolved receiver geometry")
    return f


def decoder(x, f, cosine, sine):
    """Known-angle left inverse in input coordinates. Accepts a symbolic turn."""
    x = _frame(x)
    k, l, _ = operators(x.rows//2)
    c, d = map(s.sympify, (cosine, sine))
    if any(a.has(s.Float) or a.is_real is not True for a in (c, d)):
        raise ValueError("exact real angle coordinates required")
    if s.simplify(c*c+d*d-1) != 0:
        raise ValueError("unit turn required")
    f = _frame(s.Matrix(f).T).T
    if f.cols != x.rows:
        raise ValueError("wrong receiver dimension")
    m = f*(c*k+d*l)*x
    gram = (m.T*m).applyfunc(s.simplify)
    if s.simplify(gram.det()).is_positive is not True:
        raise ValueError("cannot certify injectivity")
    return (gram.inv()*m.T).applyfunc(s.simplify)
