"""Read-only replay by default. Reject mismatches even under python -O."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent


def require(condition, name):
    if not condition:
        raise ArithmeticError(name)


def zero(residual, name):
    entries = list(residual) if isinstance(residual, s.MatrixBase) else [residual]
    for value in entries:
        require(s.cancel(value) == 0, f"{name}: residual {value}")


def rejects(callback, failure, name):
    try:
        callback()
    except failure:
        return name
    raise ArithmeticError(f"false acceptance: {name}")


def replay(label, inputs, checks, controls, samples):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true",
                        help="explicitly regenerate the local reference after review")
    args = parser.parse_args()
    passed = []
    for test in checks:
        test()
        passed.append(test.__name__)
    negative = controls()
    require(negative and len(negative) == len(set(negative)), "missing or duplicate controls")
    record = {
        "schema": 1, "chapter": label, "status": "PASS",
        "scope": "Conditional mathematical checks only. No observations.",
        "sha256": {name: sha256((HERE/name).read_bytes()).hexdigest()
                   for name in ("certificate.py", *inputs)},
        "exact_groups": passed, "rejections": negative,
        "evidence": samples(),
    }
    output = json.dumps(record, indent=2, sort_keys=True, allow_nan=False) + "\n"
    reference = HERE / (label + ".json")
    if args.write:
        reference.write_bytes(output.encode("utf-8"))
    if reference.read_bytes() != output.encode("utf-8"):
        raise SystemExit(f"{label}: certificate mismatch. Inspect the inputs and results.")
    print(f"PASS {label}: {len(passed)} exact groups, {len(negative)} rejections, "
          f"{reference.name} matched")
