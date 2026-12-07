# A relational metric-to-Yang–Mills interface on finite SU(2) lattices

**Working research manuscript — 8 December 2026.** This text integrates the repository's QG-H24–H38 results. It is a selected mathematical model with an explicit finite-lattice matter/geometry response. It is not a claim to have derived general relativity, a continuum Yang–Mills mass gap, or a physical quantum-gravity device.

**Later research note.** [H49](../native-diagonal-anisotropic-ym-uniform-gap/THEOREM.md) extends the finite-spacing matter gap uniformly in lattice volume to the spatially constant **diagonal** anisotropic subfamily in an explicit small-coupling window. The H24–H38 claim table and next-gate text below are preserved as the original synthesis; its open-gate language records the state at that stage.

**Further research note.** [H50](../native-full-spd-local-ym-uniform-gap/THEOREM.md) extends the fixed-spacing volume-uniform matter gap to uniformly elliptic, vertex-dependent **full SPD** tensors in a smaller small-coupling window. The full non-diagonal/local **matter-gap** item in the historical table is thereby resolved under H50's conditions; joint metric dynamics, constraints and continuum remain open.

**Later joint-model note.** [H51](../native-local-spd-quantum-metric-field/THEOREM.md) adds selected continuous local SPD quantum coordinates to the same finite-link SU(2) operator. [H53](../native-local-metric-ym-joint-uniform-gap/THEOREM.md) proves a fixed-spacing **volume-uniform joint gap** for its bare vertex-local Hamiltonian in a small explicit coupling window, using metric-plus-link heat blocks and rooted four-block magnetic terms. This is a chosen local quantum model, not a gravitational constraint theory; fiber-normalized subtraction and continuum remain open.

## Abstract

A spatial metric can be inferred in an ideal rod frame from two complementary channels in the selected critical Gaussian field model: six high-frequency angular variances determine its determinant-one conformal shape, while a localized positive-source ensemble mean supplies the volume density. In three dimensions, the resulting metric yields the same positive coefficient tensor for canonical electric density and Hodge-dual magnetic density, (C=q/\sqrt{\det q}). We use that tensor to define a positive internally gauge-invariant Hamiltonian on the **untruncated** SU(2) link Hilbert space of a fixed finite cubic graph. Cross-direction electric forms and rooted plaquette-flux Gram terms handle non-diagonal (C). At the identity metric its vacuum-normalized operator coincides with a pure-quadratic Yang–Mills lattice family for which YM82 supplies a fixed-spacing gap uniform in lattice volume. A non-isometric flat anisotropic metric path changes the vacuum to first order, and a separately selected two-level geometry register develops ground-state entanglement while its finite-volume gap persists. Exact negative controls show that a common energy rescaling can retain a gap without entangling the vacuum. The model separates a relational information-to-matter interface from the unsolved tasks of gravitational constraints, local metric dynamics, uniform interacting anisotropic gaps, refinement and empirical identification.

## 1. Motivation and exact scope

The research question is narrow: **Can spatial geometry recovered from relational field data be translated into a mathematically defined non-Abelian matter Hamiltonian, and can a distinct geometry label change its quantum vacuum?** The construction answers this for selected finite-spacing ingredients. It does not infer the Hamiltonian from a fundamental gravitational action. This distinction matters because many kinematic metric measurements, gauge-invariant lattice models and two-state quantum registers can be assembled without selecting lapse, metric momentum or the Einstein constraints.

The inputs are kept separate:

1. A smooth spatial torus with a selected invertible classical rod map (X:M\to R). The metric and scalar field pulled into (R) are invariant under simultaneous passive spatial coordinate changes [H24](../native-relational-rod-observables/THEOREM.md).
2. A selected Gaussian scalar law, positive Wick source and ideal high-frequency/ensemble readouts. They recover a spatial metric in the rod frame [H26](../native-local-shape-tomography/THEOREM.md), [H27](../native-two-channel-metric-reconstruction/THEOREM.md); [H28](../native-metric-inverse-sampling/THEOREM.md) tracks limited sampling error.
3. A fixed periodic SU(2) lattice with original (L^2(SU(2)^E)) link space and YM82's selected small-coupling gap theorem [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md).
4. A declared map from rod-frame spatial metric values to lattice electric and magnetic coefficients, plus a separately selected two-level geometry transition rate. This is the model choice tested below [H38](../native-full-tensor-ym-metric-link/THEOREM.md).

No finite SU(2) representation cutoff replaces the link Hilbert space in the analytic construction. The small numerical matrices in tests check identities only; they do not prove the link-space theorem.

## 2. From relational information to the spatial tensor

In the selected Gaussian model, at a rod point (y), let

\[
D(y)=\sqrt{\det q(y)},\qquad
Q(y)=(\det q(y))^{1/3}q(y)^{-1},\qquad \det Q=1.
\]

The ideal angular variance in direction \(\omega\) is (V(\omega)=h(\omega^TQ\omega)^{-3/2}). Six calibrated directions determine the symmetric matrix (Q) and common field scale (h). The positive-source ensemble mean at a shrinking rod window tends to (D). Thus

\[
q=D^{2/3}Q^{-1},\qquad
\boxed{C:=\frac{q}{D}=D^{-1/3}Q^{-1}.}             \tag{M.1}
\]

The H26 angular channel alone is blind to a local conformal factor. H27's curved conformal control has the same (Q=I) as the flat metric yet a varying (D), and therefore a varying (C=D^{-1/3}I). The volume-source mean is indispensable even when the resulting Yang–Mills coefficients are the target. These are **ideal ensemble** statements, not a single-shot geometry measurement. The total spatial volume is normalized to one in this Gaussian reconstruction; an unrestricted global scale needs a separate normalization extension.

The three-dimensional cofactor identity supplies a useful exact classical dictionary. For magnetic density (B^m=(1/2)\epsilon^{mij}F_{ij}), the canonical Yang–Mills energy density at fixed lapse and unit gauge normalization is

\[
\frac{1}{2D}q_{mn}E^mE^n
+\frac{D}{4}q^{ik}q^{j\ell}F_{ij}F_{k\ell}
=\frac12 C_{mn}(E^mE^n+B^mB^n).                \tag{M.2}
\]

The electric and Hodge-dual magnetic vectors therefore see the same (C). This is standard tensor algebra, not a newly discovered field equation. It motivates the selected finite-link form. For a diagonal metric, a plaquette in plane (ij) receives the same coefficient as an electric link in the complementary direction (k). [H37](../native-observed-metric-ym-coefficients/THEOREM.md) also bounds these coefficients deterministically when estimated (Q,D) lie in specified relative intervals. The bound controls an unshifted positive quadratic form; it does not by itself bound a vacuum-normalized spectral gap.

## 3. A full tensor on the finite SU(2) link Hilbert space

At every graph vertex (v), put a real SPD (C(v)) on the three outgoing directions. Let (E_{v,i}^a) be the left electric generators on outgoing link (i). At the same vertex root one oriented plaquette loop for each dual direction (m=(23),(31),(12)), and define its traceless Hermitian flux

\[
B_{v,m}=(U_{v,m}-U_{v,m}^{\dagger})/(2i)
=b_{v,m}^a\sigma_a.
\]

The electric form and magnetic potential are

\[
\mathfrak e_C[\psi]
=\sum_{v,a,i,j}C_{ij}(v)
  \langle E_{v,i}^a\psi,E_{v,j}^a\psi\rangle,\qquad
V_C=\theta\sum_{v,m,n,a}C_{mn}(v)b_{v,m}^ab_{v,n}^a.
                                                        \tag{M.3}
\]

The full off-diagonal tensor is present in both forms. Electric color triples and rooted plaquette fluxes transform together under internal gauge rotations at (v); right-endpoint transformations commute with the selected outgoing electric generators. SPD (C) makes both terms nonnegative. If (c_-I\preceq C(v)\preceq c_+I), then (c_-L_E\preceq\mathfrak e_C\preceq c_+L_E), and (0\le V_C\le3\theta c_+|\Lambda|) on a finite graph. The closed elliptic form plus bounded potential defines a self-adjoint compact-resolvent operator with unique positive gauge-invariant ground state. Rooting the loops is essential: separately transported plaquette color vectors at unrelated vertices cannot be contracted as if they shared a gauge frame.

At (C=I), the SU(2) identity (\tfrac12\operatorname{Tr}B_{v,m}^2=1-W_{v,m}^2) gives

\[
A_I=L_E+\theta\sum_p(1-W_p^2).
\]

After subtracting its ground energy this is **exactly** YM82's pure-quadratic potential (\Phi_p(w)=\theta w^2), because the difference is the scalar (\theta|\mathcal P|). For (0\le\theta<1/4000), YM82's gap input is positive and independent of lattice volume at fixed spacing. The full-tensor model inherits this bound **at the isotropic point**. At (\theta=0), any SPD (C) with uniform lower eigenvalue (c_->0) has a volume-uniform free electric gap at least (3c_-/4). For nonzero plaquette interaction and off-isotropic (C), H38 gives only finite-volume stability and a conservative explicit form-comparison window. A uniform interacting anisotropic gap is open.

## 4. The vacuum response and the exact controls

Compare the unit flat torus (q_0=I) with (q_t=\operatorname{diag}(e^{2t},e^{-2t},1)). Their shortest noncontractible geodesic lengths differ for (t\ne0), so the two rod-frame spatial shapes are not merely a coordinate shear of one metric. They give (C_t=q_t). Let (Y_p=W_p^2-1/4) and (D_Y=\sum_{P_{13}}Y_p-\sum_{P_{23}}Y_p). YM82's small-\(\theta\) vacuum expansion and the electric/magnetic coefficient derivatives yield, at each fixed finite graph,

\[
\dot K_I h_{I,\theta}=3\theta D_Y+O_\Lambda(\theta^2),
\qquad \|D_Y\|_{L^2(\mathrm{Haar})}^2=L^3/8.   \tag{M.4}
\]

The tangent is nonzero for sufficiently small positive \(\theta\). Couple the two selected geometry labels with an independent (\Omega>0):

\[
\mathsf H(t)=K_I\otimes|0\rangle\langle0|
 +K_{C_t}\otimes|1\rangle\langle1|
 +\Omega I\otimes(I-\sigma_x).                         \tag{M.5}
\]

At (t=0), the unique ground is (h_{I,\theta}\otimes|+\rangle) and has gap (\min(g_{\rm YM},2\Omega)>0). Analytic form perturbation preserves a positive gap for sufficiently small (t) at each fixed graph. The ground-state metric-register linear entropy satisfies

\[
S_L^{\rm gs}(t)
=\frac{t^2}{2}\left\|(K_I+2\Omega)^{-1}
                  \dot K_Ih_{I,\theta}\right\|^2+o(t^2)>0,
\]

and its ordered small-parameter coefficient is (9L^3/[16(8+2\Omega)^2]) for (\lim_{\theta\downarrow0}\lim_{t\to0}S_L^{\rm gs}/(\theta^2t^2)). The order of limits and volume dependence are part of the result; this coefficient is not a thermodynamic or continuum prediction.

Two controls prevent an overinterpretation. If (\theta=0), the constant Haar vacuum is shared by all (C_t), so the register ground stays product. In [H35](../native-ym-metric-scale-control/THEOREM.md), two metric labels merely rescale the same positive YM operator: the gapped stationary ground is **exactly product** even though its excitation energies depend on the labels. In [H32–H34](../native-ym-metric-bounded-bridge/THEOREM.md), a different bounded all-plaquette coupling produces a volume-uniform combined gap and entangled ground, but that bounded operator is not the unbounded metric-energy contrast of the present model. Geometry dependence, a matter gap and entanglement are distinct mathematical statements.

## 5. Claim ledger

| Statement | Basis | Status |
| --- | --- | --- |
| Rod-frame spatial (q) reconstructed from ideal angular law plus positive-source mean | H24, H26–H28 | Selected kinematic statistical model; limits and ensemble preparation required |
| (C=q/D) is shared by classical electric and dual magnetic densities | Three-dimensional cofactor identity; canonical YM form | Standard algebra, with fixed lapse/gauge normalization |
| Full SPD finite-link electric and rooted magnetic form is positive and internally gauge invariant | H38 | Analytic selected construction on each finite graph |
| Isotropic pure-quadratic model has volume-uniform positive gap | YM82, carried by H38 scalar-shift identity | Fixed spacing and specified small potential; continuum open |
| Anisotropic metric path changes vacuum and entangles a selected geometry qubit | H38 | Small (t,\theta) at each fixed graph; (\Omega) independently chosen |
| Uniform interacting off-isotropic gap, local metric dynamics and 3+1 constraints | None | Open |

The phrase “quantum-gravity bridge” here refers to a metric-labelled quantum matter system with a relational spatial input and a quantum register. It does not identify a propagating graviton or a physical spacetime law. The existing [H18](../native-two-geometry-source-sectors/THEOREM.md) countermodel already showed why passive covariance and a source correlation cannot select the transition rate; this manuscript retains that boundary.

## 6. Related work and what would change the claim

Reference fields and relational spatial observables have established antecedents, including [Brown and Kuchař's dust coordinates](https://doi.org/10.1103/PhysRevD.51.5600). Lattice gauge Hamiltonians and electric/plaquette terms are standard; [Husain's canonical Yang–Mills density](https://arxiv.org/abs/gr-qc/9805100) displays the spatial metric contraction behind (M.2). Geometry–matter entanglement has also been studied in other settings, including [Long and Zhang's Hamiltonian-constraint construction](https://arxiv.org/abs/2602.14282). The contribution here is the **specified composition** of this repository's ideal relational metric channels with a positive untruncated finite SU(2) metric-tensor Hamiltonian, exact isotropic benchmark, anisotropic response and negative controls. It makes no “first geometry–matter entanglement” or continuum-gravity priority claim.

The next decisive work has four parts. First, prove or disprove a volume-uniform gap for nonzero local plaquette interaction and a fixed nontrivial SPD metric neighborhood, without relying on an extensive unshifted-energy comparison. Second, promote the geometry/rod labels beyond a two-state external register and derive a metric kinetic and matter backreaction law on a common domain. Third, represent spatial and temporal gravitational constraints with a controlled algebra and physical inner product. Fourth, specify finite-resolution preparation and a discriminating observable whose predictions separate this model from existing gauge and gravity descriptions. These are separate obligations; success in one does not imply the others.
