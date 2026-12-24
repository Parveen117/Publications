"""Exact processing of signed controls for ES-19 to ES-23.

The CLI takes a local JSON file with eight labelled readings, absolute
bounds, a positive gain interval and a tolerance. All entries are integers
or rational strings. No physical constants or empirical thresholds built in.
"""
import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

SIGNS = tuple(product((-1, 1), repeat=3))


def exact(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, Fraction)):
        raise ValueError("use integer or exact rational string inputs")
    try:
        return Fraction(x)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational input") from exc


def assess(samples, gain, drift_bound, tolerance):
    """Sharp interval for a contrast alone with independent hard error bounds."""
    lo, hi = map(exact, gain)
    drift_bound, tolerance = map(exact, (drift_bound, tolerance))
    if not (0 < lo <= hi) or min(drift_bound, tolerance) < 0:
        raise ValueError("invalid gain, residual drift or tolerance")
    seen = set()
    contrast = Fraction(0)
    bound = drift_bound
    for row in samples:
        key = tuple(exact(row[k]) for k in ("order", "first", "second"))
        if key not in SIGNS or key in seen:
            raise ValueError("unknown or repeated setting")
        seen.add(key)
        reading, eps = map(exact, (row["reading"], row["error_bound"]))
        if eps < 0:
            raise ValueError("negative observation error")
        contrast += key[0]*key[1]*key[2]*reading/8
        bound += eps/8
    if len(seen) != len(SIGNS):
        raise ValueError("all eight settings required")
    candidates = [(contrast+sign*bound)/g for sign in (-1,1) for g in (lo,hi)]
    lower, upper = min(candidates), max(candidates)
    least = max(Fraction(0), lower, -upper)
    most = max(abs(lower), abs(upper))
    decision = ("within_tolerance" if most <= tolerance else
                "exceeds_tolerance" if least > tolerance else "unresolved")
    return {"observed": str(contrast), "error_budget": str(bound),
            "signed_interval": [str(lower), str(upper)],
            "minimum_undiscardable": str(least), "maximum_possible": str(most),
            "sign": "+" if lower > 0 else "-" if upper < 0 else "unresolved",
            "decision": decision}


def accumulated(z, count):
    """Visible departure after repeating one fixed ES-21 loop, without reset."""
    z = exact(z)
    if type(count) is not int or count < 0:
        raise ValueError("nonnegative integer loop count required")
    reading, difference = Fraction(1), z
    for _ in range(count):
        reading += difference
        difference += z*z*reading
    return reading - 1


def repeat_decision(interval, count, tolerance):
    """Sharp accumulation test on a nonnegative interval of loop coefficients."""
    low,high = map(exact, interval)
    tolerance = exact(tolerance)
    if low < 0 or high < low or tolerance < 0:
        raise ValueError("require a nonnegative ordered interval and tolerance")
    first,last = accumulated(low,count),accumulated(high,count)
    if last <= tolerance:
        return "within_tolerance"
    if first > tolerance:
        return "exceeds_tolerance"
    return "unresolved"


def response(r, h):
    """Signed-contrast magnitude for two orthogonal tangential displacements."""
    r,h = map(exact,(r,h))
    if r <= 0 or h <= 0:
        raise ValueError("positive radius and step required")
    return (r*h/(r*r+h*h))**2


def raw_relative_error(r,h,noise):
    """Worst relative error of the uncorrected derivative with unit gain."""
    r,h,noise = map(exact,(r,h,noise))
    if noise < 0 or r <= 0 or h <= 0:
        raise ValueError("invalid radius, step or contrast error")
    x = (h/r)**2
    return 1-1/(1+x)**2+noise/x


def line_region(bands):
    """Intersect exact bands for h/sqrt(contrast) = intercept + slope*h^2.

    Inputs (h, low, high) already use transformed ordinates. A result
    touching the nonphysical axes is reported without finite ratio bounds.
    """
    rows = []
    for triple in bands:
        h, low, high = map(exact, triple)
        if not (h > 0 and 0 < low <= high):
            raise ValueError("positive step and ordered positive bounds required")
        rows.append((h*h,low,high))
    if len({t for t,_,_ in rows}) < 2:
        raise ValueError("at least two distinct steps required")
    # Each inequality is c1*intercept + c2*slope <= rhs.
    zero,one = Fraction(0),Fraction(1)
    planes = [(-one,zero,zero),(zero,-one,zero)]
    for t,lo,hi in rows:
        planes.extend([(one,t,hi),(-one,-t,-lo)])
    vertices = set()
    for i,(p,q,b) in enumerate(planes):
        for u,v,c in planes[:i]:
            det = p*v-q*u
            if det == 0:
                continue
            a,d = (b*v-q*c)/det,(p*c-b*u)/det
            if all(x*a+y*d <= w for x,y,w in planes):
                vertices.add((a,d))
    if not vertices or max(a for a,d in vertices)==0 or max(d for a,d in vertices)==0:
        return {"status":"inconsistent"}
    if any(a*d == 0 for a,d in vertices):
        return {"status":"touches_axis"}
    ratios = [a/d for a,d in vertices]
    return {"status":"bounded","r_squared":[str(min(ratios)),str(max(ratios))],
            "vertices":[[str(a),str(d)] for a,d in sorted(vertices)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record",type=Path)
    parser.add_argument("--loops",type=int,help="same ES-21 loop repeated with no reset")
    args = parser.parse_args()
    data = json.loads(args.record.read_text(encoding="utf-8"))
    out = assess(**data)
    if args.loops is not None:
        out["repeated_loop_decision"] = repeat_decision(
            out["signed_interval"], args.loops, data["tolerance"])
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
