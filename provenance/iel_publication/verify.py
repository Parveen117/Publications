"""Candidate-bound publication receipt verifier; no scientific code is executed."""
import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

SCHEMA = "iel-publication-receipt/1"
MAX_NODES = 32
MAX_FRONTIER = 256
SHA1 = re.compile(r"[0-9a-f]{40}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
IDENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z")

def require(condition, message):
    if not condition:
        raise ValueError(message)

def keys(obj, wanted):
    require(isinstance(obj, dict) and set(obj) == set(wanted.split()), "unexpected or missing fields")

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def matches(regex, value):
    return isinstance(value, str) and regex.fullmatch(value) is not None

def no_duplicates(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, "duplicate JSON key: " + k)
        obj[k] = v
    return obj

def read_receipt(path):
    def reject_constant(value):
        raise ValueError("nonfinite JSON: " + value)
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=no_duplicates, parse_constant=reject_constant)

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"),
        ensure_ascii=True, allow_nan=False).encode("ascii")).hexdigest()

def git(repo, *args):
    env = dict(os.environ, GIT_NO_REPLACE_OBJECTS="1")
    result = subprocess.run(["git", "-C", str(repo), *args], stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, env=env, check=False)
    require(result.returncode == 0, "Git object/ancestry unavailable or invalid: " + args[0])
    return result.stdout

def path_ok(path):
    return (isinstance(path, str) and bool(path) and not path.startswith("/")
            and not any(c in path for c in ("\0", "\n", "\r", "\\", ":"))
            and all(part not in ("", ".", "..") for part in path.split("/")))

def blob_record(repo, candidate, path):
    require(path_ok(path), "unsafe artifact path")
    raw = git(repo, "ls-tree", "-z", candidate, "--", ":(literal)" + path)
    require(raw.count(b"\0") == 1 and raw.endswith(b"\0"), "artifact absent or ambiguous: " + path)
    meta, actual = raw[:-1].split(b"\t", 1)
    mode, kind, oid = meta.decode("ascii").split()
    require(actual == path.encode("utf-8") and kind == "blob" and mode in ("100644", "100755"),
            "artifact is not a regular file at the exact candidate path")
    body = git(repo, "cat-file", "blob", oid)
    return {"path": path, "git_blob": oid, "sha256": hashlib.sha256(body).hexdigest()}

def frontier(sets):
    out = []
    for s in sorted(set(sets), key=lambda x: (len(x), tuple(sorted(x)))):
        if not any(t <= s for t in out):
            out.append(s)
            require(len(out) <= MAX_FRONTIER, "repair frontier exceeds profile; review manually")
    return out

def verify(repo, receipt, expected_candidate=None, expected_digest=None):
    keys(receipt, "schema repository base candidate tree claim nodes root previous_receipt_sha256")
    require(receipt["schema"] == SCHEMA and receipt["repository"] == "Monty-Dabas/Publications",
            "wrong schema or repository")
    base, candidate, tree = (receipt[k] for k in ("base", "candidate", "tree"))
    require(all(matches(SHA1, v) for v in (base, candidate, tree)) and base != candidate,
            "full distinct base and candidate commit IDs and full tree ID required")
    if expected_candidate is not None:
        require(candidate == expected_candidate, "candidate does not match trusted expected revision")
    prior = receipt["previous_receipt_sha256"]
    require(prior is None or matches(SHA256, prior), "invalid previous receipt digest")
    commit = git(repo, "rev-parse", "--verify", candidate + "^{commit}").decode().strip()
    require(commit == candidate, "candidate must be a commit, not a tag")
    require(git(repo, "rev-parse", "--verify", base + "^{commit}").decode().strip() == base,
            "base must be a commit")
    require(git(repo, "rev-parse", "--verify", candidate + "^{tree}").decode().strip() == tree,
            "candidate tree mismatch")
    git(repo, "merge-base", "--is-ancestor", base, candidate)
    claim = receipt["claim"]
    keys(claim, "id statement scope")
    require(matches(IDENT, claim["id"]) and all(nonempty(claim[k]) for k in ("statement","scope")),
            "claim id, statement and scope required")
    nodes = receipt["nodes"]
    require(isinstance(nodes, list) and 1 <= len(nodes) <= MAX_NODES, "invalid node count")
    values, edges, artifacts = {}, {}, {}
    conflicts = []
    for node in nodes:
        require(isinstance(node, dict), "node must be an object")
        name = node.get("id")
        require(matches(IDENT, name) and name not in values, "invalid or duplicate node ID")
        kind = node.get("kind")
        if kind == "evidence":
            keys(node, "id kind state evidence_class record artifacts")
            state = node["state"]
            require(state in ("PASS", "MISSING", "CONTRADICTION"), "invalid evidence state")
            require(node["evidence_class"] in ("artifact_presence", "written_proof_review",
                "recorded_replay", "independent_replay", "simulation", "physical_measurement",
                "external_review", "engineering_qualification"), "invalid evidence class")
            require(nonempty(node["record"]), "evidence record required")
            files = node["artifacts"]
            require(isinstance(files, list) and len(files) <= 32, "invalid artifact list")
            require(state == "MISSING" or bool(files), "pass/contradiction requires candidate artifact")
            seen = set()
            for item in files:
                keys(item, "path git_blob sha256")
                p = item["path"]
                require(path_ok(p) and p not in seen, "duplicate or unsafe artifact")
                seen.add(p)
                require(matches(SHA1, item["git_blob"]) and matches(SHA256, item["sha256"]),
                        "invalid artifact digest")
                if p not in artifacts:
                    artifacts[p] = blob_record(repo, candidate, p)
                require(item == artifacts[p], "candidate artifact mismatch: " + p)
            edges[name] = set()
            if state == "PASS":
                values[name] = [frozenset()]
            elif state == "MISSING":
                values[name] = [frozenset([name])]
            else:
                conflicts.append(name)
                values[name] = []
        elif kind == "gate":
            keys(node, "id kind alternatives")
            alternatives = node["alternatives"]
            require(isinstance(alternatives, list) and 1 <= len(alternatives) <= MAX_NODES,
                    "invalid prerequisite alternatives")
            options = []
            edges[name] = set()
            for alternative in alternatives:
                require(isinstance(alternative, list) and 1 <= len(alternative) <= MAX_NODES
                        and all(matches(IDENT, d) and d in values for d in alternative),
                        "unknown, cyclic or out-of-order prerequisite")
                require(len(set(alternative)) == len(alternative), "duplicate prerequisite")
                edges[name].update(alternative)
                combined = [frozenset()]
                for dep in alternative:
                    combined = frontier(a | b for a in combined for b in values[dep])
                options = frontier(options + combined)
            values[name] = options
        else:
            raise ValueError("unknown node kind")
    root = receipt["root"]
    require(matches(IDENT, root) and root in values, "missing root")
    reachable, pending = set(), [root]
    while pending:
        x = pending.pop()
        if x not in reachable:
            reachable.add(x)
            pending.extend(edges[x])
    require(reachable == set(values), "unconnected evidence: all nodes must belong to the root")
    result_digest = digest(receipt)
    if expected_digest is not None:
        require(matches(SHA256, expected_digest) and result_digest == expected_digest,
                "receipt does not match trusted expected digest")
    repairs = values[root]
    if conflicts:
        decision, repairs = "CONTRADICTION", []
    elif frozenset() in repairs:
        decision = "SUPPORTED"
    else:
        decision = "REQUEST_EVIDENCE"
    return {"schema": "iel-publication-verification/1", "candidate": candidate, "tree": tree,
            "receipt_sha256": result_digest, "decision": decision,
            "minimal_missing_sets": [sorted(x) for x in repairs if x],
            "contradictions": sorted(conflicts), "checked_artifact_count": len(artifacts),
            "candidate_anchor_checked": expected_candidate is not None,
            "receipt_anchor_checked": expected_digest is not None,
            "scope": "Declared evidence record and Git objects only; no proof or experiment executed; no merge authorization."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt")
    parser.add_argument("--repo", default=".")
    parser.add_argument("--expected-candidate")
    parser.add_argument("--expected-digest")
    args = parser.parse_args()
    try:
        result = verify(args.repo, read_receipt(args.receipt), args.expected_candidate, args.expected_digest)
    except (ValueError, OSError) as exc:
        parser.exit(2, "INVALID: " + str(exc) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
