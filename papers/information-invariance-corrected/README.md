# Information Invariance — paper under development

`paper/information_invariance_v1_original.tex` — the original draft (kept for provenance).
`paper/information_invariance_v2.tex` and its PDF — preserved corrected edition and certificate lineage.
`paper/information_invariance_v3.tex` — preserved conditional moving-inertial-frame edition.
`paper/information_invariance_v4.tex` — preserved exact Einstein–Maxwell packet and moving-detector edition.
`paper/information_invariance_v5.tex` — current working paper: adds finite cut repair and coherent-return Theorems V–W, a conditional rest-turn limit Theorem X, exact negative controls, and explicit native/physical adapter gates. The v2 negative gravity and quantum derivation verdicts remain in force.
`CROSS_CUT_COST.md` — CC2 companion proof: an optimized complementary second cut reads the first cut's hidden coherence on intact preparations, while actual first-cut erasure blocks same-system recovery.
`NATIVE_EVENT_CUT_BRIDGE.md` — CC3 companion proof: an event-indexed native polar bridge orients a relative complementary-cut family on its active matched support; rank-one is complete, while higher-rank cancellation requires additional channel-labelled settings.
`DIAGONAL_SHADOW_LIFT.md` — DSL-1 companion proof: a declared balanced two-channel graph has a 45-degree diagonal and a \(\sqrt2\) amplitude norm from one projected component; intensity and derivatives obey distinct typed laws, with source and calibration gates.
`certificates/l1_certificates.py` — executable certificates for Theorems A and B (exact rational arithmetic).
`LEDGER.md` — what is PROVED / OPEN / CONJECTURE / RETRACTED, with named obligations.

## Certificates

| file | theorems |
|---|---|
| `l1_certificates.py` | A (invariance = flat sector), B (one cycle decides nothing) |
| `d2_phase_origin.py` | C (real flow is Schrödinger iff), D (one-channel obstruction) |
| `d2a_cut_supplies_structure.py` | E (cut supplies conjugate pair; phase is the odd part) |
| `d2b_linearisation_verdict.py` | D2b verdict: damped rotation, not Schrödinger |
| `d3_regulator_scale.py` | F (no Planck length without ħ), G (own regulator is cosmological) |
| `d3prime_emergent_einstein.py` | K (DOF no-go), L (Clausius route imports ħ), M (source not conserved) |
| `d4_decoherence_audit.py` | H (printed rate is not a rate; repair is Diósi–Penrose) |
| `d1_selection_principle.py` | I (invariance selects nothing), J (minimal scale usage selects n=2) |
| `micro_chi_characterisation.py` | N (full correlation symmetry ⟺ χ≡1), O (χ≡1 ⇒ Ω=0; converse requires faithful observation) |
| `moving_frame_pullback.py` | P (passive Lorentz pullback covariance and rank-two local gate); exact rational affine controls including a closed one-path holonomy counterexample. General smooth identity has a written proof in v3 |
| `CM1_preparation_detector.py` | Q–T: rational source-rank/phase and orientation controls, positive detector-rescaling phase control, H93 metric event Jacobian leading jet, and flat-response/active-Ricci control. General restricted statements have written proofs in v4 and depend on the exact H93/H137/H145/H146 constructions |
| `CM2_detector_ratio.py` | U: exact rational fixed-slice intensity ratio, angle and differential controls under common and unequal local detector scalings. The selected common-velocity theorem has a written proof in v4; global angular topology and general smooth statements are not finite certificates |
| `CC1_cut_cost_coherence.py` | V–X: target-relative one-bit repair, zero mixed commutator with nonzero detector contrast, nonzero mixed commutator with zero coherence contrast for a chosen effect, and selected rational rest-turn controls. The universal finite-dimensional equivalence and uniform exponential estimate are proved in v5, beyond the selected certificate cases |
| `CC2_cut_pair.py` | CC2-T1–T3: exact rational qubit controls for complementary cuts, two-quadrature recovery, fixed-analyzer blindness, observer co-rotation, and target-bit versus vanishing-contrast separation. General proofs and the physical erasure gate are in CROSS_CUT_COST.md |
| `CC3_event_bridge.py` | CC3-T1–T4: exact event-bridge orientation and two-quadrature rank-one control, observer co-transport, rank-two cancellation and a channel-labelled recovery. General proofs and conditional native interface are in NATIVE_EVENT_CUT_BRIDGE.md |
| `DS1_diagonal_shadow.py` | DS1: exact rational balanced and unbalanced two-channel controls, amplitude/intensity separation, diagonal directional derivative, observer co-transport and separate square-root reparameterization. General typed proof is in DIAGONAL_SHADOW_LIFT.md |

Rule for this folder: a sentence may claim a result only if the ledger lists it as PROVED with a reproducing certificate. Everything else is written as a conjecture with its obligation.

```bash
python3.12 papers/information-invariance-corrected/certificates/l1_certificates.py
python3.12 papers/information-invariance-corrected/certificates/moving_frame_pullback.py
python3.12 papers/information-invariance-corrected/certificates/CM1_preparation_detector.py
python3.12 papers/information-invariance-corrected/certificates/CM2_detector_ratio.py
python3.12 papers/information-invariance-corrected/certificates/CC1_cut_cost_coherence.py
python3.12 papers/information-invariance-corrected/certificates/CC2_cut_pair.py
python3.12 papers/information-invariance-corrected/certificates/CC3_event_bridge.py
python3.12 papers/information-invariance-corrected/certificates/DS1_diagonal_shadow.py
python3.12 -m pytest papers/information-invariance-corrected/tests
```

## Correction, 2026-09-25

Theorem N characterizes full microscopic correlation symmetry. Its implication
to coarse information invariance reverses only for a faithful observer on the
admissible antisymmetric response space. Theorem O supplies the cancellation
counterexample. The MICRO certificate now reports PASS_FINITE_CHECKS; the
general indicator-observable proof is written in the corrected paper.

## Moving-frame extension, 2026-12-09

Theorem P in v3 starts with a **supplied** smooth response-to-event map
`X`, response one-form `ω`, and a passive Lorentz coordinate change on an
admitted classical Minkowski chart. Its pullback `K=X* dω` transforms as a
two-form. Local recovery of a two-dimensional response curvature requires
rank two in `dX`; rank one can hide nonzero curvature. A closed path can
still traverse a two-control loop and have nonzero holonomy, so this is a
local rank gate rather than a ban on one observer measuring loops.

The `MF1_RESULT.json`/`EXPECTED_MF1.sha256` pair records exact affine
controls, a rational boost and the same geometric loop transported between
frames. The certificate is not a general proof or physical Lorentz test;
the general smooth statement is proved in the manuscript. The matched
source/reference difference is a comparison protocol under common units,
not an equation of motion. Theorem A's flatness definition, Theorem B's
limited two-witness cycle test, Theorem O's coarse-observer limitation,
and the D3′ emergent-Einstein retraction are preserved. Native
[QG-R1](../native-relative-curvature/THEOREM.md) unitary frame
invariance, [H147](../native-relational-holonomy-phase/THEOREM.md)
transverse `SO(2)` transport and [H103](../native-moving-projective-frame/THEOREM.md)
projective reparametrisation have
different domains and are not identified with this Lorentz chart.

## Exact packet and local detector extension, 2026-12-09

The current v4 working paper keeps the preparation manifold `(a, relative
polarization)` separate from the spacetime event base and from the response
chart `(p,v)`. The H137/H145 exact solution has the same complete metric for
every relative polarization at fixed amplitudes; the phase graph changes. Its
two-control source diagnostic has rank two, but any metric-only preparation
reading cannot recover the phase. H93's metric-derived response surrogates
give an actual rank-two event map near an active packet at small positive
time and remain blind to that source phase. Rank-two on events and rank-two
on preparations are different statements.

On the same selected exact-solution events, changing a detector's local
longitudinal velocity multiplies both transverse electric components by the
same positive factor. The normalized signed packet phase is unchanged under
the stated window and parallel-screen conditions. This does not compare
different simultaneity slices or supply a global inertial boost in curved
spacetime. The chosen source control two-form is **not** the paper's
thermodynamic information curvature. A response calibration and physical
event map are still needed. Under strict information invariance the latter
curvature is zero while the exact active packet has positive `R_UU`; a
proposed law imposing that flat chart on the packet cannot identify the
Ricci component solely with its response-curvature pullback. The
certificate `CM1_RESULT.json` and `EXPECTED_CM1.sha256` check selected exact
rational controls; analytic proofs and underlying exact sector carry the
general restricted results. Null electrovac metric/matter nonuniqueness has
prior art (Torre, *Class. Quantum Grav.* **31**, 045022, 2014).

Theorem U strengthens the moving-detector probe on the common initial slice.
For one longitudinal velocity setting shared by two separated packet supports,
each fixed-slice electric intensity has the same positive Doppler factor
`exp(-2ρ)`. Their **dimensionless ratio** and signed relative polarization
remain unchanged. The selected form `β_rel = log(J₁/J₂)·χ⁻¹dχ/i` and its two-form
`dβ_rel = (2/a) da∧dϑ` on a local angular arc are therefore common-velocity invariant on the
prepared family. The result does not extend automatically to unequal packet
velocities or a new detector simultaneity slice. It is a chosen source
diagnostic: observer preservation here does not mean the paper's strict
information invariance `δ𝓘=0`, which would require flat response curvature.
`CM2_RESULT.json` and its pinned SHA record finite common/unequal scaling
controls; no new gravitational interaction is inferred.
Equation (response-hypothesis) in v4 gives a **conditional** held-out
rectangle test for a measured response form proportional to this source
form, up to an exact term, with the same coefficient across compared
velocities and calibrated units. Its coefficient and response map are not
derived; the source invariant alone does not guarantee an invariant
instrument response.

## Cut cost and coherent return, 2026-12-09

Theorem V relates the exact target-relative repair count of a two-state
source set to an independently declared detector's phase-sensitive reading.
It recovers the already established U2/CW-1 component criteria and states
their joint implication. An observed detector probability separation δ gives
a sharp witness lower bound of δ/2. Its one bit is a perfect extra record needed to
recover the chosen target; overlapping detector probabilities are not
perfect single-shot identification or a thermodynamic energy cost.

Theorem W has a common exact model in which this repair bit and a
coherent-vs-dephased detector contrast of 12/25 coexist with zero
cut-graded mixed commutator [G_even,G_odd]. A four-dimensional control
keeps both generators nonzero. A nonzero-commutator control has a
nontrivial effect with zero coherent-vs-pinched contrast. This operator
commutator is separate from the paper's thermodynamic response
curvature Ω=dω, its event pullback, and gravitational Riemann curvature.

Theorem X proves a continuity bound for a **supplied** finite-dimensional
unitary family. The contrast persists as a rest-turn parameter tends to
zero only when a phase-return channel survives at zero. The selected
rational controls in CC1_RESULT.json and EXPECTED_CC1.sha256 audit the
finite examples; the general exponential estimate has a written proof.
Identifying this parameter with CCL-1's conditionally calibrated physical
mass, deriving the finite adapter from the native lambda/compass carrier,
and measuring a discriminating gravitational effect remain open. The
section makes no universal minimum positive curvature or zero-mass
quantization claim.

## Complementary-cut measurement, 2026-12-09

The CC2 companion note formalizes the two-cut proposal. For a first
binary pinching, an optimized second binary effect has intact-versus-erased
probability contrast equal to half the trace norm of the first cut's
hidden off-diagonal part. In the qubit example, a Z cut hides phase
and phase-rotated X/Y analyzers read its two quadratures; a fixed X
analyzer misses a Y-only source. This is standard coherence
distinguishability given a new typed role as a cut-cost witness.

The second cut reads an **intact** source or a retained complementary
history, comparing matched intact and phase-erased preparations.
After the first cut has physically erased the phase and discarded its
record, no subsequent system-only cut recovers it. The one-bit exact
target repair count and the continuous detector contrast remain
different quantities. CC2_RESULT.json and EXPECTED_CC2.sha256 pin
selected rational controls; native selection of the analyzer, physical
apparatus and gravitational response remain open.

## Event bridge and complementary direction, 2026-12-09

The CC3 companion takes the event-indexed bridge `C_a=Qπ(a)V₀` from
Recognition-Kernel-Framework N21 as a **supplied nonzero input**. Its polar
partial isometry fixes a relative direction on matched active supports.
Two orthogonal settings recover the single hidden complex entry at rank one.
At higher rank, the same event bridge can give zero contrast despite a
nonzero hidden block; a predeclared internal channel catalogue can resolve
that ambiguity if those controls are available. The written theorem,
counterexample and exact CC3 pin distinguish the conditional source bridge
from a derived native apparatus. A first physical erasure with discarded
record still cannot be reversed by a later system-only measurement.

## Diagonal shadow and differentiation, 2026-12-09

DSL-1 isolates the precise balanced sector of a paired cut. In a declared
positive, equally calibrated two-channel pairing, an x-channel amplitude
`a` with second channel `a` has full norm `sqrt(2)|a|`, while an
x-channel **intensity** `|a|²` gives full intensity `2|a|²`. The graph
condition and relative phase cannot be inferred from an x-only reading.
Differentiation along a unit diagonal carries a `1/sqrt(2)` factor
relative to the sum of two partial derivatives; differentiating a path
parameterized by its x coordinate or by `sqrt(x)` follows different
chain rules. R36's native paired observer supplies a relevant isometry
in its own response target, but its separate dual count metric is not
a second universal physical correction. See DIAGONAL_SHADOW_LIFT.md for
the exact equations, negative controls and open physical calibration.
