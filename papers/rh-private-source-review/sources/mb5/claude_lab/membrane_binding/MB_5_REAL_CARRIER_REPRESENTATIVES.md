# MB-5 — First exact representatives on the actual five-label carrier

Status: CERTIFIED (exact statements about the extracted arrays under the
MB-4 pins). Witness: mb5_real_carrier_witness.py on committed data
mb5_actual_arrays.json (three clean extractions, NO shim, eta 0.05/0.01/
0.001, operator b9891991, state f9e2f71c; every float serialized by repr
and re-embedded as its exact binary rational — lossless).

## Theorems certified on real data

MB5-T1 (representatives exist — DLR-1 R1 executed on the real membrane).
K = response_metric is exactly symmetric with a DECLARED rational margin
at each eta (1/2^6, 1/2^8, 1/2^11; K − tau·I exact PSD). For each of the
six extracted Hermitian forms (declared symmetrization, asymmetry budget
measured ~2^-89-scale, not assumed zero), the exact solve X = K^{-1}Q_sym
is the unique K-self-adjoint representative — verified exactly, no roots,
no floats. To our knowledge the first exact bounded-representative
certificates on the actual extracted membrane data.

MB5-T2a (eta-stability of stable-form verdicts — DLR-1 R3 on real data).
Exact inertia signatures of loop/memory/compensated holonomy and
source_metric are IDENTICAL across all three etas. The floor buys
invertibility only; sign verdicts don't move.

MB5-T2c (SIGN-1 observed in the wild — the headline). source_metric is a
Gram (square-sourced). Its exact signature is (5,0,0) at every eta EVEN
THOUGH its smallest eigenvalue is ~8e-16: a square's tiny eigenvalue is
still exactly nonnegative. Square-sourced positivity is exact-sign-stable
at machine-noise scale on real data — the SIGN-1 dichotomy, empirically.

FINDING MB5-F1 (the other half of the dichotomy, also in the wild).
Intended-null forms (the projector pair) carry float-noise signs on their
intended zero eigenvalues: the defect projector's raw exact signature is
(2,2,1) at eta=0.05 but (1,4,0) at 0.01/0.001 — noise nulls swing both
ways. NO raw exact signature statement about intended-null forms is
stable; a sign verdict is meaningful only after a DECLARED quotient
(DLR1-F1 / Thm 47, now exact on the actual carrier). An earlier draft of
this capsule claimed "positive count stably 1" — killed by the 0.05 run;
kept here as a worked example of why the finding is stated negatively.

MB5-T3 (exact-rank upgrade of MB-3). As exact rationals the embedded
source_metric has FULL rank 5 at every eta: MB-3's "rank deficiency" has
no exact-rank content; radical/kernel claims about this carrier are only
meaningful relative to a declared tolerance or quotient. The DLR-1 R2
rank-jump test cannot even be posed exactly here — the declared-section
route is not merely available, it is FORCED.

MB5-T4 (honest downgrade of MB-2). "sdp + acp = I exactly" was a float-
display artifact: embedded exactly, the identity and idempotence have
measurable defects, both certified < 2^-40. The quotient pair is a
declared quotient with a measured exactness budget, not an exact identity.

Controls: declared margin sharp (eta=0.05's tau fails at eta=0.001 —
also the positive control that K's margin, unlike the verdicts, IS
eta-dependent); planted sign flip changes the recorded signature.

## What this means

The complete DLR-1 pattern now runs on the real carrier: declared margin,
exact representative, sign verdict — and the two sign-provenance laws
(square-sourced = stable, convention/intended-null = declare-or-nothing)
hold not just abstractly (SIGN-1, DLR-1 R3) and not just at float scale
(MB-3) but EXACTLY on the extracted data. The endpoint program's shape is
confirmed from below: whatever positivity survives eta→0 must be carried
by square-sourced structure through a declared quotient.

## Claim boundary

Certificates about the extracted arrays as exact rational objects under
the MB-4 pins. No ledger flip, no D01 discharge, no claim about T03_C or
RH, no new endpoint theorem — endpoint relevance is via DLR-1 R3's
mechanism. The declared symmetrization and the declared margins/taus are
recorded obligations of this capsule.
