"""Exact replay of the classical mirror comparison and its limits."""
from itertools import combinations
import sympy as s
from certificate import replay, zero, rejects, require

r, a, ell, t, h, c = s.symbols("r a ell T h c", positive=True)
v, w = s.symbols("v w", real=True)
alpha = (v**2-1)/4


def shape():
    u = s.Symbol("u", real=True)
    pair = s.Matrix([s.exp(v*u), s.exp(-v*u)])
    swap = s.Matrix([[0, 1], [1, 0]])
    zero(pair.subs(u, -u)-swap*pair, "reflection")
    zero(pair[0]*pair[1]-1, "product")
    zero(pair.subs(u, 0)-s.ones(2, 1), "fixed reading")
    zero(pair.diff(u).subs(u, 0)-s.Matrix([v, -v]), "moving diagonal")


def gram():
    x, y = s.symbols("x y")
    H = s.Matrix([[x, y], [y, -x]])
    C = s.Matrix(2, 2, s.symbols("c:4"))  # invertible on the stated domain
    Cp = (s.eye(2)+H)*C/(2*r)
    G = C.T*C
    Gp = Cp.T*C+C.T*Cp
    M = r*C.inv()*(C.T.inv()*Gp).applyfunc(s.cancel)-s.eye(2)
    M = M.applyfunc(s.cancel)
    zero(M-C.inv()*H*C, "normalized Gram")
    zero(s.trace(M*M)/2-x*x-y*y, "shape speed")
    theta = (M+s.eye(2))/(2*r*a)
    zero(theta.det()-(1-x*x-y*y)/(4*r*r*a*a), "transverse product")


def fields_and_probe():
    A, B, scale = [s.Function(n)(r) for n in ("A", "B", "a")]
    L = (A+(B-1)/r)/4
    K = L.diff(r).subs(B.diff(r), -r*A.diff(r))/scale**2
    mass = ell/scale
    zero(K/mass**2-(1-B)/(4*r*r*ell**2), "tidal ratio")
    dot = lambda expr: expr.diff(r)/scale
    zero(dot(dot(scale))/scale-s.diff(s.log(scale), r, 2)/scale**2, "clock")
    zero(2*(dot(mass)/mass)**2-dot(dot(mass))/mass-dot(dot(scale))/scale,
         "inertia")
    sourced = s.exp((r-1)/4)*r**(-s.Rational(1, 4))
    zero(sourced.diff(r)/sourced-(1-1/r)/4, "equal shape with source")


def window():
    # Integrate each half of the triangular kernel using positive endpoints.
    left = s.log(c/(c-h))+(c-h)/c-1
    right = (c+h)/c-1+s.log(c/(c+h))
    zero(left.diff(h)-(1/(c-h)-1/c), "left integral derivative")
    zero(right.diff(h)-(1/c-1/(c+h)), "right integral derivative")
    zero((left+right).subs(h, 0), "empty interval")
    J = 2*s.log(c)-s.log(c-h)-s.log(c+h)
    zero(s.expand_log(left+right, force=True)-J, "normalization")
    logs = [-alpha*s.log(z) for z in (c-h, c, c+h)]
    D = logs[0]+logs[2]-2*logs[1]
    zero(1+4*D/J-v*v, "exact finite recovery")
    # A variable profile with B = 1 + 4 r^2 and log mass = r^2 / 2.
    zero(((c-h)**2+(c+h)**2-2*c**2)/2 -
         2*s.integrate(h-r, (r, 0, h)), "variable speed window")


def vacuum():
    q = [s.cancel(z/(1+alpha)) for z in (alpha, (1+v)/2, (1-v)/2)]
    rates = [z/t for z in q]
    accel = [z.diff(t)+z*z for z in rates]
    zero(sum(accel), "vacuum time Ricci")
    for z in rates:
        zero(z.diff(t)+z*sum(rates), "vacuum spatial Ricci")
    zero(accel[0]-rates[1]*rates[2], "independent tidal check")
    curvature = 4*(sum(z*z for z in accel) +
                   sum((i*j)**2 for i, j in combinations(rates, 2)))
    zero(curvature*t**4-64*(v*v-1)**2/(v*v+3)**3, "curvature")
    zero(accel[0].subs(t, a*r/(1+alpha))+alpha/(a*r)**2, "area clock")


def full_reflection():
    rates = s.symbols("H:3")
    derivatives = s.symbols("D:3")
    rtt = -sum(derivatives)-sum(z*z for z in rates)
    scalar = -rtt+sum(derivatives)+sum(rates)**2
    energy = rtt+scalar/2
    zero(energy-sum(i*j for i, j in combinations(rates, 2)), "constraint")
    zero(energy.subs(dict(zip(rates, (0, w, -w))))+w*w, "full mirror")


def samples():
    return {str(n): {"a0_squared_K": str(-alpha.subs(v, n)),
                     "mass_ratio_at_16": str(16**(-alpha.subs(v, n)))}
            for n in (0, 1, 2)}


def controls():
    def log_probe(momentum):
        require(momentum != 0, "massless mode")
        return s.log(abs(momentum)/a)

    def reject(expr, name):
        return rejects(lambda: zero(expr, name), ArithmeticError, name)

    return [
        reject(alpha.subs(v, 2)-alpha.subs(v, 0), "same diagonal fixes tide"),
        reject(alpha.subs(v, 2), "moving mirror always flat"),
        reject(ell/a-2*ell/a, "probe independent mass"),
        rejects(lambda: log_probe(0), ArithmeticError, "log of zero mass"),
        reject(1-4*alpha.subs(v, 2)-4, "reversed finite difference sign"),
        reject((-w*w).subs(w, 1), "unit speed full mirror in vacuum"),
    ]


if __name__ == "__main__":
    replay("H266", ("H266.md", "winding.tex", "verify_mirror.py"),
           (shape, gram, fields_and_probe, window, vacuum, full_reflection),
           controls, samples)
