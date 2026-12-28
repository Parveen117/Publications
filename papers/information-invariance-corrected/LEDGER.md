# Ledger — Information Invariance paper

Status vocabulary: **PROVED** (finite theorem + executable certificate) ·
**OPEN** (obligation named, not discharged) · **CONJECTURE** (stated, no proof
attempted here) · **RETRACTED** (present in v1, removed in v2 with reason).

## PROVED
| id | statement | certificate |
|---|---|---|
| A | δ𝓘 = 0 ⟺ dω = 0 ⟺ ω exact, on a finite simply-connected chart; on the λ-chart this is the Onsager-flat sector Γ_cΓ_m = 1 | `certificates/l1_certificates.py` → `L1_certificate.json` |
| B | A single cycle's loop area does not witness curvature: explicit flat-with-offset and curved-without-offset constructions with equal first-cycle area, separated only at cycle 2 (reopen ratio 0 vs 1) | same |
| C | A real linear flow x' = Ax is exactly a Schrödinger flow iff it carries a complex structure J with A antisymmetric and AJ = JA; then H = −ħJA is Hermitian and iħψ' = Hψ | `certificates/d2_phase_origin.py` → `D2_certificate.json` |
| E | On a balanced cut, a real generator is a Schrödinger generator iff its diagonal (cut-even) blocks are equal and antisymmetric and its transport (cut-odd) block is symmetric with C = −B; phase lives in the odd transporting part, damping in the symmetric part | `certificates/d2a_cut_supplies_structure.py` → `D2a_certificate.json` |
| D | One-channel obstruction: an odd-dimensional real flow — in particular a single scalar channel — admits no complex structure (det J² = (−1)^N), so no rescaling of the scalar linearisation can yield Schrödinger evolution | same |

| N | Microscopic characterisation: with χ(Γ)=W(ΘΓ)/W(Γ), the weighted correlation obeys C_W(f,g)−C_W(g,f)=Σ W(1−χ) f·(g∘Θ) exactly, and χ≡1 ⟺ symmetry for all observables ⟺ vanishing antisymmetric response. This implies δ𝓘 = 0 under Theorem A; the converse requires injectivity of the coarse observer on admissible antisymmetric responses | `certificates/micro_chi_characterisation.py` → `MICRO_certificate.json` |
| O | Nonzero curvature witnesses microscopic asymmetry: χ≡1 ⇒ Ω=0 always, but an explicit two-orbit weight with χ≠1 has opposite orbit contributions whose coarse-grained total vanishes. A null curvature measurement is therefore uninformative about microscopic reversibility | same |
| P | **Conditional classical observer bridge.** For a supplied C² response-to-event map `X` into a two-dimensional C¹ response chart, `K=X* dω` is covariant under a passive constant Lorentz change `X^Λ=X∘Λ⁻¹`; `K` vanishes at rank `dX<2`, while rank two makes `K=0` equivalent to `dω=0` at the sampled point. Written general pullback proof in v3; exact rational affine Lorentz, rank-one, closed-loop and matched-reference controls in `MF1_RESULT.json`. The finite certificate does not prove all smooth cases or a physical boost law | `certificates/moving_frame_pullback.py` → `MF1_RESULT.json` |
| Q | **Prepared source observability, selected exact sector.** For H145's disjoint two packets with amplitude `a>0` and relative polarization `ϑ`, `(K₁=c_h a², χ₁₂=e^{iϑ})` has rank two on preparation space, while the complete exact metric is ϑ-blind. The chosen `d(K₁ dϑ)` is nonzero on a local arc and is a source-control diagnostic, not thermodynamic or gravitational curvature. General proof in v4 using H137/H145; exact rational local and orientation controls in CM1 | `certificates/CM1_preparation_detector.py` → `CM1_RESULT.json` |
| R | **Physical local detector velocity, selected events.** On the H137/H145 exact slab, longitudinal tetrad rapidity ρ rescales both transverse electric readings by `exp(-ρ)>0` at fixed selected events. With H146's parallel transverse frame and positive H145 packet windows, normalized signed pair phase χ is unchanged. This is not boosted-slice equivariance or a global inertial frame. General tetrad proof in v4; finite positive-scaling controls in CM1 | same |
| S | **Actual rank-two metric event map with phase loss.** H93's metric-coordinate surrogates `(v_x(E),v_⊥(Q))` have a nonzero `(t,x)` Jacobian at small positive time near an interior positive maximum of `f`; leading coefficient is `-2(54/5)²κ_g f²/P` there. The map stays blind to H145's relative angle at fixed amplitudes. It is not yet the physical `(p,v)` response chart. General smooth-jet proof in v4; exact rational coefficient control in CM1 | same |
| T | **Conditional direct-identification no-go.** If a proposed source law both admits an active H137 packet and imposes strict information invariance on its associated response chart, then `Ω=0` and every supplied `X*Ω=0`, while the packet has `R_UU=κ_g|α_U|²/(e²Q)>0`. A zero-at-zero law identifying Ricci solely with this pullback fails under those joint assumptions. Written proof in v4 from Theorem A and exact H137; a separate finite algebraic positive-source/flat-response control in CM1 | same |
| U | **Common local velocity, dimensionless source form.** On H137's selected `t=0` slice, a longitudinal rapidity shared and spatially constant on the two H145 packet supports gives `J_j^(ρ)=exp(-2ρ)K_j`, hence the electric intensity ratio `r=a²/b²` and signed phase `χ=e^{iϑ}` are preserved. The chosen global `β_rel=log(r)·χ⁻¹dχ/i` has `dβ_rel=(2/a)da∧dϑ` on a local angular arc, unchanged by common rapidity. This is control-space observer invariance, not the flat `δ𝓘=0` thermodynamic principle. Written proof in v4; finite exact-rational common/unequal scaling and orientation controls in CM2 | `certificates/CM2_detector_ratio.py` → `CM2_RESULT.json` |

Pins: `EXPECTED_L1.sha256`, `EXPECTED_D2.sha256`, `EXPECTED_D2A.sha256`, `EXPECTED_MICRO.sha256`, `EXPECTED_MF1.sha256`, `EXPECTED_CM1.sha256`, `EXPECTED_CM2.sha256`, `EXPECTED_CC1.sha256`, `EXPECTED_CC2.sha256`, `EXPECTED_CC3.sha256` and `EXPECTED_DS1.sha256` (in `certificates/`). MF1, CM1, CM2, CC1, CC2, CC3 and DS1 are recomputed and checked by the CI gate; prior pins and evidence are unchanged. Finite certificates check declared fixtures, not all analytic or physical claims.

## PROVED in the v5 finite cut extension

| id | scoped result | evidence |
|---|---|---|
| V | For a supplied finite binary cut, unitary and effect, a nonzero cut memory detector witness is equivalent to two same-reading preparations with different later detector probabilities. On that presented two-state set, exact identity-target repair is 1 bit; a measured probability separation δ gives witness norm at least δ/2. CW-1 and U2 already contain the components; v5 proves the joint statement. The bit is target-relative and is not thermodynamic work or one-shot perfect discrimination. | Written proof in v5; CC1 rational cases |
| W | Exact finite countermodels: 1 repair bit and 12/25 detector contrast coexist with zero mixed cut-graded commutator, including with both even and odd generators nonzero. Conversely a nonzero commutator does not force a nonzero coherent-vs-pinched contrast for every effect. This commutator is distinct from the thermodynamic, source and gravitational curvatures. | Written counterexamples in v5; CC1_RESULT.json and EXPECTED_CC1.sha256 |
| X | For supplied skew-Hermitian generators and a fixed binary cut/effect, the operator witness changes by at most t|g| times the perturbation norm. A nonzero zero-rest-turn witness survives nearby; a zero endpoint witness tends to zero. No physical mass map is proved. | Analytic Duhamel proof in v5; CC1 only checks selected rational Cayley controls |

The CC1 pin is recomputed in the Information Invariance CI gate. Earlier
MF1, CM1 and CM2 pins and source evidence remain unchanged.

## PROVED in the CC2 complementary-cut companion note

| id | scoped result | evidence |
|---|---|---|
| CC2-T1 | For a finite binary first pinching, the optimal binary second-cut contrast between intact and first-erased preparations equals half the trace norm of the hidden cut-odd state block. Its nonzero spectral directions are balanced across the first cut. The second effect can depend on the state; no physical selection rule is inferred. | Written spectral proof in CROSS_CUT_COST.md; CC2 qubit fixture |
| CC2-T2 | For a Z qubit cut and equatorial rotated second cut, contrast is (r_x cos φ + r_y sin φ)/2; X and Y settings together recover both hidden quadratures. Fixed X misses Y. One bit of exact target repair need not have a fixed positive contrast. | Written Pauli proof; exact CC2_RESULT.json and EXPECTED_CC2.sha256 |
| CC2-T3 | A catalogue of second readouts is injective on the admitted hidden difference space exactly when its common kernel meets that space only at zero. Common state/apparatus frame transport preserves the contrast. Physical first-cut dephasing with discarded record prevents any later system-only recovery of equal pinched states. | Written finite linear proof and data-processing argument; selected CC2 controls |

CC2's optimal binary discrimination and complementary basis algebra
are established quantum mathematics, used here as a typed cross-paper
bridge. The certificate checks selected finite cases, not the full
lambda/compass or physical gravitational map.

## PROVED in the CC3 event-bridge companion note

| id | scoped result | evidence |
|---|---|---|
| CC3-T1 | For a **supplied nonzero** event bridge `C_a=Qπ(a)V₀` with polar partial isometry `U` and matched active support, `U±U†` gives two complementary cut axes, the N21 quarter turn, and an equatorial binary analyzer family. For the intact-versus-pinched state, its maximal contrast is `|Tr(U†B)|≤||B||₁`, with equality for rank-one support. The bridge is event-indexed and is not a universal state-independent selector from the first cut alone. | Written finite-dimensional proof in NATIVE_EVENT_CUT_BRIDGE.md; CC3 exact rank-one fixture |
| CC3-T2 | A rank-two state can have nonzero hidden block and optimal contrast `1/4` while **every** equatorial analyzer from one `U` has zero contrast. A channel-labelled `U W` with `W=diag(1,-1)` sees `1/4`. Thus the bridge alone does not generally complete higher-rank hidden-state tomography. | Written positive-state counterexample; exact rational CC3 fixture |
| CC3-T3 | If a predeclared full internal unitary catalogue is physically available, its variational maximum reaches `||B||₁`; a Weyl operator basis with two quadratures per channel reconstructs arbitrary matched rank-`r` hidden `B` in `2r²` real settings. That many independent real readouts are necessary on an open state family. The access assumption is separate from N21. | Written trace-norm and linear-algebra proof; CC3 checks selected `r=1,2` controls only |
| CC3-T4 | A second-cut selector depending covariantly on the first binary cut **alone** must be invariant under its relative-phase stabilizer and therefore has zero cut-odd part. Common frame transport of event bridge, state and analyzer preserves the contrast. This is a conditional orientation result, not post-erasure phase recovery. | Written stabilizer and trace proof; CC3 frame control |

N21 supplies the event-indexed polar bridge and its rank condition is an
explicit hypothesis. The polar decomposition, Pauli algebra, trace-norm
variational identity and tomography dimension count are standard
mathematics. The new contribution here is a typed conditional bridge
between N21 and CC2, with its rank-two failure mode and separate access
gate; it is not a new physical measurement law or quantum-gravity proof.

## PROVED in the DSL-1 diagonal-shadow companion note

| id | scoped result | evidence |
|---|---|---|
| DSL-T1 | For a supplied active isometry `U:E→F` between orthogonal equally calibrated channels, the graph lift `ξ+Uξ` has x projection `ξ` and norm `sqrt(2)||ξ||`. For an arbitrary vector, a declared graph mismatch `r` gives an exact residual identity and norm-error bound. An x projection alone does not establish the graph condition. | Written finite proof in DIAGONAL_SHADOW_LIFT.md; DS1 equal/unequal rational controls |
| DSL-T2 | Amplitude, squared intensity and relative phase are distinct types: balanced full intensity is twice one channel's intensity; if `x` denotes that intensity, full magnitude is `sqrt(2x)` with derivative `1/sqrt(2x)` for `x>0`. These identities do not recover a hidden phase or rescale a general physical observable. | Written algebra and phase countermodels; DS1 exact selected values |
| DSL-T3 | For an equally scaled Euclidean pair, the unit-diagonal directional derivative is `(∂x+∂y)/sqrt(2)`, while differentiating `f(t,t)` per x-coordinate gives `∂x+∂y`. The finite difference has the same normalization; changing variable to `u=sqrt(t)` invokes a separate chain rule. | Written chain-rule proof; DS1 polynomial and root-variable controls |
| DSL-T4 | With a moving event bridge, a fixed x shadow can have a changing relative phase and nonzero full-state derivative. On fixed matched supports the derivative norm has the extra connection term `U† Udot`; co-transport preserves the graph norm. | Written finite Hilbert calculation; DS1 checks a fixed observer rotation, not the general moving-bridge formula |

The `sqrt(2)` is conditional on a specified positive equal-scale pairing.
R36.3 already provides a native paired observer and isometry in its own
response target; R36.1's dual information length, R18's normalization,
IRT-1's log-chart diagonal and the graph norm above have different types.
The DS1 certificate tests selected exact cases, not a physical rod, clock,
energy, action scale or quantum-gravity prediction.

## OPEN (named obligations, v2 §V)
The v3 observer extension and v4 exact source probe leave these separate physical gates. The local detector result R resolves only its stated velocity test, not general apparatus equivariance:

| id | obligation |
|---|---|
| MF-1 | Construct the full native lambda/compass carrier, source-to-event map and its typed zero-reading; `X` is currently supplied as a classical adapter. |
| MF-2 | Derive the physical boost action on source, apparatus, reference and response chart and prove equivariance. Passive coordinate change alone is not this action. |
| MF-3 | Calibrate a common source/reference connection, units and closed-loop protocol; distinguish drift with controls beyond the two specific Theorem B witnesses. |
| MF-4 | Derive a conserved source, metric/connection identification and joint quantum constraint representation before any gravitational conclusion. `K=X*dω` is response curvature, not Riemann curvature. |
| MF-5 | Calibrate a physical `B: preparation → (p,v)` with a response one-form and source/reference units; show that its Jacobian and measured `Ω` pass the two-control test with drift controls. The selected source form `d(K₁ dϑ)` is not that connection. |
| MF-6 | If a spacetime information pullback is intended, construct an operational event-to-preparation/readout map `C:M→preparation` with two independent local directions, screen transport, and its physical boost law. H145's solution family is not an event map; H93's metric surrogates have event rank two but lose the phase. |
| MF-7 | Exhibit a reproducible observable departure from standard Einstein–Maxwell theory before describing the packet/velocity result as new interaction physics. Null electrovac geometry/matter nonuniqueness is prior art. |
| MF-8 | Test Theorem U's initial-slice, common-velocity domain under a calibrated detector protocol. Unequal constant packet rapidities change `β_rel` but leave `dβ_rel` unchanged; preparation-dependent differences can change both. The selected log ratio is not uniquely fixed by velocity symmetry. |
| MF-9 | **Conditional constitutive ansatz, not a result:** test `B_ρ*ω_ρ = κ_I β_rel + dΦ_ρ` on held-out amplitude/angle rectangles with a constant `κ_I` and common physical units across compared detector rapidities, both traversal orientations, and repeated/reset cycles. Source-form invariance alone does not establish apparatus-response invariance. Nonzero `κ_I` would put the measured response in a nonflat sector, distinct from strict `δ𝓘=0`. No physical response map, coefficient, or departure from standard Einstein–Maxwell theory is derived. |

The earlier v2 obligations and verdicts follow unchanged.

| id | additional v5 obligation |
|---|---|
| CC-1 | Construct the finite Hilbert cut, retained history, complementary channel, transport and effect as a typed specialization of the full native lambda/compass carrier; prove zero-reading compatibility with composition. |
| CC-2 | Supply clock, ruler and action calibrations and a physical map from CCL-1's free rest-turn parameter to the v5 dimensionless parameter, including an apparatus protocol that survives the limit. |
| CC-3 | Calibrate any map intended to relate T42's operator commutator to thermodynamic response, gravitational curvature and joint quantum constraints. The v5 counterexample excludes a universal positive mixed commutator from cut cost alone. |
| CC-4 | Predeclare a physical preparation, phase-erasure intervention, detector and source/reference controls, and test a new gravitational prediction against standard coherence and Einstein–Maxwell theory. |
| CC-5 | **Partially advanced by CC3.** A supplied nonzero N21 event bridge orients a relative second-cut family on matched support, and its rank-one two-setting readout is complete. Derive why particular events and internal channel settings are available from the full native lambda/compass carrier without using the unknown state, and show which history survives a physical first measurement. A single polar bridge can miss higher-rank channels; a discarded erased record cannot be recovered. |
| CC-6 | Provide an operational map from event-labelled polar support to calibrated apparatus effects, with a state-independent preparation catalogue, source/reference units and an empirical prediction distinct from ordinary quantum coherence tomography. No such physical map follows from CC3. |
| DS-1 | Construct a balanced graph and diagonal difference on the full native lambda/compass carrier with retained history and typed source/target, and prove compatibility with its zero-specialization. The finite Hilbert graph and R36 selected response observer do not alone prove that universal lift. |
| DS-2 | For any proposed physical quantity, specify common units, positive channel pairing, independent measurement of the second component or a tested balance law, event-bridge phase/transport, and an apparatus protocol. Compare its prediction with the ordinary two-component model before applying a `sqrt(2)` correction. |

| id | obligation |
|---|---|
| D1 | Derive the null-coordinate energy dynamics *from* Definition 1, rather than positing it; show why α_G ℰ² is the unique quadratic term under δ𝓘 = 0. |
| D2 | **Reduced by Theorems C, D** (not discharged). The scalar linearisation d(δℰ)/du = 2α_G Ē δℰ + … is one real channel and therefore cannot be Schrödinger evolution. What remains: |
| ~~D2a~~ | **DISCHARGED by Theorem E** — the conjugate channel is the image of the fluctuation on the *opposite sheet of the oriented cut*, and the complex structure is the framework's derived quarter turn ι (F00E: ι²=−1, ι†=−ι; grading from theorum/41, pin 34afc445…). Nothing new is assumed: both are already PROVED/certified in Recognition-Kernel-Framework. |
| ~~D2b~~ | **EXECUTED — negative result** (`certificates/d2b_linearisation_verdict.py`). On a transverse lattice with the parity cut: the quadratic term contributes pointwise multiplication (symmetric, cut-even → pure growth/decay); a diffusive term is symmetric (→ diffusion); only a first-difference transport term is antisymmetric and cut-odd (→ phase). For the full generator the symmetric part is exactly M + L, which does not vanish at a nonzero background, and rescaling cannot remove it. **Therefore the linearised dynamics as written is not a Schrödinger generator; it is a damped or amplified rotation.** Unitarity requires M + L = 0 at the background — a concrete modelling requirement on the dynamics, now stated rather than assumed. |
| ~~D3~~ | **EXECUTED — negative result** (`certificates/d3_regulator_scale.py`). Theorem F: ħ is dimensionally independent of {c, G}; no length can be built from c and G alone, so L_P = √(ħG/c³) requires ħ as an *input* — inserting it presupposes the constant the framework claims to derive. Theorem G: the length the dynamics does generate is L_E = c²/√(G ℰ) ≡ Λ^(−1/2), of order the Hubble scale (~10⁶¹ L_P). **Hence the model's own regularisation is cosmological, not Planckian, and the ultraviolet-finiteness claim does not follow.** The emergent-Einstein half is treated separately as D3′. |
| ~~D3′~~ | **EXECUTED — negative on three independent grounds** (`certificates/d3prime_emergent_einstein.py`). **K:** in 4D the metric has 10 components, 8 removed by gauge and constraints, leaving 2 propagating polarisations; the dynamics carries one scalar function, so it can at best reproduce a one-function sector, never the full equations. **L:** the cited Clausius/Unruh route needs the Unruh temperature, and no temperature is constructible from acceleration and c alone — ħ and k_B must be admitted, contradicting "deterministic, non-quantised". **M:** Bianchi forces ∇^μT_μν = 0, but ∂_uℰ = αℰ² + … is not a divergence: on a periodic lattice the total changes, while a genuine divergence control keeps it fixed. **The emergent-gravity claim is withdrawn as a derivation**; three concrete ways to retain a weaker programme are listed in the certificate. |
| ~~D4~~ | **EXECUTED — corrected** (`certificates/d4_decoherence_audit.py`). Theorem H: Gm²/(ħV) has dimensions M⁰L⁻²T⁻¹ — a rate *per unit area*, not a rate; the unique length-based repair Gm²/(ħR) is exactly the Diósi–Penrose rate E_G/ħ. Numerically the draft's 10⁻³ s⁻¹ is recovered (6.3×10⁻⁴ s⁻¹) **only** after the repair, i.e. it is a DP number. No regime of departure from DP has been exhibited, so this must be stated as a consistency requirement, not an independent prediction. Three concrete ways it could become one are listed in the certificate. |

## DISCHARGED WITH NEGATIVE RESULT
- **D3 (Planck-scale regularisation).** Proved that the regulator was inserted, not derived, and identified the scale the theory actually produces (cosmological). The UV-finiteness claim of v1 is withdrawn.
- **D2 (emergent Schrödinger step).** Theorems C, D, E fixed the criterion; the computation (D2b) shows the proposed energy dynamics fails it. The emergent-quantum claim of v1 is therefore withdrawn as a result and retained only as a *conditional* statement: it holds if and only if the dynamics is amended so the cut-even symmetric part vanishes at the background. Theorems A and B are independent and unaffected.

- **D4 (decoherence prediction).** Formula corrected (dimensional error), identified with Diósi–Penrose, and demoted from prediction to consistency check.

- **D1 (origin of the dynamics).** Negative half: invariance alone derives nothing. Positive half: the quadratic law follows from a *stated* selection principle (one new length, used once), which also repairs the coupling's dimensions.

- **D3′ (emergent Einstein).** Withdrawn as a derivation on counting, ħ-dependence and non-conservation grounds; retained only as a one-function-sector programme with stated repairs.

## RETRACTED from v1 (with reason)
- "Validated Onsager violations" / "absence of defect-driven entropy generation" → the measured first-cycle loops **do not close** at 300 K; by Theorem B the observation is compatible with irreversible drift. Replaced by the honest statement plus the predeclared cycle-2 rule (T02).
- "Reproducibility across material platforms" → one platform (CVD graphene on SiO₂), two spots, one cycle. Rewritten.
- Numerical decoherence example → the printed formula is dimensionally invalid (Theorem H); the quoted value is recovered only under the Diósi–Penrose repair, and is presented as such.
- "the fluctuation dynamics yield the Schrödinger equation" → shown false for the stated dynamics by D2b; replaced with the conditional statement and its exact condition.
- "Triple invariance" section incl. the Riemann-Hypothesis remark → removed; no obligation for it is discharged anywhere, and RH is OPEN in the framework's own ledger.

## Patent boundary
The theory content here is covered by, and later than, PCT/IB2025/060887
(filed 26 Oct 2025, priority 6 Aug 2025). Publication of the theory does not
affect the device/method claims. No unfiled device detail appears in this paper.
