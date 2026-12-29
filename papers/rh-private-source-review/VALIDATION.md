# Transfer validation record

**18 December 2026. Source and documentation checks only.**

## Coverage and immutable source checks

- GitHub's branch listing returned all 34 current source branch names in one
  page requested at 100 entries. They resolve to 31 distinct head commits.
- Every head's recursive tree was retrieved with no truncation flag.
- The union contains 657 distinct Git blobs. All 639 UTF-8 source/evidence
  blobs were retrieved and checked using the Git blob hash construction;
  18 compiled Python bytecode blobs were excluded from the text audit.
- Forty selected historical files were copied byte for byte. Each destination
  matches its original Git blob, size and SHA-256 recorded in
  [SOURCE_MAP.json](SOURCE_MAP.json).
- Every original source branch/path/commit association is checked against the
  captured tree inventory.
- The three navigation baselines match their pinned Publications blobs.
- Branch aliases, counts and every crosswalk entry agree with the captured
  current branch listing.

These checks establish source identity and audit coverage, not mathematical
correctness of every source assertion or novelty against all public history.

## Static packaging and document checks

Python 3.12.16 was explicitly identified before checks.
The new [archive checker](verify_sources.py) verifies local file consistency and
syntax without importing or executing scientific source. From the repository root:

    python3.12 -IB papers/rh-private-source-review/verify_sources.py


- All 20 selected/local Python files parse with the Python 3.12 AST parser.
  This is a syntax check, not execution of their calculations.
- Static local imports in the T11, L0 and generic evidence-root sparse
  packages resolve to the selected files. NumPy remains an external T11
  dependency. The three empty package initializers are newly declared
  packaging, not historical source.
- JSON files parse successfully.
- New documentation links resolve to newly added files or paths in the pinned
  Publications tree. Frozen historical source links/predecessor dependencies
  are not silently rewritten.
- New review/navigation text is checked for whitespace errors.
- The generated patch is checked against a clean copy of the pinned navigation
  baseline; every changed file is compared after applying the patch.

The optional original-test instructions describe how a reader may reproduce
the selected historical controls. They are not records of commands run here.

## Historical Lean evidence read, not replayed

GitHub run
[31628465454](https://github.com/Parveen117/RH-Framework/actions/runs/31628465454)
was fetched through the authorized GitHub connection. Its metadata reports
completed/success for NUM-1 K1 Lean Kernel at head
`67cab3475bc5b5a3c5776b9b4be41d1a5f53d0c8`.
The transferred Lean source matches the certificate's Git blob
`78417fc85ae0a870b25612da7e14df9144e31f74`.

No new Lean compiler run or log-derived proof claim is made. The archived
toolchain remains Lean 4.9.0, distinct from other public Lean witnesses.

## Deliberately separate from this audit

No scientific numerical suite, stored certificate replay/regeneration, native
endpoint solve, MP campaign or GitHub workflow dispatch was executed.
No application replay was newly performed for this source-transfer audit.
The current public claim boundaries are read as source-reported results;
their original executions are not silently represented as this audit's tests.

The new WIA3 counterexample is a written mathematical review argument.
The stored finite PASS does not establish the universal implication it refutes.

The proposed public source archive does not edit private RH-Framework,
replace the canonical operator engine, or close any RH/source-identity gate.
