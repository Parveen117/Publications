from __future__ import annotations

import argparse
import json
from pathlib import Path

from rh_framework.l0_rank_one_seam_jet import PASS, fixture_report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--fixture",
        choices=("subcritical", "threshold", "supercritical"),
        default="threshold",
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    report = fixture_report(args.fixture)
    text = json.dumps(report, indent=2, sort_keys=True)
    print(text)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    print(report["status"])
    print("L0_RANK_ONE_SEAM_JET_SHA256 =", report["certificate_sha256"])
    return 0 if report["status"] == PASS else 1


if __name__ == "__main__":
    raise SystemExit(main())
