"""Print exact forward settings and weights for H252-T1. No propagation model."""

import argparse
import json
from math import comb
import sys


if sys.version_info[:2] != (3, 12):
    raise SystemExit("Use Python 3.12")


def design(n=2):
    """Times are in steps h from launch. Phase integers multiply pi/6."""
    if type(n) is not int or n < 2 or n % 2:
        raise ValueError("Occupation must be a positive even integer at least two")
    mid = n+1
    settings = [{"id": "center", "phases": [], "arrival": mid}]
    signals = [{"name": "P", "scale": [1, 0, 0], "terms": [[1, 0, "center"]]}]

    def add_setting(q, r, p=None, sign=0):
        name = f"q{q}r{r}"
        phases = []
        if p is not None:
            name += f"p{p}s{sign:+d}"
            phases.append([p, 3*sign])
        if r:
            phases.append([mid, 4*r])
        settings.append({"id": name, "phases": phases, "arrival": mid+q})

    # q=0 gives zero in both nonconstant Fourier coefficients.
    for q in range(1, n+1):
        for r in range(3):
            add_setting(q, r)
            for p in range(n+1):
                for sign in (-1, 1):
                    add_setting(q, r, p, sign)

    def diff(j, q):
        return (-1)**(j-q)*comb(j, q)

    for j in range(1, n+1):
        terms = [[diff(j, q), r, f"q{q}r{r}"]
                 for q in range(1, j+1) for r in range(3)]
        signals.append({"name": f"T{j}", "scale": [3, 0, j], "terms": terms})
        for i in range(1, n+1):
            terms = [[-sign*diff(i, p)*diff(j, q), r, f"q{q}r{r}p{p}s{sign:+d}"]
                     for p in range(i+1) for q in range(1, j+1)
                     for r in range(3) for sign in (-1, 1)]
            signals.append({"name": f"C{i},{j}", "scale": [6, 1, i+j], "terms": terms})

    return {
        "occupation": n,
        "phase_units": "Pairs [clock offset in steps h, angle in units of pi/6]",
        "arrival_units": "Clock offset in steps h for a yes/no measurement of P",
        "weights": ("For terms [a,r,id] and scale [d,b,j], sum a*exp(2*pi*i*r/3)"
                    "*Pr(yes|id) over terms and divide by d*i^b*h^j."),
        "settings": settings,
        "signals": signals,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--occupation", type=int, default=2)
    args = parser.parse_args()
    try:
        protocol = design(args.occupation)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(protocol, indent=2))
