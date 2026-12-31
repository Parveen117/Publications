# Canonical repository governance

The canonical repository is https://github.com/Monty-Dabas/Publications (formerly linked under Parveen117).
The repository owner, **@Monty-Dabas**, controls acceptance of changes and publication of releases.

## Changes and review

- External suggestions may be submitted through issues or pull requests. Submission does not grant write access or permission to merge.
- Only the owner, or an integration explicitly authorized by the owner, may update the canonical repository. Do not add other write collaborators without the owner's explicit authorization.
- A fork, copied repository, or modified certificate is a separate work; it is not an owner-approved canonical release merely because it shares a name or history.
- Preserve prior authors, contributors, source citations, licenses, notices and claim boundaries. This governance policy does not change copyright ownership or existing reuse permissions.
- Keep release tags, archived files and dated provenance snapshots unchanged. Publish corrections in a new commit and a new version, linking the earlier record.

## Enforcement

`.github/CODEOWNERS` routes review requests; it does not itself remove write access or protect branches.
Actual enforcement is through GitHub collaborator permissions, branch/tag rules and release immutability.
The target configuration is owner-controlled writes, blocked force pushes/deletions, and immutable new releases.
Audit authorized Apps, deploy keys and Actions permissions as well as human collaborators; keep the Zenodo archival integration working.

## Citation and evidence

Use [RESEARCH_PROVENANCE.md](RESEARCH_PROVENANCE.md) for the dated content record and the exact archived versions.
An archive timestamp helps document availability of particular content. It does not by itself establish novelty, a universal result, or patent priority.

## IEL evidence before canonical commitment (30 December 2026)

Adopt the [publication receipt pilot](provenance/iel_publication/README.md) prospectively for substantive result, certificate, correction and release reviews. Each review identifies the exact candidate and base, scoped claim, theorem prerequisites, source/evidence artifacts and checks actually performed. Distinguish written proof, recorded replay, independent review, measurement and engineering qualification. Retain explicit SUPPORTED, REQUEST_EVIDENCE or CONTRADICTION decisions under the declared contract; unavailable evidence is never a pass. A missing prerequisite or applicable contradiction blocks a claim of completion, not publication of explicitly open work. Record owner/integration authorization and actual CI status separately. No validated receipt itself grants merge permission.

Use the candidate-bound validator when the declared finite dependency model applies. For out-of-profile or otherwise unmodeled cases retain a manual review record instead of fabricating a decision. Owner-authorized corrections link the superseded record; frozen certificates, citation credits and release tags stay intact. Attach receipts after the candidate is fixed, retain independently authenticated prior checkpoints when continuity matters, and record the actual integrated revision separately. The validator checks declared input and Git artifact integrity; it does not independently establish scientific truth, authenticity or legal priority. Automated mandatory enforcement and access-control changes are outside this pilot; preserve all existing branch/release checks and the archive integration.
