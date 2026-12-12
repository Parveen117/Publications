"""H248. Projector-only moving transport and a terminal order witness."""

from collections import Counter
import sys

import sympy as sp

from passenger import (
    BASE, E1, E2, I, PLUS, X, Z, controller, direct_step, passenger,
    projector_loop, receive, response, rotation,
)


if sys.version_info[:2] != (3, 12) or not __debug__:
    raise SystemExit("Use Python 3.12 with assertions enabled")

def check(expr):
    for value in (list(expr) if isinstance(expr, sp.MatrixBase) else [expr]):
        assert sp.trigsimp(sp.simplify(sp.expand(value)), method="fu") == 0, value


def carry(sequence):
    """Keep one previous projector, the passenger and a running map for audit."""
    it = iter(sequence)
    p = next(it)
    v = E1
    t = sp.eye(4)
    for r in it:
        link = direct_step(p, r)
        check(link.T-direct_step(r, p))
        check(link.T*link-sp.eye(4))
        check(r*link-link*p)
        # The positive factor in the polar decomposition has eigenvalues
        # 1 on the stationary plane and 1/2 on the turning plane.
        b = r*p+(sp.eye(4)-r)*(sp.eye(4)-p)
        check(link.T*b-sp.eye(4)+2*(r-p)**2/3)
        v, t = (link*v).applyfunc(sp.expand), (link*t).applyfunc(sp.expand)
        check(r*v-v)
        check(v.dot(v)-1)
        check(r*t-t*BASE)
        check(sp.trace(p*r)-sp.Rational(5, 4))
        p = r
    return v, t


def edges(path):
    return Counter((sp.ImmutableMatrix(a), sp.ImmutableMatrix(b))
                   for a, b in zip(path, path[1:]))


def verify_trip():
    a = list(projector_loop(0))
    b = list(projector_loop(sp.pi/4))
    ab, ba = a+b[1:], b+a[1:]
    assert len(ab) == len(ba) == 7 and edges(ab) == edges(ba)
    check(a[0]-BASE)
    check(b[-1]-BASE)
    for path, angle in [(a, 0), (b, sp.pi/4)]:
        for p in path:
            check(p*p-p)
            check(p.T-p)
        _, t = carry(path)
        check(t-sp.kronecker_product(I, response(angle)))
    v1, u1 = carry(ab)
    v2, u2 = carry(ba)
    check(v1-PLUS)
    for word, expected in [("AB", 1), ("BA", 0)]:
        out = passenger(controller(iter(word), sp.pi/4))
        check(receive(out)-expected)
    check(v1.dot(v2))
    check(PLUS.dot(v1)**2-1)
    check(PLUS.dot(v2)**2)
    check(sp.trace(u1)-sp.trace(u2))
    # A detector carried by the same transport loses the difference.
    for u, v in [(u1,v1), (u2,v2)]:
        check((u*PLUS).dot(v)**2-sp.Rational(1, 2))
    print("PASS H248 six directed steps, zero defect and fixed versus carried detector")


def verify_blindness():
    a, b = (list(projector_loop(t)) for t in [0, sp.pi/4])
    # The two longer histories have the same edge counts AND the same map.
    p = a+a[1:]+b[1:]+b[1:]
    q = a+b[1:]+b[1:]+a[1:]
    assert p != q and edges(p) == edges(q)
    for path in [p,q]:
        check(carry(path)[1]-sp.eye(4))
    # Replacing polar links by projections loses norm on the active axis.
    y = E2
    for cut in a[1:]:
        y = (cut*y).applyfunc(sp.expand)
    check(y+E2/8)
    check(y.dot(y)-sp.Rational(1,64))
    print("PASS H248 collision of distinct words and lossy projection control")


def verify_angles():
    d = sp.symbols("delta", real=True)
    c, w = sp.cos(d), sp.sin(d)
    f, g = response(d)*Z, Z*response(d)
    check(f-rotation(d))
    check(g-rotation(-d))
    check((f-g).T*(f-g)-4*w**2*I)
    v = f[:,0]
    r = g[:,0]
    check((v.T*X*v)[0]-2*c*w)
    check((v.T*Z*v)[0]-(1-2*w**2))
    check(v*v.T-r*r.T-2*c*w*X)
    check((v.T*X*v)[0]**2+(v.T*Z*v)[0]**2-1)
    check(8*(v.T*X*v)[0]-2*sp.diff(4*w**2, d))
    check(rotation(sp.pi/3)**3+I)
    # In three real dimensions a rotation through pi about this axis
    # implements the required endpoint, but its lift reverses sign.
    axis = sp.Matrix([sp.cos(d/2), sp.sin(d/2), 0])
    check(2*axis*axis.T-sp.eye(3)-sp.diag(response(d),-1))
    check(axis.subs(d,2*sp.pi)+axis.subs(d,0))
    print("PASS H248 angle law, terminal contrast, H246 inference and lift endpoints")


if __name__ == "__main__":
    verify_angles()
    verify_trip()
    verify_blindness()
