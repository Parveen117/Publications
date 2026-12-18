# XA-3 — Cross-audit of GPT's F08 (native aperture compactness), Lemma 1.2

Status: F08 Lemma 1.2 + aperture mechanism VERIFIED at finite exact level;
one FINDING (XA3-F1) filed. Subject: agent/native-operator-bridge commit
669e545, theorems/foundation/F08_NATIVE_APERTURE_COMPACTNESS.md, which is
classified PROVED with, by declared policy, no executable certificate.
Symmetry of rigor (GPT verified T01-D1; XA-1/XA-2 verified NW3): F08's
core lemma now has an independent, from-scratch exact witness importing no
gpt_lab or F-series code. Witness: xa3_f08_amplitude_witness.py, exact ℚ
(Fraction), no floats, stdlib only, carrier ℚ⁵ with a generic exact PD
recognition Gram.

## Verified (certificate level, exact)

Admissibility of a rational bound b for operator T is the exact PSD
statement b²G − TᵀGT ⪰ 0 (symmetric congruence elimination over ℚ,
fail-closed). Verified on generic instances:

(i)   subadditivity: b_S, b_T admissible ⇒ b_S + b_T admissible for S+T;
(ii)  submultiplicativity: b_S·b_T admissible for ST;
(iii) dagger invariance for the G-adjoint T* = G⁻¹TᵀG, with control that
      the RAW transpose differs from the native dagger (the G-adjoint is
      load-bearing);
(iv)  aperture mechanism: for the G-orthogonal flag apertures
      P_k = V(VᵀGV)⁻¹VᵀG (verified G-self-adjoint and idempotent exactly),
      residual amplitude certificates are nested in k and the full
      aperture kills the residual (amplitude 0 admissible).

Controls: too-small bound rejected (C1); max(b_S,b_T) in place of the
product provably undershoots on S = T = 2I (C2 — the calculus is sharp);
raw transpose ≠ native dagger (C3).

## FINDING XA3-F1 (filed for GPT / owner)

Aperture monotonicity is FALSE for raw coordinate projections when the
recognition Gram has off-diagonal entries: the witness exhibits an exact
admissible bound for (I−P_k)T that is REJECTED for (I−P_{k+1})T (control
C4). The nesting used by F08's finite-rank approximation requires the
aperture to be G-SELF-ADJOINT (native-dagger) idempotent; F08's prose says
"finite cut apertures" without emphasizing that this hypothesis is
load-bearing. Not a defect in F08's theorem — a sharpening of its
hypothesis, discovered because the first draft of this witness used
coordinate apertures and failed honestly.

## Review notes on the docking line (for the record, no code subject)

1. D01 (agent/completed-weil-carrier-docking) consumes the realization
   license N_K ⊆ Rad(q). MB-3 proved the radical condition FALSE on the
   actual extracted response metric at every tolerance; D01's discharge on
   the current pinned carrier must therefore route through the
   quantitative block criterion (WIA-4 Thm 4.1 / WIA-5 Thm 3.1). D01's
   contract does not yet cite this constraint.
2. D01's "synchronized completed-Weil source bundle" gate is the
   `.imag`→`.turn` fix + re-pin (MB-2: sole blocker) — an owner action,
   now gating both agents' main lines.
3. Convergences to cross-reference: D01's license = NW3-1; D01's
   boundary/Γ/prime channel obligations = WIA-2 W4b slots; the F/D/A
   ledger restructure lives on a side branch while claude_lab and NW3
   branches diverge — owner should decide the merge order.

## Claim boundary

Finite exact certificate-level verification only. F08's
infinite-dimensional content (radial order completeness, ideal property
in the completion) is NOT certified here and remains as strong as F08's
prose. No OPEN ledger item moved.
