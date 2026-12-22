"""Recompute the exact evidence. Default mode compares with the committed JSON.
python3.12 -IB verify.py
python3.12 -IB verify.py --matrices    # also run SymPy SU(2) checks
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
from invariants import (echoes, moments, hankel, cosine_gram, determinant, witness,
                        dispersion, cosine_dispersion, certify_two)
import check_words
import check_content


def build():
    counts = Counter()

    def check(label, predicate):
        if not predicate:
            raise ValueError("failed: "+label)
        counts[label] += 1

    def rejects(label, call):
        try:
            call()
        except (ValueError, TypeError):
            counts[label] += 1
            return
        raise ValueError("missing rejection: "+label)

    summary = {"scope": "exact model and synthetic fixtures only",
               "schema": "incomplete-observation-1"}
    summary["finite_content"] = check_content.run(check)
    summary["mixed_words"] = check_words.run(check)
    # Threshold witnesses. Every pair agrees strictly before its first separating pass.
    table = []
    for r in range(2, 9):
        for mode in ("unknown", "calibrated", "silent"):
            pair = witness(r, mode)
            target = 2*r-(2 if mode == "calibrated" else 1)
            check("gain_"+mode, (pair[0][1] == pair[1][1]) == (mode != "unknown"))
            check("support", [sum(k > 0 for k, p in rows) for rows, g in pair] == [r, r-1])
            for t in [Q(1, 32), Q(3, 16), Q(1, 4), Q(2, 3), Q(1)]:
                a, b = [echoes(rows, t, g, 2*r+1) for rows, g in pair]
                check("indistinguishable_"+mode, a[:target-1] == b[:target-1])
                check("separated_"+mode, a[target-1] != b[target-1])
                for j, (f, (rows, g)) in enumerate(zip([a, b], pair)):
                    s = moments(f)
                    for k, m in enumerate(s, start=1):
                        check("moment_identity", m == g*sum(p*(t*x)**k for x, p in rows))
                    check("same_dispersion", dispersion(f) == cosine_dispersion(f))
                    check("moment_ratio", dispersion(f) == s[0]*s[2]/s[1]**2-1)
                    known = g if mode == "calibrated" else None
                    det = determinant(hankel(f[:target], r, known))
                    check("threshold_det", det > 0 if j == 0 else det == 0)
                    for size in (r-1, r, r+1):
                        mono = determinant(hankel(f, size))
                        trig = determinant(cosine_gram(f, size))
                        check("matched_rank", (mono > 0 and trig > 0) if size <= r-j else mono == trig == 0)
            table.append(dict(visible=r, mode=mode, first_distinct_pass=target,
                              worst_case_blocks=4*target))
    summary["thresholds"] = table
    cases = [([(Q(5, 8), 1)], Q(512, 5)),
             ([(Q(1, 4), Q(1, 2)), (Q(3, 4), Q(1, 2))], 128)]
    samples = [echoes(law, Q(1, 4), g, 3) for law, g in cases]
    check("example", samples == [[16, 54, Q(361, 4)], [16, 54, 91]])
    check("example", list(map(dispersion, samples)) == [0, Q(3, 25)])
    check("noise", certify_two(samples[1], "0.04") == "at_least_two_conditional")
    check("noise", certify_two(samples[1], "0.05") == "unresolved")
    check("noise", certify_two([16, 54, 89], 0) == "inconsistent")
    check("noise", certify_two([0, 0, 0], 0) == "unresolved")
    check("drift", dispersion(samples[0][:2]+[samples[0][2]+Q(3, 4)]) == Q(3, 25))
    rejects("blind", lambda: dispersion([0, 0, 0]))
    rejects("blind", lambda: dispersion([1, 4, 9]))
    rejects("gain", lambda: echoes([(1, 1)], 1, -1, 3))
    rejects("weights", lambda: echoes([(1, 2), (0, -1)], 1, 1, 3))
    rejects("short", lambda: hankel([1, 2], 2))
    rejects("negative_error", lambda: certify_two([1, 2, 3], -1))
    rejects("inexact_input", lambda: dispersion([1, 2, 3.0]))
    summary["three_pass"] = [{"F": list(map(str, f)), "D": str(dispersion(f)),
                               "conventional_D": str(cosine_dispersion(f))} for f in samples]
    summary["checks"] = dict(counts)
    summary["total"] = sum(counts.values())
    names = ["verify.py", "invariants.py", "check_words.py", "check_content.py", "verify_su2.py"]
    summary["code_sha256"] = {n: hashlib.sha256((BASE/n).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
                               for n in names}
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrices", action="store_true")
    parser.add_argument("--write", type=Path, help="new output path, never overwrites")
    args = parser.parse_args()
    result = build()
    if args.matrices:
        out = subprocess.check_output([sys.executable, "-B", str(BASE/"verify_su2.py")], text=True)
        result["matrices"] = json.loads(out)
    if args.write:
        if not args.matrices:
            parser.error("--write requires --matrices")
        with args.write.open("x", encoding="utf-8") as f:
            json.dump(result, f, sort_keys=True, indent=2)
            f.write("\n")
    else:
        reference = json.loads((BASE/"certificate.json").read_text())
        if not args.matrices:
            del reference["matrices"]
        if result != reference:
            raise SystemExit("certificate mismatch")
    print("PASS", result["total"], "exact checks including", result["mixed_words"], "mixed words")
    print("Matched conventional D and rank checks", result["checks"]["same_dispersion"],
          result["checks"]["matched_rank"])
    if args.matrices:
        print("SymPy matrix and symbolic equalities", result["matrices"]["exact_equalities"],
              "blind rejections", result["matrices"]["blind_rejections"])
    else:
        print("Optional SymPy run omitted. Use --matrices for the full replay.")


if __name__ == "__main__":
    main()
