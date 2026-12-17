"""H273 certificate: new error bounds and sign decisions only.

H271/H272 are reused through their unchanged, hash-checked source records.
Their predecessor verifiers and ODE witnesses are not regenerated here.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from math import factorial
import sys

import sympy as s
from certificate import HERE, replay, require, zero, rejects
from enclose import Box, UNIT, box
import uncertain_observer as u

if sys.version_info[:2] != (3, 12):
    raise RuntimeError("Use Python 3.12")

BASE = "82ccdc7729fe351f6402de13449aab05a22b1ab1"


def contains(outer, inner):
    return outer.lo <= inner.lo <= inner.hi <= outer.hi


def inherited_sources():
    for chapter in ("H271", "H272"):
        record = json.loads((HERE/(chapter+".json")).read_text(encoding="utf-8"))
        require(record["status"] == "PASS", "inherited certificate status")
        for path, expected in record["sha256"].items():
            require(sha256((HERE/path).read_bytes()).hexdigest() == expected,
                    "inherited source pin: "+path)


def elementary_enclosures():
    require(u.sqrt_box(box(Q(9, 16))) == box(Q(3, 4)), "rational square root")
    lo, hi = u.sqrt_box(box(2)).endpoints()
    require(lo*lo <= 2 <= hi*hi and hi-lo <= Q(1, UNIT), "irrational square root")
    require(u.log_point(Q(1)) == box(0) and u.exp_point(Q(0)) == box(1), "exact origins")
    require(u.asinh_point(Q(3, 4)) == u.log_point(Q(2)), "asinh rational triangle")
    require(u.acosh_box(box(Q(5, 4))) == u.log_point(Q(2)), "acosh rational triangle")
    # Independent, shorter factorial bracket encloses the 80-term result.
    low = sum((Q(1, factorial(k)) for k in range(19)), Q(0))
    high = low+Q(20, 19*factorial(19))
    require(contains(u.interval(low, high), u.exp_point(Q(1))), "independent exp bracket")
    for value in (Q(1, 2), Q(3, 4), Q(34, 33), Q(2)):
        require(contains(u.exp_box(u.log_point(value)), box(value)), "exp/log enclosure")
    for value in (Q(-1, 2), Q(0), Q(1, 100), Q(1, 2)):
        c, t = u.cosh_box(box(value)), u.sinh_box(box(value))
        require(contains(c*c-t*t, box(1)), "hyperbolic normalization")


def weighted_sign_and_constants():
    t, h = s.symbols("t h", positive=True)
    W1, W2 = 4*t, 4*(1-t)
    B1 = s.integrate(W1, (t, 0, t))-t*t
    B2 = s.Rational(1, 2)+s.integrate(W2, (t, s.Rational(1, 2), t))-t*t
    zero(B1-t*t, "first CDF difference")
    zero(B2-(1-t)*(3*t-1), "second CDF difference")
    zero(s.integrate(B1, (t, 0, s.Rational(1, 2)))+
         s.integrate(B2, (t, s.Rational(1, 2), 1))-s.Rational(1, 6), "kernel mass")
    # Positive factors on both stated subintervals prove B >= 0; the
    # polynomial probes independently check the integration-by-parts sign.
    for power in range(1, 6):
        f = (h*t)**power
        diff = s.integrate((2*t-W1)*f, (t, 0, s.Rational(1, 2)))
        diff += s.integrate((2*t-W2)*f, (t, s.Rational(1, 2), 1))
        integrated = s.integrate(B1*s.diff(f, t), (t, 0, s.Rational(1, 2)))
        integrated += s.integrate(B2*s.diff(f, t), (t, s.Rational(1, 2), 1))
        zero(diff-integrated, "CDF integration by parts")
    require(u.FLOW_RATE == Q(17, 16)*(4+5), "F derivative bound")
    require(u.TIDAL_REMAINDER == Q(51, 128), "tidal finite remainder")
    require(u.J_RATE == Q(17, 8)+Q(1, 16)*u.FLOW_RATE/6, "spacing derivative of J")
    require(u.TENT_RATE == u.FLOW_RATE/2, "spacing derivative of tent average")
    require(Q(8, 5)/(1-Q(7, 10)) == Q(16, 3), "variable-data state factor")
    require(Q(5, 2)*Q(16, 3) == Q(40, 3), "variable-data tide factor")
    require(Q(5, 2)*Q(17, 8) == Q(85, 16), "moving endpoint factor")
    require(u.M_MAX == Q(17, 16)*(Q(3, 2)+Q(5, 16)), "positive amount range")
    require(Q(1, 2)+Q(1005, 4096)/16 < 1, "adjacent cosh arguments bounded by h")


def finite_error_vertices():
    zc, hc = Q(1)+Q(1, 16)**2/2, Q(1, 20)
    ez, en, eh, sigma = Q(1, 10**6), Q(1, 10**8), Q(1, 10**5), Q(1, 10**7)
    count = 0
    for sign in (-1, 1):
        nc = sign*Q(1, 16000)
        bounds = u.finite_error_bound(zc, ez, nc, en, hc, eh, sigma)
        center_a = u.asinh_box(box(nc)/u.sqrt_box(box(2*(zc-1))))
        center = 16*center_a/box(hc*hc)
        center_t = u.acosh_box(box(zc))-4*center_a-box(hc)
        for kz in (-1, 0, 1):
            for kn in (-1, 0, 1):
                for kh in (-1, 0, 1):
                    z, n, h = zc+kz*ez, nc+kn*en, hc+kh*eh
                    axial = u.asinh_box(box(n)/u.sqrt_box(box(2*(z-1))))
                    for offset in (-u.P_MAX*sigma, u.P_MAX*sigma):
                        actual = 16*(axial+box(offset))/box(h*h)
                        require(u.max_abs(actual-center) <= bounds["M_error_upper"],
                                "joint nonlinear error enclosure")
                        actual_t = u.acosh_box(box(z))-4*(axial+box(offset))-box(h)
                        require(u.max_abs(actual_t-center_t) <= bounds["T_error_upper"],
                                "joint direct-sign statistic enclosure")
                        count += 1
    require(count == 108, "finite error control count")


def area_and_midpoint():
    a, b = u.interval(Q(999, 1000), Q(1001, 1000)), u.interval(Q(105, 100), Q(106, 100))
    spacing = u.area_spacing(a, b)
    for left in a.endpoints():
        for right in b.endpoints():
            require(contains(spacing, u.log_point(right/left)), "area endpoint corner")
    q = Q(34, 33)
    require(u.midpoint_offset(box(1), box(q*q), box(q)) < Q(1, 10**55), "geometric midpoint")
    req = witness_input("1/2")
    del req["h"]
    req["areas"] = {"A": {"center": "1", "error": "1/100000000"},
                    "B": {"center": str(q*q), "error": "1/100000000"}}
    require(u.classify(req)["decision"] == "negative", "raw-area uncertainty decision")
    for key, sign in (("1/2", "negative"), ("3/2", "positive")):
        req = witness_input(key)
        req["midpoint_log_offset"] = "1/10000000"
        require(u.classify(req)["decision"] == sign, "bounded midpoint misplacement")
        req["midpoint_log_offset"] = "1/1000"
        require(u.classify(req)["decision"] == "unresolved", "midpoint budget cannot be ignored")


def traces(h, M):
    L = h*(1+h/4)
    axial = M*h*h/16
    return {"Z_AB": u.cosh_box(L), "Z_Astar": u.cosh_box(L/2+axial),
            "Z_starB": u.cosh_box(L/2-axial)}


def covered(value, extra=Q(0), fixed_error=None, places=None):
    center = Q(value.lo+value.hi, 2*UNIT)
    if places is not None:
        scale = 10**places
        center = Q((center*scale+Q(1, 2)).numerator//(center*scale+Q(1, 2)).denominator, scale)
    radius = max(abs(endpoint-center) for endpoint in value.endpoints())+extra
    if fixed_error is not None:
        require(radius <= fixed_error, "fixture rounding fits its declared error")
        radius = fixed_error
    return {"center": str(center), "error": str(radius)}


def source_witnesses():
    return json.loads((HERE/"H271.json").read_text(encoding="utf-8"))["evidence"]


def witness_input(key, eta=Q(5, 10**9), endpoint_error=Q(1, 10**8), spacing_error=Q(1, 10**7)):
    h = 2*u.log_point(Q(34, 33))
    M = u.interval(*source_witnesses()[key]["M"])
    data = {"schema": 1, "sector": u.SECTOR, "use_model_endpoint_floor": True,
            "h": covered(h, fixed_error=spacing_error, places=18),
            "mass_ratio": {"center": "33/34", "error": "0"}, "midpoint_log_offset": "0"}
    for name, value in traces(h, M).items():
        data[name] = covered(value, fixed_error=endpoint_error if name == "Z_AB" else eta, places=18)
    return data


@lru_cache(maxsize=16)
def checked_witness(key, eta=Q(5, 10**9), endpoint_error=Q(1, 10**8), spacing_error=Q(1, 10**7)):
    data = witness_input(key, eta, endpoint_error, spacing_error)
    obs = u.observe(data)
    direct, anchor = u.direct_sign(obs), u.anchor_sign(obs)
    return data, obs, direct, anchor


def witness_decisions():
    for key, expected in (("1/2", "negative"), ("3/2", "positive")):
        _, obs, direct, anchor = checked_witness(key)
        require(direct["decision"] == anchor["decision"] == expected, "all-error witness decision")
        require(contains(direct["Y"], u.interval(*source_witnesses()[key]["normalized_tide"])),
                "new tidal enclosure contains the inherited witness")
        _, _, direct, anchor = checked_witness(key, Q(1, 10**6))
        require(direct["decision"] == expected and anchor["decision"] == "unresolved",
                "target sign can survive beyond full-record bound")
        for budgets in ((Q(1, 10**5), Q(1, 10**8), Q(1, 10**7)),
                        (Q(5, 10**9), Q(1, 10**4), Q(1, 10**7)),
                        (Q(5, 10**9), Q(1, 10**8), Q(8, 10**4))):
            req = witness_input(key, *budgets)
            require(u.classify(req)["decision"] == "unresolved", "large individual uncertainty withheld")


def small_family_input(h, E0, noise=Q(1, 1000)):
    h, E0 = Q(h), Q(E0)
    M = u.interval(E0, E0+u.FLOW_RATE*h/2)
    data = {"schema": 1, "sector": u.SECTOR, "use_model_endpoint_floor": True,
            "h": {"center": str(h), "error": str(noise*h*h)},
            "mass_ratio": covered(u.exp_point(-h/2)), "midpoint_log_offset": "0"}
    for name, value in traces(box(h), M).items():
        data[name] = covered(value, extra=noise*h**3)
    return data


@lru_cache(maxsize=16)
def small_family(h, E0):
    data = small_family_input(h, E0)
    obs = u.observe(data)
    return data, obs, u.direct_sign(obs)


def common_small_box():
    h = Q(1, 10**6)
    branches = [traces(box(h), u.interval(e, e+u.FLOW_RATE*h/2)) for e in (Q(1, 2), Q(3, 2))]
    data = {"schema": 1, "sector": u.SECTOR, "use_model_endpoint_floor": True,
            "h": {"center": str(h), "error": "1/1000000000000"},
            "mass_ratio": covered(u.exp_point(-h/2)), "midpoint_log_offset": "0"}
    for name in branches[0]:
        hull = Box(min(v[name].lo for v in branches), max(v[name].hi for v in branches))
        data[name] = covered(hull, extra=Q(1, 10**18) if name == "Z_AB" else Q(1, 10**19))
        for branch in branches:
            require(contains(u.reading(data[name]), branch[name]), "both opposite-sign families fit")
    return data


def near_degenerate_endpoints():
    for h in (Q(1, 100), Q(1, 10**4), Q(1, 10**6), Q(1, 10**12)):
        for E0, expected in ((Q(1, 2), "negative"), (Q(3, 2), "positive")):
            _, obs, direct = small_family(h, E0)
            require(obs.z.lo > UNIT and direct["decision"] == expected, "small spacing sign with scaled errors")
    common = common_small_box()
    require(u.classify(common)["decision"] == "unresolved", "two signs inside one uncertainty box")
    common["Z_AB"]["error"] = "1/1000000000000"
    common["use_model_endpoint_floor"] = False
    raw = u.classify(common)
    require(raw["decision"] == "unresolved" and "degeneracy" in raw["reason"], "measurement floor fails")
    common["use_model_endpoint_floor"] = True
    model = u.classify(common)
    require(model["decision"] == "unresolved" and model["model_endpoint_floor_used"], "model floor does not invent a sign")


def boundaries_and_controls():
    require(u.strict_sign(box(0), Q(1)) == "unresolved", "zero is not positive")
    require(u.strict_sign(box(Q(1, 10)), Q(1, 10)) == "unresolved", "equality is not negative")
    require(u.strict_sign(box(-Q(1, 10)), Q(1, 10)) == "positive", "strict positive tide")
    require(u.strict_sign(box(Q(2, 10)), Q(1, 10)) == "negative", "strict negative tide")
    data = witness_input("1/2")
    data["Z_AB"] = {"center": "1", "error": "0"}
    require(u.classify(data)["decision"] == "incompatible", "collapsed endpoints excluded by H271")
    data = witness_input("1/2")
    t, b = Q(1, 64), Q(1, 10000)
    c, sn, cb = (1+t*t)/(1-t*t), 2*t/(1-t*t), (1+b*b)/(1-b*b)
    data.update(h={"center": "3/50", "error": "0"},
                Z_AB={"center": str(c*c+sn*sn), "error": "0"},
                Z_Astar={"center": str(c*cb), "error": "0"},
                Z_starB={"center": str(c*cb), "error": "0"})
    require("diagonal" in u.classify(data)["reason"], "a genuine turn cannot use the diagonal tide law")


def controls():
    missing = witness_input("1/2")
    del missing["Z_starB"]
    bad_sector = witness_input("1/2")
    bad_sector["sector"] = "arbitrary turning shape"
    bad_midpoint = witness_input("1/2")
    bad_midpoint["midpoint_log_offset"] = "-1"
    return [
        rejects(lambda: u.exact(0.1), ValueError, "binary float"),
        rejects(lambda: u.exact(True), ValueError, "boolean rational"),
        rejects(lambda: u.reading({"center": "1", "error": "-1"}), ValueError, "negative budget"),
        rejects(lambda: u.interval(2, 1), ValueError, "reversed interval"),
        rejects(lambda: u.sqrt_box(box(-1)), ValueError, "negative radical"),
        rejects(lambda: u.log_point(Q(0)), ValueError, "logarithmic zero"),
        rejects(lambda: u.exp_point(Q(2)), ValueError, "unsupported exponential range"),
        rejects(lambda: u.acosh_box(box(Q(1, 2))), ValueError, "nonphysical half-trace"),
        rejects(lambda: u.area_spacing(box(1), box(1)), ValueError, "unordered areas"),
        rejects(lambda: u.midpoint_offset(box(1), box(2), box(3)), ValueError, "outside midpoint"),
        rejects(lambda: u.finite_error_bound(1, 0, 1, 0, 1, 0), ValueError, "collapsed quotient"),
        rejects(lambda: u.finite_error_bound(2, 0, 1, 0, 1, 1), ValueError, "zero spacing floor"),
        rejects(lambda: u.observe(bad_sector), ValueError, "unadmitted physical sector"),
        rejects(lambda: u.observe(bad_midpoint), ValueError, "negative midpoint offset"),
        rejects(lambda: u.observe(missing), KeyError, "missing adjacent comparison"),
    ]


def samples():
    witnesses = {}
    for key in ("1/2", "3/2"):
        data, obs, direct, anchor = checked_witness(key)
        center_n = Q(data["Z_Astar"]["center"])-Q(data["Z_starB"]["center"])
        budget = u.finite_error_bound(Q(data["Z_AB"]["center"]), Q(data["Z_AB"]["error"]),
                                      center_n, 2*Q(data["Z_Astar"]["error"]),
                                      Q(data["h"]["center"]), Q(data["h"]["error"]))
        _, _, coarse_direct, coarse_anchor = checked_witness(key, Q(1, 10**6))
        witnesses[key] = {"input": data, "M": obs.M, "direct": direct,
                          "reference": anchor, "finite_error_bound": budget,
                          "adjacent_error_1e_6": {"direct": coarse_direct, "reference": coarse_anchor}}
    near = []
    for h in (Q(1, 100), Q(1, 10**4), Q(1, 10**6), Q(1, 10**12)):
        for E0 in (Q(1, 2), Q(3, 2)):
            data, obs, direct = small_family(h, E0)
            near.append({"h": h, "E0": E0, "Z_AB_minus_one": obs.z-1,
                         "adjacent_error_A": data["Z_Astar"]["error"],
                         "direct": direct})
    return u.jsonable({"base_revision": BASE,
                       "arithmetic": "Python 3.12, integers and Fractions, outward 10^-60 grid; exact symbolic weight identities",
                       "inherited_evidence": "H271/H272 source pins checked; predecessor suites and ODE witnesses not regenerated",
                       "finite_error_controls": 108, "small_spacing_family_controls": 8,
                       "C_F": u.FLOW_RATE, "C_J": u.J_RATE, "C_T": u.TENT_RATE,
                       "tidal_remainder": u.TIDAL_REMAINDER, "witnesses": witnesses,
                       "near_degenerate": near, "common_two_sign_box": common_small_box(),
                       "common_two_sign_decision": u.classify(common_small_box())["decision"]})


CHECKS = (inherited_sources, elementary_enclosures, weighted_sign_and_constants,
          finite_error_vertices, area_and_midpoint, witness_decisions,
          near_degenerate_endpoints, boundaries_and_controls)

if __name__ == "__main__":
    replay("H273", ("H271.md", "H271.json", "H272.md", "H272.json", "H273.md",
                    "enclose.py", "uncertain_observer.py", "verify_uncertain_observer.py",
                    "example_uncertain_observer.json"), CHECKS, controls, samples)
