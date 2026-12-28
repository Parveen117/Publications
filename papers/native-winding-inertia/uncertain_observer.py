"""H273: finite, outward error bounds for the H271 diagonal receiver.

Python 3.12; exact integer/Fraction arithmetic, including transcendental
enclosures. The 60-decimal grid rounds OUTWARDS. A sign is conditional on
the declared model and actual data compatibility; this is not an existence
solver or a physical calibration certificate. Default execution is read-only.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
import argparse
import json
from math import isqrt
from pathlib import Path
import sys

from enclose import Box, UNIT, box

if sys.version_info[:2] != (3, 12):
    raise RuntimeError("Use Python 3.12")

HERE = Path(__file__).resolve().parent
FLOW_RATE = Q(153, 16)
TIDAL_REMAINDER = FLOW_RATE / 24
J_RATE = Q(1139, 512)
TENT_RATE = FLOW_RATE / 2
P_MIN, P_MAX = Q(7, 8), Q(5, 4)
M_MIN, M_MAX = Q(1, 2), Q(493, 256)
SECTOR = "H271 real diagonal mixed-source box"
SCOPE = ("Conditional on the H271 initial box, imported moment flow, correctly "
         "matched frames, bounded reading errors and a common probe. "
         "Compatibility/existence and physical calibration are not certified.")


def exact(value):
    if type(value) not in (str, int, Q):
        raise ValueError("use integer or rational/decimal strings; floats and booleans rejected")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational input") from exc


def interval(lo, hi=None):
    lo = exact(lo)
    hi = lo if hi is None else exact(hi)
    if lo > hi:
        raise ValueError("reversed interval")
    return Box(box(lo).lo, box(hi).hi)


def max_abs(value):
    return Q(max(abs(value.lo), abs(value.hi)), UNIT)


def sqrt_box(value):
    value = box(value)
    if value.lo < 0:
        raise ValueError("negative square-root argument")
    lower = isqrt(value.lo * UNIT)
    upper = isqrt(value.hi * UNIT)
    upper += int(upper * upper < value.hi * UNIT)
    return Box(lower, upper)


def _log_reduced(value):
    """1 <= value <= 2; 80 odd terms and a positive geometric tail."""
    if not Q(1) <= value <= Q(2):
        raise ValueError("log reduction outside [1,2]")
    if value == 1:
        return box(0)
    x = box(value)
    z = (x - 1) / (x + 1)
    total, term = box(0), z
    for k in range(80):
        total += 2 * term / (2*k + 1)
        term = term * z * z
    tail = 2 * term / (161 * (box(1) - z*z))
    return total + Box(0, tail.hi)


@lru_cache(maxsize=512)
def log_point(value):
    value = exact(value)
    if value <= 0:
        raise ValueError("positive logarithm argument required")
    if value < 1:
        return -log_point(1 / value)
    power = 0
    while value > 2:
        value /= 2
        power += 1
    return _log_reduced(value) + power * _log_reduced(Q(2))


def log_box(value):
    value = box(value)
    if value.lo <= 0:
        raise ValueError("log interval reaches zero")
    lo, hi = value.endpoints()
    return Box(log_point(lo).lo, log_point(hi).hi)


@lru_cache(maxsize=512)
def exp_point(value):
    """Restricted to |value| <= 1; 80 Taylor terms, geometric remainder."""
    value = exact(value)
    if abs(value) > 1:
        raise ValueError("exponential argument outside [-1,1]")
    if value < 0:
        return box(1) / exp_point(-value)
    if value == 0:
        return box(1)
    x, term, total = box(value), box(1), box(1)
    for k in range(1, 80):
        term = term * x / k
        total += term
    first = term * x / 80
    tail = first / (box(1) - x / 81)
    return total + Box(0, tail.hi)


def exp_box(value):
    lo, hi = box(value).endpoints()
    return Box(exp_point(lo).lo, exp_point(hi).hi)


def cosh_box(value):
    value = box(value)
    # cosh is even; do not treat a negative interval as increasing.
    lower = Q(0) if value.lo <= 0 <= value.hi else min(map(abs, value.endpoints()))
    upper = max_abs(value)
    def at(x):
        return (exp_point(x) + exp_point(-x)) / 2
    return Box(at(lower).lo, at(upper).hi)


def sinh_box(value):
    value = box(value)
    lo, hi = value.endpoints()
    def at(x):
        return (exp_point(x) - exp_point(-x)) / 2
    return Box(at(lo).lo, at(hi).hi)


def asinh_point(value):
    value = exact(value)
    if value < 0:
        return -asinh_point(-value)
    if value == 0:
        return box(0)
    x = box(value)
    return log_box(x + sqrt_box(1 + x*x))


def asinh_box(value):
    lo, hi = box(value).endpoints()
    return Box(asinh_point(lo).lo, asinh_point(hi).hi)


def acosh_box(value):
    value = box(value)
    if value.lo < UNIT:
        raise ValueError("acosh interval below one")
    def at(x):
        if x == 1:
            return box(0)
        x = box(x)
        return log_box(x + sqrt_box((x - 1)*(x + 1)))
    lo, hi = value.endpoints()
    return Box(at(lo).lo, at(hi).hi)


def reading(spec):
    if type(spec) is not dict or set(spec) != {"center", "error"}:
        raise ValueError("a reading needs exactly center and error")
    center, error = exact(spec["center"]), exact(spec["error"])
    if error < 0:
        raise ValueError("negative reading error")
    return interval(center-error, center+error)


def area_spacing(left, right):
    left, right = box(left), box(right)
    if left.lo <= 0 or right.lo <= left.hi:
        raise ValueError("positive, strictly ordered area intervals required")
    return log_box(right/left)


def midpoint_offset(left, right, middle):
    left, right, middle = map(box, (left, right, middle))
    if left.lo <= 0 or not left.hi < middle.lo <= middle.hi < right.lo:
        raise ValueError("midpoint area interval must lie strictly between endpoints")
    return max_abs(log_box(middle) - (log_box(left) + log_box(right))/2)


def finite_error_bound(z_center, z_error, numerator_center, numerator_error,
                       h_center, h_error, midpoint_error=Q(0)):
    """Theorem 1's simultaneous, non-asymptotic M error bound."""
    zc, ez, nc, en, hc, eh, sigma = map(exact, (
        z_center, z_error, numerator_center, numerator_error,
        h_center, h_error, midpoint_error))
    if min(ez, en, eh, sigma) < 0 or zc-ez <= 1 or hc-eh <= 0:
        raise ValueError("positive denominator floors and nonnegative errors required")
    q0 = sqrt_box(box(2*(zc-1)))
    qm = sqrt_box(box(2*(zc-ez-1)))
    if qm.lo <= 0:
        raise ValueError("denominator unresolved at the arithmetic precision")
    u0 = box(nc) / q0
    eu = box(en)/qm + box(2*ez*abs(nc))/(qm*q0*(qm+q0))
    inv_change = Q(1, 1)/(hc-eh)**2 - Q(1, 1)/hc**2
    a0 = max_abs(asinh_box(u0))
    em = 16*eu/box((hc-eh)**2) + box(16*a0*inv_change + 20*sigma/(hc-eh)**2)
    el = box(ez)/sqrt_box(box((zc-ez)**2-1))
    et = el+4*eu+box(eh+5*sigma)
    l0 = max_abs(acosh_box(box(zc)))
    ev = el/box(hc-eh)+box(l0*eh/(hc*(hc-eh)))
    return {"U_error_upper": Q(eu.hi, UNIT), "M_error_upper": Q(em.hi, UNIT),
            "L_error_upper": Q(el.hi, UNIT), "T_error_upper": Q(et.hi, UNIT),
            "v_error_upper": Q(ev.hi, UNIT)}


class Incompatible(ValueError):
    pass


def meet(left, right, name):
    lo, hi = max(left.lo, right.lo), min(left.hi, right.hi)
    if lo > hi:
        raise Incompatible(name)
    return Box(lo, hi)


@dataclass(frozen=True)
class Observation:
    z: Box
    x: Box
    y: Box
    h: Box
    L: Box
    U: Box
    a: Box
    M: Box
    v: Box
    d: Box | None
    sigma: Q
    model_floor_used: bool


def observe(data):
    allowed = {"schema", "sector", "Z_AB", "Z_Astar", "Z_starB", "h", "areas",
               "mass_ratio", "midpoint_log_offset", "use_model_endpoint_floor"}
    if type(data) is not dict or set(data)-allowed:
        raise ValueError("unknown input fields")
    if type(data.get("schema")) is not int or data["schema"] != 1 or data.get("sector") != SECTOR:
        raise ValueError("declare schema 1 and the exact H271 sector")
    if ("h" in data) == ("areas" in data):
        raise ValueError("supply h or two area readings, exclusively")
    if "areas" in data:
        if set(data["areas"]) != {"A", "B"}:
            raise ValueError("areas need A and B")
        h = area_spacing(reading(data["areas"]["A"]), reading(data["areas"]["B"]))
    else:
        h = reading(data["h"])
    if h.lo <= 0:
        raise ValueError("spacing interval reaches zero")
    if h.hi > log_point(Q(17, 16)).lo:
        raise ValueError("spacing exceeds the certified H271 area domain")
    sigma = exact(data.get("midpoint_log_offset", "0"))
    if sigma < 0 or 2*sigma >= Q(h.lo, UNIT):
        raise ValueError("midpoint error must be nonnegative and below half the spacing floor")
    flag = data.get("use_model_endpoint_floor", True)
    if type(flag) is not bool:
        raise ValueError("model endpoint floor flag must be boolean")
    z = reading(data["Z_AB"])
    x, y = reading(data["Z_Astar"]), reading(data["Z_starB"])
    if min(z.hi, x.hi, y.hi) < UNIT:
        raise Incompatible("a half-trace interval is wholly below one")
    x, y = Box(max(UNIT, x.lo), x.hi), Box(max(UNIT, y.lo), y.hi)
    floor_used = False
    if flag:
        model_z = Box(cosh_box(box(P_MIN)*h).lo, cosh_box(box(P_MAX)*h).hi)
        floor_used = z.lo < model_z.lo
        z = meet(z, model_z, "endpoint contradicts the positive-slope H271 box")
    if z.lo <= UNIT:
        raise ValueError("endpoint interval reaches degeneracy; no positive denominator floor")
    # Necessary diagonal Gram relation; containment of zero is NOT existence.
    gram = 1 + 2*x*y*z - x*x - y*y - z*z
    if not gram.lo <= 0 <= gram.hi:
        raise Incompatible("half-traces exclude a diagonal three-cut record")
    denominator = sqrt_box(2*(z-1))
    if denominator.lo <= 0:
        raise ValueError("denominator unresolved at the arithmetic precision")
    U = (x-y)/denominator
    a = asinh_box(U) + interval(-P_MAX*sigma, P_MAX*sigma)
    M = meet(16*a/(h*h), interval(M_MIN, M_MAX), "midpoint amount outside H271 bounds")
    # Intersect with the model amount, retaining a guaranteed axial enclosure.
    a = meet(a, M*h*h/16, "axial and midpoint intervals disagree")
    L = acosh_box(z)
    v = meet(L/h, interval(P_MIN, P_MAX), "mean slope outside H271 bounds")
    d = None
    if "mass_ratio" in data:
        ratio = reading(data["mass_ratio"])
        d = 1-4*log_box(ratio)/h
        d = meet(d, interval(Q(757, 320), Q(93, 16)), "mass ratio outside H271 moment bounds")
    return Observation(z, x, y, h, L, U, a, M, v, d, sigma, floor_used)


def strict_sign(t, remainder_upper):
    """Strict conditions; equality and overlapping margins always abstain."""
    if t.hi < 0:
        return "positive"
    if Q(t.lo, UNIT) > exact(remainder_upper):
        return "negative"
    return "unresolved"


def direct_sign(obs):
    t = obs.L - 4*obs.a - obs.h
    rem = TIDAL_REMAINDER * Q(obs.h.hi, UNIT)**3
    central = (obs.L - 4*obs.a)/obs.h
    p = Box((central-box(TIDAL_REMAINDER)*obs.h*obs.h).lo, central.hi)
    p = meet(p, interval(P_MIN, P_MAX), "endpoint slope outside H271 bounds")
    tide = 1-p*p
    return {"decision": strict_sign(t, rem), "T": t,
            "negative_threshold_upper": rem, "p_B": p, "Y": tide}


def anchor_sign(obs, witnesses=None):
    """Variable h,v,d extension of H272's fixed-record contraction bound."""
    if obs.d is None:
        return {"decision": "unavailable", "reason": "mass ratio not supplied"}
    if witnesses is None:
        witnesses = json.loads((HERE/"H271.json").read_text(encoding="utf-8"))["evidence"]
    href = 2*log_point(Q(34, 33))
    dh, dv, dd = max_abs(obs.h-href), max_abs(obs.v-(1+href/4)), max_abs(obs.d-3)
    bp = dv+J_RATE*dh/2
    ba = dd+Q(11, 5)*bp+J_RATE*dh
    rows, signs = {}, set()
    for key, row in witnesses.items():
        source_M = interval(*row["M"])
        source_Y = interval(*row["normalized_tide"])
        if source_Y.lo <= 0 <= source_Y.hi:
            raise ValueError("reference tide must have a strict sign")
        dm = max_abs(obs.M-source_M)
        be = dm+TENT_RATE*dh
        residual = max(bp, ba, be)
        budget = Q(40, 3)*residual+Q(85, 16)*dh
        margin = min(map(abs, source_Y.endpoints()))
        accepted = budget < margin
        sign = "positive" if source_Y.lo > 0 else "negative"
        if accepted:
            signs.add(sign)
        rows[key] = {"M_distance_upper": dm, "residual_upper": residual,
                     "Y_error_upper": budget, "witness_margin": margin,
                     "decision": sign if accepted else "unresolved"}
    if len(signs) > 1:
        raise Incompatible("reference bounds certify conflicting signs")
    return {"decision": next(iter(signs), "unresolved"), "delta_h": dh,
            "delta_v": dv, "delta_d": dd, "comparisons": rows}


def jsonable(value):
    if isinstance(value, Box):
        return {"rational": list(map(str, value.endpoints())),
                "outward_decimal": value.decimals(36)}
    if type(value) is Q:
        return str(value)
    if type(value) is dict:
        return {key: jsonable(item) for key, item in value.items()}
    if type(value) in (tuple, list):
        return [jsonable(item) for item in value]
    return value


def classify(data):
    try:
        obs = observe(data)
        direct, anchor = direct_sign(obs), anchor_sign(obs)
        accepted = {record["decision"] for record in (direct, anchor)
                    if record["decision"] in {"positive", "negative"}}
        if len(accepted) > 1:
            raise Incompatible("direct and reference rules conflict")
        return jsonable({"decision": next(iter(accepted), "unresolved"),
                         "direct": direct, "reference": anchor,
                         "intervals": {name: getattr(obs, name) for name in ("z", "h", "L", "U", "a", "M", "v", "d")},
                         "model_endpoint_floor_used": obs.model_floor_used,
                         "midpoint_log_offset": obs.sigma, "scope": SCOPE})
    except Incompatible as exc:
        return {"decision": "incompatible", "reason": str(exc), "scope": SCOPE}
    except (ValueError, KeyError) as exc:
        return {"decision": "unresolved", "reason": str(exc), "scope": SCOPE}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON with rational center/error readings")
    args = parser.parse_args()
    result = classify(json.loads(args.input.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    return 0 if result["decision"] in {"positive", "negative"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
