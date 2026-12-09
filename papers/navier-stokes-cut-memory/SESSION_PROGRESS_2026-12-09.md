# Navier–Stokes research ledger — 9 December 2026

**Scope.** Smooth, mean-zero, unforced three-dimensional
incompressible Navier–Stokes on the unit periodic torus, with
fixed viscosity nu>0. The spatial Fourier cut and physical
clock are admitted classical coordinates. This packet
does not construct a native TVSP constitutive map.

## What the present packet actually establishes

| Thread | Exact result | Boundary |
| --- | --- | --- |
| Source-preserving observation, NS-1–8 and NS-13–14 | Every finite cut has a complete retained/hidden source. Smooth rank-three pairs can share any prescribed finite low time jet and energy yet differ at the next jet. | Finite-readout nonclosure gives no all-scale PDE bound. |
| Signed balance, NS-11, NS-18, NS-21–22 | Matched initial scalar records can have a zero source followed by positive or negative source derivatives. The equal-shell two-wave angle/polarization formula is exact; the signs persist with a small dynamically coupled third-direction wave. | The planar pair is globally smooth; the rank-three perturbation has only local smoothness established. Source sign alone is no singularity test. |
| Energy-only negative controls, NS-9–10, NS-15, NS-17, NS-20, NS-23, NS-26–27, NS-29 | Fixed-energy concentrated data make positive stretching, its viscously compensated short-time excess, the complete projected-driver integral, and each finite-q critical middle-strain time norm arbitrarily large across a smooth family. The universal instantaneous energy/dissipation upper bound has the concentration-sharp V^(9/8) exponent. | These are different smooth data and shrinking local intervals, not a blowup trajectory. The q=infinity time-norm test is neutral. A bound depending on full initial scale data remains possible. |
| Positive docks, NS-12, NS-16, NS-19, NS-24–25, NS-28–29 | Known small critical data are globally smooth. A fixed small high critical tail, uniformly small endpoint middle strain, or integrable critical middle-strain time norm implies continuation even with large low modes. Energy gives a weak-L1 time occupation law for the smallest absorbable cut; its 5/2-power time moment would suffice. An arbitrarily large fully 3D Beltrami base and a quantified small perturbation neighborhood are globally smooth. | The high-tail/geometry/frontier conditions are not certified for every large datum. Beltrami stability and middle-strain estimates are prior-theory mechanisms. |
| Typed zero balance, NS-18, NS-21, NS-25, NS-30 | Four zero readings are inequivalent. An exact nonzero high-pass state has zero net production-minus-viscosity, stationary initial enstrophy, decaying kinetic energy, and an active nonlinear driver. Its source is a relative weighted transfer across distinct Laplacian shells. A planar-wavevector variant is globally smooth. | The rank-three example has only local smoothness asserted; a one-shell field cannot have this active net zero, and persistence and all-data continuation do not follow. |
| Linear endpoint stress test, NS-31 | A fixed-energy globally smooth Stokes family accumulates an unbounded positive-middle-strain `L^1_tL^infinity_x` reading across nested heat scales. | This is not a nonlinear Navier–Stokes estimate; the nonlinear transport error remains open even though the associated 2D-plus-passive-scalar flows are globally smooth. |
| Qualitative nonlinear geometry, NS-32 | A new quadrant-positive vorticity and signed scalar heat packet keeps its signs under the actual globally smooth planar Navier–Stokes evolution; the middle strain at the origin remains strictly positive for every finite time. | The Stokes family has a logarithmic time integral at fixed energy, but no uniform nonlinear lower bound on the size or ratio of the corner derivatives has been proved. |
| Positive corner observable, NS-33 | The origin's horizontal hyperbolic coefficient is a positive Green-kernel vorticity moment; exact Duhamel formulas keep the advective memory and the scalar boundary derivative. | Local transport of the positive moment has either sign; uniform magnitude at each scale and a scalar-to-strain ratio remain unproved for the original packet-only `1/j` normalization. |
| Nonlinear endpoint negative control, NS-34 | Slower divergent packet weights make the microscopic nonlinear error smaller than each Stokes scale signal. The actual globally smooth planar Navier–Stokes family has exactly fixed initial energy and an unbounded positive-middle-strain `L^1_tL^infinity_x` integral. | This refutes an energy-only endpoint allowance across data; no individual blowup or complete-datum 3D net-source budget follows. |
| Logarithmic nonlinear refinement, NS-35 | An orthogonal smooth passive scalar holds any prescribed energy while small `1/j` packets contribute `c log n` to the actual positive-middle-strain endpoint integral. | The reservoir does not affect horizontal dynamics, but the full initial profile varies with `n`; every individual flow is globally smooth. |
| Initial profile calibration, NS-36 | Along NS-35, `||grad u_0||_2` grows like `rho*2^m/m`; any allowance depending on this norm must permit `c log log K` growth along the family. | Necessary lower growth only; no profile-dependent upper bound or all-data estimate. |
| Zero-visible-cut pair, NS-37 | At any fixed Fourier cut, two globally smooth flows share exactly fixed initial energy and zero low-mode initial data. One has zero middle strain everywhere; the other's endpoint integral grows as `c log n`. | Their complete initial profiles and future low-mode histories differ; no 3D blowup or all-data source bound follows. |
| All-time blind observer, NS-38 | Exact periodic covering puts both globally smooth equal-energy flows entirely above a fixed observer cut for every time. Their retained velocity and projected-source histories are identically zero, while their endpoint costs are zero versus `c log n`; `Q_Nu=u` also refutes an energy-only fixed-high-pass endpoint allowance. | Full high-pass fields and complete initial data differ. This is no universal 3D continuation theorem. |
| Rank-three robustness, NS-39 | A nonzero third-direction wave has an isolated projected cross-plane coefficient; finite-horizon smooth stability preserves the fixed-energy endpoint lower bound for actual 3D-dependent flows. | The perturbation may shrink with family index; only smoothness through the chosen finite horizon is established. |
| Planar compensated source, NS-40 | Pointwise planar stretching identity and a complete initial-profile bound on the positive net high-pass source, uniform in the cut and time horizon. | The bound uses the initial scalar gradient and the closed 2D vorticity balance; it does not cover general 3D data. |
| Global rank-three handoff, NS-41 | Every member of a genuinely coupled 3D fixed-energy endpoint counterfamily is globally smooth; late planar H1 decay and finite-interval stability enter the small-data regime. Exact covering hides the family above every prescribed finite cut for all times, and each member's compensated-source time integral is finite uniformly over cuts. | Perturbations depend on the member; the bound is not uniform over data or an all-data 3D proof. |
| Quadratic off-plane defect, NS-42 | Vertical averaging removes linear off-plane terms; 2D interpolation absorbs half the off-plane viscosity and leaves an energy-paid planar coefficient. The Reynolds tensor is energy-paid in `L²_t L²`; an initial split criterion isolates forced planar and pure off-plane net sources; NS-48 later absorbs the planar part into an energy-paid coefficient. NS-15 concentration gives `c ell²-O(ell^(3/2))` positive pure off-plane net-source integral at fixed full energy for every preassigned finite cut. | The forcing loses one derivative; no profile-dependent universal bound or single singular trajectory is proved. |
| Single rough endpoint trace, NS-43 | The `1/j` packets converge in L² to one non-H¹ datum. Its actual 2D-plus-scalar flow is smooth for `t>0` and has infinite endpoint integral on every `(0,T)`. | Divergence occurs at the nonsmooth initial trace, not at positive time from Clay smooth data. |
| Dynamic plane-return derivative loss, NS-44 | A fixed-energy genuine smooth 3D concentration family has projected off-plane-to-plane force with squared `L²_tL²_h` budget at least `c ell^(3/2)` on a shrinking interval. The full Reynolds stress is energy-controlled in `L²_tL²_h`, its divergence in `L²_tH^-1_h`. | The same family carries pure off-plane positive net-source excess at least `c ell²-O_N(ell^(3/2))` after every fixed cut. This rules out energy-only allowances for both residual diagnostics across data; a full-profile time-history estimate and all-data continuation remain open. |

| Whole-plane exchange, NS-45 | Exact kinetic and enstrophy transfer pairs cancel between plane and off-plane components. The full-plane kinetic exchange has absolute time integral `<=C E^(3/2)/nu`; integrable positive enstrophy transfer into the plane gives a planar H1 bound. | The enstrophy transfer is not energy-paid by this argument; the remaining off-plane source and complete 3D continuation are open. |

| Dynamic signed transfer, NS-46 | Two disjoint vertical profiles and explicit planar streamfunctions give a positive enstrophy-transfer pairing. Uniform local H6 control preserves its sign; after exact fixed-energy concentration its positive time integral is at least `c ell` on shrinking smooth intervals. | No energy-only bound for this separate signed plane-transfer integral across data; the full joint source may cancel, and no single-datum blowup follows. |

| Finite plane-transfer resolution, NS-47 | Every fixed horizontal cut has absolute signed enstrophy-transfer time budget `C K² E^(3/2)/nu`. NS-46's positive burst leaves at least `c ell-C K² E^(3/2)/nu` above that cut; capturing half needs `K>=c sqrt(ell)`. | This is across changing smooth data and shrinking intervals. The complete all-scale one-datum gate is open. |

| One-channel off-plane gate, NS-48 | At one fixed Fourier cut the planar self-source and mixed defect are each bounded by full enstrophy times an energy-integrable planar coefficient. Finite positive time integral of only the pure off-plane source minus half its viscous loss suffices for full H1 continuation at one fixed radial cut or directly for the whole vertical-plane complement. | NS-42's smooth concentrated family defeats an energy-only budget across data; all-data profile-dependent finiteness and single-datum blowup remain open. |

[Consolidated theorem and proof chain](MAIN_ENDPOINT_THEOREM.md)
states the fixed-energy global rank-three observer pair
and its exact limits in one place.

## The exact remaining net-source gate

Fix one finite cut N and write v=P_Nu, w=Q_Nu.
The high/high return to low modes has a finite **absolute**
time integral from the energy law (NS-23). Mixed and low
transport contributes at most
C(1+N)^(5/2)*sqrt(E)*W to the full enstrophy growth,
where W=||grad u||_2²/2. The unresolved part is

\[
 \Gamma_N(t)
 =\underbrace{\int_{\mathbb T^3}
       (\nabla\times w)^T S(w)(\nabla\times w)\,dx}
       _{\mathcal M(w)=-4\int\det S(w)}
   -\nu\|\Delta w\|_2^2.                       \tag{1}
\]

If the positive time integral of Gamma_N is finite up
to a proposed finite maximal time for **one fixed N**,
Gronwall and H1 continuation exclude that breakdown.
Conversely, a hypothetical finite breakdown requires
that integral to diverge for **every fixed N** (NS-26).
At a smooth time the same balance has an exact dyadic
signed-rung expansion with a top-cut boundary; no rung
has a universal sign.
NS-29 makes one necessary geometric exposure explicit:
at every fixed cut, a hypothetical finite breakdown would
require infinite time integral of the high-pass viscous
quantity `V_w` weighted by the positive excess of the
middle-strain `L^(3/2)` norm above its viscosity threshold.
This follows from an upper bound on the signed net source;
such exposure has not been constructed.
At spatial exponent `q=2`, energy pays the second time
power of the positive middle-strain norm, whereas the
continuation criterion asks for its fourth. The NS-15
concentrated family realizes a short, large burst despite
its small contribution to the energy-paid integral.

The NS-15 concentration family disproves an allowance
for this net integral depending only on initial energy,
viscosity and horizon. It does **not** disprove a
scale-sensitive or source-specific dynamic estimate.
Proving such a complete-data estimate for every smooth
datum is essentially the original global-continuation
difficulty. The alternative is a rigorously admissible
singular solution with all problem hypotheses verified.

## Most useful next proof attempt

1. Work with the exact compensated high-pass source (1), not
   a finite-cut proxy or an unsigned positive-flux assumption.
2. Derive a time-history cancellation or coherent geometric
   defect bound for the complete dyadic signed sum of NS-26.
   State the initial norm/profile dependence and the cut
   boundary explicitly.
   NS-29's critical middle-strain line identifies two sharp
   stress tests: finite-`q` energy-only allowances fail under
   concentration, while the `q=infinity` integral remains
   order one on that particular short-time family. NS-31
   shows an accumulating multiscale obstruction for the
   **linear Stokes** endpoint. NS-32 preserves its sign geometry
   through actual nonlinear planar transport, but quantitative
   scale persistence for those original weights remains
   open. NS-33 identifies a positive corner kernel and signed
   transport and passive-scalar memories. NS-34 resolves the
   energy-only endpoint negative test for a slower divergent
   weight sequence by bounding microscopic nonlinear error;
   NS-35 strengthens it to logarithmic growth at any fixed
   energy using an orthogonal passive reservoir. Neither
   result bounds the complete high-pass net source. NS-36
   records the initial-gradient cost of the family and the
   `1/j` threshold of this quadratic-tail proof. NS-37
   also makes the endpoint negative result invisible to
   any one fixed initial Fourier observer, while retaining
   full source and distinct later histories. NS-38
   strengthens this to matching **entire** zero low-mode
   histories via exact periodic covering, while the hidden
   endpoint costs remain different. NS-39 certifies that
   a small genuinely coupled 3D perturbation does not
   remove the endpoint negative test on any one fixed
   finite horizon. NS-40 pays the complete planar
   high-pass net source uniformly over cuts from the full
   initial scalar-gradient profile. A 3D analogue would
   need to control the newly coupled vorticity stretching.
   NS-41 uses the resulting planar decay and a late-time
   handoff to show the NS-39 coupled 3D counterfamily can
   be globally smooth, still with no all-data source bound.
   NS-42 gives the exact vertical-plane split: mixed
   stretching is quadratic in the off-plane field, while
   the pure off-plane cubic term and quadratic plane
   forcing remain unpaid in general 3D.
   NS-42 also exhibits a fixed-energy zero-plane-mean
   static field whose pure off-plane net source exceeds
   viscosity pointwise by an arbitrary amount; this is
   not a time-integrated blowup construction. NS-43
   realizes the NS-35 harmonic accumulation along one
   positive-time smooth trajectory whose initial trace
   is outside H1. NS-44 shows that the missing derivative
   in the planar return persists over a genuine smooth
   interval; any forced-planar estimate must use more
   than kinetic energy alone. NS-45 identifies the
   signed enstrophy exchange that cancels between
   channels, while energy already pays their absolute
   kinetic exchange. NS-46 proves that the positive
   enstrophy-transfer integral itself defeats an
   energy-only allowance across smooth data. NS-47 pays
   each fixed plane transfer and quantifies why the
   growing burst must escape its cut. NS-48 absorbs
   the forced planar self-source into Gronwall, leaving
   just the pure off-plane half-viscosity residual.
3. Stress-test each proposed bound against NS-11/21's
   opposite-sign equal-shell pair, NS-22's coupled rank-three
   perturbation, NS-15's shrinking fixed-energy concentration,
   NS-30's active instantaneous net zero, and the zero-driver
   Beltrami/shear controls.
4. If no such estimate survives, identify an actual
   repeatable scale-transfer mechanism along **one** smooth
   trajectory and prove its endpoint and admissibility. A
   single large positive slope or short-time gain is not
   such a mechanism.

## Verification and claim limits

The dependency-free Python 3.12 Gaussian-rational checker
independently recomputes the finite NS-7 quartet/second low
jet, NS-8 delays at M=2,3, and NS-11/21 signed shell pair
(-216*pi^4 and +936*pi^4), including a positive-viscosity
factor check. It passed in this session. The unrestricted
claims are written analytic arguments; the checker is not a
certificate of the all-depth or all-data statements.

NS-15's uniform expanding-torus H6 local estimate and
NS-16/23/26's transport and source decompositions have
written proofs but no independent peer review here. The
draft PR uses [skip ci], and its GitHub status checks have
no reported combined-status entries at the checked head.
No universal smoothness, admissible blowup,
Clay alternative, or native TVSP identification is claimed.
