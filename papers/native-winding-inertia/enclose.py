"""Validated ODE samples for H259 and H260. Python integers only.

Each endpoint is in units of 10^-60. A Taylor step is accepted only
after a strict first-exit test. No assumed global bound on the solution
or use of the claimed finite comparison in the integrator.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache

UNIT = 10**60
ORDER = 18
STEPS = 32


@dataclass(frozen=True, slots=True)
class Box:
    lo: int
    hi: int

    def __post_init__(self):
        if type(self.lo) is not int or type(self.hi) is not int or self.lo > self.hi:
            raise ValueError("invalid interval")

    def __add__(self, other):
        other = box(other)
        return Box(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if type(other) is int:
            a, b = self.lo * other, self.hi * other
            return Box(min(a, b), max(a, b))
        other = box(other)
        p = (self.lo * other.lo, self.lo * other.hi,
             self.hi * other.lo, self.hi * other.hi)
        return Box(min(p) // UNIT, -(-max(p) // UNIT))

    __rmul__ = __mul__

    def __truediv__(self, d):
        if type(d) is int and d > 0:
            return Box(self.lo // d, -(-self.hi // d))
        d = box(d)
        if d.lo <= 0:
            raise ValueError("division requires a positive denominator")
        bottom = d.lo if self.lo < 0 else d.hi
        top = d.hi if self.hi < 0 else d.lo
        return Box(self.lo * UNIT // bottom, -(-self.hi * UNIT // top))

    def inside(self, outer):
        return outer.lo < self.lo and self.hi < outer.hi

    def endpoints(self):
        return Q(self.lo, UNIT), Q(self.hi, UNIT)

    def decimals(self, places=22):
        """Shorter printed enclosure, also rounded outwards."""
        if not 0 <= places <= 60:
            raise ValueError("invalid output precision")
        scale = 10**(60 - places)

        def fmt(n):
            a, b = divmod(abs(n), 10**places)
            return ("-" if n < 0 else "") + f"{a}.{b:0{places}d}"
        return [fmt(self.lo // scale), fmt(-(-self.hi // scale))]


def box(value):
    if isinstance(value, Box):
        return value
    if type(value) not in (int, Q):
        raise TypeError("only rational input")
    num, den = value.numerator * UNIT, value.denominator
    return Box(num // den, -(-num // den))


def product(u, v, k):
    """Coefficient of z^k in u(z)v(z)."""
    return sum((u[i] * v[k-i] for i in range(k+1)), box(0))


def jet(r, state, nu, order):
    """Taylor coefficients at any enclosed base point for equation (21).

    State = Re p, Im p, Re E, Im E, A, log(a/a_initial).
    If W(z) = F(z)/(r+z), then W_k = (F_k - W_{k-1})/r.
    """
    u, v, c, d, a, y = series = [[value] for value in state]
    ua = va = dot = norm = box(0)
    for k in range(order):
        ua = (product(u, a, k) - ua) / r
        va = (product(v, a, k) - va) / r
        dot = (product(u, c, k) + product(v, d, k) - dot) / r
        norm = (product(u, u, k) + product(v, v, k) - int(k == 0) - norm) / r
        u.append(-c[k] / (2*(k+1)))
        v.append(-d[k] / (2*(k+1)))
        c.append((ua - 2*nu*d[k]) / (k+1))
        d.append((va + 2*nu*c[k]) / (k+1))
        a.append(dot / (k+1))
        y.append((a[k] + norm) / (4*(k+1)))
    return series


def advance(r, state, nu, step, order):
    if not (step.lo > 0 and r.lo >= UNIT and order >= 2):
        raise ValueError("invalid Taylor step")
    dt = Box(0, step.hi)
    slab = r + dt
    tube = [z + Box(-UNIT//2, UNIT//2) for z in state]
    for start, outer, deriv in zip(state, tube, jet(slab, tube, nu, 1), strict=True):
        if not (start + dt*deriv[1]).inside(outer):
            raise ArithmeticError("unverified solution tube")
    base = jet(r, state, nu, order-1)
    remainder = jet(slab, tube, nu, order)
    result = []
    for coeffs, bounds in zip(base, remainder, strict=True):
        end = bounds[order]
        for term in reversed(coeffs):
            end = term + step*end
        result.append(end)
    return tuple(result)


@lru_cache(maxsize=64)
def trajectory(nu, e0, end, steps=STEPS, order=ORDER):
    if type(nu) is not int or type(e0) not in (int, Q) or not 0 <= e0 <= 1:
        raise ValueError("integer winding and normalized real initial E required")
    count = (Q(end) - 1) * steps
    if count <= 0 or count.denominator != 1:
        raise ValueError("endpoint off grid")
    history = [tuple(map(box, (0, 0, e0, 0, 1, 0)))]
    for j in range(int(count)):
        history.append(advance(box(1 + Q(j, steps)), history[-1], nu,
                               box(Q(1, steps)), order))
    return tuple(history)


def log_25_24():
    # 2 atanh(1/49), with a geometric bound on the tail.
    z = Q(1, 49)
    s = sum(2*z**(2*k+1)/(2*k+1) for k in range(18))
    return Box(box(s).lo, box(s + 2*z**37/(37*(1-z*z))).hi)
