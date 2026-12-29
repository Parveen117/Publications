"""Rebuild the EFE-13 to EFE-17 evidence record, offline, without float tolerances."""
from pathlib import Path
import argparse
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import sympy
import signature
import coupling
import evolution
import seam
import persistence
import clocks
import spectrum


def digest(name):
    return hashlib.sha256((ROOT/name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def build():
    for filename in ["certificate.json", "extension.json"]:
        original = json.loads((ROOT/filename).read_text(encoding="utf-8"))
        for name, expected in original["sha256_lf"].items():
            if digest(name) != expected:
                raise SystemExit(f"Input changed for {filename}: {name}")
    modules = [signature, coupling, evolution, seam, persistence, clocks, spectrum]
    records = {}
    for m in modules:
        data = m.run()
        if data["checks"] <= 0 or sum(data["groups"].values()) != data["checks"]:
            raise ArithmeticError(m.__name__)
        records[m.__name__] = data
    files = ["verify_paths.py", "certificate.json", "extension.json", "PATHS.md",
             "SIGNATURE.md", "COUPLING.md", "EVOLUTION.md", "SEAM.md",
             "PERSISTENCE.md", "CLOCKS.md", "SPECTRUM.md"]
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
        old = json.loads((ROOT/"paths.json").read_text(encoding="utf-8"))
        if old != record:
            changed = [k for k in old.keys() | record.keys() if old.get(k) != record.get(k)]
            raise SystemExit("certificate mismatch in " + ", ".join(sorted(changed)))
        print("PASS", record["checks"], "checks, SymPy", sympy.__version__)
        for name, result in record["records"].items():
            print(name, result["checks"])


if __name__ == "__main__":
    main()
