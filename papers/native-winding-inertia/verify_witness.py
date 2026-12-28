"""H261. Four marginal projections distinguish a particular non-Gaussian state."""
from fractions import Fraction as Q
from math import factorial
import sympy as s

from audit_readings import BIAS, CUT, N, WEIGHTS, compare, winding, witness
from certificate import replay, require, zero, rejects

T = s.symbols("t", real=True)
DELTA = s.Rational(1, 5)


def fourier(t):
    # Fourier transform of 2 q^2 exp(-q^2)/sqrt(pi) by differentiating the Gaussian.
    return (-2*s.diff(s.exp(-T**2/4), T, 2)).subs(T, t)


def preparation():
    R = s.diag(s.sqrt(3*DELTA), -s.sqrt(DELTA/3))  # positive winding
    zero(R.det()+DELTA, "commutator sign")
    zero(fourier(0)-1, "normalization")
    var = -fourier(T).diff(T, 2).subs(T, 0)
    zero(var-s.Rational(3, 2), "excited variance")
    K = R*(var*s.eye(2))*R.T
    zero(K-s.diag(s.Rational(9, 10), s.Rational(1, 10)), "initial second moments")
    zero(4*K.det()-s.Rational(9, 25), "H260 determinant")
    zero(K.trace()-1, "unit intensity")
    zero(K[0, 0]-K[1, 1]-s.Rational(4, 5), "matched shear")
    a, b, c, d = s.symbols("a b c d")
    P = s.Matrix([[a, b], [c, d]])
    zero(P*K*P.T-P*R*(var*s.eye(2))*R.T*P.T, "classical ensemble propagation")
    axis = s.Matrix(s.symbols("x y"))
    zero(((P*R).inv().T*axis).T*P*R-axis.T, "transported settings")


def projection_square():
    x, y = s.symbols("x y", real=True)
    w = 1+s.cos(2*x)+s.cos(2*y)+(s.cos(2*x+2*y)+s.cos(2*x-2*y))/2
    zero(s.trigsimp(s.expand_trig(w)-4*s.cos(x)**2*s.cos(y)**2), "positive square")
    zero(fourier(T)-(1-T**2/2)*s.exp(-T**2/4), "one-excitation characteristic")
    zero(1+2*fourier(2)+fourier(2*s.sqrt(2))-(1-2/s.E-3/s.E**2),
         "four independent settings")
    # A centered Gaussian with the same covariance always passes the classical bound.
    g = s.exp(-3*T**2/4)
    zero(1+2*g.subs(T, 2)+g.subs(T, 2*s.sqrt(2))-(1+s.exp(-3))**2,
         "Gaussian control")


def exp_bracket():
    # After term 16 every successive ratio is at most 1/18 past the first omitted term.
    lo = sum(Q(1, factorial(k)) for k in range(17))
    return lo, lo + Q(18, 17*factorial(17))


def ideal(e):
    return 1-2/e-3/e**2


def margin():
    lo, hi = exp_bracket()
    require(Q(8, 3) < lo < hi < Q(68, 25), "exponential bounds")
    require(ideal(lo) < ideal(hi) < -Q(1, 8), "strict negative margin")
    require(WEIGHTS == (1, 1, Q(1, 2), Q(1, 2)), "fixed weights")
    require(sum(WEIGHTS)*BIAS == Q(1, 80), "systematic budget")
    require(CUT == -Q(1, 16) and -CUT-sum(WEIGHTS)*BIAS == Q(1, 20),
            "one-sided sampling margin")
    require(N*Q(1, 20)**2/(2*sum(w*w for w in WEIGHTS)) > 8, "tail exponent")
    require(Q(8, 3)**8 > 2500, "tail bound")


def decision_controls():
    z = Q(0)
    require(winding(z, z, -Q(1, 80), z)[2] == "zero", "negative score")
    require(winding(z, z, Q(1, 80), z)[2] == "nonzero", "positive score")
    require(winding(z, z, Q(1, 250), z)[2].startswith("both"), "forbidden interval")
    require(winding(z, z, z, Q(1, 100))[2] == "zero,nonzero", "ambiguous score")
    base = (1, Q(1, 2), Q(9, 25))
    for value, eps, label in [(z, z, "finite bound excluded"),
                              (z, Q(1, 1000), "unresolved overlap"),
                              (Q(1, 10000), z, "inside necessary bound")]:
        require(compare(*base, 4, 4+value, -2, -2, eps)[2] == label, "offset invariance")
    lo, _ = exp_bracket()
    means = (-1/lo, -1/lo, -3/lo**2, -3/lo**2)
    require(witness(means, N, BIAS)[0] == ideal(lo), "signed score")
    require(witness(means, N, BIAS)[1].startswith("reject common"), "excited decision")
    require(witness([z]*4, N, BIAS)[1].startswith("reject specified"), "null decision")


def controls():
    return [
        rejects(lambda: witness([0]*3, N, BIAS), ValueError, "missing setting"),
        rejects(lambda: witness([1, 1, 1, -2], N, BIAS), ValueError, "non-cosine input"),
        rejects(lambda: witness([0]*4, N-1, BIAS), ValueError, "sample shortfall"),
        rejects(lambda: witness([0]*4, N, 2*BIAS), ValueError, "bias over budget"),
        rejects(lambda: winding(0, 0, 0, -1), ValueError, "negative reading uncertainty"),
    ]


def samples():
    lo, hi = exp_bracket()
    return {"ideal_W_rational_bracket": [str(ideal(lo)), str(ideal(hi))],
            "settings": ["2U", "2V", "2(U+V)", "2(U-V)"],
            "shots_per_setting": N, "max_bias_per_setting": str(BIAS),
            "decision_cut": str(CUT), "conditional_one_sided_tail_below": "1/2500",
            "data": "Analytic inputs and synthetic controls only"}


if __name__ == "__main__":
    replay("H261", ("H261.md", "winding.tex", "verify_witness.py", "audit_readings.py", "enclose.py"),
           (preparation, projection_square, margin, decision_controls), controls, samples)
