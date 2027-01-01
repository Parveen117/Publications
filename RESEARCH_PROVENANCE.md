# Research provenance and citation

Canonical repository: **[Parveen117/Publications](https://github.com/Parveen117/Publications)**. Maintainer: **@Parveen117**.
For author and contributor credit, retain the repository's citation metadata and the credits in the specific work being cited.

## Dated content record

Recorded on **2026-10-26 (UTC)**, before this provenance update:

- Default branch: `main`.
- Exact baseline commit: [`b7323b72928a6300bf915c38482822c79812960a`](https://github.com/Parveen117/Publications/commit/b7323b72928a6300bf915c38482822c79812960a).
- Git tree: `4b7d1fa9d725e19636728a70b8e9f52fa287a9bf`.
- Inventory: **739 tracked entries**, including SHA-256 hashes of every Git blob's bytes.
- [Machine-readable snapshot](provenance/2026-10-26/baseline.json) · [Snapshot checksum](provenance/2026-10-26/baseline.sha256).

This is a content snapshot taken today, not a backdated first-disclosure claim.
Git object IDs and SHA-256 file digests are recorded separately. Gitlinks, if present, identify submodule commits; their external contents are not included.

## Latest archive — 1 January 2027

[Public Research Collection, version 2027.01.01, DOI 10.5281/zenodo.25860692](https://doi.org/10.5281/zenodo.25860692) preserves the eleven files of version 2026.12.30 and adds the exact public main commit `022b20c4f64cc575f82795c4c659a145411af080`. The collection concept DOI is [10.5281/zenodo.23671479](https://doi.org/10.5281/zenodo.23671479). The GitHub ZIP contains 4,183 files (92,212,303 uncompressed bytes), SHA-256 `bb3f44aabaa0038d6cd8ff22b616907b789505a8bc7752f7236fa9386bb2ede2`, MD5 `6e37c9c3bf9e23fc61cb6ae64453ba25` (matches published record); ZIP CRC and commit comment checked. All 11 observed push workflows passed at that exact commit. See [archive manifest](https://zenodo.org/records/25860692/files/Publications-SUPPLEMENT-2027.01.01.json?download=1). Existing repository-specific licences, rights and patent notices were retained. The associated engine source and separately archived development files are [10.5281/zenodo.25860763](https://doi.org/10.5281/zenodo.25860763). This receipt is a post-archive documentation update and does not imply fresh scientific validation or an independent complete Git-tree byte comparison.

## Previous collection reference — 30 December 2026

[Public Research Collection, version 2026.12.30 (DOI 10.5281/zenodo.25800958)](https://doi.org/10.5281/zenodo.25800958) records the Publications main source snapshot at `e30422782d9d5b534eed22089a1baec113a7509c` and a separately identified cross-repository development supplement. Zenodo's record reports repository-specific licences and rights notices; the archive does not relicense the underlying works. This citation pointer is based on the published record metadata, not a fresh byte-level verification. Subsequent main changes and draft branches are not included merely because they are linked from this repository. See [PATENT_NOTICE.md](PATENT_NOTICE.md) and the exact archive manifest.

## Historical archived release

Verified record metadata: [10.5281/zenodo.22164767](https://zenodo.org/records/22164767), version `v3.3`, record created `2026-08-29T17:50:46.820818+00:00`.

Recorded release commit: `75aeb2cb941e8e85dcd29bd912c8a24f1ef9fa5f`. Archive byte verification: **verified** (details and archive SHA-256 in the snapshot).

The record DOI identifies this version. The concept DOI, `10.5281/zenodo.21672717`, groups versions and should not replace an exact-version citation.

The snapshot records the published GitHub releases observed during this audit. Existing root citation metadata can describe an older release: cite the exact artifact, tag, commit and version DOI used.
The live branch may contain work added after the archive. A prior DOI does not timestamp those additions.

## Verify without running research code

From a clone that contains the baseline commit:

```bash
python provenance/verify_snapshot.py --repo . --snapshot provenance/2026-10-26/baseline.json
```

If a shallow clone lacks the baseline, fetch that exact commit first. The verifier reads Git objects, checks the manifest checksum, tree identity, file inventory and each blob's SHA-256. It does not execute experiments or validate scientific claims.
The checksum file is an integrity check; independent anchoring requires a dated external archive or timestamp receipt.

## New result → new evidence record

1. State the exact result, assumptions, limitations, reproduction command and relevant file paths.
2. Record the commit and content hashes, preserve raw observations and record any independent review separately.
3. Check citation metadata, rights notices and release contents. Where both files exist, Zenodo uses `.zenodo.json` rather than `CITATION.cff` for archival metadata.
4. Create a new release at that commit after the repository's existing release gates pass. Do not move a published tag to new content.
5. Verify the Zenodo record, exact version DOI, creation time and archive bytes; record the receipt in a later additive commit.

See [governance](GOVERNANCE.md) for owner-controlled changes and the [public research index](https://github.com/Parveen117/Publications/blob/main/PUBLIC_RESEARCH_INDEX.md) for the cross-repository record.
