"""Rebuild the EFE-8 to EFE-12 evidence record, offline, without float tolerances."""
from pathlib import Path
import argparse
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import sympy
import target
import inverse
import warp
import selection
import compass
import balance


def digest(name):
    return hashlib.sha256((ROOT/name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def build():
    original = json.loads((ROOT/"certificate.json").read_text(encoding="utf-8"))
    for name, expected in original["sha256_lf"].items():
        if digest(name) != expected:
            raise SystemExit("Original EFE-1 to EFE-7 file changed: " + name)
    modules = [target, inverse, warp, selection, compass, balance]
    records = {}
    for m in modules:
        data = m.run()
        if data["checks"] <= 0 or sum(data["groups"].values()) != data["checks"]:
            raise ArithmeticError(m.__name__)
        records[m.__name__] = data
    files = ["verify_extension.py", "certificate.json", "CONTINUATION.md", "TARGET.md",
             "INVERSE.md", "WARP.md", "SELECTION.md", "COMPASS.md"]
    files.extend(m.__name__+".py" for m in modules)
    return {"schema": 1, "scope": "Local identities and conditional models. No empirical data.",
            "checks": sum(v["checks"] for v in records.values()),
            "sha256_lf": {f: digest(f) for f in sorted(files)}, "records": records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="Create a new comparison file, never replace")
    args = parser.parse_args()
    record = build()
    if args.write is not None:
        with args.write.open("x", encoding="utf-8") as f:
            f.write(json.dumps(record, sort_keys=True, indent=2)+"\n")
        print("CREATED", args.write)
    else:
        old = json.loads((ROOT/"extension.json").read_text(encoding="utf-8"))
        if old != record:
            changed = [k for k in old.keys() | record.keys() if old.get(k) != record.get(k)]
            raise SystemExit("certificate mismatch in " + ", ".join(sorted(changed)))
        print("PASS", record["checks"], "checks, SymPy", sympy.__version__)
        for name, result in record["records"].items():
            print(name, result["checks"])


if __name__ == "__main__":
    main()
