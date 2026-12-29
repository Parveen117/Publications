"""A receiver driven by the current field. No past sample enters the API.

The coordinates of W are (x,y,z). The fixed upstream map supplies all
three. The screen chooses its ports from (x,y) only. Port ordering and
signs are part of the experiment. Exact rational inputs, algebraic outputs.
"""
import sympy as sp


def _rational(*args):
    values = tuple(sp.sympify(x) for x in args)
    if any(getattr(x, "is_Rational", None) is not True for x in values):
        raise ValueError("exact rational data required")
    return values


def propagate(current, c=0, s=1):
    """One current-state EMK turn on the first and third coordinates."""
    x, y, z = _rational(*current)
    c, s = _rational(c, s)
    if c*c + s*s != 1:
        raise ValueError("unit pair required")
    return sp.Matrix([c*x - s*z, y, s*x + c*z])


def ports(x, y, gain, along=0, across=1):
    """Two rows in the declared frame. The default realizes the optimum.

    A zero visible vector uses a fixed fallback, not a remembered direction.
    along, across define a constant offset relative to the incident ray.
    """
    x, y, b, d, f = _rational(x, y, gain, along, across)
    if not 0 < b < 1 or d*d + f*f != 1:
        raise ValueError("interior gain and unit partner required")
    r = sp.sqrt(x*x + y*y)
    ex, ey = (x/r, y/r) if r != 0 else (sp.S.One, sp.S.Zero)
    gx, gy = d*ex - f*ey, d*ey + f*ex
    a = sp.sqrt(1-b*b)
    return sp.Matrix([[gy, -gx, 0], [a*gx, a*gy, b]])


def observe(current, gain):
    """Only the two current scalars reach the decoder."""
    x, y, z = _rational(*current)
    return (ports(x, y, gain) * sp.Matrix([x, y, z])).applyfunc(sp.simplify)


def decode(readings, gain):
    """Optimal policy. In the quarter-turn model this estimates previous x."""
    b, = _rational(gain)
    if not 0 < b < 1 or len(readings) != 2:
        raise ValueError("expected two readings and interior gain")
    return sp.sympify(readings[1])/b


def pair_radius(du, df, delta, gain):
    """Exact two-context ambiguity radius for differences in u and offset f.

    None means the two output strips have disjoint noise neighbourhoods.
    """
    du, df, delta, gain = _rational(du, df, delta, gain)
    if delta < 0 or not 0 < gain < 1:
        raise ValueError("invalid error bound or gain")
    room = 4*delta**2 - du**2
    if room < 0:
        return None
    return (abs(df) + sp.sqrt(room))/(2*gain)
