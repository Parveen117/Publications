"""Replay IF-12 through IF-16 offline with the original IF-10 and IF-11 operators."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import sympy
import schedule
import gain
import reciprocal
import routing
import contacts
import history_graph
import inertia
import attraction
import front


def digest(name):
    data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def build():
    files = ["COLLECTIVE.md", "verify_collective.py"]
    for module in (schedule, gain, reciprocal, routing):
        name = module.__name__
        if Path(module.__file__).resolve() != ROOT / (name + ".py"):
            raise RuntimeError("Unexpected input module " + name)
        files.append(name + ".py")
    records = {}
    for module in (contacts, history_graph, inertia, attraction, front):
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
            "scope": "IF-12 to IF-16, conditional finite networks of calibrated contacts. No gravitational input or measured data.",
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
    old = json.loads((ROOT / "collective.json").read_text(encoding="utf-8"))
    if old != record:
        changed = [k for k in old.keys() | record.keys() if old.get(k) != record.get(k)]
        raise SystemExit("certificate mismatch in " + ", ".join(sorted(changed)))
    print("PASS", record["checks"], "checks, SymPy", sympy.__version__)
    for name, result in record["records"].items():
        print(name, result["checks"])


if __name__ == "__main__":
    main()
