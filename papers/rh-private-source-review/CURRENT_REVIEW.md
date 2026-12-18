# Current review of the selected historical sources

**18 December 2026.** Read this note before interpreting status labels inside
the frozen private-source files. Each original is unchanged and has a source
record in [SOURCE_MAP.json](SOURCE_MAP.json). The following review annotations
are new and deliberately kept separate from the historical bytes.

## 1. Source identity comes before historical positivity labels

The public
[SE4 correction](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/016dfeda7f5711e8c06944d15e11fd6dc66600f7/papers/rkf_completed_weil_endpoint/development/SE4_CENTRAL_GAMMA_AND_CRITICAL_RESERVE.md)
gives a negative odd sine witness for the earlier full-two-sheet Gamma source.
It then constructs the corrected central Fourier Gamma term with the two-sheet
prime term and separate debt channels. Later
[SE39/current claim boundaries](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/016dfeda7f5711e8c06944d15e11fd6dc66600f7/papers/rkf_completed_weil_endpoint/CLAIM_BOUNDARY.md)
expressly do not validate the historical manuscript's closure claims.

Therefore old D01/D03/NW3 five-label or source-binding records are useful
provenance, but they are not certificates for the corrected current source.
Matching a source hash proves which source was used; it does not prove that a
disproved identification was correct. Current SE49 finite `V_24` evidence
does not close the all-order condition.

This supplement leaves the current Publications BRT and closure records
unchanged. No historical eta refinement is identified with the BRT width
parameter merely because both have a small scalar.

## 2. T11: useful contract, two limits to state accurately

The [T11 theorem](sources/t11/docs/T11_UNIFORM_SCALED_GRAM_SOLVE_MODULUS.md)
gives the conditional bound

\[
 \eta\|\widetilde B_\eta-B_\eta\|
 \le C_s\rho_\eta,\qquad
 C_s=\beta+\kappa/a_0,\qquad
 \rho_\eta\le \eta/(48C_s).
\]

It requires a positive accepted-block floor `a0`, a boundary norm bound `beta`,
a coupling Hilbert-Schmidt bound `kappa`, the source floor `S_eta>=eta M`,
and actual residuals in the native dual `M^-1` metric. A Euclidean residual
reported by an arbitrary solver is not that object.

### 2.1 An upper bound is not a lower error floor

The frozen [fixed-RTOL note](sources/t11/docs/T11_NO_GO_FIXED_RTOL.md) calls
`C_s rho_fixed` an error floor. The displayed estimate proves an **upper
bound**. The defensible conclusion is:

> A fixed positive certified residual upper bound cannot, through this estimate
> alone, guarantee an error allocation that shrinks proportionally to eta.

An exact solve can have zero actual error despite a loose positive reported
upper bound. No strictly positive actual-error lower bound, or universal
failure of every fixed-tolerance computation, follows from the inequality.

### 2.2 The scheduler does not validate the entire source contract

Static reading of the archived
[scheduler](sources/t11/src/rh_framework/t11_uniform_scaled_gram_solve_modulus.py)
shows that its `REQUIRED_PINS` contains three caller-supplied status strings:
accepted floor, boundary norm and coupling norm. The actual dual-norm residual
packet and `S_eta>=eta M` theorem are descriptive source-ledger entries, not
mandatory validated inputs to that status decision.

Accordingly, its historical `PROVED_T11...` output is not a complete
native-source or outward-certificate validator. It is archived conditional
scheduler/calibration code. The [four-part source contract](sources/t11/docs/T11_SOURCE_PIN_CONTRACT.md)
and remaining actual-source obligations must still be discharged.

Public
[YM75](../yang-mills-certified-benchmark/YM75_RH_SOURCE_RESOLVED_SPECTRAL_TRANSFER.md)
already cites the private T09-T11 snapshot and derives a one-sided quadratic
residual identity under its actual hidden-source floor. This transfer adds
access to the original metric/refinement contract; it does not replace YM75
with a newly claimed generic linear estimate.

## 3. NUM1-K1: formal artifact and exact scope

[PacketArithmetic.lean](sources/num1/claude_lab/num1_cut_packet_arithmetic/lean_num1a/PacketArithmetic.lean)
defines internal inductive packet naturals, recursively defined operations and
an oriented packet-integer cancellation/sign/order model. The archived
[certificate](sources/num1/claude_lab/num1_cut_packet_arithmetic/NUM1_K1_LEAN_CERTIFICATE.json)
pins Lean 4.9.0 and the exact source blob.

Historical GitHub run
[31628465454](https://github.com/Parveen117/RH-Framework/actions/runs/31628465454)
was read during this review. Its metadata reports `completed/success` at
`67cab3475bc5b5a3c5776b9b4be41d1a5f53d0c8`, matching the certificate's
reported run. The copied Lean source matches blob
`78417fc85ae0a870b25612da7e14df9144e31f74`.

No new kernel execution occurred here. The model explicitly uses Lean
`Nat`/`Int` verification anchors; packet integer equivalence is defined
through equality of its standard integer value. The formal witness does not
eliminate the host foundations. Rational localization and representative-
independent field/order laws remain `NUM1-K2` obligations, and real completion
is not derived. A prior external software-kernel run is distinct from
independent mathematical peer review.

## 4. D04: the historical exclusion was not justified

The [near-zero reopen audit](sources/d04/theorems/docks/D04_NEAR_ZERO_COERCIVITY_REOPEN_AUDIT.md)
identifies three separate failures in the earlier calibration:

1. The local spectral multiplier was not proved equal to the raw two-sheet lower
   branch merely by source naming. The same-carrier map is required.
2. A differentiable even threshold function has derivative zero at the origin.
   A positive active-band minimum derivative cannot be used as a constant
   derivative floor through that threshold.
3. `slot_far=1` is provisional. The needed object is an outward bound on the
   actual far contribution, not the chosen unit value.

The conditional coefficient `14.484613724685312` is explicitly unpromoted
in the original audit. It is not a new certified constant supplied by this
review. The historical route is reopened, not proved. Its eventual use must
also respect the later central-Gamma source correction.

## 5. L0: exact finite demand, not a continuum endpoint

The [L0 audit](sources/l0/theorems/docks/L0_FINITE_SHADOW_EXACT_DEMAND_AUDIT.md)
uses the determinant-lemma threshold

\[
 t_*(\eta)=-\frac{v_\eta^Tv_\eta}
 {v_\eta^TB_\eta^{-1}v_\eta}
\]

on a pinned real-symmetric six-node shadow. Binary-exact conversion of committed
floating values and decimal-exact conversion of the original strings are
different declared inputs. The source records a small node-dependent drift
in `t_*/eta_c`, not one exact constant manufactured by limited-denominator
rounding.

Public [YM7's v7 source](../yang-mills-certified-benchmark/certificates/ym7_v7_crossing_curves.py)
already names this audit and preserves that warning. The copied source/data
complete the public citation. They do not identify the shadow with the
discarded complex packet, the current completed target or the continuum jet.

## 6. MB5 and aperture controls: read the actual data representation

The [MB5 capsule](sources/mb5/claude_lab/membrane_binding/MB_5_REAL_CARRIER_REPRESENTATIVES.md)
reports exact rank five for the binary-embedded source arrays and small but
nonzero projector/identity defects. Static reading of its
[witness](sources/mb5/claude_lab/membrane_binding/mb5_real_carrier_witness.py)
adds two necessary qualifications:

- Representative/inertia verdicts use the real symmetrized arrays. Although
  imaginary entries are loaded, they are not carried through those verdicts.
  This is a **real-symmetrized binary-embedded finite-array audit**.
- The module's older introductory sentence says the projector sum is exact.
  The later capsule and test path instead bound nonzero defects by `2^-40`.
  The older docstring is not the active interpretation.

Exact statements about those embedded arrays are not exactness claims about
the underlying continuum operators. Earlier MB3 tolerance-selected kernel or
`NONRADICAL` language cannot become a theorem about an exact kernel after
MB5's full-rank result.

The [XA3 aperture audit](sources/aperture/claude_lab/cross_audit_f08/capsule.md)
gives an off-diagonal-Gram counterexample: raw coordinate projections need not
be self-adjoint for the native pairing, so the nesting/monotonicity argument
requires the correct apertures. Its earlier MB3 references must be read with
the MB5 correction. The public canonical operator work already contains the
general native-dagger distinction; the transferred artifact adds the concrete
finite control.

## 7. Evidence-root accounting is combinatorial, not a truth probability

The [generic engine](sources/evidence_roots/theorems/GENERIC_ADAPTER_INDEPENDENCE_ENGINE.md)
counts canonical evidence roots rather than local slot labels:

\[
 H_{ii}=|R_i|,\quad H_{ij}=|R_i\cap R_j|,\qquad
 \beta=\max_i\frac{\sum_{j\ne i}H_{ij}}{H_{ii}}.
\]

Its alias and denominator-padding controls are useful for a declared graph.
They do not independently establish that the declarations describe all real
dependencies. A reported `beta=1/5` is not a probability of correctness,
a quantified amount of external peer review, an RH source reserve or a
spectral gap. Only the generic engine/test is retained here; its separate
E6C subject-specific runtime is not reproduced.

## 8. T01-E4: retain the corrected revision

The [corrected historical theorem](sources/tail_correction/theorems/T01_E4_NATIVE_FUNCTION_COMPLETION.md)
uses

\[
 I_1(zf)\le D(z)I_1(f)
\]

and continuity under each fixed scalar. Equality is false: on one unit cell
take `z=f=1+iota`. The left side is `2` and the proposed product is `4`.
The inequality is sufficient for the fixed-scalar completion argument.

This principle is already public in
[canonical N07](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/016dfeda7f5711e8c06944d15e11fd6dc66600f7/operator_foundation/theory/02_COMPLETION_AND_MEMORY.md)
and the YM75 source-version discussion. Copying this revision harmonizes the
historical T01-E4 file; it does not claim a newly discovered public inequality.
The older private main/native-zeta copies are not selected.

## 9. WIA3 exclusion: a direct counterexample to the asserted necessity

The historical
[WIA3 Theorem 4.1](https://github.com/Parveen117/RH-Framework/blob/97be08b476b42395298b3fd7d88c460710e31c9b/claude_lab/weil_interface_audit/WIA_3_SYMMETRIC_ORDERING_THEOREM.md)
asserts that convergence with the same limit under every pair-respecting
ordering requires a summable tail of constituent pair masses. This necessity
does not hold as stated.

Take

\[
 w_j=\iota/j,\qquad w_j^\dagger=-\iota/j.
\]

Every completed pair sums to zero. In any permutation of consecutive pairs,
the even partial sums are zero and the odd partial sums have magnitude
`1/pi(j)`. Every permutation of the positive integers satisfies
`pi(j)->infinity`: only finitely many values lie below any fixed bound.
Therefore the complete partial-sum sequence converges to zero in every
pair-respecting ordering.

Yet the constituent pair masses sum to the divergent series
`sum_j 2/j`. Cancellation inside a pair destroys the claimed necessity.
Summable constituent tails remain a sufficient condition; necessity cannot
be recovered by the source's argument that reorders still-consecutive pairs.

This written counterexample is part of the present review. No numerical
experiment is needed for it, and no finite stored PASS repairs the quantified
claim. The historical WIA3 file is linked for auditability but is not copied
as an active proved theorem.

## 10. What this review does not promote

No new all-width arithmetic sign, global eta-zero positivity, completed actual
prime/Gamma atlas, rational localization kernel, or RH proof is claimed.
Original stored numerical values remain attributed to their historical
sources. File identity checks and source publication do not replace execution,
outward error bounds, mathematical proof or independent external review.
