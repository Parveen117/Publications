# IEL publication receipts — evidence before canonical commitment

30 December 2026 · Prospective pilot. Publications applies the same recognition architecture used in the [merged IEL adaptive evidence and memory release](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/blob/c8eeb86bef3bc694617f63fdf70eca21a29811f9/covariant/DEC30_APPLICATION_UPGRADES.md) and [causal receipt](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/blob/c8eeb86bef3bc694617f63fdf70eca21a29811f9/covariant/CAUSAL_RECEIPT.md). The [IEL governance pilot PR #7](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/pull/7) is a proposal, not a merged mandatory policy. This is a specialized finite Boolean prerequisite adapter, not an import or claim of equivalence to the rational IEL rank planner.

## What a publication receipt recognizes

The review operator declares a claim and its scope, exact base/candidate/tree, evidence leaves and a dependency graph. Each leaf has a typed evidence class, descriptive record and status PASS, MISSING or CONTRADICTION. A PASS or CONTRADICTION must identify regular candidate files by Git blob ID and SHA-256. File presence, recorded replay, independent replay, written proof review, physical measurements and engineering qualification are different evidence classes. Do not label one class as another; the verifier checks declared metadata and artifact bytes, not the veracity of the declaration. All prerequisites must point to prior declared nodes and every node must be reachable from the root. A gate is a nonempty disjunction of nonempty conjunctions of prerequisites. Declare alternatives only if they genuinely satisfy the same scoped requirement; independent proof review must never be replaced by a mere numerical replay.

The verifier reads Git objects rather than worktree files, checks commit and tree identity, base ancestry and each artifact byte digest; it checks the exact receipt digest if an independently trusted expected digest is supplied. No arbitrary command named by a receipt is executed. No source, test, certificate or release is modified during verification.

**Decision:** if any declared (root-reachable) leaf reports contradiction, report CONTRADICTION conservatively, even if another route passes. Otherwise report SUPPORTED if the root has a complete declared route; if not, report REQUEST_EVIDENCE with every inclusion-minimal missing leaf set in the bounded profile. SUPPORTED means the declared contract is satisfied; it is not a proof of a theorem or permission to merge. INVALID is separate from a valid unresolved receipt. A successful CLI exit means the receipt was structurally replayed, not that its decision is SUPPORTED.

## Exact finite closure and missing-evidence proof

For node v, let F(v) be the antichain of inclusion-minimal missing leaf sets that, if supplied with passing declarations, would satisfy v under the declared consistent prerequisite model. A PASS leaf has F = {empty set}; MISSING leaf i has F = {{i}}; a contradictory leaf has F = empty family. For a conjunctive alternative A, enumerate unions of one set from each prerequisite frontier; then discard every set containing a proper subset already in the family. For a gate take the union of the families of its alternatives and again retain only inclusion-minimal sets.

Induct on declared topological order. Every leaf frontier is exactly correct by definition. A conjunctive route can be completed precisely when every prerequisite can be completed. Any completing set contains a minimal completion for each prerequisite (finite ground set), hence contains their union; conversely every such union suffices. A disjunctive gate needs at least one completing alternative, so its completion sets are the upward closure of their union. Removing dominated sets does not change upward closure, including during incremental conjunction. This proves exactness for each node and the root. A minimum-cardinality set is a smallest member of the resulting antichain, but inclusion-minimal sets of larger cardinality may be operationally preferable. Prerequisites can share missing leaves, so summing separate costs can overcount. A separate conservative contradiction veto avoids using a different route to conceal a declared conflict.

The profile is deliberately bounded to 32 nodes and 256 retained frontier members; if an intermediate antichain would exceed the profile, the verifier fails closed for manual review. No complexity or speed advantage over conventional Boolean dependency evaluation is asserted. The graph and evidence selection belong to an authorized human/review integration; no universal automatic extraction of theorem dependencies from text is claimed.

## Actual Publications pilot — EMK-G3

[Merge #401](https://github.com/Monty-Dabas/Publications/pull/401) preserves original G3 evidence and links a corrected inverse-fibre deck. Use [the pinned candidate](https://github.com/Monty-Dabas/Publications/commit/b2416e7428773856edc3f893cae06dcfd10414be), its first parent and tree. The [example receipt](emkg3_pilot.json) includes corrected derivation, historical certificate, verifier and test files. The four source bytes were retrieved at that candidate; each reconstructed Git blob ID matched its GitHub-reported object ID. SHA-256 values are recorded independently of Git SHA-1. No new mathematical proof review or G3 numeric replay was performed. The pilot is a new review contract, not a retroactive judgement of #401 or its CI.

Expected decision for the declared contract: REQUEST_EVIDENCE. Independent written proof review must be retained, together with one of two independent replay routes; neither route substitutes for a proof review. Minimal missing sets:

- independent-lab-replay + independent-proof-review
- independent-proof-review + independent-replay

From a clone containing the pinned candidate and its ancestry:

    python -B provenance/iel_publication/verify.py provenance/iel_publication/emkg3_pilot.json --expected-candidate b2416e7428773856edc3f893cae06dcfd10414be --expected-digest 180dfb6bdb82482d863f5806f1d7186f5445f5fbda8d8155e20772ea9c729854

The digest above is a reproducibility pin in this branch, not an independent trusted timestamp or external anchor. The initial author audit inspected the GitHub commit and pinned file objects; the [dedicated CI workflow](../../.github/workflows/iel-publication-receipt.yml) now checks the actual candidate and first parent in a repository checkout, verifies both normal and optimized output, and compares the exact expected missing-evidence sets. See the [workflow runs](https://github.com/Monty-Dabas/Publications/actions/workflows/iel-publication-receipt.yml) for live outcomes; a passing receipt replay is not independent scientific proof review. A future independently obtained review artifact must be bound to a new fixed candidate (preserving old artifact pins and prior receipt reference), not inserted into the old candidate.

## Local exact control tests

    python -B -m unittest discover -s provenance/iel_publication -p test_verify.py
    python -OB -m unittest discover -s provenance/iel_publication -p test_verify.py

21/21 tests passed in each mode using temporary synthetic Git repositories; no scientific certificates were rerun. Controls include wrong tree/blob/SHA-256, malformed and disconnected prerequisites, cycles, conflicting evidence, missing artifact, unsafe path/symlink, stale candidate, non-ancestor base, alternate repair sets and an unanchored self-consistent rewritten receipt rejected against the retained expected digest.

## Operational integration / limits

For a substantive change, freeze candidate first and attach the receipt/digest in a later PR review record or separately committed record. Do not put a receipt's enclosing commit hash inside itself. Record the actual merged commit and applicable CI outcomes separately; re-review if the candidate changes. A previous-receipt digest is a reference only; this validator does not fetch or recursively certify an entire predecessor chain. Match a separately authenticated digest or checkpoint to protect against wholesale rewrite/rollback. Public receipts should contain only approved evidence or references; no credentials or confidential source material.

A receipt from an untrusted party may assert false PASS even if all file hashes match. Authentication, actual replay, scientific proof review, permissions, trusted time and independent archival verification remain separate. A hash does not establish authorship, legal priority or scientific novelty. Existing [repository provenance](../../RESEARCH_PROVENANCE.md), [maintenance](../../REPOSITORY_MAINTENANCE.md), GitHub rules and Zenodo arrangements remain unchanged. The scoped receipt CI workflow does not alter required-check settings. No mandatory branch rule, credential, release or archive is configured by this pilot.
