# NS-1 — Source decisions and research gates

Checked 9 December 2026. Research inputs are pinned below. This document
records their **scope**, not independent re-verification of every cited
manuscript, computer certificate or external proof claim.

## External target and 2026 developments

- C. L. Fefferman, [official Clay problem description](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf): alternatives A/B concern unforced global smoothness on `R³`/`T³`; C/D permit smooth forcing for a breakdown example. NS-1 treats the periodic unforced equation, not a forced proof.
- [Clay announcement, 11 September 2026](https://www.claymath.org/news/navier-stokes-announcement/) and [Millennium update, 4 December 2026](https://www.claymath.org/news/millennium-prize-problems-update/): Clay acknowledges an *apparently settled* problem and says evaluation/understanding take time. Do not describe the problem as untouched by the 2026 claims or as having received a prize decision.
- OpenAI, [*Finite Time Blowup for Navier–Stokes*](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf), Theorem 1.1: a **claimed** smooth compactly supported force and bounded-energy finite-time blowup from rest, addressing C/D; [research announcement](https://openai.com/index/navier-stokes-solution/). NS-1 does not repeat that construction.
- L. Alpöge and T. Buckmaster, [2026 unforced-blowup preprint and Lean repository](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546): an unforced blowup **claim**, with the repository explicitly reporting that its finite-data certificate is not included and the patched Lean package was not rebuilt when assembled. This is a specific evaluation gate, not a reason to ignore the preprint.
- E. Miller, [strain eigenvalue criterion](https://arxiv.org/abs/1710.05569): prior source for strain geometry, the enstrophy/determinant identity (4.23)–(4.35), and continuation criteria. NS-4 adapts the determinant identity to smooth periodic data by periodic integration by parts; it makes no novelty claim for this strain formula. See also T. Tao's [periodic `H¹` formulation](https://terrytao.wordpress.com/2007/10/09/a-quantitative-formulation-of-the-global-regularity-problem-for-the-periodic-navier-stokes-equation/) for the distinction between finite-energy and a uniform `H¹` bound.
- Z. Lei, F.-H. Lin and Y. Zhou, [helicity structure and large global solutions](https://arxiv.org/abs/1505.00142), and J. Burczak and W. M. Zajączkowski, [quantitative robustness of periodic strong solutions](https://arxiv.org/abs/1409.3485): prior context for the structured large-data perturbation in NS-25. Its written ABC-type energy bootstrap does not claim novelty for Beltrami stability.

## Internal source chain and exact transfer decision

| Source at inspected commit | Lesson used | What is not imported |
| --- | --- | --- |
| Private `Parveen117/MP/adapters/navier_stokes/README.md@e5daed4f9fecd83da54945848715aa8088af281d` and `MP/ROADMAP.md` | Demand a native continuation criterion, sound and complete obstruction, and scale/compactness control. | No claim that the MP adapter already proves any Clay alternative. This private file is not published here. |
| `Parveen117/Publications/RH_BOUNDARY_REGULAR_TRIAL.md@34767236da8b6f321365620d3806e5766c375955`, T64–T74; `RH_CLOSURE_AUDIT.md` | A fixed window with controlled remainder is not all widths; finite observer data can hide a negative source direction. | RH's prime weights, positivity constants, and equivalence theorem have no Navier–Stokes meaning. |
| `Parveen117/Publications/papers/yang-mills-certified-benchmark/YM91_CONDITIONAL_MEMORY_FLUX.md`, `YM92_WILSON_FLUX_CORRECTOR.md`, `YM93_BOCHNER_CONTINUATION.md@34767236da8b6f321365620d3806e5766c375955` | Bound a source with the complete omitted response; separate finite model, source-specific estimate and continuum claim. | No Yang–Mills spectral gap, vacuum, coupling threshold or positive operator order is transplanted into the advective term. |
| `Parveen117/Publications/RH_YM_WEIGHTED_MEMORY_TRANSFER.md@34767236da8b6f321365620d3806e5766c375955` | The same residual *method* can cross domains only after auditing the actual new source and its sign. | Its finite-volume constants are not fluid bounds. |
| `Parveen117/Publications/papers/generalized-euler-evolution/THEOREM.md@34767236da8b6f321365620d3806e5766c375955` | Joint cutoff/time limits need stable bounds, not just pointwise finite-mode evolution. | Its phase heat carrier is not the nonlinear fluid equation. |
| `Parveen117/Publications/papers/native-cut-record-completeness/THEOREM.md@34767236da8b6f321365620d3806e5766c375955` | Equal visible records with different later readings disprove source-free prediction on that observer class. | The finite algebra theorem is not by itself a global PDE theorem. |
| `Parveen117/Publications/papers/native-tvsp-lambda-matrices/THEOREM.md@34767236da8b6f321365620d3806e5766c375955`; `Recognition-Kernel-Framework/AGENTS.md@744ec1882d65a32f15fb732109c9f8c42350640b` | Retain typed source, complement and history; an operator-tower layer is not simply another scalar cutoff or clock tick. | No thermodynamic TVSP `lambda` has yet been identified with Fourier resolution, fluid strain or a physical observer. |

The consolidated [finite-observer endpoint theorem](MAIN_ENDPOINT_THEOREM.md)
states the globally smooth rank-three, all-time blind pair
and lists the exact dependencies NS-32–43. Its novelty and
+proof details await independent mathematical review.

## Next decisive work

1. **Literature audit:** compare the source and finite-data gates of both 2026 blowup constructions with the exact fluid class and force specification. Record which claims have an independently reproduced certificate; update the programme's target if the status changes.
2. **Actual all-scale source:** use the explicit velocity triad sum (NS-1, (5a)) to derive the corresponding complete `G_N` vorticity source, separating retained/hidden stretch and transport. Bound all omitted triads in a stated function class; do not truncate the source and call it positive.
3. **Discriminating control:** test any proposed sign, monotonicity or uniform-bound lemma against NS-T2, the high-frequency shear and the publicly available blowup constructions. If one fails, preserve the counterexample and narrow the lemma.
4. **Possible closure route:** use NS-26's exact localization to establish a new scale-sensitive time budget for the positive **net** high-pass source `M(Q_Nu)-nu*||Delta Q_Nu||²` at one fixed cut for each datum, **or** construct an admissible singular source and certify all requirements of one Clay alternative. The present identities and concentration tests supply neither result.
5. **Native bridge:** specify the full operator/compass carrier, typed source-to-fluid map, admissible domains and clock calibration, then prove an actual zero-specialization identity with all memory channels retained. Until then this is a classical PDE adapter with a relational reading.

NS-2 now supplies exact return-frequency cancellation, a fixed-cut
time-Lipschitz bound, an active zero-reading witness, and a composition
identity between cuts; [read its scoped proofs](NS2_RETURN_AND_ZERO_READING.md).
Its constants depend on cut depth, so the all-scale gate above remains.

NS-3 adds a time-integrated `N^-2` bound for return to each fixed
nonzero observed mode and a scaled, fixed-energy counterfamily to a
pointwise source bound independent of cut depth; [read the proof](NS3_DISSIPATIVE_RETURN_GATE.md).
The all-scale signed budget in NS-1 (13) is still open.

NS-4 derives the exact finite-cut relation between the *complete*
vorticity source and the signed lower-cut kinetic-flux moment, with a
necessary boundary term, and its full strain/determinant limit;
[read the proof](NS4_SCALE_MOMENT_AND_STRAIN.md). Its explicit
three-coordinate-dependent initial family exhibits both signs of
stretching and nonzero third-coordinate coupling. It also audits why
NS-1's planar visibility example has zero vortex stretching. These
identities isolate the positive time-budget question; they do not
settle it or establish a Clay alternative.

NS-5 decomposes one invariant wavevector plane into a 2D velocity
and an advected scalar, yielding an exact per-triad polarization
selection rule and equal-radius cancellation;
[read the derivation](NS5_TRIAD_PLANES_AND_COUPLING.md).
It also records a nonzero interaction between different wavevector
planes. Standard smooth 2D regularity applies only while the
support remains in one fixed plane; it does not control the coupled
3D sum.

NS-6 isolates an exact whole-plane return channel: mixed
plane/complement terms cannot return to the plane, but two
off-plane waves can; [read the proof and delayed-source witness](NS6_PLANE_RETURN_MEMORY.md).
The witness has zero initial plane source and a calculated nonzero
first derivative. Neither its finite-mode coefficient nor its
second-order local expansion is an all-scale bound. It also has an
exact global smooth linear reduction on a *tilted* invariant plane;
that special solution is not a rank-three Fourier-support model.

NS-7 supplies an exact four-wave rank-three witness with an isolated
mixed stretching coefficient and a second low derivative that
distinguishes equal first jets; [read its finite algebra](NS7_RANK_THREE_QUARTET.md).
NS-8 uses a frequency-leaf induction and a unimodular high-mode
pair to make the first low return occur at any chosen finite
derivative order; [read the proof](NS8_ARBITRARY_FINITE_JET_DELAY.md).
The additional rank-three wave does not enter that earliest
return's coefficient. Neither result controls the later complete
positive time budget.

NS-9 uses the explicit NS-4 positive-strain datum and a torus
frequency covering to rule out a universal positive stretching
time budget based only on initial L2 energy, viscosity and time;
[read the scaling proof](NS9_ENERGY_ONLY_TIME_BUDGET_OBSTRUCTION.md).
It does not contradict the NS-1 conditional gate, whose constant
may depend on the complete initial datum, and it does not defeat
viscosity-compensated or scale-sensitive estimates.

NS-10 constructs a compactly supported positive-source seed from
NS-4 by a divergence-free vector-potential cutoff and concentrates
it inside a torus cell; [read the proof](NS10_CONCENTRATION_VISCOSITY_CONTROL.md).
At fixed initial energy, its instantaneous stretching dominates
any fixed multiple of viscous enstrophy dissipation. This
disproves only an energy-only pointwise excess bound, not a
time-history estimate with the complete scale profile.

NS-11 uses the exact energy orthogonality and the differentiated
nonlinearity to compute the first stretching-source response of
one Fourier shell; [read the derivation](NS11_SINGLE_SHELL_SOURCE_ACCELERATION.md).
The unit-shell sign is nonnegative, while an explicit matched
higher-shell pair has negative and positive first derivatives
after Leray selects the low or high output. The pair matches
initial energy, enstrophy, dissipation, helicity and support.
Both concern the initial response, not a global regularity claim.

NS-12 gives a self-contained periodic derivation of the known
small-`Hdot^(1/2)` global-smoothness result by absorbing the
complete stretching source into enstrophy dissipation;
[read the estimate](NS12_CRITICAL_SMALL_DATA_DOCK.md). This is
a baseline theorem on a restricted small-data class, not a
resolution of the universal large-data question.

NS-13 packages the source-labeled frequency-leaf induction into
a marked observer-depth lower bound;
[read its proof and attained examples](NS13_MARKED_RECOGNITION_DEPTH.md).
It is a finite-support classical adapter. It does not derive
the native operator tower, a physical clock or the all-scale
positive source estimate.

NS-14 applies the source-pinned CRC-1 record-fibre criterion to
an admitted finite physical-time jet module and NS-8's
distinguishing pairs; [read the typed obstruction](NS14_TYPED_JET_FACTORIZATION_GATE.md).
It compares formal jet mechanics with TLM-1 while explicitly
leaving the TVSP constitutive-source map and native
zero-specialization unconstructed.

NS-15 evolves the NS-10 compact seed on expanding tori for a common
short rescaled smooth interval; [read the uniform local estimate and
scaling](NS15_SHORT_TIME_COMPENSATED_BUDGET_OBSTRUCTION.md).
At fixed initial energy its integrated positive stretching minus any
fixed multiple of viscous enstrophy loss diverges along a sequence
of shrinking physical intervals. Thus an energy-only, even
viscosity-compensated, all-data budget cannot close the NS-1 gate.
This does not exclude a budget depending on the complete initial
scale profile or prove blowup for any member of the family.

NS-16 keeps the entire high/high advective source while bounding
the interactions with one finite observer by Bernstein and energy;
[read the conditional high-tail continuation proof](NS16_CRITICAL_TAIL_CONTINUATION.md).
A finite maximal smooth time would require a positive critical tail
beyond every fixed cut. The unresolved all-data gate is proving
uniform tail control, not restating the criterion.

NS-17 computes the critical norm of NS-15's concentration family
without a Fourier-sampling limit; [read the necessary growth
calibration](NS17_CRITICAL_SIZE_COST.md). A pointwise energy-and-critical-
norm allowance needs at least ninth-power growth along this family;
the uniform-horizon integrated compensated allowance needs at least
fourth-power growth along it. No matching upper estimate is supplied.

NS-18 compares two globally smooth initial unit-shell states with
identical kinetic energy, enstrophy, dissipation, helicity and zero
stretching, but distinct first stretching-source derivatives;
[read the active-zero calculation](NS18_ACTIVE_ZERO_FULL_SOURCE.md).
This discriminates a source-free shear from an active balanced zero.
It does not make positive stretching a singularity criterion.

NS-19 integrates the high-tail critical norm using only the exact
energy law; [read its occupation estimate](NS19_SPARSE_TAIL_ACTIVATION.md).
The `O(1/N)` bound on time above threshold can coexist with
threshold crossings arbitrarily near a hypothetical finite
singularity. Uniform temporal control is still missing.

NS-20 expresses the nonlinear source through the complete projected
Lamb vector and gives two source-specific continuation conditions;
[read its balance and concentration stress test](NS20_PROJECTED_LAMB_BALANCE.md).
The NS-15 family makes the time-integrated driver square unbounded
at fixed energy, so this criterion needs scale-sensitive information.

NS-21 derives an exact angle and normal-polarization selector for
the two-wave equal-shell source derivative; [read its complete
driver calculation](NS21_EQUAL_SHELL_SIGN_SELECTOR.md). It
generalizes NS-11's signed pair, while the entire example class
has a globally smooth 2D/advected-scalar reduction. An all-data
rank-three estimate cannot take the sign rule as a singularity test.

NS-22 adds a small but dynamically coupled third-direction wave;
[read its rank-three sign-robustness proof](NS22_RANK_THREE_SIGN_ROBUSTNESS.md).
The matched initial scalar record and opposite stretching-source
derivatives persist. Only local smoothness is asserted after
this perturbation; no planar global theorem is imported.

NS-23 splits the complete high/high contribution into low returned
and high-output enstrophy channels; [read its fixed-cut budget and
remaining source gate](NS23_UNRESOLVED_SELF_SOURCE_GATE.md). The low
return has a finite absolute time integral from energy. A
hypothetical finite smooth breakdown requires divergent positive
high-output source for every fixed cut. The high-output source
also equals the stretching/determinant/scale moment of the
high-pass field itself, with no autonomous evolution claim.
NS-15's concentration
family shows that this isolated channel has no energy-only
uniform-horizon budget across different initial data.

NS-24 defines the smallest moving cut whose high critical tail is
absorbable by viscosity; [read its frontier and exponent gap](NS24_MOVING_OBSERVER_FRONTIER.md).
The sharpened NS-16 low-mode commutator makes a finite `5/2`-power
time moment sufficient for continuation. Energy alone yields only
a weak-`L1` occupation estimate for that cut. Neither assertion
closes the gap for all initial data.

NS-25 records an explicit rank-three Beltrami flow with zero
projected nonlinear driver at any amplitude and proves a small
H1 perturbation neighborhood is globally smooth;
[read its structured-data bootstrap](NS25_LARGE_BELTRAMI_BALANCE.md).
This is a standard perturbative mechanism around a special base,
not a claim about generic large data or a novel universal theorem.

NS-26 subtracts the high-pass field's own viscous enstrophy loss
from NS-23's remaining source; [read the compensated balance
criterion](NS26_COMPENSATED_HIGH_PASS_GATE.md). A finite positive
net excess at one fixed cut suffices for continuation. The fixed-
energy concentration family defeats any energy-only universal
budget even for this compensated channel. A complete-data,
signed estimate remains open.

NS-27 gives the standard full-source Sobolev interpolation upper
bound with `V^(9/8)` and proves the exponent cannot be smaller
for a universal energy-only instantaneous power-law allowance;
[read the sharpness calculation](NS27_SHARP_ENERGY_DISSIPATION_EXPONENT.md).
The positive compact NS-10 concentration family saturates the
exponent. Superlinear growth cannot be absorbed pointwise by
the linear viscous term from energy alone.

NS-28 uses the positive middle strain eigenvalue of the high-pass
field to bound the *signed* complete determinant source;
[read the geometric continuation dock](NS28_MIDDLE_STRAIN_HIGH_PASS_GATE.md).
This is a scoped use of Miller's prior strain geometry. NS-10's
fixed-energy concentration makes the full field's critical
middle-strain norm grow, so energy alone cannot certify the dock.

NS-29 derives a fixed-cut time-integrated middle-strain criterion
on the classical critical line `2/p+3/q=2`, `q>3/2`;
[read its interpolation and Young proof](NS29_MIDDLE_STRAIN_TIME_BUDGET.md).
The full-field criterion is prior work by Miller. For each fixed
finite `q`, NS-15 concentration makes this time norm unbounded
at fixed initial energy across smooth short intervals. The
`q=infinity` concentration exponent is zero and is not claimed
as a negative result. The `q=3/2` endpoint instead needs the
NS-28 uniform-smallness gate in this argument.

NS-30 separates four zero readings at a finite cut and gives
a nonzero smooth initial field with exact zero **net**
high-pass balance but nonzero projected nonlinear driver;
[read the typed construction](NS30_TYPED_ZERO_BALANCE.md).
This is an instantaneous relational balance, not an
invariant zero manifold or a global solution criterion.

NS-31 shows that the NS-29 `q=infinity` **heat-only**
endpoint can accumulate across many scales even when initial
energy is fixed; [read the exact Stokes construction](NS31_STOKES_ENDPOINT_MULTISCALE_CONTROL.md).
This is a negative control on a heat-smoothing shortcut.
The same datum has a globally smooth 2D-plus-passive-scalar
Navier–Stokes evolution, but the Stokes lower bound has
**not** been transferred through nonlinear advection.

NS-32 replaces the heat packet with positive odd-odd vorticity
and a signed passive scalar; [read the exact sign proof](NS32_NONLINEAR_QUADRANT_SIGN.md).
A quadratic-corner comparison and the parabolic maximum
principle prove that its actual, globally smooth Navier–Stokes
flow has positive middle strain at the origin at each finite
time. The proof is qualitative: it gives no uniform scale
persistence or nonlinear logarithmic lower bound. The NIST
DLMF [theta product](https://dlmf.nist.gov/20.5) certifies the
initial quadrant sign.

NS-33 represents the positive corner coefficient by a
Dirichlet-heat Green kernel and isolates its exact signed
nonlinear transport memory; [read its kernel and conditional
scale gate](NS33_CORNER_KERNEL_AND_TRANSPORT.md).
The local hyperbolic transport diagnostic changes sign across
the quadrant diagonal. Positivity alone cannot give the
nonlinear logarithmic time lower bound, and the passive
scalar derivative requires a separate magnitude bound for
the original packet-only normalization.

NS-34 uses slower divergent weights and a period-uniform
positive-time perturbation estimate to establish an
[actual nonlinear endpoint obstruction](NS34_NONLINEAR_ENDPOINT_LACUNARY.md)
across globally smooth 2D-plus-passive-scalar Navier–Stokes
solutions at exactly fixed energy. Its time integral grows
at least like the divergent sum of `1/[j log(j+1)]`.
This closes the **energy-only endpoint negative test** left by
NS-31; it does not close the complete-datum NS-26
compensated-source gate or establish a 3D Clay alternative.

NS-35 strengthens the nonlinear negative test: keep `1/j`
active weights at a small fixed amplitude and add a smooth
orthogonal passive scalar reservoir to fix **any** given
energy. The reservoir's Stokes origin strain is zero; the
NS-34 microscopic error is a small multiple of the packet
signal, so the [actual nonlinear integral](NS35_NONLINEAR_LOG_ENDPOINT_RESERVOIR.md)
grows at least as `c log n`. Each solution remains globally
smooth. This still gives no complete-datum bound or Clay
alternative.

NS-36 computes the [initial gradient cost and weight threshold](NS36_ENDPOINT_PROFILE_COST.md):
for the NS-35 family `||grad f_n||_2` grows like `rho*2^m/m`,
so any universal allowance depending also on this initial
norm needs at least `c log log(1+||grad f_n||_2)` growth
along the family. This is a necessary lower calibration,
not a new profile-dependent upper bound. Heavier power
weights defeat this particular quadratic-tail estimate;
that does not rule out another mechanism.

NS-37 places the active packets wholly above any one fixed
Fourier cut; [read the equal-energy observer pair](NS37_INVISIBLE_ENDPOINT_PAIR.md).
A pure vertical reference flow has the same zero initial
low-mode velocity and exactly the same total energy, while
its middle eigenvalue stays zero everywhere. The active
flow's nonlinear endpoint integral grows as `c log n`.
This is an initial-readout nonclosure result; future low
histories are not matched, and no all-data 3D theorem follows.

NS-38 uses [exact periodic covering covariance](NS38_ALL_TIME_BLIND_SUBLATTICE.md)
to strengthen this observer example: after scaling both
flows into a Fourier sublattice above the fixed cut,
**all** retained velocity histories are identically zero,
not just their initial values. The positive-middle-strain
endpoint integral is invariant under the covering's space-
time scaling; the reference remains zero and the active
family remains logarithmically unbounded. Their complete
high fields differ, and no 3D continuation gate closes.
No finite-valued endpoint bound can depend only on energy,
viscosity, horizon and that one fixed cut's complete zero
velocity/source record.

NS-39 adds a genuinely coupled third-direction Fourier
wave to NS-35 while retaining exact energy;
[read its explicit Leray coefficient and finite-time argument](NS39_RANK_THREE_ENDPOINT_ROBUSTNESS.md).
For each datum a sufficiently small **nonzero** perturbation
keeps the endpoint integral large on the fixed horizon by
smooth solution-map stability. Only that finite horizon is
certified for the 3D perturbations; no global-smoothness
claim or singularity construction is made. The NS-38
covering also preserves this rank-three negative test behind
an all-time zero finite-cut record on the certified horizon.

NS-40 [proves the planar compensated-source allowance](NS40_PLANAR_COMPENSATED_SOURCE.md)
with a pointwise two-dimensional stretching identity and a
cut-uniform time integral bound depending on the full initial
passive-scalar gradient. It holds for arbitrary 2D-plus-passive-scalar
data, including NS-35/38's endpoint counterfamily. The bound cannot
be transferred to general 3D data, where vorticity stretches in the
horizontal equation as well.

NS-41 [upgrades the rank-three family to global smoothness](NS41_GLOBAL_RANK_THREE_HANDOFF.md).
Each mean-zero planar base decays in H1 by NS-40; finite-horizon
continuous dependence carries a sufficiently small **nonzero**
third-direction perturbation until the base enters the classical
small-H1 global regime. For every fixed energy and finite
observer, the resulting genuinely coupled global flows still
have endpoint integrals growing as `c log n`, even though
all retained histories vanish after exact covering. The
perturbation threshold can depend on `n`. After handoff,
all fixed-cut compensated sources are nonpositive; before
handoff smoothness makes their positive integrals finite
uniformly in the cut for each member. This is a known
stability mechanism applied to this family, not an all-data
3D regularity theorem. Prior periodic near-planar stability:
[Zajączkowski–Zadrzyńska](https://arxiv.org/abs/1406.0693).

NS-42 [splits the exact vertical-plane defect](NS42_VERTICAL_PLANE_DEFECT.md):
linear off-plane terms vanish after vertical averaging.
The plane receives a quadratic complementary-pair force,
while mixed enstrophy stretching is bounded by
`(nu/2)*||Delta b||_2²+(C/nu)*||grad a||_2²*||grad b||_2²`;
energy pays the planar coefficient in time. A split
continuation test remains for the forced planar net source
and the pure off-plane cubic source. The full-plane
Reynolds tensor has an energy-paid `L²_t L²` budget;
its divergence loses a derivative. NS-15's smooth
concentration family makes the positive *pure off-plane*
net-source time integral grow as `c ell²-O(ell^(3/2))`
at fixed full energy and each preassigned finite cut,
after the planar/mixed integrals
cost only `O(ell^(3/2))`. A single-datum profile-dependent
bound is still open. The planar projection is forced,
so the NS-40 budget does not transfer to arbitrary 3D
data without these missing bounds.

NS-43 takes the NS-35 packet sequence to an [exact L² limit](NS43_SINGLE_ROUGH_ENDPOINT_TRACE.md).
One finite-energy datum outside H1 gives a planar flow
smooth for every positive time but with an infinite
positive-middle-strain endpoint integral at the rough
initial instant. This does not give a positive-time
singularity from smooth initial data and cannot be used
as a Clay counterexample.

NS-44 turns NS-42's static plane-return derivative-loss witness
into an [actual smooth-time concentration theorem](NS44_DYNAMIC_PLANE_RETURN_DERIVATIVE_LOSS.md).
An explicit compact solenoidal wave supplies a nonzero planar
projected return while a disjoint NS-10 seed retains positive
stretching. NS-15's period-uniform local solution and an exact
test pairing keep the force size at least `c ell²` throughout
a shrinking interval, so its squared `L²_tL²_h` integral
grows like `ell^(3/2)` at fixed energy. NS-42's positive
`L²_tH^-1_h` energy bound survives; no single blowup or
complete-profile estimate is inferred.

NS-45 gives the [paired plane/off-plane exchange ledger](NS45_PLANE_OFFPLANE_EXCHANGE_LEDGER.md).
The whole-plane kinetic exchange has an absolute `L¹_t`
budget `C E^(3/2)/nu` from the NS-42 stress estimate and
energy law. The higher enstrophy transfer enters the planar
and off-plane equations with exactly opposite signs. Finite
positive transfer into the plane controls only its H1
component; its unconditional payment and the off-plane
source remain open. NS-44's large force norm alone does
not imply that the signed enstrophy exchange is large.

NS-46 [tests the positive signed plane transfer dynamically](NS46_DYNAMIC_SIGNED_PLANE_TRANSFER.md).
Two explicit horizontal streamfunctions with disjoint vertical
profiles produce a nonzero cross-profile enstrophy pairing.
The exact vertically integrated equation and NS-15's uniform
H6 local control retain a positive transfer `>=c/ell²`
on expanding tori; exact concentration makes its positive
time integral `>=c ell` at fixed energy on a shrinking
smooth interval. Thus NS-45's conditional plane H1 dock
cannot receive an energy-only positive-transfer allowance.
The kinetic exchange remains energy-paid, and a
complete-profile joint-source law remains open.

NS-47 [pays the plane transfer at finite resolution](NS47_FINITE_PLANE_TRANSFER_RESOLUTION.md).
For any fixed horizontal Fourier cut `K`, NS-42's whole-plane
stress budget and the full energy law give
`int |T_(W,K)|<=C K² E^(3/2)/nu`. Subtracting this from
NS-46's signed short-time transfer shows its positive
unresolved part grows as `c ell-C K² E^(3/2)/nu`.
A cut capturing half the integrated burst must be at
least order `sqrt(ell)` along that family. No single-datum
unbounded resolution or full all-scale bound is inferred.

NS-48 [sharpens the fixed-cut continuation criterion](NS48_ONE_CHANNEL_OFFPLANE_GATE.md).
The planar net source is bounded instantaneously by a
coefficient `C||grad a||²/nu` times full enstrophy;
energy pays that coefficient in time even though the plane
is forced. NS-42 pays the mixed defect the same way.
Consequently only the pure off-plane half-viscosity
compensated source needs a finite positive time integral
at one fixed cut for full H1 continuation. Its energy-only
budget fails across NS-42's short smooth family; its
complete-profile all-data budget remains open.

The new [exact source-algebra checker](check_source_algebra.py)
recomputes the NS-7 pair ledger and mixed term, the NS-8
`M=2,3` return coefficients, and the NS-11 unit-shell
acceleration and matched higher-shell signed pair from the full
Fourier convolution in Python 3.12
standard-library Gaussian rationals. It is a changed-claim
factor/sign audit, not proof of the all-depth or all-data
statements.

**Difficulty equivalence for the remaining gate.** For one smooth
datum and any finite physical interval on which the solution stays
smooth, its complete stretching source has a finite positive
time integral. Conversely, if its maximal smooth time were finite,
the standard `H1` continuation criterion would force unbounded
enstrophy, and the exact identity `W'+nu*V=M` would force the
positive source integral to diverge toward that endpoint.
Thus a universal finite positive time budget for *all* smooth
data is essentially the original global-continuation difficulty;
writing the source as a signed scale moment does not itself
reduce the proof burden. The contribution of this packet is
the exact source organization, attained observer obstructions,
negative controls and a known small-data calibration.

No numerical sample, analogy between an RH zero and a fluid vortex, or finite Galerkin plot substitutes for an all-scale PDE theorem.
