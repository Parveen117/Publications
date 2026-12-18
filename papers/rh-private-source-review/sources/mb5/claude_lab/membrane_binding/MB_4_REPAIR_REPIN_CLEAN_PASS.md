# MB-4 — Source repair executed, re-pin landed, T03-B/T03-C1 certify clean

Status: EXECUTED + CERTIFIED (clean pinned run, no shim). Closes the gate
identified by MB-1 and predicted by MB-2. Follows MB-1/2/3.

## What was done

1. Source repair (repo Parveen117/MP, branch `claude/imag-turn-repair`,
   commit b9891991781606945df8a6f404c72972240eeb53), branched EXACTLY from
   the previous operator pin abc9725a so the diff against the pin is one
   file, two lines:
   - `cut_matrix_to_numpy`: `entry.imag` → `entry.turn` (MB-1's blocker);
   - certificate field: `cut_norm_square.imag` → `.turn` — a SECOND defect
     site of the same class, found during repair (`vector_inner` returns
     CutScalar). MB-2's "sole blocker" framing was alias-shaped: with a
     rename repair the honest count is two sites. Legitimate
     Python-complex `.imag` (line 327) untouched.
2. Validation at source: with the package root set, MP's own
   native_operator_algebra unittest suite FAILS with 4 errors at the
   pinned commit abc9725a and passes fully (20 OK) with the repair — the
   pin was carrying a broken float shadow all along.
3. Re-pin (this repo): `pinned_mp_carrier.py` OPERATOR_COMMIT →
   b9891991…, blob pin for `state_locked_carrier_interface.py` →
   bf82949a6e220517765cb983988eb9b64622cb97. STATE_COMMIT and all other
   blob pins unchanged and verified matching by the run itself.
4. Clean end-to-end run of `rh_framework.pinned_mp_action_inventory` on
   verified clean worktrees at the re-pinned commits, NO shim, defaults
   (eta 0.01, tolerance 1e-8):

```text
status            PASS_RH_FRAMEWORK_T03_C1_PINNED_ACTION_INVENTORY
certificate hash  282bcf5aac695bbd9338334fc0081b9b5dbb3af2f0c5899e5a3aae861aaeb49d
T03_A  PROVED
T03_B  PROVED      (ledger: OPEN → promotion evidence now exists)
T03_C1 PROVED      (ledger: OPEN → promotion evidence now exists)
T03_C  OPEN
RH     OPEN
```

The shim-run hash from MB-2 (520cbc39…) is superseded by this clean hash;
they differ because the certificate embeds worktree provenance (the
repaired commit), exactly as it should.

## What was deliberately NOT touched

- GPT's `t03_action_domain_certificate.py` provenance still cites
  abc9725a: it pins a file (`ugd_normalized_memory_group.py`) whose blob
  is unchanged by the repair, so its record remains valid for what it
  reads. Altering another agent's certified artifact is not this
  capsule's call.
- Ledger promotion. The evidence above supports flipping T03_B and
  T03_C1 to PROVED, but the ledger now lives under the F/D/A governance
  on GPT's docking branch; the flip is an owner/GPT governance action,
  to be made citing this capsule and certificate hash.
- MP `main`. The repair sits on `claude/imag-turn-repair` for the owner
  to merge; the RH-Framework pin references the commit, not the branch,
  so it is stable either way.

## Downstream now unblocked

- D01 promotion audit can run against the re-pinned bundle;
- DLR-1's consumption pattern can be executed on the REAL re-extracted
  carrier (declared section/margin/bound against the actual response
  metric with its MB-3 blind block);
- the blind-tower campaign's prerequisite is met.

## Claim boundary

This capsule certifies the repair, the re-pin, and the clean pinned run.
It does not itself flip ledger lines, does not discharge D01, and moves
no claim about T03_C or RH. The clean run's floats are MP's own
cross-check shadow (their pipeline, their tolerance discipline); all
RH-Framework-side exactness rules are unchanged.
