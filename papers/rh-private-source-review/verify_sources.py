"""Check the frozen source archive without executing any scientific source.

This verifies consistency with the committed source map. It does not establish
the correctness of source claims, independent source truth, or an RH proof.
"""
from pathlib import Path
import ast
import hashlib
import json
import sys


def main() -> int:
    if sys.version_info[:2] != (3, 12):
        raise RuntimeError("Use Python 3.12 for this archive check.")
    root = Path(__file__).resolve().parent
    repo = root.parent.parent
    source_map = json.loads((root / "SOURCE_MAP.json").read_text())
    errors = []
    for item in source_map["files"]:
        path = (repo / item["destination"]).resolve()
        if not path.is_relative_to(root / "sources"):
            errors.append(f"source destination outside archive: {item['destination']}")
            continue
        data = path.read_bytes()
        header = b"blob " + str(len(data)).encode("ascii") + b"\0"
        checks = {
            "size": len(data) == item["bytes"],
            "sha256": hashlib.sha256(data).hexdigest() == item["sha256"],
            "git_blob": hashlib.sha1(header + data).hexdigest() == item["source_git_blob"],
        }
        for name, ok in checks.items():
            if not ok:
                errors.append(f"{item['destination']}: {name}")
    python_files = list(root.rglob("*.py"))
    for path in python_files:
        ast.parse(path.read_text(), filename=str(path))
    for path in root.rglob("*.json"):
        json.loads(path.read_text())
    inventory = json.loads((root / "BRANCH_INVENTORY.json").read_text())
    branch_count = len(inventory["branches"])
    head_count = len({row["head"] for row in inventory["branches"]})
    if branch_count != 34 or head_count != 31:
        errors.append("branch/head count mismatch")
    result = {
        "scope": "SOURCE_IDENTITY_AND_STATIC_SYNTAX_ONLY",
        "source_files": len(source_map["files"]),
        "python_files_parsed": len(python_files),
        "branches": branch_count,
        "distinct_heads": head_count,
        "scientific_code_executed": False,
        "errors": errors,
        "passed": not errors,
    }
    print(json.dumps(result, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
