"""Recompute IO-5 extension certificate. No dependencies beyond Python 3.12."""
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import io5_noise as m
from io5_noise import Q, gram, det, pd, matrix, mul, norm, analyze, echoes

checks = Counter()


def check(group, value):
    if not value:
        raise AssertionError((group, checks[group]+1))
    checks[group] += 1


def rejected(fn):
    try:
        fn()
    except (TypeError, ValueError, ZeroDivisionError):
        check("invalid_inputs", True)
        return
    raise AssertionError("invalid input accepted")


def transpose(a):
    return list(map(list, zip(*a)))


def congruence(a, p, scale):
    b = mul(mul(p, a), transpose(p))
    return [[scale*x for x in row] for row in b]


def polys(r, sine):
    # Coefficients of T_i(1-2x) or sin((2i+1)u)/sin(u).
    rows = [[1]+[0]*(r-1)]
    if r > 1:
        rows.append([3, -4] + [0]*(r-2) if sine else [1, -2]+[0]*(r-2))
    while len(rows) < r:
        a, b = rows[-2:]
        rows.append([2*b[i]-(4*b[i-1] if i else 0)-a[i] for i in range(r)])
    return rows


def rank_controls():
    records = []
    for r in range(1, 9):
        n = 2*r-1
        for j in range(n):
            y = [int(i == j) for i in range(n)]
            h = gram(y, r, "hankel")
            for name, sine, scale in (("cosine", False, 2), ("sine", True, 1)):
                check("linear_map_columns", gram(y, r, name) ==
                      congruence(h, polys(r, sine), scale))
        for t in (Q(1), Q(3, 16)):
            for s in sorted({0, r-1, r, r+1}):
                atoms = [(Q(i, s+1), Q(1, s+1)) for i in range(s+1)]
                g = Q(7, 3)
                y = echoes(atoms, t, g, n)
                exact = matrix(r, lambda i, j: g*sum(
                    p*(k*t)**(i+j+1) for k, p in atoms))
                check("direct_moments", gram(y, r, "hankel") == exact)
                for basis in ("sine", "hankel", "cosine"):
                    a = gram(y, r, basis)
                    check("support", pd(a) == (s >= r))
                    check("support", (det(a) > 0) == (s >= r))
                check("known_counts_zero", pd(gram(y[:-1], r, "known", g)) == (s+1 >= r))
                if s == r:
                    # Every rank has an exact strictly positive bound.
                    radius = 1/(2*norm(m.inverse(gram(y, r)))*n)
                    decision = analyze(r, y, [radius]*n)["decision"]
                    check("positive_radius", decision == "at_least_r_conditional")
                    records.append({"r": r, "t": str(t), "epsilon": str(radius)})
                if s == r-1:
                    drift = [Q(i+1, 10000) for i in range(n)]
                    shifted = [v+d for v, d in zip(y, drift)]
                    result = analyze(r, shifted, [0]*n, extra=[drift],
                                     enumerate_vertices=True, witness={
                                         "atoms": atoms, "t": t, "gain": g,
                                         "coefficients": [-1]})
                    check("correlated_drift_rejection", result["decision"] == "unresolved")
    return records


def algebraic_boundary(y):
    # Pairs (a,b) denote a+b*sqrt(201). No floating point root decisions.
    def plus(*vals):
        return tuple(map(sum, zip(*vals)))

    def times(x, z):
        a, b = x
        c, d = z
        return (a*c+201*b*d, a*d+b*c)

    def scale(s, x):
        return tuple(s*v for v in x)

    one, zero = (Q(1), Q(0)), (Q(0), Q(0))
    u = (Q(-14, 30), Q(1, 30))
    d = (Q(13, 128), Q(1, 128))
    h = plus(one, scale(-2, u))
    check("boundary_field", plus(scale(180, times(u, u)), scale(168, u),
                                 scale(-1, one)) == zero)
    check("boundary_field", 14**2 < 201 < 15**2 and 0 < 13+14 < 13+15 < 32)
    # Equal weights at complementary x, 1-x, product d.
    # Odd powers average to h/2. Echoes two and four follow by doubling.
    q = scale(4, d)
    second = times(h, q)
    fourth = scale(4, times(second, plus(one, scale(-1, q))))
    odd = scale(Q(1, 2), h)
    for i, value in enumerate([odd, second, odd, fourth, odd]):
        check("two_strength_collision", value == plus(scale(y[i], one),
                                                       scale((-1)**(i+1), u)))
        check("known_gain_silent", plus(h, scale(2, u)) == one)
    # Cubic identity checked at four points. The degree is at most three.
    for e in map(Q, (0, 1, -1, 2)):
        f = [v+(-1)**(i+1)*e for i, v in enumerate(y)]
        check("cubic_identity", 72*det(gram(f, 3)) == (1+2*e)*(1-168*e-180*e**2))
    return {"root": "(sqrt(201)-14)/30", "gain": "(29-sqrt(201))/15",
            "complementary_node_product": "(13+sqrt(201))/128",
            "silent_mass_if_gain_one": "2*root"}


def reference(y):
    invs = {"hankel": (Q(1, 294912), 6240, Q(555,128), 2346),
            "cosine": (Q(1, 144), 38, Q(21,2), 298),
            "sine": (Q(1, 72), 42, 5, 210)}
    lower, upper = Q("0.00591489595859"), Q("0.00591489595860")
    result = {}
    for basis, (delta, inverse_norm, row_norm, prod_norm) in invs.items():
        a = gram(y, 3, basis)
        inv = m.inverse(a)
        check("reference_matrix", det(a) == delta and norm(inv) == inverse_norm)
        check("reference_matrix", mul(inv, a) == matrix(3, lambda i, j: int(i == j)))
        rows, products = [], []
        for s in product((-1, 1), repeat=5):
            shift = gram(s, 3, basis)
            rows.append(norm(shift))
            products.append(norm(mul(inv, shift)))
            for e in (lower, upper):
                f = [v+sign*e for v, sign in zip(y, s)]
                b = gram(f, 3, basis)
                expected = e == lower or s != (-1, 1, -1, 1, -1)
                check("corner_pd", pd(b) == expected)
                check("corner_minors", all(det([row[:k] for row in b[:k]]) > 0
                                            for k in range(1, 4)) == expected)
        check("norm_extrema", max(rows) == row_norm and max(products) == prod_norm)
        result[basis] = {"matrix": a, "inverse": inv, "det": delta, "inverse_norm": inverse_norm,
                         "row_norm": row_norm, "product_norm": prod_norm,
                         "simple_radius": 1/(row_norm*inverse_norm),
                         "product_radius": Q(1, prod_norm)}
    # Matched two-node Prony fit of the prefix in the x-tilted moments.
    h = gram(y, 3, "hankel")
    b = [row[:2] for row in h[:2]]
    v = [[row[2]] for row in h[:2]]
    c = mul(m.inverse(b), v)
    check("prefix_prony", c == [[Q(-19,80)], [Q(21,20)]])
    p5 = mul(transpose(v), c)[0][0]
    f5 = y[4]-256*(h[2][2]-p5)
    gain = (h[0][1]-c[1][0]*h[0][0])/c[0][0]
    check("prefix_prony", (p5, f5, gain) == (Q(229,2560), Q(2,5), Q(56,57)))
    check("prefix_prony", det(gram(y[:4]+[f5], 3)) == 0)
    mean = h[0][1]/h[0][0]
    poly = lambda x: x*x-c[1][0]*x-c[0][0]
    check("prefix_prony", 0 < mean < 1 and poly(0) > 0 > poly(mean) and poly(1) > 0)
    result["prefix_prony"] = {"recurrence": c, "gain": gain, "predicted_F5": f5}
    coarse = Q(1, 38*4*3)
    check("coarse_cosine", coarse == Q(1,456))
    check("root_bracket", (30*lower+14)**2 < 201 < (30*upper+14)**2)
    result.update(coarse_cosine_radius=coarse, bracket=[lower, upper])
    return result


def optical_controls(y):
    cases = {}
    for label, e, b, expected in (
        ("uniform_pass", Q(1,200), 0, True),
        ("uniform_abstain", Q(3,500), 0, False),
        ("blank_only", 0, Q(1,50), True),
        ("blank_as_independent", Q(1,50), 0, False),
        ("split_budget", Q(1,250), Q(1,200), True),
        ("split_as_independent", Q(9,1000), 0, False)):
        a = analyze(3, y, [e]*5, b, enumerate_vertices=True)
        check("optical_budgets", a["exact_robust_pd"] == expected)
        cases[label] = {"independent": e, "shared": b, "robust_pd": expected}
    # Separate raw offsets can manufacture rank. An admitted bias must undo it.
    f = echoes([(Q(1, 2), 1)], 1, 1, 5)
    shifted = [v+Q(1,1000) for v in f]
    check("blank_false_positive", pd(gram(shifted, 3)))
    check("blank_false_positive", analyze(3, shifted, [0]*5, Q(1,1000),
          witness={"atoms": [["1/2", 1]], "t": 1, "gain": 1,
                   "coefficients": [-1]})["decision"] == "unresolved")
    for i in range(6):
        radii = [Q(i*(j+1), 5000) for j in range(5)]
        b = Q(i, 2000)
        a = analyze(3, y, radii, b, enumerate_vertices=True)
        check("unequal_errors", a["exact_robust_pd"] == a["sine"]["comparison_pd"])
    for e, ok in ((Q(1,25), True), (Q(1,20), False)):
        check("old_IO5", analyze(2, [16, 54, 91], [e]*3,
                                 enumerate_vertices=True)["exact_robust_pd"] == ok)
    for f in ([0]*3, [16, 54, Q(361, 4)]):
        check("blind_or_single", analyze(2, f, [0]*3)["decision"] == "unresolved")
    check("known_gain", analyze(3, y[:4], [0]*4, known_gain=1,
          enumerate_vertices=True)["target"] == "all_support")
    # Positive Gram alone is not feasibility. Here S2>S1.
    check("inconsistent", pd(gram([1,-1,5], 2)) and
          analyze(2, [1, -1, 5], [0]*3)["decision"] == "inconsistent")
    check("inconsistent", analyze(2, [1, 5, 1], [0]*3)["decision"] == "inconsistent")
    check("inconsistent", analyze(2, [2, 1], [0]*2, known_gain=1)["decision"] ==
          "inconsistent")
    outside = echoes([(Q(i,10), Q(1,3)) for i in (1,2,3)], 1, 1, 5)
    a = analyze(3, outside, [Q(1,10**7)]*5, enumerate_vertices=True)
    check("vertex_fallback", not m.signed_z(gram(outside, 3)) and
          not a["sine"]["comparison_pd"] and a["exact_robust_pd"])
    # A positive common gain rescales the signal and its error budget together.
    for factor in (Q(1,19), Q(8)):
        a = analyze(3, [factor*v for v in y], [factor/200]*5)
        check("gain_scaling", a["exact_robust_pd"])
    return cases


def build():
    checks.clear()
    example = json.loads((BASE/"io5_example.json").read_text())
    y = list(map(Q, example["y"]))
    result = analyze(**example)
    check("example", result["decision"] == "at_least_r")
    for kw in ({"r": 0}, {"y": y[:-1]}, {"radii": [-1]*5}, {"blank": -1},
               {"extra": [[1]]}, {"y": [0.5]*5}, {"known_gain": 0},
               {"witness": dict(example["witness"], t=0)},
               {"witness": dict(example["witness"], gain=2)},
               {"witness": dict(example["witness"], coefficients=[2]*5)}):
        rejected(lambda: analyze(**(example | kw)))
    data = {"fixture": result, "reference": reference(y), "boundary": algebraic_boundary(y),
            "optical_controls": optical_controls(y), "positive_radius_fixtures": rank_controls()}
    data["checks"] = dict(checks)
    data["total"] = sum(checks.values())
    data["sha256"] = {name: hashlib.sha256((BASE/name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
                      for name in ("io5_noise.py", "verify_io5_noise.py", "io5_example.json")}
    return json.loads(json.dumps(data, default=str))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="write a new certificate, never overwrite")
    args = parser.parse_args()
    data = build()
    if args.write:
        with args.write.open("x", encoding="utf-8") as out:
            out.write(json.dumps(data, indent=2, sort_keys=True)+"\n")
    elif data != json.loads((BASE/"io5_certificate.json").read_text()):
        raise SystemExit("certificate mismatch")
    print("PASS", data["total"], "exact checks", data["checks"])
