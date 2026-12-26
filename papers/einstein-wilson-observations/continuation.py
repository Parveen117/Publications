"""Finite controls for the shear, column and thermodynamic arguments.

Used by verify.py. All data and operations are rational. The checks concern
the algebraic certificates, not the validity of the analytic limit arguments.
"""

from fractions import Fraction as Q
from itertools import product

ETA = Q(1, 100)
MAX_STEP = Q(1, 100)
RATE = Q(16, 125)
BLOCK = Q(251, 100)
MESSAGE = Q(1, 16)
COST = Q(8, 15)
TAIL = Q(51, 100)
RATIO = Q(7, 5)


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def exact(values):
    need(all(type(x) in (int, Q) for x in values), "rational inputs only")


def shear(scores):
    """Return S11,S22,S33,S12,S13,S23 in the supplied orthonormal frame."""
    scores = tuple(scores)
    exact(scores)
    need(len(scores) == 5, "five signed shape scores required")
    x, y, z, u, v = map(Q, scores)
    return x/3, y/3, -(x+y)/3, (2*z-x-y)/6, (2*u+y)/6, (2*v+x)/6


def observe(tensor):
    """H26 scores with a supplied normal rate H=2B. A trace cancels."""
    tensor = tuple(tensor)
    exact(tensor)
    a, b, c, d, e, f = map(Q, tensor)
    tr = a+b+c
    return tuple(3*x-tr for x in (a, b, (a+b)/2+d, (a+c)/2+e, (b+c)/2+f))


def square(tensor):
    return sum(x*x*(1 if i < 3 else 2) for i, x in enumerate(tensor))


def point_norm_sq(scores, scalar, acceleration_sq):
    exact([scalar, acceleration_sq])
    s2 = square(shear(scores))
    need(acceleration_sq >= 0 and s2 >= scalar, "inconsistent vacuum data")
    return acceleration_sq+Q(3, 2)*s2-Q(1, 2)*scalar


def decay_factor_cap(gamma):
    """Rational upper bound on exp(-alpha) from exp(alpha) >= 1+alpha."""
    exact([gamma])
    need(0 <= gamma < 3, "shift bound is outside G2")
    return 1/(2-Q(gamma, 3))


def convolution(fs, ratio):
    """G2 shell majorant, one application of the geometric history filter."""
    fs = tuple(fs)
    exact([ratio, *fs])
    need(0 <= ratio < 1 and all(f >= 0 for f in fs), "shell assumptions")
    previous = Q(0)
    outputs = []
    for f in fs:
        outputs.append(f+previous)
        previous = f+ratio*previous
    return outputs


def gravity():
    for i in range(5):
        scores = tuple(int(i == k) for k in range(5))
        fitted = shear(scores)
        need(observe(fitted) == scores and sum(fitted[:3]) == 0, "shape basis")
    worst = max(square(shear(v)) for v in product((-1, 1), repeat=5))
    need(worst == Q(23, 9) == square(shear((1, 1, -1, 1, 1))), "sharp corner")
    # Pure dilation is indistinguishable from zero to these five scores.
    flat = (0,)*6
    milne = (1, 1, 1, 0, 0, 0)
    need(observe(flat) == observe(milne) and square(milne) == 3, "volume blindness")
    need(point_norm_sq(observe(milne), -6, 0) == 3, "Milne curvature")
    kasner = (Q(-1, 3), Q(2, 3), Q(2, 3), 0, 0, 0)
    need(square(shear(observe(kasner))) == Q(2, 3), "Kasner shear")
    need(point_norm_sq(observe(kasner), 0, 0) == 1, "Kasner deformation")
    # Check the vacuum trace elimination against a complete integer jet grid.
    grid = 0
    for b in product((-1, 0, 1), repeat=6):
        scalar = square(b)-sum(b[:3])**2
        need(point_norm_sq(observe(b), scalar, 2) == 2+square(b), "constraint elimination")
        grid += 1
    cases = 0
    for gamma in (0, 1, 2, Q(29, 10)):
        ratio = decay_factor_cap(gamma)
        l1 = 1+1/(1-ratio)
        for fs in product((0, 1, 3), repeat=5):
            h = convolution(fs, ratio)
            direct = [fs[j]+sum(fs[i]*ratio**(j-i-1) for i in range(j)) for j in range(5)]
            need(h == direct, "history weights")
            need(sum(y*y for y in h) <= l1*l1*sum(f*f for f in fs), "shell budget")
            cases += 1
    return dict(score_basis=5, noise_vertices=32, sharp_error_squared=worst, trace_grid=grid,
                shell_histories=cases, kasner_shear_squared=Q(2, 3), milne_norm_squared=3)


def exp_cap(x):
    exact([x])
    need(0 <= x < 32, "exponential envelope domain")
    return (1-Q(x, 32))**-32


def block_cost(p, r):
    """The rational upper sum of paired exponential endpoint weights."""
    exact([p, r])
    need(0 <= p < 1 and r >= 1 and p*r < 1, "nonsummable block tail")
    return ((1+r)/(1-p*r)+(1+Q(1, r))/(1-Q(p, r)))/2


def window(step, coefficients):
    """Eligibility only. Face incidences and the Wilson model are external assumptions."""
    coefficients = tuple(coefficients)
    exact([step, *coefficients])
    need(0 < step <= MAX_STEP, "time step outside U1")
    need(all(abs(x) <= ETA for x in coefficients), "coefficient outside U1")
    return RATE


def link_bounds():
    # U2, including the ratio and spherical integration-by-parts constants.
    ratio = Q(3, 2)
    r_min = 1-3*MAX_STEP/4
    need(2*Q(16, 5)*MESSAGE == Q(2, 5), "diameter")
    need(exp_cap(Q(2, 5)) < ratio, "message ratio")
    need(MESSAGE*r_min/ratio == Q(397, 9600) > 4*ETA, "gradient budget")
    need(Q(1, 4)+MESSAGE/2 == Q(9, 32) < COST**2, "variance improvement")
    # U3. n=2,3 use the exponent 500. n>=4 uses exponent 10.
    first = 4*Q(400, 403)**500+9*Q(50, 51)**500
    rest = 16*Q(8, 23)**10+Q(8**10, 5**18)*(1+Q(5, 17))
    diameter = Q(5, 16)
    need(first+rest < diameter**2, "free row series")
    need(first+rest > Q(31, 100)**2, "excessive rounding control")
    perturbed = ratio*diameter/(1+(ratio-1)*diameter)+4*ETA*BLOCK
    need(perturbed == Q(46787, 92500) < TAIL, "tilted diameter")
    need(5*Q(1, 2)+MAX_STEP == BLOCK and exp_cap(RATE*BLOCK) < RATIO, "time envelope")
    b = block_cost(TAIL, RATIO)
    q = 12*COST*ETA*BLOCK*b
    need(b == Q(70560, 12727) and q == Q(7084224, 7954375) < Q(9, 10), "U4 contraction")
    # This same certificate cannot discard the variance improvement.
    need(q/COST > 1, "naive contraction must fail")
    q0 = 12*COST*ETA*BLOCK*2/(1-TAIL)
    seam = 4*ETA*BLOCK/(1-TAIL)
    need(q0 == Q(4016, 6125) < Q(2, 3) and seam == Q(251, 1225), "spatial budget")
    return dict(free_diameter=diameter, conditional_upper=perturbed,
                gradient_margin=MESSAGE*r_min/ratio-4*ETA, rate=RATE,
                paired_blocks=b, weighted_row=q, ordinary_row=q0, deletion_cost=seam)


def temporal_checks():
    # Independent finite sums over clipped left/right tails, with r chosen
    # so each single-step weight is exactly rational.
    rows = 0
    for m in (1, 2, 3, 7, 11, 17, 31):
        z = 1+Q(1, 4*m)
        need(z**m <= RATIO, "test weight")
        budget = m*block_cost(TAIL, z**m)
        for n in (m, 3*m+1, 7*m+2):
            kernel = [TAIL**(abs(t)//m)*z**t for t in range(-n, n+1)]
            prefix = [Q(0)]
            for v in kernel:
                prefix.append(prefix[-1]+v)
            for s in range(n+1):
                # Offsets -s,...,n-s inside an open interval [0,n].
                need(prefix[2*n-s+1]-prefix[n-s] <= budget, "clipped temporal row")
                rows += 1
    return rows


def joint():
    # Exact Neumann support on a line with a single changed boundary.
    q = Q(4016, 6125)
    cost = Q(251, 1225)
    touched = 0
    for length in (3, 6, 12):
        vec = [cost]+[Q(0)]*(length-1)
        totals = vec.copy()
        for k in range(1, 25):
            vec = [q*((vec[i-1] if i else 0)+(vec[i+1] if i+1 < length else 0))/2
                   for i in range(length)]
            for i, x in enumerate(vec):
                need(i <= k or x == 0, "premature boundary influence")
                totals[i] += x
                need(totals[i] <= cost*q**i/(1-q), "buffer error")
                touched += 1
    need(10*RATE == Q(32, 25), "calibrated physical gap")
    return dict(buffer_coordinates=touched, first_buffer=cost/(1-q),
                physical_coefficient=10*RATE, floor=window(Q(1, 100), (-ETA, 0, ETA)))


def generate():
    return {"G": gravity(), "U": {**link_bounds(), "clipped_rows": temporal_checks()}, "J": joint()}
