"""Finite real EMK models for ES-13–18. No gain, accuracy or noise input.

Only the comparison model uses a reference path. It receives the complete
current vector (x,y,z), unlike the measured-vector protocol in present.py.
"""
import sympy as sp

I = sp.eye(2)
K = sp.diag(1, -1)
R = sp.Matrix([[0, -1], [1, 0]])
L = R*K
P = (I+K)/2
N = I-P
A, B = P*R*N, N*R*P
# On W, turn the visible pair backwards for the comparison path.
T = sp.diag(-R, 1)
# Reuse the ES-8 quarter-turn on the (x,z) block for an autonomous trial.
U = sp.Matrix([[0, 0, -1], [0, 1, 0], [1, 0, 0]])
M = T*U*T.T


def _real(*values):
    out = [sp.sympify(val) for val in values]
    if any(x.has(sp.Float) or x.is_real is not True or x.is_finite is not True
           or x.free_symbols for x in out):
        raise ValueError("finite exact real inputs required")
    return out


def next_interval(x, radius, c, s):
    """Extrema on the invariant circle for a turn cI+sR.

    At fixed radius the two endpoints are attainable. Interior points need
    not be. The radius is a condition on the state family, not a tolerance.
    """
    x, radius, c, s = _real(x, radius, c, s)
    if radius < abs(x) or sp.simplify(c*c+s*s-1) != 0:
        raise ValueError("inconsistent radius or turn")
    shift = c*x
    spread = abs(s)*sp.sqrt(radius**2-x**2)
    return shift-spread, shift+spread


def screen(current):
    """Orthogonal complement of the instantaneous reference T w."""
    x, y, z = _real(*current)
    ref = T*sp.Matrix([x,y,z])
    norm2 = sp.simplify(ref.dot(ref))
    if norm2 == 0:
        raise ValueError("zero has no unique normal")
    return sp.eye(3)-ref*ref.T/norm2


def next_screen(q):
    """Closed evolution of a screen on its initialized orbit."""
    return M*q*M.T


def read(current):
    """Calibrated output pair and diagnostics, with no supplied sensitivity."""
    x, y, z = _real(*current)
    rho = sp.sqrt(x*x+y*y)
    if rho == 0:
        raise ValueError("the axial reference gives no signed z reading")
    r = sp.sqrt(rho*rho+z*z)
    h = sp.Matrix([x,y,0])/rho
    q = sp.Matrix([-z*y,z*x,rho*rho])/(rho*r)
    ports = h.row_join(q).T
    out = (ports*sp.Matrix([x,y,z])).applyfunc(sp.simplify)
    return {"ports":ports, "reading":out, "frozen_gain":rho/r,
            "total_gain":(rho/r)**3, "radius":(out[0]-abs(out[1]))/sp.sqrt(2),
            "curvature_xy":z/r**3}


def inverse_z(u, v):
    """Recover the present third coordinate in the open output wedge."""
    u, v = _real(u,v)
    if u <= abs(v):
        raise ValueError("outside the invertible output wedge")
    return sp.simplify(u*v/sp.sqrt(u*u-v*v))


def inverse_bounds(u, v, error):
    """Exact extrema when u is fixed and only v varies in a closed interval."""
    u, v, error = _real(u,v,error)
    if error < 0 or u <= abs(v)+error:
        raise ValueError("need a closed interval strictly inside the wedge")
    return inverse_z(u,v-error), inverse_z(u,v+error)
