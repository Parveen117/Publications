"""H260. Stress, oscillator, moments, finite comparison and probe tests."""
from fractions import Fraction as Q
import sympy as s

from certificate import replay, require, zero, rejects
from enclose import ORDER, STEPS, UNIT, trajectory

r, a, h = s.symbols("r a h", positive=True)
n = s.Symbol("n", real=True, nonzero=True)
u, v, c, d, A = s.symbols("u v c d A", real=True)
B = u*u + v*v
L = (A+(B-1)/r)/4
I = s.eye(2)
J = s.Matrix([[0, -1], [1, 0]])
H = s.Matrix([[u, v], [v, -u]])
flow = (-c/2, -d/2, -2*n*d+u*A/r, 2*n*c+v*A/r, (u*c+v*d)/r)


def dr(expr):
    return s.diff(expr, r) + sum(s.diff(expr, z)*dz for z, dz in
                                 zip((u, v, c, d, A), flow, strict=True))


def stress_from_field():
    # Orthonormal frame, C removed. Field rows are cos(theta) f,
    # sin(theta) Jf times the common 1/(a sqrt(2r)).
    x, y, z, t = s.symbols("x y cos_theta sin_theta", real=True)
    g = s.diag(-1, 1, 1, 1)
    F = s.zeros(4)
    F[:2, 2:] = s.Matrix([[z*x, z*y], [-t*y, t*x]])
    F = F - F.T
    raw = F*g*F.T
    stress = (raw-g*s.trace(raw*g)/4)/(2*r*a**2)
    density = (x*x+y*y)*(z*z+t*t)/(4*r*a**2)
    zero(stress[:2, :2] - density*I, "base stress and flux")
    zero(stress[:2, 2:], "transverse flux")
    zero(s.trace(stress*g), "Maxwell trace")
    zero((stress[0, 0]*2*s.pi*a*r).subs(t**2, 1-z**2)
         - s.pi*(x*x+y*y)/(2*a), "integrated energy")


def oscillator_graph():
    # General real lift with nonzero determinant R.
    C = s.Matrix(2, 2, s.symbols("c0:4"))
    R = C.det()
    S = R*(C.T*C).inv()
    zero(S*J*S-J, "unimodular shape")
    zero(J*C.T*J+R*C.inv(), "quarter turn")
    zero(S.inv()*J-J*S, "invariant graph")
    # Strip the common sqrt(2R) factor when differentiating b.
    f = s.Matrix(s.symbols("f0:2"))
    K = (I+H)/(2*R)
    fp = (n*J+H/(2*R))*f
    zero(-(C.T*K.T*J*f+C.T*J*fp-C.T*J*f/(2*R))/n-C.T*f, "potential derivative")
    b = -C.T*J*f/n
    zero(S*C.T*f-n*J*b, "graph normalization")
    zero((b.T*S*b)[0]/(2*R) - f.dot(f)/(2*n**2), "Hamiltonian normalization")
    q = s.Matrix(s.symbols("b0:2"))
    momentum = s.pi*n*J*q
    omega = momentum.jacobian(q).T - momentum.jacobian(q)
    poisson = omega.inv()
    zero(poisson-J/(2*s.pi*n), "induced Poisson bracket")
    energy = s.pi*n**2*(q.T*S*q)[0]/a
    zero(poisson*s.Matrix([energy.diff(z) for z in q]) - n*J*S*q/a,
         "Hamiltonian equations")
    det_map = (n*J*C.inv().T).det()*2*R
    zero(det_map*poisson[0, 1]+n/s.pi, "quadrature commutator coefficient")
    zero((n*J*S/a).det()-n**2/a**2, "frozen oscillator frequency")


def uncertainty_and_flow():
    x, y, z = s.symbols("K11 K22 K12", real=True)
    K = s.Matrix([[x, z], [z, y]])
    gram = K + s.I*h*n*J/(2*s.pi)
    zero((x+y)**2 - (x-y)**2 - 4*z*z - (h*n/s.pi)**2 - 4*gram.det(),
         "uncertainty residual")
    K0 = s.Matrix([[A+c, d], [d, A-c]])/2
    F = n*J + H/(2*r)
    zero(F*J+J*F.T, "preserved commutator")
    zero(K0.applyfunc(dr) - F*K0 - K0*F.T, "moment equations from two quadratures")
    zero(dr(A**2-c**2-d**2), "moment determinant")
    zero(dr(A+B/r)+B/r**2, "total budget")
    zero(dr(v*c-u*d-2*n*B), "oriented invariant")
    zero(dr(dr(B)) - ((c*c+d*d)/2-A*B/r-2*n*(v*c-u*d)), "shear equation")
    zero(dr(L)-(1-B)/(4*r**2), "tidal identity after feedback")


def leading(coefficient=s.Rational(1, 192)):
    # Repeated Lie derivatives of log a via the original five real ODEs.
    e = s.symbols("e", real=True)
    at_start = {r: 1, u: 0, v: 0, d: 0, A: 1, c: e}
    expr = L
    for j in range(1, 5):
        q = expr.subs(at_start)
        target = (1-e**2)*coefficient if j == 4 else 0
        zero((q-q.subs(e, 1))/s.factorial(j)-target, f"area power {j}")
        if j != 4:
            expr = s.expand(dr(expr))


def comparison_constants():
    x, t, delta2 = s.symbols("x t delta2", positive=True)
    bc, bq, ac, aq = s.symbols("bc bq ac aq")
    dB, dA = bc-bq, ac-aq
    forcing = ac**2/2-ac*bc/r-((aq**2-delta2)/2-aq*bq/r)
    zero(forcing - (delta2/2+((ac+aq)/2-bq/r)*dA-ac*dB/r), "forcing split")
    # x^2/(4(1-x^2)) is increasing for 0 < x <= 1/2.
    factor = x**2/(4*(1-x**2))
    zero(factor.diff(x)-x/(2*(1-x*x)**2), "monotone tube factor")
    zero(factor.subs(x, s.Rational(1, 2))-s.Rational(1, 12), "tube endpoint")
    for sign, kernel, expected in [(-1, s.Rational(1, 2), 576), (1, 1, 144)]:
        drive = delta2*(s.Rational(1, 2)+sign*s.Rational(2, 12))
        bound = s.integrate((x-t)*kernel*drive, (t, 0, x))
        weight = 1 if sign == 1 else 1/(1+x)**2
        value = s.integrate((x-t)*weight*bound.subs(x, t)/4, (t, 0, x))
        zero(value-weight*delta2*x**4/expected, "finite bound")


def probe_action():
    ell, lapse, speed, qt, qs = s.symbols("ell lapse speed qt qs", positive=True)
    omega = lapse*ell/a**2
    routh = (-speed**2+a**2*omega**2)/(2*lapse)-ell*omega
    extremum = a*speed/ell
    zero(routh.diff(lapse).subs(lapse, extremum), "lapse equation")
    mass = -routh.subs(lapse, extremum)/speed
    zero(2*s.pi*a*mass-2*s.pi*ell, "mass circumference")
    energy = s.sqrt(qt**2+qs**2+mass**2)
    zero(s.hessian(energy, (qt, qs)).subs({qt: 0, qs: 0})-I/mass,
         "dispersion curvature")
    z = s.Function("z")(r)
    # Scalar wave in the area gauge, zero transverse momentum.
    zero((s.diff(r*z.diff(r), r)+n**2*r*z)/r -
         (z.diff(r, 2)+z.diff(r)/r+n**2*z), "scalar zero transverse channel")


def finite(nu, x, delta2, score):
    if type(nu) is not int or not nu or not 0 < x <= Q(1, 2*abs(nu)):
        raise ValueError("outside the finite window")
    if not 0 < delta2 <= 1:
        raise ValueError("invalid determinant")
    lower = delta2*x**4/(576*(1+x)**2)
    upper = delta2*x**4/144
    left, right = score.endpoints()
    require(lower <= left <= right <= upper, "failed finite comparison")
    return lower, upper


def controls():
    from enclose import box
    return [
        rejects(lambda: leading(s.Rational(1, 96)), ArithmeticError, "doubled quartic coefficient"),
        rejects(lambda: leading(-s.Rational(1, 192)), ArithmeticError, "reversed quartic sign"),
        rejects(lambda: finite(1, Q(1, 2), Q(9, 25), box(0)), ArithmeticError, "no response"),
        rejects(lambda: finite(1, Q(1, 2), Q(9, 25), box(1)), ArithmeticError, "excess response"),
        rejects(lambda: finite(0, Q(1, 2), 1, box(0)), ValueError, "zero source harmonic"),
        rejects(lambda: finite(2, Q(1, 2), 1, box(0)), ValueError, "out-of-window area"),
        rejects(lambda: finite(1, Q(1, 2), 2, box(0)), ValueError, "overlarge determinant"),
    ]


def samples():
    records = []
    for nu in (1, -1, 2, -2, 4):
        xmax = Q(1, 2*abs(nu))
        ref = trajectory(nu, 1, 1+xmax)
        for e0 in (Q(0), Q(4, 5), Q(12, 13), Q(9999, 10000)):
            gap = 1-e0*e0
            q = trajectory(nu, e0, 1+xmax)
            for x in (xmax/2, xmax):
                i = int(x*STEPS)
                diff = q[i][-1] - ref[i][-1]
                low, high = finite(nu, x, gap, diff)
                require(diff.hi-diff.lo < UNIT//10**17, "comparison too wide")
                records.append({"nu": nu, "x": str(x), "E_initial": str(e0),
                                "delta_squared": str(gap), "lower": str(low),
                                "log_circle_difference": diff.decimals(),
                                "upper": str(high)})
    return {"step": f"1/{STEPS}", "order": ORDER, "finite_cases": records}


if __name__ == "__main__":
    replay("H260", ("winding.tex", "verify_exact.py", "enclose.py", "crosscheck.py"),
           (stress_from_field, oscillator_graph, uncertainty_and_flow,
            leading, comparison_constants, probe_action), controls, samples)
