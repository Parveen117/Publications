"""Optional exhaustive stress run. The routine H268 check uses a small subset."""
import argparse
import hashlib
from triangle import Q, UNIT, box, triangle


def factor(nu, t):
    width = 2*t+t*t
    return 1-2*nu**2*(t+t*t)**2-width**2


def test_case(nu, e, t):
    R, F = triangle(nu, e, t, 12, 18)
    margin = F*F-R*R-box(1-e*e)
    clearance = R-box(e*factor(nu, t))
    if not (0 <= R.lo and F.lo > 0 and factor(nu, t) > 0):
        raise ArithmeticError("inadmissible triangle")
    if e:
        # No winding and a coherent real source give exact collinear saturation.
        saturated = nu == 0 and e == 1
        valid = margin.lo <= 0 <= margin.hi if saturated else margin.lo > 0
        if not (valid and clearance.lo > 0 and R.hi < box(e).lo and F.hi < UNIT):
            raise ArithmeticError((nu, e, t, margin, clearance, R, F))
    elif not (R.lo == 0 and F.lo <= UNIT <= F.hi):
        raise ArithmeticError("lost stationary equality")
    return R, F


def run(first, last):
    for n in range(first, last+1):
        digest = hashlib.sha256()
        worst = 0
        for j in range(41):
            for k in (4, 8, 16, 32):
                R, F = test_case(n, Q(j, 40), Q(1, k*max(1, n)))
                worst = max(worst, R.hi-R.lo, F.hi-F.lo)
                row = (n, j, k, R.lo, R.hi, F.lo, F.hi)
                digest.update((",".join(map(str, row))+"\n").encode("ascii"))
        print(n, 164, worst, digest.hexdigest(), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--first", type=int, default=0)
    parser.add_argument("--last", type=int, default=24)
    args = parser.parse_args()
    if not 0 <= args.first <= args.last <= 24:
        parser.error("require 0 <= first <= last <= 24")
    run(args.first, args.last)
