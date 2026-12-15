"""Outward-rounded three-cut readings. Reuse the H260 field jet and add F=C/sqrt(r)."""
from fractions import Fraction as Q
from math import isqrt
from enclose import UNIT, Box, box, jet, product


def lift_jet(r, state, nu, order):
    series = list(jet(r, state[:6], nu, order))
    u, v = series[:2]
    for i in (6, 8):
        x, y = [state[i]], [state[i+1]]
        dx = dy = box(0)
        for k in range(order):
            dx = (product(u, x, k)+product(v, y, k)-dx)/r
            dy = (product(v, x, k)-product(u, y, k)-dy)/r
            x.append(dx/(2*k+2))
            y.append(dy/(2*k+2))
        series.extend((x, y))
    return series


def advance(r, state, nu, step, order):
    if r.lo < UNIT or step.lo <= 0 or order < 2:
        raise ValueError("invalid step")
    dt = Box(0, step.hi)
    slab = r+dt
    tube = [z+Box(-UNIT//2, UNIT//2) for z in state]
    for start, outer, deriv in zip(state, tube, lift_jet(slab, tube, nu, 1), strict=True):
        if not (start+dt*deriv[1]).inside(outer):
            raise ArithmeticError("exit from Taylor tube")
    base = lift_jet(r, state, nu, order-1)
    remainder = lift_jet(slab, tube, nu, order)
    result = []
    for coeffs, bounds in zip(base, remainder, strict=True):
        end = bounds[order]
        for term in reversed(coeffs):
            end = term+step*end
        result.append(end)
    return tuple(result)


def gram(state):
    x, y, z, w = state[6:]
    det = x*w-y*z
    if not det.lo <= UNIT <= det.hi:
        raise ArithmeticError("lost determinant")
    return x*x+y*y, x*z+y*w, z*z+w*w


def excess(P, R):
    x, y, z = P
    a, b, c = R
    value = (x*c+z*a-2*y*b)/2-1
    return Box(max(0, value.lo), value.hi)


def log_factor(x, terms=16):
    # acosh(1+x)/sqrt(x(2+x)), continued at 0. Alternating integral series.
    if not 0 <= x.lo <= x.hi < UNIT or terms < 1:
        raise ValueError("series outside domain")
    total, term = box(0), box(1)
    for k in range(terms):
        total += term
        term = -term*x*(k+1)/(2*k+3)
    return total+Box(min(0, term.lo), max(0, term.hi))


def sqrt_box(x):
    if x.hi < 0:
        raise ValueError("negative squared norm")
    return Box(isqrt(max(0, x.lo)*UNIT), isqrt(x.hi*UNIT)+1)


def readings(B, C, t):
    # The first cut is the identity with log(a/a_initial)=0.
    I = tuple(map(box, (1, 0, 1)))
    P, R = gram(B), gram(C)
    x, y, z = excess(I, P), excess(P, R), excess(I, R)
    f, g = log_factor(x), log_factor(y)
    turn2 = x*(2+x)*f*f+y*(2+y)*g*g+2*f*g*(x+y+x*y-z)
    scale = box(t*t)
    turn = 2*sqrt_box(turn2)/scale
    response = 4*(C[5]-2*B[5])/scale
    return turn, response


def cut_states(nu, e, t, steps=8, order=16):
    if (type(nu) is not int or type(e) not in (int, Q) or not 0 <= e <= 1
            or type(t) is not Q or t <= 0 or type(steps) is not int or steps < 1):
        raise ValueError("invalid preparation")
    state = tuple(map(box, (0, 0, e, 0, 1, 0, 1, 0, 0, 1)))
    cuts = []
    for start in (Q(1), 1+t):
        step = start*t/steps
        for j in range(steps):
            state = advance(box(start+j*step), state, nu, box(step), order)
        cuts.append(state)
    return cuts


def triangle(nu, e, t, steps=8, order=16):
    return readings(*cut_states(nu, e, t, steps, order), t)
