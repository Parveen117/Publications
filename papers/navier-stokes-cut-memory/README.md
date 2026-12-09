# NS-1 — A cut-complete observer for Navier–Stokes

**Status (9 December 2026):** [NS-1](THEOREM.md) through
[NS-48](NS48_ONE_CHANNEL_OFFPLANE_GATE.md) are written
research stages on the periodic three-torus; NS-43 alone
uses an L² initial trace that is smooth only at positive time.
They prove exact cut identities, a distinguishing example, fixed-cut
control and a zero-visible-velocity return. They do not establish
global regularity, an admissible blowup, or a solution of a Clay
alternative. The proposed all-scale bound remains open.

[Read the finite-observer endpoint theorem and proof chain](MAIN_ENDPOINT_THEOREM.md).

[Read the session research ledger](SESSION_PROGRESS_2026-12-09.md)
for grouped results, verification status and the precise
compensated high-pass source gate.

## Why begin here?

The Recognition Kernel programme asks what a cut sees, what it hides, and
which retained information makes an operation lawful. In a fluid, the
unresolved modes can interact with each other and change a visible mode.
The exact observable therefore has two channels: the retained velocity
and its unresolved nonlinear source. The latter is computed from the full
fluid state, not guessed from a finite reading.

The study starts from the **actual three-dimensional incompressible
Navier–Stokes equation** with positive viscosity and zero force on
`T³ = R³/Z³`. The first examples are independent of the third spatial
coordinate; NS-4 adds a three-coordinate-dependent witness with
nonzero dynamic coupling. These audit the observer and the stretching
sign, not a singularity. The physical clock and spatial torus are
explicitly admitted classical PDE coordinates. No identification with a
native thermodynamic TVSP response, physical measurement device, or
derived spacetime is asserted.

## What the written stages establish

1. **Exact source-preserving cut:** for every Fourier cutoff `N`, the
   projected equation includes an explicit source `R_N` made of every
   retained/hidden and hidden/hidden interaction. The retained kinetic
   energy has the signed transfer `Pi_N = <u_N,R_N>`.
2. **An exact distinguishing pair:** two smooth divergence-free data
   have the same entire retained velocity at a selected finite cutoff,
   but different instantaneous retained derivatives. The flux has
   either sign. Thus there is no source-free autonomous finite-cut law
   valid for all smooth data.
3. **A separate continuation gate:** the complete positive part of a
   projected vorticity-source budget, if bounded uniformly across every
   cutoff by a finite function of initial data, viscosity and elapsed
   time, implies continuation. Establishing such a bound is the open
   mathematical task. The condition is a sufficient restatement of the
   missing a priori control, not a proven new regularity theorem.
4. **NS-2:** incompressibility replaces the large input frequency in a
   hidden pair by its small returned frequency. A fixed cut is Lipschitz
   controlled by initial energy, even if high gradients grow. Two high
   modes can produce a nonzero low-mode derivative from zero visible
   velocity and zero instantaneous flux; its low energy grows quadratically.
5. **NS-3:** viscous dissipation bounds the time-integrated return of
   arbitrarily distant hidden pairs to each *fixed* observed mode.
   A scaled smooth family shows why initial energy alone cannot give
   a pointwise source bound uniform over every cut.
6. **NS-4:** the exact vorticity source at a finite cut equals a
   weighted integral of lower-cut kinetic fluxes **minus its boundary
   flux**. The complete signed scale moment equals the full stretching
   source and the classical strain-determinant integral. A
   three-coordinate-dependent smooth family has either sign of
   stretching and a nonzero dynamic third-coordinate coupling.
   The identity does not bound its own positive part.
7. **NS-5:** each noncollinear cubic Fourier triad has its own
   wavevector plane; its integrated stretching contribution needs
   two out-of-plane polarizations and one in-plane polarization.
   Equal-radius normal-polarization pairs cancel exactly in that
   triad's cubic source.
   Different triad planes share modes and couple dynamically, so
   fixed-plane regularity cannot be summed into a 3D theorem.
8. **NS-6:** a whole plane observer has no mixed plane/complement
   source; only two off-plane modes can return to it. An explicit
   smooth 3D datum has zero initial plane source but a nonzero
   source derivative and a quadratic change in the plane reading.
   This witness has an exact global smooth reduction in a *tilted*
   invariant plane; it tests memory, not a rank-three singularity.
9. **NS-7:** a noncoplanar four-wave initial state gives identical
   low velocity and first derivative for two hidden signs, yet
   different second low derivatives and different first derivatives
   of the full signed stretching source. The mixed coefficient is
   isolated from all two-wave contributions by exact Fourier algebra.
10. **NS-8:** for each specified finite `J`, smooth rank-three data
    can have identical low derivatives through `J` and opposite
    first nonzero low derivatives at `J+1`, with the return order
    fixed by a unimodular frequency relation. This is a finite-jet
    nonclosure result, not a uniform all-scale bound.
11. **NS-9:** a frequency covering keeps initial kinetic energy
    exactly fixed while the positive stretching source integrated
    over a short smooth interval grows without bound. An all-data
    positive-source estimate cannot depend only on energy,
    viscosity and the observation horizon; the full-datum
    continuation gate of NS-1 remains open.
12. **NS-10:** a compactly supported positive-strain field can be
    concentrated while keeping its initial energy fixed. Its
    instantaneous stretching grows faster than any fixed multiple
    of enstrophy dissipation. This rules out a stronger energy-only
    pointwise viscous estimate, not a dynamic scale-sensitive one.
13. **NS-11:** a one-radius initial field has zero instantaneous
    full stretching source, while its first source derivative is
    exactly the squared-frequency displacement of the generated
    nonlinear modes. The unit Fourier shell has a positive
    initial source acceleration whenever its nonlinearity is nonzero;
    a matched higher-shell two-wave pair has opposite source
    derivatives after Leray selects different output radii, despite
    identical initial scalar budgets and Fourier support.
14. **NS-12:** the full source obeys a critical `Hdot^(1/2)`
    absorption bound; sufficiently small smooth critical data
    remain globally smooth. This is an established small-data
    theorem derived here as a calibration, not an all-data result.
15. **NS-13:** a source-marked frequency distance bounds the first
    derivative order at which a sign-flipped hidden input can be
    observed. NS-1, NS-7 and NS-8 attain the bound in distinct
    finite-cut examples; the distance says nothing about signal size.
16. **NS-14:** the admitted physical-time low-jet module has a
    valid degree-zero reading, but any finite visible jet plus
    initial energy and viscosity fails to predict its next layer
    for all smooth data. This is a typed use of the programme's
    cut-record factorization test; the native TVSP lift stays open.
17. **NS-15:** a common smooth interval for concentrated positive-source
    data makes integrated positive stretching exceed any fixed
    multiple of viscous enstrophy dissipation by an unbounded amount
    at fixed energy. The interval shrinks with concentration, and
    the initial scale profile changes; no singularity follows.
18. **NS-16:** the complete nonlinear source yields a fixed-cut
    continuation criterion when its unresolved critical-size tail
    stays small relative to viscosity. Low modes may be large;
    certifying the tail condition for all data remains open.
19. **NS-17:** the concentration family has initial critical size
    proportional to the square root of its concentration scale;
    any pointwise or uniform-horizon compensated allowance expressed
    through that norm needs at least ninth or fourth-power growth,
    respectively, along this family.
20. **NS-18:** two globally smooth shear-based flows match initial
    energy, enstrophy, viscous loss, helicity and zero stretching,
    yet one has an active nonlinear source and a strictly positive
    first stretching derivative. The scalar zero reading does not
    specify the next source response.
21. **NS-19:** the energy law bounds the time spent above a fixed
    high-tail critical threshold by a constant proportional to
    `1/N`. A hypothetical finite breakdown would still require
    threshold crossings arbitrarily close to its endpoint beyond
    every finite cut; brief bursts are the missing gate.
22. **NS-20:** the complete projected Lamb driver identifies the
    active part behind a zero scalar source. Its finite time-
    integrated square, or a critical vorticity-misalignment
    condition, suffices for continuation. NS-15 shows that energy
    alone cannot bound the driver integral across all data.
23. **NS-21:** a two-wave equal-shell formula selects positive or
    negative initial source acceleration by wavevector angle and
    normal polarization. Opposite signs can have identical initial
    energy, enstrophy, helicity, source and frequency support;
    the whole family evolves globally smoothly.
24. **NS-22:** adding a small third-direction wave preserves the
    opposite source derivatives and matched initial scalar budgets.
    An explicit nonzero cross-direction nonlinear coefficient
    confirms genuine rank-three coupling; the new solutions have
    only local smoothness established here.
25. **NS-23:** the low-output hidden/hidden enstrophy source has
    a finite energy-paid time budget at each fixed cut. Any finite
    smooth breakdown would require divergent positive high/high-
    to-high source at every fixed cut. The NS-15 fixed-energy family
    makes that high-output budget unbounded across data.
26. **NS-24:** the smallest cut with a viscosity-absorbable
    critical tail may move in time. A finite `5/2`-power time
    moment of that cut suffices for continuation, whereas energy
    provides only a weak-`L1` occupation law. This is the current
    quantitative gap in the moving-observer route.
27. **NS-25:** an explicit fully three-dimensional Beltrami field
    has zero projected nonlinear driver and an arbitrary-amplitude
    global heat evolution. A quantified small H1 perturbation
    neighborhood around each large base is also globally smooth
    by a standard enstrophy bootstrap.
28. **NS-26:** after paying the fixed-cut low return and mixed
    transport, the remaining gate is the positive time integral
    of high-pass self-stretching **minus its own viscous loss**.
    Finite net excess at one fixed cut implies continuation;
    NS-15 rules out an energy-only universal allowance for it.
29. **NS-27:** the universal instantaneous bound
    `|M|<=C*E^(3/8)*V^(9/8)` has a scaling-sharp dissipation
    exponent in the energy-only power-law class: NS-10's
    fixed-energy concentration attains that exponent.
30. **NS-28:** the positive middle eigenvalue of high-pass strain
    gives a sign-sensitive, scale-critical sufficient condition
    for the net source to be viscously absorbed. Fixed energy
    does not certify that condition on NS-10's concentration.
31. **NS-29:** at one fixed cut, a finite time integral of the
    positive middle-strain `L^q` norm to power `p`, with
    `2/p+3/q=2` and `q>3/2`, suffices for continuation.
    Fixed-energy concentration rules out a universal allowance
    for each finite `q`, while the `q=infinity` test remains neutral.
    At `q=2`, energy pays the second time power but the criterion
    asks for the fourth, exposing the short-burst gap.
32. **NS-30:** a zero unresolved field, zero projected driver,
    zero scalar source, and zero viscosity-compensated net
    source are distinct readings. An exact amplitude choice
    gives a nonzero high-pass state with zero net balance and
    an active driver. The source is a relative weighted
    shell transfer: one occupied Laplacian shell cannot
    support this active net zero. Only a time-history
    inequality closes continuation.
33. **NS-31:** positive middle strain from nested heat-kernel
    packets accumulates an unbounded endpoint time integral at
    fixed energy for **linear Stokes** flow. The associated
    2D-plus-passive-scalar Navier–Stokes data are globally
    smooth, but transferring the lower bound through nonlinear
    transport remains an open gate.
34. **NS-32:** a modified heat packet has quadrant-positive
    horizontal vorticity and a signed vertical scalar. Both signs
    persist under its actual globally smooth planar Navier–Stokes
    evolution, giving strictly positive middle strain at the
    origin for every finite time. Its nonlinear logarithmic
    endpoint lower bound remains open.
35. **NS-33:** the horizontal corner strain is an exact
    positive Dirichlet-heat-kernel weighted vorticity integral.
    Its nonlinear transport memory has no unconditional sign;
    a paired scalar-gradient and strain magnitude estimate on
    viscous windows is the explicit gate for the original
    `1/j` packet-only family.
36. **NS-34:** slower divergent weights `1/[j log(j+1)]` make
    the finer-scale squared energy tail `o(a_j)`. A uniform
    positive-time small-data perturbation lemma on enlarged
    tori transfers each heat packet's strain lower bound to
    the **actual nonlinear** planar Navier–Stokes flow.
    Its fixed-energy endpoint time integral diverges although
    every member is globally smooth. This rules out only an
    energy-only endpoint allowance, not the 3D all-data gate.
37. **NS-35:** add an orthogonal smooth vertical passive
    reservoir to hold any specified energy while keeping the
    `1/j` active packets at a fixed small amplitude. The
    reservoir has zero Stokes strain at the origin; the NS-34
    microscopic remainder is a small multiple of each packet's
    signal. The **actual nonlinear** endpoint integral grows
    at least as `c log n` across globally smooth data.
    No individual blowup or 3D all-data theorem follows.
38. **NS-36:** the NS-35 family's initial gradient norm grows
    as `rho*2^m/m`, with `m` its last scale index. Any proposed
    profile-dependent endpoint allowance must grow at least
    `c log log K` along this family when `K=1+||grad u_0||_2`.
    The `1/j` weights are the divergent threshold within this
    quadratic-tail perturbation method, not a universal limit.
39. **NS-37:** for any one finite Fourier observer, remove
    its modes from the active packets and use two orthogonal
    vertical spectators. The pair matches exact initial energy
    and has zero visible initial velocity. One globally smooth
    flow has identically zero middle strain; the other has an
    endpoint integral at least `c log n`. Their future low
    histories and complete initial data differ.
40. **NS-38:** periodic covering covariance upgrades the
    equal-energy zero-visible pair to identical **entire**
    low-mode time histories. Choose the covering frequency
    above the finite cut. The reference's middle strain
    stays zero; the active globally smooth family's endpoint
    integral grows as `c log n`. The unresolved high fields
    and complete initial data remain distinct. Even the full
    low velocity/source time record cannot bound this endpoint
    cost from energy alone.
41. **NS-39:** add a nonzero third-direction wave to each
    NS-35 datum and adjust the passive reservoir to preserve
    exact energy. An isolated projected Fourier coefficient
    proves cross-plane coupling. Finite-horizon smooth
    stability preserves the divergent endpoint lower bound;
    global smoothness of the perturbed 3D flows is not proved.
    Covering also keeps this rank-three variant invisible
    to a fixed low observer throughout its certified horizon.

42. **NS-40:** the planar vorticity balance pays the positive complete
    high-pass net source at every cut from the initial scalar gradient.
43. **NS-41:** a late-time small-data handoff makes every member of the
    genuinely coupled rank-three endpoint counterfamily globally smooth.
44. **NS-42:** vertical averaging pays the mixed off-plane defect as a
    Gronwall coefficient; the pure off-plane compensated source remains
    unbounded at fixed energy across short smooth solution families.
45. **NS-43:** one rough finite-energy initial trace has an infinite
    initial-layer endpoint integral while smoothing for positive time.
46. **NS-44:** a compact fixed-energy 3D family makes the projected
    planar return force unbounded in `L²_tL²_h` across shrinking
    smooth intervals, though energy controls it in `L²_tH^-1_h`.

47. **NS-45:** whole-plane kinetic-energy exchange has an
    absolute time budget `C E^(3/2)/nu`; the signed plane
    enstrophy exchange cancels against its off-plane counterpart.
    Finite positive plane transfer controls planar H1, leaving
    the all-data off-plane channel open.

48. **NS-46:** an explicit compact two-profile 3D datum has
    positive plane enstrophy transfer. A period-uniform smooth
    interval carries its sign, and exact concentration makes
    its positive integral grow as `c ell` at fixed energy.
    A single-datum cascade remains unproved.

49. **NS-47:** each fixed horizontal cut pays its absolute
    plane enstrophy transfer by `C K² E^(3/2)/nu`.
    NS-46's positive burst escapes every such fixed cut;
    capturing half requires `K>=c sqrt(ell)` along the family.

50. **NS-48:** NS-40's instantaneous planar source inequality
    and NS-42's mixed estimate make their coefficients
    energy-integrable in Gronwall. One fixed-cut *pure
    off-plane* half-viscosity compensated integral suffices
    for full H1 continuation; its all-data finiteness
    remains unproved.

This is a **resolution-operator scaffold**: all cut levels, source
channels and ordered evolution histories are retained before any
single-level readout. The cut depth `N` is neither elapsed time nor the
thermodynamic `lambda` in the existing TVSP tower. A faithful lift into
that full native operator/compass carrier, with typed specialization and
calibration, is an explicit future obligation.

## Reading order

- [SESSION_PROGRESS_2026-12-09.md](SESSION_PROGRESS_2026-12-09.md):
  concise result table, remaining net-source gate and next proof tests.
- [THEOREM.md](THEOREM.md): definitions, derivations, exact negative
  controls and conditional continuation statement.
- [NS2_RETURN_AND_ZERO_READING.md](NS2_RETURN_AND_ZERO_READING.md):
  return-frequency cancellation, complete source bounds, bounded fixed
  observers, active zero reading and exact composition between cuts.
- [NS3_DISSIPATIVE_RETURN_GATE.md](NS3_DISSIPATIVE_RETURN_GATE.md):
  time-integrated fixed-mode return, a scaled negative control and
  the remaining collective all-scale source question.
- [NS4_SCALE_MOMENT_AND_STRAIN.md](NS4_SCALE_MOMENT_AND_STRAIN.md):
  finite-cut boundary correction, all-scale flux/strain identity,
  planar audit and signed 3D-dependent initial witness.
- [NS5_TRIAD_PLANES_AND_COUPLING.md](NS5_TRIAD_PLANES_AND_COUPLING.md):
  fixed-plane equations, triad-polarization and radius selection, and
  the dynamic cross-plane coupling gate.
- [NS6_PLANE_RETURN_MEMORY.md](NS6_PLANE_RETURN_MEMORY.md):
  exact plane/complement source, no mixed return and a calculated
  second-order memory witness, with its global special-family solution.
- [NS7_RANK_THREE_QUARTET.md](NS7_RANK_THREE_QUARTET.md):
  a rank-three four-wave relation, exact mixed stretching response,
  and the next visible derivative after an identical first jet.
- [NS8_ARBITRARY_FINITE_JET_DELAY.md](NS8_ARBITRARY_FINITE_JET_DELAY.md):
  a frequency-leaf theorem and an arbitrarily delayed low reading
  from a separate smooth rank-three pair at each finite depth.
- [NS9_ENERGY_ONLY_TIME_BUDGET_OBSTRUCTION.md](NS9_ENERGY_ONLY_TIME_BUDGET_OBSTRUCTION.md):
  an exact fixed-energy scaling family that defeats an energy-only
  time-integrated positive stretching bound.
- [NS10_CONCENTRATION_VISCOSITY_CONTROL.md](NS10_CONCENTRATION_VISCOSITY_CONTROL.md):
  divergence-free localization and a fixed-energy concentration
  family that defeats energy-only pointwise viscous domination.
- [NS11_SINGLE_SHELL_SOURCE_ACCELERATION.md](NS11_SINGLE_SHELL_SOURCE_ACCELERATION.md):
  exact source acceleration from one Fourier shell, a unit-shell
  positive-sign control and a matched opposite-sign higher-shell pair.
- [NS12_CRITICAL_SMALL_DATA_DOCK.md](NS12_CRITICAL_SMALL_DATA_DOCK.md):
  a self-contained periodic proof of the known small-critical-data
  absorption estimate for the complete source.
- [NS13_MARKED_RECOGNITION_DEPTH.md](NS13_MARKED_RECOGNITION_DEPTH.md):
  a tagged Fourier-tree lower bound for finite observer delay,
  attained by the previous distinguishing examples.
- [NS14_TYPED_JET_FACTORIZATION_GATE.md](NS14_TYPED_JET_FACTORIZATION_GATE.md):
  a typed classical time-jet adapter, its finite-record
  factorization obstruction and the missing native bridge.
- [NS15_SHORT_TIME_COMPENSATED_BUDGET_OBSTRUCTION.md](NS15_SHORT_TIME_COMPENSATED_BUDGET_OBSTRUCTION.md):
  a uniform rescaled smooth interval and a fixed-energy obstruction
  to any energy-only viscously compensated positive-source budget.
- [NS16_CRITICAL_TAIL_CONTINUATION.md](NS16_CRITICAL_TAIL_CONTINUATION.md):
  complete-source high/high absorption, low-mode cost, and a
  conditional fixed-cut continuation criterion.
- [NS17_CRITICAL_SIZE_COST.md](NS17_CRITICAL_SIZE_COST.md):
  a critical-norm audit of the concentration family and lower-growth
  calibration for candidate source allowances.
- [NS18_ACTIVE_ZERO_FULL_SOURCE.md](NS18_ACTIVE_ZERO_FULL_SOURCE.md):
  a matched-scalar inactive/active zero pair, distinct source
  derivative and two exact globally smooth reductions.
- [NS19_SPARSE_TAIL_ACTIVATION.md](NS19_SPARSE_TAIL_ACTIVATION.md):
  exact energy-time occupation bound for high critical tails and
  the unresolved intermittent-burst gate.
- [NS20_PROJECTED_LAMB_BALANCE.md](NS20_PROJECTED_LAMB_BALANCE.md):
  the complete projected nonlinear driver, geometric defect
  continuation and a fixed-energy driver-integral obstruction.
- [NS21_EQUAL_SHELL_SIGN_SELECTOR.md](NS21_EQUAL_SHELL_SIGN_SELECTOR.md):
  an exact angle/polarization sign law for the complete two-wave
  projected source and its globally smooth family.
- [NS22_RANK_THREE_SIGN_ROBUSTNESS.md](NS22_RANK_THREE_SIGN_ROBUSTNESS.md):
  matched opposite source derivatives under an explicitly coupled
  third-direction perturbation.
- [NS23_UNRESOLVED_SELF_SOURCE_GATE.md](NS23_UNRESOLVED_SELF_SOURCE_GATE.md):
  an exact low-return/high-output enstrophy-source split,
  a fixed-cut paid return bound, and the remaining high-output gate.
- [NS24_MOVING_OBSERVER_FRONTIER.md](NS24_MOVING_OBSERVER_FRONTIER.md):
  a measurable minimal critical-tail cut, its conditional
  continuation moment and the energy-paid weak-time law.
- [NS25_LARGE_BELTRAMI_BALANCE.md](NS25_LARGE_BELTRAMI_BALANCE.md):
  a large three-dimensional zero-driver base and a written
  perturbative global-smoothness neighborhood.
- [NS26_COMPENSATED_HIGH_PASS_GATE.md](NS26_COMPENSATED_HIGH_PASS_GATE.md):
  the exact compensated high-pass enstrophy ledger, its
  continuation criterion and fixed-energy stress test.
- [NS27_SHARP_ENERGY_DISSIPATION_EXPONENT.md](NS27_SHARP_ENERGY_DISSIPATION_EXPONENT.md):
  a full-source Sobolev upper bound and an exact concentration
  lower test for its energy-only dissipation exponent.
- [NS28_MIDDLE_STRAIN_HIGH_PASS_GATE.md](NS28_MIDDLE_STRAIN_HIGH_PASS_GATE.md):
  the positive middle-strain geometry of the high-pass net
  source and a fixed-energy concentration check.
- [NS29_MIDDLE_STRAIN_TIME_BUDGET.md](NS29_MIDDLE_STRAIN_TIME_BUDGET.md):
  a time-integrated scale-critical strain gate and finite-`q`
  concentration stress test, with its endpoint boundary.
- [NS30_TYPED_ZERO_BALANCE.md](NS30_TYPED_ZERO_BALANCE.md):
  exact operator typing of four zero readings and an active
  nonzero field whose net high-pass source is zero, with
  its necessary multishell transfer relation.
- [NS31_STOKES_ENDPOINT_MULTISCALE_CONTROL.md](NS31_STOKES_ENDPOINT_MULTISCALE_CONTROL.md):
  exact fixed-energy multiscale Stokes endpoint obstruction
  and the separately stated nonlinear transfer obligation.
- [NS32_NONLINEAR_QUADRANT_SIGN.md](NS32_NONLINEAR_QUADRANT_SIGN.md):
  positive quadrant vorticity, exact Stokes accumulation and
  qualitative nonlinear middle-strain sign; quantitative
  scale persistence remains open.
- [NS33_CORNER_KERNEL_AND_TRANSPORT.md](NS33_CORNER_KERNEL_AND_TRANSPORT.md):
  positive corner Green kernel, exact advective memory and
  a conditional two-channel scale-persistence target.
- [NS34_NONLINEAR_ENDPOINT_LACUNARY.md](NS34_NONLINEAR_ENDPOINT_LACUNARY.md):
  period-uniform quadratic perturbation estimate and actual
  nonlinear fixed-energy endpoint obstruction in a planar class.
- [NS35_NONLINEAR_LOG_ENDPOINT_RESERVOIR.md](NS35_NONLINEAR_LOG_ENDPOINT_RESERVOIR.md):
  exact passive-energy bookkeeping and logarithmic nonlinear
  endpoint growth at any prescribed fixed energy.
- [NS36_ENDPOINT_PROFILE_COST.md](NS36_ENDPOINT_PROFILE_COST.md):
  explicit initial gradient cost, necessary profile growth and
  the weight threshold of this perturbation estimate.
- [NS37_INVISIBLE_ENDPOINT_PAIR.md](NS37_INVISIBLE_ENDPOINT_PAIR.md):
  equal-energy, zero-initial-cut smooth pair with zero versus
  logarithmically accumulating endpoint strain.
- [NS38_ALL_TIME_BLIND_SUBLATTICE.md](NS38_ALL_TIME_BLIND_SUBLATTICE.md):
  exact covering covariance and full-time identical zero
  low histories with zero versus logarithmic endpoint cost;
  the fixed-high-pass `q=infinity, p=1` energy-only test fails.
- [NS39_RANK_THREE_ENDPOINT_ROBUSTNESS.md](NS39_RANK_THREE_ENDPOINT_ROBUSTNESS.md):
  exact cross-plane Fourier coefficient and fixed-horizon
  stability of the energy-only endpoint negative test.
- [NS40_PLANAR_COMPENSATED_SOURCE.md](NS40_PLANAR_COMPENSATED_SOURCE.md):
  pointwise planar stretching identity and a complete-datum,
  cut-uniform time budget for the viscously compensated source.
- [NS41_GLOBAL_RANK_THREE_HANDOFF.md](NS41_GLOBAL_RANK_THREE_HANDOFF.md):
  late-time small-data handoff upgrades the coupled rank-three
  endpoint family to global smoothness and all-time observer blindness;
  each member has a finite all-cut compensated-source budget.
- [NS42_VERTICAL_PLANE_DEFECT.md](NS42_VERTICAL_PLANE_DEFECT.md):
  exact vertical-average return, an energy-paid quadratic
  mixed-source coefficient, L²_t L² plane stress, and a
  split conditional 3D continuation gate; NS-15 concentration
  makes its pure off-plane positive net source grow as `c ell²`
  across fixed-energy smooth data on shrinking intervals,
  even after any preassigned finite Fourier cut. Exact
  covering also hides this short source burst from the
  complete low observer history on its smooth interval.
- [NS43_SINGLE_ROUGH_ENDPOINT_TRACE.md](NS43_SINGLE_ROUGH_ENDPOINT_TRACE.md):
  one nonsmooth L² initial trace produces a positive-time
  smooth planar flow with an infinite *initial-layer*
  endpoint integral; smooth initial Clay data are not asserted.
- [NS44_DYNAMIC_PLANE_RETURN_DERIVATIVE_LOSS.md](NS44_DYNAMIC_PLANE_RETURN_DERIVATIVE_LOSS.md):
  a dynamic fixed-energy witness for the one-derivative loss in
  the off-plane-to-plane force; its authentic smooth-time
  `L²_tL²_h` return has no energy-only allowance.
- [NS45_PLANE_OFFPLANE_EXCHANGE_LEDGER.md](NS45_PLANE_OFFPLANE_EXCHANGE_LEDGER.md):
  exact opposed kinetic/enstrophy transfers, an energy-paid
  absolute kinetic budget and a signed conditional plane H1 dock.
- [NS46_DYNAMIC_SIGNED_PLANE_TRANSFER.md](NS46_DYNAMIC_SIGNED_PLANE_TRANSFER.md):
  a two-profile compact seed, uniform nonlinear sign
  persistence and fixed-energy short-time positive
  plane-transfer growth across smooth data.
- [NS47_FINITE_PLANE_TRANSFER_RESOLUTION.md](NS47_FINITE_PLANE_TRANSFER_RESOLUTION.md):
  an energy-paid finite-plane transfer budget and a
  quantitative lower resolution for the NS-46 burst.
- [NS48_ONE_CHANNEL_OFFPLANE_GATE.md](NS48_ONE_CHANNEL_OFFPLANE_GATE.md):
  a sharpened one-channel conditional continuation proof
  and the exact remaining pure off-plane source.
- [SOURCES_AND_GATES.md](SOURCES_AND_GATES.md): the MP/RH/YM lessons,
  current 2026 Navier–Stokes claims, provenance and next proof gates.
- [check_triad.py](check_triad.py): an independent numerical quadrature
  sanity check for the displayed triad; its result is **not** a proof.
- [check_source_algebra.py](check_source_algebra.py): dependency-free
  Gaussian-rational Fourier enumeration of the NS-7 quartet
  coefficients and second low jet, NS-8 delay at `M=2,3`, and
  NS-11 unit-shell acceleration and matched NS-11/21 signed pair;
  the written proofs carry the unrestricted quantifiers.

Run the single changed-claim check with `python3.12 check_triad.py`.
For the NS-7/8/11 algebra use `python3.12 check_source_algebra.py`.
No predecessor certificate or CI suite is modified. The
preexisting NS-4 display has one TeX spacing correction.
