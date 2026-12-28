"""R35 finite-stencil transfer and velocity witnesses for H219."""
from pathlib import Path
import sys

import sympy as sp

block_dir = Path(__file__).resolve().parents[1] / "native-finite-block-cut-trace-approximation"
sys.path.insert(0, str(block_dir))
from signed_block import signed_block


def coefficients(plus, minus, imaginary):
    """Recover the three Laurent coefficients from markers 1, -1 and i."""
    central = (plus+minus)/2
    total = (plus-minus)/2
    difference = (imaginary-central)/sp.I
    return {0: central.applyfunc(sp.expand),
            1: ((total+difference)/2).applyfunc(sp.expand),
            -1: ((total-difference)/2).applyfunc(sp.expand)}


markers = (1, -1, sp.I)
horizontal = {t: coefficients(*(signed_block(s, t) for s in markers)) for t in markers}
stencil = {}
for dx in (-1, 0, 1):
    vertical = coefficients(*(horizontal[t][dx] for t in markers))
    for dy, value in vertical.items():
        stencil[dx, dy] = value

identity = sp.eye(16)
zero = sp.zeros(16)
assert sum(stencil.values(), zero) == identity
for dx in range(-2, 3):
    for dy in range(-2, 3):
        pairs = (matrix.T*stencil[i+dx, j+dy] for (i,j),matrix in stencil.items()
                 if (i+dx,j+dy) in stencil)
        assert sum(pairs, zero) == (identity if (dx,dy) == (0,0) else zero)

carrier = identity[:, 0]
a, b = stencil[-1,-1]*carrier, stencil[0,0]*carrier
assert a.dot(a) == sp.Rational(11, 256)
assert b.dot(b) == sp.Rational(5, 16)
assert a.dot(b) == -sp.Rational(7, 128)
for sign, expected in ((1, 63), (-1, 119)):
    psi = {(0,0):carrier, (1,1):sign*carrier}
    output = {}
    for (x,y), old in psi.items():
        for (dx,dy), matrix in stencil.items():
            site = x+dx, y+dy
            output[site] = output.get(site, sp.zeros(16, 1)) + matrix*old
    transfers = {}
    for r, old in psi.items():
        for (dx,dy), matrix in stencil.items():
            site = r[0]+dx, r[1]+dy
            transfers[r,site] = output[site].dot(matrix*old)
        assert sum(val for (source,_),val in transfers.items() if source == r) == old.dot(old)
    for site, new in output.items():
        assert sum(val for (_,dest),val in transfers.items() if dest == site) == new.dot(new)
    assert output[0,0].dot(output[0,0]) == sp.Rational(expected, 256)
    if sign == 1:
        assert transfers[(1,1),(0,0)] == -sp.Rational(3,256)


def symbol_moment(s, t, axis=None):
    # Integer markers become SymPy integers before the negative powers.
    s, t = sp.sympify(s), sp.sympify(t)
    return sum((matrix * s**d[0] * t**d[1] * (1 if axis is None else d[axis])
                for d, matrix in stencil.items()), zero)


Z = symbol_moment(-1, 1)
A = symbol_moment(1, 1, 0)
V = [Z.H * symbol_moment(-1, 1, axis) for axis in (0, 1)]
assert Z**2 == -identity and A**2 == identity/2
for velocity in V:
    assert velocity.H == velocity
    assert Z.H*velocity*Z == -velocity
assert sp.trace((V[0]-A)**2) == 16
indices = [2,10,13]
assert V[0].extract(indices, indices) == sp.Matrix([[-1,-1,0], [-1,1,0], [0,0,1]])/2
assert V[1].extract(indices, indices) == sp.Matrix([[1,0,0], [0,1,-1], [0,-1,-1]])/4
w = identity[:,2] - 3*identity[:,10] + identity[:,13]
jx, jy = [(w.T*vel*w)[0]/w.dot(w) for vel in V]
assert (jx,jy) == (sp.Rational(15,22),sp.Rational(15,44))
assert (jx+jy)**2/2 > sp.Rational(1,2)
print("H219 passed: signed local margins, two-site coherence and finite-phase interband current.")
