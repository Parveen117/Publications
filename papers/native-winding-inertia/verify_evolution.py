"""H263. Computable checks for the finite bound in the marked evolution."""
from functools import lru_cache
from math import factorial

import sympy as s

from certificate import require, zero, rejects, replay
from radial import (R, z, W2, WEIGHTS, ZERO, coeff, get, trial, lap, matter,
                    channel_norm, bell_probability, integrated_defect, residual)

ETA = R(206, 100000)
PAIR = (R(669, 100000), R(739, 100000))
BELL = (R(577, 1000), R(584, 1000))
CUT = R(43, 80)
BIAS = R(1, 160)
COUNT = 4096


def radial_operator():
    # Differentiate the unstripped polar expression with symbolic k.
    t = z+1
    k = s.Symbol("k", integer=True, nonnegative=True)
    p = s.Function("p")(z)
    # Logarithmic derivative of exp(-z) * (t^2-1)^(k/2).
    a = -1+k*t/(t*t-1)
    raw = ((t*t-1)*(p.diff(z, 2)+2*a*p.diff(z)+(a.diff(z)+a*a)*p)
           + 2*t*(p.diff(z)+a*p) - k*k*p/(t*t-1))
    expected = ((t*t-1)*(p.diff(z, 2)-2*p.diff(z)+p)
                +2*(k+1)*t*(p.diff(z)-p)+k*(k+1)*p)
    zero(raw-expected, "conjugated radial action")
    for j in range(len(WEIGHTS)+1):
        probe = W2 + j
        direct = expected.subs({k: j, p: probe.as_expr()}).doit()
        zero(direct-lap(j, probe).as_expr(), "implemented radial action")
        # Ladder multipliers after pulling out sqrt((2j)!).
        zero(s.factorial(2*j+2)/s.factorial(2*j)-2*(j+1)*(2*j+1), "lowering")
    zero(channel_norm(1, coeff(1)[1])-R(3, 4), "H262 leading pair norm")
    zero(sum(channel_norm(j, p) for j, p in enumerate(coeff(1)))-R(317, 200),
         "H262 generator norm")
    require(matter(coeff(0), 1) == -R(1, 2)*coeff(0)[0], "pair coupling")


def time_recurrence():
    # With unit weights every residual coefficient below degree nine must vanish.
    degree = len(WEIGHTS)-1
    test = residual((1,)*(degree+1))
    require(all(p.is_zero for row in test[:degree] for p in row), "Taylor cancellations")
    require(not test[-1][-2].is_zero, "highest leaked occupation must be included")
    require(trial(WEIGHTS, 0)[0] == coeff(0)[0] and
            all(p.is_zero for p in trial(WEIGHTS, 0)[1:]), "initial condition")


def legendre_defect(rows):
    # Second exact integration. Shifted Legendre channels are orthogonal on [0,1].
    total = s.S.Zero
    for m in range(len(rows)):
        for k in range(len(rows[-1])):
            moment = sum((R(factorial(j)**2, factorial(j-m)*factorial(j+m+1))
                          * get(rows[j], k) for j in range(m, len(rows))), ZERO)
            if not moment.is_zero:
                total += (2*m+1)*channel_norm(k, moment)
    return total


@lru_cache(None)
def defect():
    rows = residual()
    exact = integrated_defect(rows)
    zero(exact-legendre_defect(rows), "two integrations of the entire residual")
    require(0 < exact < ETA**2, "evolution error")
    return exact


def bracket(lower, upper, claim, eta=ETA):
    # Prove sqrt(lower)-eta > sqrt(claim[0]) and
    # sqrt(upper)+eta < sqrt(claim[1]) with rational comparisons.
    a, b = claim
    require(0 < lower <= upper and 0 < a < b < 1 and eta > 0, "probability inputs")
    left = lower-a-eta**2
    right = b-upper-eta**2
    require(left > 0 and left**2 > 4*a*eta**2, "lower endpoint unjustified")
    require(right > 0 and right**2 > 4*upper*eta**2, "upper endpoint unjustified")


@lru_cache(None)
def projections():
    state = trial(WEIGHTS)
    p = channel_norm(1, state[1])
    f = bell_probability(state)
    # Rational bounds on the only radical.
    low, high = R(17320508, 10**7), R(17320509, 10**7)
    require(low**2 < 3 < high**2, "sqrt(3) bounds")
    fl, fh = [f.subs(s.sqrt(3), v) for v in (low, high)]
    require(fl.is_Rational and fh.is_Rational and fl < fh, "positive radical slope")
    return p, fl, fh


def finite_bounds():
    defect()
    p, fl, fh = projections()
    bracket(p, p, PAIR)
    bracket(fl, fh, BELL)
    require(R(1, 500) < PAIR[0] < PAIR[1] < R(1, 64), "H262 inclusion")


def logical_projector():
    # Local basis index two represents leakage. Those events score zero.
    P = s.diag(1, 1, 0)
    X = s.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    Y = s.Matrix([[0, -s.I, 0], [s.I, 0, 0], [0, 0, 0]])
    Z = s.diag(1, -1, 0)
    kron = s.kronecker_product
    op = (kron(P, P)+kron(Z, Z)+kron(X, X)-kron(Y, Y))/4
    target = s.zeros(9, 1)
    target[0] = target[4] = 1/s.sqrt(2)
    zero(op-target*target.H, "unconditional Bell projector")
    zero(op*op-op, "projector")
    zero(op[0, 0]-R(1, 2), "saturating product")
    require(all(op[i, i] == 0 for i in (2, 5, 6, 7, 8)), "leakage retained")


def sampling():
    margin = R(1, 32)
    require(CUT-R(1, 2)-BIAS >= margin and BELL[0]-CUT-BIAS >= margin, "bias budget")
    exponent = 2*COUNT*margin**2/(3*R(1, 2)**2)
    require(exponent > 10 and R(8, 3)**10 > 10000, "one-sided tail")


def controls():
    p, fl, fh = projections()
    return [
        rejects(lambda: bracket(p, p, (R(7, 1000), PAIR[1])),
                ArithmeticError, "overconfident pair lower bound"),
        rejects(lambda: bracket(p, p, (PAIR[0], R(72, 10000))),
                ArithmeticError, "overconfident pair upper bound"),
        rejects(lambda: bracket(fl, fh, (R(58, 100), BELL[1])),
                ArithmeticError, "inflated fidelity floor"),
        rejects(lambda: require(defect() < R(1, 500)**2, "unsafe budget"),
                ArithmeticError, "underestimated residual"),
        rejects(lambda: bracket(fl, fh, BELL, R(1, 20)),
                ArithmeticError, "excess evolution uncertainty"),
    ]


def samples():
    p, fl, fh = projections()
    return {"integrated_residual_squared": str(defect()), "norm_error_below": str(ETA),
            "trial_P2": str(p), "trial_F_bracket": [str(fl), str(fh)],
            "P2_strict": list(map(str, PAIR)), "F_strict": list(map(str, BELL)),
            "separable_ceiling": "1/2", "copies_per_setting": COUNT,
            "decision_cut": str(CUT), "max_combined_bias": str(BIAS),
            "conditional_one_sided_tail_below": "1/10000",
            "scope": "Finite arithmetic under the H263 written propagation argument."}


if __name__ == "__main__":
    replay("H263", ("H262.md", "H263.md", "radial.py", "verify_evolution.py"),
           (radial_operator, time_recurrence, finite_bounds, logical_projector,
            sampling), controls, samples)
