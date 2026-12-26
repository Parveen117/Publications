"""Exact finite checks for E, T, S, M, P and the G, U, J extensions.

python3.12 -IB verify.py compares fresh bytes. --emit prints JSON.
The analytic estimates in the papers are separate mathematical proofs.
"""

import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
CERTIFICATE = HERE / "certificate.json"
SPEC = importlib.util.spec_from_file_location("continuation", HERE / "continuation.py")
extension = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(extension)
PAPERS = ("EINSTEIN.md", "SURVIVAL.md", "TRANSFER.md", "PRESSURE.md", "MOMENTS.md",
          "SHEAR.md", "UNIFORM_GAP.md", "JOINT_LIMIT.md")
PAIRS = ((0, 1), (0, 2), (1, 2))
ZERO = (Q(0),) * 9
C_UP = Q(51, 8)


def need(condition, message):
    if not condition:
        raise ValueError(message)


def basis(n, i):
    return tuple(Q(j == i) for j in range(n))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def directions():
    for i in range(3):
        u = basis(3, i)
        yield u
        yield tuple(-x for x in u)
    for i, j in PAIRS:
        yield tuple((3*a + 4*b)/5 for a, b in zip(basis(3, i), basis(3, j)))


def readings(jet):
    need(len(jet) == 9, "nine jet coordinates")
    a, d, b = jet[:3], jet[3:6], jet[6:]
    return tuple(dot(a, u) + dot(d, [t*t for t in u]) +
                 2*dot(b, [u[i]*u[j] for i, j in PAIRS]) for u in directions())


def recover(y):
    need(len(y) == 9, "nine signed readings")
    a = tuple((y[2*i]-y[2*i+1])*Q(1, 2) for i in range(3))
    d = tuple((y[2*i]+y[2*i+1])*Q(1, 2) for i in range(3))
    b = tuple((25*y[6+k] - 15*a[i] - 20*a[j] - 9*d[i] - 16*d[j])*Q(1, 24)
              for k, (i, j) in enumerate(PAIRS))
    return a+d+b


def size2(a):
    return dot(a, a) + dot(a[6:], a[6:])


def link_cap(nhat, dbound, length, error, angle):
    """E2 with upper bounds on reconstructed norm, derivative, and mean row error."""
    need(length > 0 and min(nhat, dbound, error, angle) >= 0, "link inputs")
    need(C_UP*angle < 1, "uncertain link design")
    return (nhat+C_UP*(dbound*length+2*error/length))/(1-C_UP*angle)


def shell_cap(peak, mesh, chart, derivative):
    """peak is the maximum scaled upper reading, chart bounds C_Lambda above."""
    need(0 <= mesh < 1 and min(peak, derivative) >= 0 and chart > 0, "shell inputs")
    return (peak+mesh*chart*derivative)/(1-mesh)


def einstein():
    rays = tuple(directions())
    need(len(set(rays)) == 9 and all(dot(u, u) == 1 for u in rays), "directions")
    for i in range(9):
        b = basis(9, i)
        need(recover(readings(b)) == b, "inverse")
        hidden = recover(b)
        need(readings(hidden) == b and size2(hidden) > 0, "deleted row")
    cross = basis(9, 6)
    need(readings(cross)[:6] == ZERO[:6] and size2(cross) == 2, "axis blindness")
    for u, v in product(rays, repeat=2):
        z = dot(u, v)
        need(2-2*z+2-2*z*z == (2+z)*(2-2*z), "row displacement")
    worst = max(size2(recover(y)) for y in product((-1, 1), repeat=9))
    need(worst == size2(recover((-1, 1)*3+(1,)*3)) == Q(81, 2) < C_UP**2, "corner norm")
    n = link_cap(Q(1, 2), Q(1, 4), Q(1, 8), Q(1, 1024), Q(1, 51))
    need(n == Q(409, 448), "finite link example")
    # Lambda=2 gives C_Lambda^2=24, hence 5 is a safe upper bound.
    u = shell_cap(n, Q(1, 16), Q(5), Q(1, 5))
    need(u*15/16 == n+Q(1, 16), "mesh bound")
    kasner = (Q(-1, 3), Q(2, 3), Q(2, 3))
    need(sum(kasner) == dot(kasner, kasner) == 1, "Kasner exponents")
    for tau in (Q(1), Q(1, 2), Q(1, 4)):
        jet = ZERO[:3]+tuple(v/(2-tau) for v in kasner)+ZERO[:3]
        need(size2(recover(readings(jet))) == 1/(2-tau)**2, "Kasner N")
    # Exact powers for the concentrating graph, not an integration of a spacetime.
    for j in range(1, 14):
        w = Q(1, 2**j)
        need(w**3*(1/w)**3 == 1 and w**3*(1/w)**4 > 1, "critical exponent")
    return dict(inverse_basis=9, deletion_controls=9, error_vertices=512,
                sharp_norm_squared=worst, link_upper=n, shell_upper=u,
                kasner_exponents=kasner, critical_scaling_powers=13)


def mul(a, b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(out)


def moments(atoms, degree):
    need(all(0 <= x <= 1 and w >= 0 for x, w in atoms), "positive contraction required")
    return tuple(sum(w*x**k for x, w in atoms) for k in range(degree+1))


def functional(c, h):
    need(len(c) >= len(h), "missing moments")
    return dot(c[:len(h)], h)


def quotient(c, p):
    d = tuple(x-y for x, y in zip(c, c[1:]))
    h = mul(p, p)
    den = functional(d, h)
    need(den > 0, "null polynomial")
    return functional(d[1:], h)/den


def rejects(c, h, delta):
    need(delta >= 0, "negative noise")
    return functional(c, h) > delta*sum(map(abs, h))


def finite_moments():
    for n in range(1, 17):
        mu = [tuple((Q(j+1, n+2), Q(comb(n, j), 2**(n-1)))
                    for j in range(s, n+1, 2)) for s in (0, 1)]
        a, b = (moments(v, n) for v in mu)
        need(a[:-1] == b[:-1] and a[-1] != b[-1], "finite difference")
        need(mu[0][-1][0] != mu[1][-1][0], "different edges")
        if n == 4:
            even, odd = mu
    c, d = moments(even, 6), moments(odd, 6)
    need(c[4]-d[4] == Q(1, 432), "distinguishing reading")
    p = mul((-Q(1, 6), 1), (-Q(1, 2), 1))
    h = mul(mul((-Q(3, 4), 1), (1, -1)), mul(p, p))
    a, b = functional(c, h), functional(d, h)
    need((a, b) == (Q(1, 11664), -Q(19, 93312)), "moving support scores")
    need(quotient(c, p) == Q(5, 6) and quotient(d, (-Q(1, 3), 1)) == Q(2, 3), "attained edges")
    for mu, val in ((even, a), (odd, b)):
        need(functional(moments(mu+((1, 7),), 6), h) == val, "stationary cancellation")
    norm = max(dot(y, h) for y in product((-1, 1), repeat=len(h)))
    need(norm == sum(map(abs, h)) == Q(343, 32), "dual norm")
    need(a/norm == Q(2, 250047) and not rejects(c, h, a/norm), "strict endpoint")
    # r=0 compression, then restore the unused stationary mass for C0..C2.
    edge = quotient(c, (1,))
    weight = (c[0]-c[1])/(1-edge)
    need(0 < weight < c[0], "residual mass")
    need(moments(((edge, weight), (1, c[0]-weight)), 2) == c[:3], "mass restoration")
    m, x, y = moments(((Q(1, 4), Q(1, 2)), (Q(1, 2), Q(1, 2))), 2)
    u = Q(3, 16)
    need((x-y-u*m)/(Q(1, 4)-u) == Q(1, 2), "contrast equality case")
    return dict(shared=c[:4], fourth_difference=c[4]-d[4], prefix_families=16,
                degree_zero_edge=edge, restored_stationary=c[0]-weight,
                scores=[a, b], dual_norm=norm, noise_vertices=128,
                strict_delta=a/norm, sharp_contrast=x-y)


def gap_window(side, theta, step):
    need(type(side) is int and side >= 4 and 0 <= theta <= Q(1, 100), "YM93 window")
    c = 1+12*side**3*theta
    need(0 < step <= Q(1, 4000)/c**2, "step outside sufficient schedule")
    return Q(1, 2)-32*theta-520*theta**2-256*step*c**2


def transfer():
    # T2. The extreme product of upper bounds is rational. The lower
    # product clips negative factors to zero for large spins.
    count = 0
    for beta in (Q(1, 2), Q(1), Q(7), Q(1000)):
        eps = 2/beta
        for spins in product(range(8), repeat=2):  # twice each spin
            k = sum(Q(j*(j+2), 4) for j in spins)
            xs = [Q(2*l+1, 2)/beta for j in spins for l in range(1, j+1)]
            need(sum(xs) == eps*k, "Casimir normalization")
            for x in xs:
                bound = 1/(1+x)
                need(bound**2+2*x*bound >= 1, "upper comparison polynomial")
            low = prod(max(0, 1-x) for x in xs)
            high = prod(1/(1+x) for x in xs)
            need(1-eps*k <= low <= high <= 1/(1+eps*k), "product bounds")
            for c in (Q(1), Q(16)):
                need(0 <= 1/(c+k/(1+eps*k))-1/(c+k) <= eps, "free resolvent")
            count += 1
    # T3. The rational norm bounds used before minimax.
    need(1/(1-Q(1, 16)) == Q(16, 15), "exponential envelope")
    cost = Q(3, 2)*Q(4, 3)*(1+Q(7, 24))
    conjugation = Q(16, 15)*Q(3, 2)/4
    need(cost == Q(31, 12) and conjugation == Q(2, 5) and cost+conjugation < 3, "shift")
    need(2*Q(16, 15)**2/16 <= 1 and 4*4*8 == 128, "log and inverse")
    tested = []
    for side, theta in product((4, 5, 8, 16, 128), (Q(0), Q(1, 200), Q(1, 100))):
        c = 1+12*side**3*theta
        step = Q(1, 4000)/c**2
        value = gap_window(side, theta, step)
        need(step*c <= Q(1, 32) and value >= Q(8, 125), "T4 schedule")
        tested.append(value)
    return dict(free_modes=count, shifted_cost=cost, conjugation=conjugation,
                gap_cases=len(tested), least_lower=min(tested),
                side5_endpoint_step=Q(1, 4000*16**2))


def quaternion(x, y):
    a, b, c, d = x
    u, v, w, z = y
    return (a*u-b*v-c*w-d*z, a*v+b*u+c*z-d*w,
            a*w-b*z+c*u+d*v, a*z+b*w-c*v+d*u)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def plaquette(links):
    a, b, c, d = links
    return quaternion(quaternion(a, b), inv(quaternion(d, c)))[0]


def band(theta):
    need(theta >= 0, "coupling")
    k2 = (16*theta)**2
    lo, hi = Q(9)/(16+k2), 9+k2
    return lo/4, 4*hi/lo, lo**2/(4*hi)


def survival():
    units = tuple(basis(4, i) for i in range(4)) + (
        (Q(3, 5), Q(4, 5), Q(0), Q(0)), (Q(1, 2),)*4)
    for x in units:
        need(dot(x, x) == 1, "quaternion norm")
    count = 0
    for js in product(range(len(units)), repeat=2):
        links = [units[js[0]], units[js[1]], units[4], units[5]]
        W = plaquette(links)
        grad2 = lap = Q(0)
        for e, x in enumerate(links):
            local = Q(0)
            for i in (1, 2, 3):
                # d/dt x exp(t i/2) at zero. Conjugation is real linear.
                velocity = tuple(a/2 for a in quaternion(x, units[i]))
                changed = links.copy()
                changed[e] = velocity
                local += plaquette(changed)**2
                changed[e] = tuple(-a/4 for a in x)
                lap += plaquette(changed)
            need(local == (1-W*W)/4, "one-link gradient")
            grad2 += local
        need(grad2 == 1-W*W and lap == -3*W, "plaquette energy")
        count += 1
    # Exact zero-coupling Haar second moment by coordinate symmetry.
    need(sum(x[0]**2 for x in units[:4])/4 == Q(1, 4), "free mass")
    for b in (Q(2), Q(13), Q(100)):
        eps = 2/b
        rlo, rhi = 1-Q(3, 2)/b, 1/(1+Q(3, 2)/b)
        # S3-S5 free drift and limiting coefficient of tangent variance.
        need(0 <= 3-(1-rlo**4)/eps <= 3-(1-rhi**4)/eps <= Q(45, 4)/b, "drift")
        need(4/(2*eps*b) == 1 and 8/(eps*b) == 4, "time factors")
    floor = (1-8*Q(1, 100))/4
    retained = floor-Q(4, 25)**2*(1-floor)
    need(retained == Q(13143, 62500) > Q(21, 100), "retained mass")
    need(Q(21, 100)/3*(1-Q(2, 3)) == Q(7, 300), "contrast at 1/4")
    for theta in (Q(0), Q(1, 100), Q(1), Q(100)):
        a, b, mass = band(theta)
        need(0 < a < b and 0 < mass < 1, "finite-coupling band")
        need((9+(16*theta)**2)/b == a and mass*(9+(16*theta)**2) == (2*a)**2,
             "band Cauchy bound")
    return dict(plaquettes=count, small_window_mass=retained, contrast_at_quarter=Q(7, 300),
                all_fixed_theta_example_at_one=band(Q(1)), free_mass=Q(1, 4))


def face(start, i, j, lengths):
    def shifted(k):
        return tuple((x+(m == k)) % lengths[m] for m, x in enumerate(start))
    return ((start, i), (shifted(i), j), (shifted(j), i), (start, j))


def pressure():
    # Enumerate every incident plaquette, then check the slab supersolution
    # for each possible starting time and link direction.
    q = Q(1, 2)
    need(18*Q(1, 36) == q and 1+Q(1, 2) < 1/(1-Q(1, 2)) == 2, "weak exponent example")
    checks = 0
    for t in range(8, 21):
        d = t//2-2
        for extent in (t, 2*t):
            sizes = (extent, 4, 4, 4)
            need(len({s % extent for s in range(-d-1, d+2)}) == 2*d+3, "no slab wrapping")

            def weight(s):
                return q**max(0, d+1-min(s, extent-s))

            for s, i in product(range(-d, d+1), range(4)):
                origin = (s % extent, 0, 0, 0)
                edge = (origin, i)
                adjacent = []
                for j in range(4):
                    if j == i:
                        continue
                    prev = tuple((z-(k == j)) % sizes[k] for k, z in enumerate(origin))
                    for anchor in (origin, prev):
                        square = face(anchor, i, j, sizes)
                        need(edge in square and len(set(square)) == 4, "edge incidence")
                        adjacent.extend(y for y in square if y != edge)
                need(len(adjacent) == 18, "Dobrushin row")
                need(q*sum(weight(y[0][0]) for y in adjacent)/18 <= weight(origin[0]), "slab")
                checks += 1
    # The identity for the total variation chord, at rational ratios.
    for m, b in product(range(2, 11), (Q(1, 2), Q(2, 3), Q(1))):
        high = b*m*m
        need((high-1)*(1-b)/(high-b) <= Q(m-1, m+1), "TV bound")
    return dict(slab_rows=checks, incidence_count=18, pressure_prefactor=2*6*2*4,
                beta_example=Q(1, 36), q_upper=q, admissible_exponent=Q(1, 4))


def generate():
    return {"schema": "einstein-wilson-observations/v2",
            "scope": "Exact finite controls only. Analytic proofs are in the linked papers.",
            "sources_sha256": {n: hashlib.sha256((HERE/n).read_bytes()).hexdigest()
                               for n in (*PAPERS, "SOURCES.md", "verify.py", "test_verify.py", "continuation.py")},
            "E": einstein(), "T": transfer(), "S": survival(),
            "M": finite_moments(), "P": pressure(), **extension.generate()}


def encode(item):
    if isinstance(item, Q):
        return str(item)
    raise TypeError(str(type(item)))


def canonical(result):
    return (json.dumps(result, default=encode, indent=2, sort_keys=True, allow_nan=False)
            + "\n").encode("ascii")


def verify(raw, result):
    need(raw == canonical(result), "certificate bytes differ from fresh computation")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--emit", action="store_true", help="print a fresh record to stdout")
    mode.add_argument("--check", action="store_true", help="compare the committed record (default)")
    args = parser.parse_args()
    result = generate()
    if args.emit:
        print(canonical(result).decode("ascii"), end="")
    else:
        verify(CERTIFICATE.read_bytes(), result)
        print("PASS E T S M P G U J | exact finite checks and source hashes match")


if __name__ == "__main__":
    main()
