from __future__ import annotations

import argparse
import json
from pathlib import Path

from rh_framework.l0_finite_shadow_demand import (
    PASS,
    build_finite_shadow_report,
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    report = build_finite_shadow_report(args.root)
    text = json.dumps(report, indent=2, sort_keys=True)
    print(text)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    print(report["status"])
    print("L0_FINITE_SHADOW_DEMAND_SHA256 =", report["certificate_sha256"])
    return 0 if report["status"] == PASS else 1


if __name__ == "__main__":
    raise SystemExit(main())
