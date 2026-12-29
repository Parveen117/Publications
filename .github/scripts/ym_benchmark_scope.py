#!/usr/bin/env python3
"""Conservative Yang-Mills PR applicability check. Uncertain => full replay."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

RH_PREFIXES = (
    "papers/layered-shunya/prime-gamma-flux/",
    "papers/relational-cut-dynamics/",
    "papers/directional-information-flatness/",
)
RH_FILES = frozenset({
    "README.md",
    "papers/layered-shunya/README.md",
    ".github/workflows/layered-shunya.yml",
    ".github/workflows/relational-cut-dynamics.yml",
    ".github/workflows/directional-information-flatness.yml",
})

def full_replay(event, paths):
    if event != "pull_request" or not paths:
        return True
    return any(not (path in RH_FILES or any(path.startswith(p) for p in RH_PREFIXES))
               for path in paths)

def changed_paths(base):
    if not base or not all(c in "0123456789abcdef" for c in base) or len(base) != 40:
        raise ValueError("missing exact base SHA")
    subprocess.run(["git", "merge-base", "--is-ancestor", base, "HEAD"], check=True)
    raw = subprocess.check_output(["git", "diff", "--no-renames", "--name-only", "-z", base, "HEAD", "--"])
    return tuple(p.decode("utf-8", "strict") for p in raw.split(b"\x00") if p)

def self_test():
    rh="papers/layered-shunya/prime-gamma-flux/NEW.md"
    ym="papers/yang-mills-certified-benchmark/certificates/ym37_space_transfer.py"
    cases=[
        ("pull_request", [rh], False),
        ("pull_request", [rh,"README.md",".github/workflows/layered-shunya.yml"], False),
        ("pull_request", ["papers/relational-cut-dynamics/verify.py"], False),
        ("pull_request", ["papers/directional-information-flatness/THEOREM.md"], False),
        ("pull_request", [rh,ym], True),
        ("pull_request", [rh,"pyproject.toml"], True),
        ("pull_request", [rh,"conftest.py"], True),
        ("pull_request", [rh,".github/workflows/yang-mills-benchmark.yml"], True),
        ("pull_request", [rh,".github/scripts/ym_benchmark_scope.py"], True),
        ("pull_request", ["papers/layered-shunya/THEOREM.md"], True),
        ("pull_request", ["papers/nsb1-nonlinear-spectral-blindness/verify.py"], True),
        ("pull_request", [], True),
        ("push", [rh], True),
        ("workflow_dispatch", [rh], True),
        ("pull_request", ["unknown.md"], True),
    ]
    for event, paths, expected in cases:
        if full_replay(event,paths) != expected:
            raise RuntimeError((event,paths,expected))
    print(f"Scope regression controls: {len(cases)} passed")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args=parser.parse_args()
    self_test()
    if args.self_test:
        return
    event=os.environ.get("GITHUB_EVENT_NAME","")
    run=True
    if event=="pull_request":
        try:
            paths=changed_paths(os.environ.get("PR_BASE_SHA",""))
            run=full_replay(event,paths)
            print(f"Changed paths audited: {len(paths)}")
            for path in paths:
                print(repr(path))
        except (OSError,ValueError,subprocess.CalledProcessError) as exc:
            print(f"Scope unavailable; requiring full replay: {exc}")
    msg=("Applicable: executing the original complete benchmark."
         if run else "Not applicable: audited RH-only PR scope. No Yang-Mills replay was performed; push/main and mixed PRs retain the full benchmark.")
    print(msg)
    with Path(os.environ["GITHUB_OUTPUT"]).open("a",encoding="utf-8") as f:
        f.write(f"full_replay={'true' if run else 'false'}\n")
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a",encoding="utf-8") as f:
        f.write(f"## Yang-Mills benchmark applicability\n\n{msg}\n")
if __name__=="__main__":
    main()
