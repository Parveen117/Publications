"""Replay IF-1 through IF-6 offline, independently of the EFE studies."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import sympy
import interaction
import winding
import observations
import deflection
import entropy
import tides


def digest(name):
    data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def build():
    files = ["FEEDBACK.md", "verify_feedback.py"]
    records = {}
    for module in (interaction, winding, observations, deflection, entropy, tides):
        name = module.__name__
        if Path(module.__file__).resolve() != ROOT / (name + ".py"):
            raise RuntimeError("Module outside this directory: " + name)
        record = module.run()
        counts = list(record["groups"].values())
        if (not counts or any(type(n) is not int or n < 1 for n in counts)
                or sum(counts) != record["checks"]):
            raise ArithmeticError("Incorrect group counts: " + name)
        records[name] = record
        files.extend([name + ".py", name.upper() + ".md"])
    return {"schema": 1,
            "scope": "EMK pair updates, windings, path likelihoods and conditional tidal comparisons. No empirical observations.",
            "checks": sum(r["checks"] for r in records.values()),
            "records": records, "sha256_lf": {f: digest(f) for f in sorted(files)}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="Create a fresh comparison file")
    args = parser.parse_args()
    record = build()
    text = json.dumps(record, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if json.loads(text) != record:
        raise ValueError("Record did not round-trip through JSON")
    if args.write is not None:
        with args.write.open("x", encoding="utf-8") as f:
            f.write(text)
        print("CREATED", args.write, record["checks"], "checks")
        return
    old = json.loads((ROOT / "feedback.json").read_text(encoding="utf-8"))
    if old != record:
        changed = [k for k in old.keys() | record.keys() if old.get(k) != record.get(k)]
        raise SystemExit("certificate mismatch in " + ", ".join(sorted(changed)))
    print("PASS", record["checks"], "checks, SymPy", sympy.__version__)
    for name, result in record["records"].items():
        print(name, result["checks"])


if __name__ == "__main__":
    main()
