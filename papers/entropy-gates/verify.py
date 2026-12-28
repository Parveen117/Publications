"""Run with python3.12 -IB verify.py. All certificate arithmetic is rational."""
import argparse
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("entropy_gates", HERE / "entropy_gates.py")
eg = module_from_spec(spec)
spec.loader.exec_module(eg)


def check(ok, why):
    if not ok:
        raise AssertionError(why)


def cases():
    p = eg.example()
    for key in p:
        yield "missing_"+key, {k: v for k, v in p.items() if k != key}
    for name, field, value in [
        ("winding", "winding", 2), ("flux", "flux", "1/3"), ("seam", "seam", "other"),
        ("depth", "depth", 2), ("invalid_phase", "phase", 1), ("no_float", "phase", 0.25),
        ("boolean_winding", "winding", True)]:
        yield name, dict(p, after=dict(p["after"], **{field: value}))
    for name, updates in [
        ("indefinite_symmetric_part", dict(L=[[2, 1, 0], [-1, 2, 0], [0, 0, -1]])),
        ("positive_but_unrelated", dict(L=[[2, 0, 0], [0, 2, 0], [0, 0, 1]])),
        ("missing_row", dict(B=p["B"][:-1])),
        ("defect_leak", dict(defects=[[0, 1, 0, 0]])),
        ("zero_defect", dict(defects=[[0]*4])),
        ("empty_defects", dict(defects=[])),
        ("overburden", dict(decoder=[1, 1, 0, 0])),
        ("wrong_polarity", dict(decoder=["-4/5", 0, "-3/5", 0])),
        ("overlap", dict(rails=[[0, "3/4"], ["3/4", 1]])),
        ("bad_order", dict(rails=[[0, "-1/4"], ["3/4", 1]])),
        ("endpoint_collision", dict(threshold="109/100", margin="1/100", error=0)),
        ("excess_margin", dict(margin="126/1000")),
        ("excess_error", dict(error="32/1000")),
        ("zero_margin", dict(margin=0)),
        ("negative_error", dict(error="-1/8")),
        ("extra_field", dict(approval=True)),
        ("unknown_threshold", dict(threshold=None)),
        ("nominal_only", dict(threshold="3/2", error=0, margin="3/10")),
    ]:
        yield name, dict(p, **updates)


def build():
    p = eg.example()
    r = eg.evaluate(p)
    check(r["status"] == "PASS_MODEL" and r["available_margin"] == Q(1, 8), "margin")
    check(r["E_AND"] == {"00": 0, "01": 0, "10": 0, "11": 1}, "AND")
    check(r["E_NAND"] == {"00": 1, "01": 1, "10": 1, "11": 0}, "NAND")
    lo = [("01", 3, "1/2"), ("10", 3, "1/2")]
    hi = [("11", 0, 1)]
    opt = eg.check_optimum(r["rows"], p["decoder"], lo, hi)
    check(opt["radius"] == Q(5, 32) and opt["threshold"] == Q(997, 800), "optimum")
    axis = dict(p, decoder=[1, 0, 0, 0], threshold="11/8")
    plain = eg.evaluate(axis)
    check(plain["best_margin"] == Q(3, 32) and plain["status"] == "ABSTAIN", "axis")
    check(eg.evaluate(dict(axis, margin="3/32"))["status"] == "PASS_MODEL", "axis boundary")
    # A conventional linear detector using the same two features.
    grid = 0
    for i, j in product(range(2), repeat=2):
        row = r["rows"][str(i)+str(j)]
        for u, v in product(range(17), repeat=2):
            a, b = Q(48*i+u, 64), Q(48*j+v, 64)
            score = Q(4, 5)*(a+b)+Q(9, 25)*a*b
            q = 2*(a*a+b*b)+Q(9, 25)*a*a*b*b
            check(row["lower"] <= score <= row["upper"] and q <= row["q_max"], "bounds")
            for noise in (Q(-1, 32), Q(1, 32)):
                signed = score+noise-Q(997, 800)
                check(signed*(1 if i*j else -1) >= Q(1, 8), "conventional detector")
                grid += 1
    # The negative control passes if only the four drive centers 0,1 are checked.
    nominal = dict(p, threshold="3/2", error=0, margin="3/10", rails=[[0, 0], [1, 1]])
    check(eg.evaluate(nominal)["status"] == "PASS_MODEL", "nominal example")
    # Matched scalar costs can hide different orientations.
    transpose = dict(p, L=[list(row) for row in zip(*p["L"])])
    rev = eg.evaluate(transpose)
    check(rev["status"] == "PASS_MODEL", "transpose")
    orientation_changes = 0
    for k, row in r["rows"].items():
        for a, b in zip(row["corners"], rev["rows"][k]["corners"], strict=True):
            check(a["q"] == b["q"] and a["score"] == b["score"], "scalar collision")
            check(a["orientation"] == tuple(-x for x in b["orientation"]), "orientation")
            orientation_changes += int(a["orientation"] != b["orientation"])
    rejected = {}
    for name, bad in cases():
        result = eg.circuit(bad, 1, 1, 0)
        check(result["status"] == "ABSTAIN" and
              all(k not in result for k in ("E_AND", "E_NAND", "carry", "sum", "xor")),
              name)
        rejected[name] = result["reason"]
    addition = {}
    for a, b, c in product(range(2), repeat=3):
        result = eg.circuit(p, a, b, c)
        check(result["sum"]+2*result["carry"] == a+b+c and result["xor"] == a ^ b,
              "full adder")
        check(len(result["trace"]) == 9, "gate count")
        addition[f"{a}{b}{c}"] = result
    return dict(schema="recognition-entropy-gates/5", scope="synthetic normalized model",
                model=p, certificate=r, low_mix=lo, high_mix=hi, optimum=opt,
                one_channel_margin=plain["best_margin"], equal_feature_checks=grid,
                changed_orientation_corners=orientation_changes, negative_controls=rejected,
                full_adder=addition)


def encoded():
    return (json.dumps(build(), indent=2, sort_keys=True, default=str)+"\n").encode()


def verify(blob):
    check(blob == encoded(), "certificate mismatch")
    return json.loads(blob)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit", action="store_true")
    if parser.parse_args().emit:
        print(encoded().decode(), end="")
    else:
        r = verify((HERE / "certificate.json").read_bytes())
        print("PASS | five gates | E-AND/E-NAND | XOR and full adder 8/8")
        print("margin 3/32 -> 1/8 | matched linear detector ties |",
              r["equal_feature_checks"], "grid checks |", len(r["negative_controls"]), "abstentions")
        print("ABSTAIN_UNCERTIFIED_CHANNEL | synthetic model only")
