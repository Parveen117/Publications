"""Exact controls for H220's routed thin slice and weak flux recovery."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product

DIRECTIONS = list(product((-1, 0, 1), repeat=2))


def route_faces(transfers):
    # Keys identify the cell to the left (x) or below (y) each face.
    flux_x, flux_y = defaultdict(F), defaultdict(F)
    for (i, k, dx, dy), value in transfers.items():
        if dx:
            left = i + min(dx, 0)
            flux_x[left, k] += dx*value/2
            flux_x[left, k+dy] += dx*value/2
        if dy:
            below = k + min(dy, 0)
            flux_y[i, below] += dy*value/2
            flux_y[i+dx, below] += dy*value/2
    return flux_x, flux_y


# Signed transfers with both path orientations, self-loops, backward
# edges and diagonals. Integrated signed identities apply to any W.
transfers = {}
outgoing, incoming = defaultdict(F), defaultdict(F)
for i, k in product(range(-2, 3), repeat=2):
    for dx, dy in DIRECTIONS:
        value = F(3*i*k + 5*i*dy - 2*k*dx + 7*dx*dy + 1, 9)
        transfers[i, k, dx, dy] = value
        outgoing[i, k] += value
        incoming[i+dx, k+dy] += value
fx, fy = route_faces(transfers)
for i, k in product(range(-4, 5), repeat=2):
    div = fx[i, k] - fx[i-1, k] + fy[i, k] - fy[i, k-1]
    assert incoming[i, k] - outgoing[i, k] + div == 0

# Constant ledgers reproduce the first signed displacement moment;
# the absolute route weight for each direction is exactly |d_x|.
for dx, dy in DIRECTIONS:
    constant = {(i, k, dx, dy): F(1) for i, k in product(range(-2, 3), repeat=2)}
    fx, fy = route_faces(constant)
    assert fx[0, 0] == dx and fy[0, 0] == dy
    weight = F(0)
    for i, k in product(range(-2, 3), repeat=2):
        sx, _ = route_faces({(i, k, dx, dy): F(1)})
        weight += abs(sx[0, 0])
        if sx[0, 0]:
            assert max(abs(i), abs(k), abs(i+dx), abs(k+dy)) <= 1
    assert weight == abs(dx)

# Discrete scalar tests use the calculated face identity to retain a
# freely chosen n and right-face j, then verify exact dual orientations.
eps = F(2, 7)
phi = {(j, i): F((j+2)**2 - 2*i + i*j, 13)
       for j, i in product(range(-2, 3), range(-3, 3))}
def test(j, i):
    return phi.get((j, i), F(0))


def density(j, i):
    return 7 + (eps*j)**2 + eps**2*i*j/3


def horizontal(j, i):
    return (eps*i)**2 * (1 - eps*j)


def transverse(j, i):
    return -(density(j+1, i) - density(j, i)
             + horizontal(j, i) - horizontal(j, i-1))/eps


grid = list(product(range(-5, 6), repeat=2))
lhs = sum(eps**2 * transverse(j, i)*test(j, i) for j, i in grid)
rhs = sum(eps*(density(j, i)*(test(j, i)-test(j-1, i))
               + horizontal(j, i)*(test(j, i+1)-test(j, i)))
          for j, i in grid)
assert lhs == rhs and lhs != 0

# A quadratic trace control gives K_t=-2ab exactly. The discrete
# flux difference takes the forward temporal midpoint value.
a, b = F(2, 7), -F(3, 11)
def n_test(t):
    return 5 - a*b*t*t


def q_test(t):
    return -(n_test(t+eps) - n_test(t))/eps


for j in range(-5, 6):
    t = j*eps
    assert q_test(t) == 2*a*b*(t+eps/2)
    assert (q_test(t+eps)-q_test(t))/eps == 2*a*b

# Joint limiting exponents using r=s^(1/6), s=theta^(N+1).
# These controls are rational by choosing s as an exact sixth power.
for k in range(1, 8):
    r = F(1, 3**k)
    scale = r**6
    assert scale/r**4 == r**2 and scale/r**5 == r
    assert scale/r < 1

# Noncommuting rational rotations/reflections test the ordered
# telescoping identities used for time differences of the block.
ident = ((F(1), F(0)), (F(0), F(1)))
zero = ((F(0), F(0)), (F(0), F(0)))
Z = ((F(3, 5), -F(4, 5)), (F(4, 5), F(3, 5)))
E = ((F(1), F(0)), (F(0), -F(1)))


def scaled(A, c):
    return tuple(tuple(c*x for x in row) for row in A)


def add(A, B):
    return tuple(tuple(x+y for x, y in zip(ar, br)) for ar, br in zip(A, B))


def sub(A, B):
    return add(A, scaled(B, -1))


def mult(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1))
                       for j in (0, 1)) for i in (0, 1))


def power(A, n):
    value = ident
    for _ in range(n):
        value = mult(value, A)
    return value


Gz, Ge = scaled(sub(Z, ident), 1/eps), scaled(sub(E, ident), 1/eps)
assert mult(Gz, Ge) != mult(Ge, Gz)
for h in (0, 1, 2):
    summed = zero
    for r in range(h):
        term = mult(power(Gz, r), mult(sub(Gz, Ge), power(Ge, h-1-r)))
        summed = add(summed, term)
    assert summed == sub(power(Gz, h), power(Ge, h))
    for j in range(5):
        lhs_mat = sub(mult(power(Gz, h), power(Z, j)),
                      mult(power(Ge, h), power(E, j)))
        rhs_mat = add(mult(power(Gz, h), sub(power(Z, j), power(E, j))),
                      mult(summed, power(E, j)))
        assert lhs_mat == rhs_mat

# Shifted product and mixed product rules for a right-face packet
# with arbitrary real end values. Test backward left and forward time.
def f(j, i):
    return eps**3*j*i*i + F(2, 5)*i


def g(j, i):
    return eps**2*(j*j - i) - F(7, 11)*j


def prod(f, g):
    return lambda j, i: f(j, i)*g(j, i)


def shift(f, dj, di):
    return lambda j, i: f(j+dj, i+di)


def diff(f, dj, di, sign=1):
    return lambda j, i: sign*(f(j+dj, i+di)-f(j, i))/eps


def prod_derivative(f, g, dj, di, sign=1):
    Df, Dg = diff(f, dj, di, sign), diff(g, dj, di, sign)
    Sg = shift(g, dj, di)
    return lambda j, i: Df(j, i)*Sg(j, i) + f(j, i)*Dg(j, i)


fg = prod(f, g)
for j, i in grid:
    for dj, di, sign in [(1, 0, 1), (0, -1, -1)]:
        assert diff(fg, dj, di, sign)(j, i) == prod_derivative(f, g, dj, di, sign)(j, i)
    assert diff(diff(fg, 1, 0), 0, -1, -1)(j, i) == diff(prod_derivative(f, g, 0, -1, -1), 1, 0)(j, i)

# Rational scaling that resolves order-two differences of rounded data.
for k in range(1, 7):
    spacing = F(1, 2**(4*k))
    mesh_budget = spacing**2 * F(1, 3**k)
    assert (2/spacing)**2 * mesh_budget == F(4, 3**k)

print("H220 exact: routed balance, weak derivative signs, noncommuting")
print("modal telescopes, shifted product rules and pointwise scaling pass.")
