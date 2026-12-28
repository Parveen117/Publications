"""Compare externally supplied summaries with the declared model windows.

No data are bundled. Rational or decimal strings only, never binary floats.
These arithmetic decisions cannot verify preparation or sampling assumptions.
"""
import argparse
from fractions import Fraction as Q

from enclose import log_25_24

N = 16384
BIAS = Q(1, 240)
CUT = -Q(1, 16)
WEIGHTS = (Q(1), Q(1), Q(1, 2), Q(1, 2))


def window(score, eps):
    if eps < 0:
        raise ValueError("negative uncertainty")
    return score-4*eps, score+4*eps


def winding(y4, y5, y6, eps):
    lo, hi = window(y4-2*y5+y6, eps)
    threshold, _ = (3*log_25_24()/16).endpoints()
    # Use the lower endpoint for conservative exclusion only.
    candidates = []
    if lo < 0:
        candidates.append("zero")
    if hi >= threshold:
        candidates.append("nonzero")
    return (lo, hi, ",".join(candidates) or "both necessary conditions excluded")


def compare(nu, x, delta2, q_start, q_end, c_start, c_end, eps):
    if type(nu) is not int or not nu or not 0 < x <= Q(1, 2*abs(nu)):
        raise ValueError("nonzero integer winding and in-window area increment required")
    if not 0 < delta2 <= 1:
        raise ValueError("require 0 < Delta^2 <= 1")
    lo, hi = window((q_end-q_start)-(c_end-c_start), eps)
    lower = delta2*x**4/(576*(1+x)**2)
    upper = delta2*x**4/144
    if lo > upper or hi < lower:
        return lo, hi, "finite bound excluded"
    if lo >= lower and hi <= upper:
        return lo, hi, "inside necessary bound"
    return lo, hi, "unresolved overlap"


def witness(means, count, bias):
    if type(count) is not int or count != N or not 0 <= bias <= BIAS:
        raise ValueError("fixed sample size or bias budget violated")
    if len(means) != 4 or any(abs(z) > 1 for z in means):
        raise ValueError("require four cosine means in [-1,1]")
    w = 1 + sum(a*b for a, b in zip(WEIGHTS, means, strict=True))
    # Two specific one-sided decisions. Either hypothesis can fail.
    return w, ("reject common positive projection model" if w < CUT
               else "reject specified excited preparation")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="name", required=True)
    for name, keys in (("winding", "y4 y5 y6 eps"),
                       ("compare", "nu x delta2 q_start q_end c_start c_end eps"),
                       ("witness", "cos_u cos_v cos_plus cos_minus count bias")):
        sub = commands.add_parser(name)
        for key in keys.split():
            sub.add_argument(key, type=int if key in ("count", "nu") else Q)
    opts = vars(parser.parse_args())
    name = opts.pop("name")
    try:
        if name == "winding":
            out = winding(**opts)
        elif name == "compare":
            out = compare(**opts)
        else:
            means = [opts.pop(k) for k in ("cos_u", "cos_v", "cos_plus", "cos_minus")]
            out = witness(means, **opts)
    except ValueError as error:
        parser.error(str(error))
    print("Conditional on the documented preparation and error model")
    print(*out, sep=" | ")


if __name__ == "__main__":
    main()
