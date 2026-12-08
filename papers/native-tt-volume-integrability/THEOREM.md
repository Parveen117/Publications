# QG-H60 — A compact-torus linearization-instability witness and its volume repair

8 December 2026. H59 has the classical 3+1 Einstein constraint algebra from MG. To start local quantum work one might quantize only the two transverse-traceless (TT) perturbations about a flat torus. On a compact slice that misses a second-order integral constraint. This packet computes the obstruction and an explicit *second-order constraint jet* after retaining the homogeneous timelike volume momentum of H56/H57. The underlying linearization-instability phenomenon is due to Brill and Deser and Moncrief; the source-bound numerical coefficients and explicit local repair below are the contribution here. No Yang–Mills input is needed.

## 1. H60-T1: a linearly admissible inhomogeneous TT wave

Use H59's vacuum ADM constraints on a unit-coordinate-volume `T³`, `kappa_g>0`, `Lambda=0`, background `q_ij=delta_ij`, `pi^{ij}=0` and a nonzero integer Fourier wave number `k=2 pi n` along `x=x_1`. Put `f(x)=a cos(kx)` with real `a≠0`. The first-order metric perturbation is

\[
 h_{ij}=\operatorname{diag}(0,f,-f),\qquad
 \partial^i h_{ij}=0,\quad \delta^{ij}h_{ij}=0.
                                                               \tag{H60.1}
\]

For `q=delta+epsilon h+O(epsilon²)`, `pi^{ij}=epsilon p^{ij}+O(epsilon²)`, H59.2 gives

\[
 \mathcal H^{(1)}=-\frac1{2\kappa_g}
     (\partial_i\partial_j h_{ij}-\Delta\operatorname{tr}h),
 \qquad \mathcal D_i^{(1)}=-2\partial_j p^{ij}.
                                                               \tag{H60.2}
\]

Thus (H60.1) with `p=0` solves both linearized constraints. So does the first-order **constant isotropic momentum density** `p^{ij}=s delta^{ij}` for arbitrary real `s`: its divergence vanishes. These statements concern the linearized *initial constraints*, not all full nonlinear Einstein solutions or a completed free-field physical Hilbert space.

## 2. H60-T2: the second-order global obstruction

First take the exact positive-metric curve `q_epsilon=diag(1,1+epsilon f,1−epsilon f)` for sufficiently small `|epsilon a|<1`, with zero momentum. Its scalar curvature is

\[
 R=-\frac{A''}{A}-\frac{B''}{B}
   +\frac{(A')²}{2A²}+\frac{(B')²}{2B²}
   -\frac{A'B'}{2AB},\qquad A=1+\epsilon f,\ B=1-\epsilon f.
                                                               \tag{H60.3}
\]

Consequently `R=epsilon²(2 f f''+3(f')²/2)+O(epsilon³)`. Since `sqrt(q)=1+O(epsilon²)` and `∫_0^1 f f''dx=−∫_0^1(f')²dx`, the integrated H59 Hamiltonian constraint has the strictly positive second-order coefficient

\[
 \int_{T³}\mathcal H(q_\epsilon,0)d^3x
   =\frac{\epsilon²}{4\kappa_g}\int_0^1(f')²dx+O(\epsilon³)
   =\boxed{\frac{\epsilon² a² k²}{8\kappa_g}+O(\epsilon³).}
                                                               \tag{H60.4}
\]

This coefficient **cannot** be removed by an arbitrary second-order metric correction `h^(2)` if first-order momentum remains zero: the contribution `∫ H^(1)[h^(2)]` is an integral of total derivatives on the torus; `pi^(2)` enters the momentum-squared Hamiltonian only at higher order. Hence a pure first-order TT wave with no first-order homogeneous balancing momentum is not tangent to a differentiable one-parameter family of *vacuum constraint solutions* at this flat background. This is a concrete Brill–Deser type linearization-instability control, not a claim against TT waves on noncompact or other backgrounds.

## 3. H60-T3: homogeneous volume momentum balances the integral

Now choose `pi^{ij}_epsilon=epsilon s delta^{ij}+O(epsilon²)`. Its first-order momentum constraint still vanishes. At the flat base the ADM kinetic contribution is `2 kappa_g epsilon²(3s²−(3s)²/2)=−3 kappa_g epsilon² s²`. Thus the **necessary** second-order integrated condition becomes

\[
 \int_{T³}\mathcal H^{(2)}d^3x
 =\frac{a²k²}{8\kappa_g}-3\kappa_gs²=0,
 \qquad\boxed{s=\pm\frac{ak}{2\sqrt6\,\kappa_g}}
 \quad\text{(equivalently }s²=\frac{a²k²}{24\kappa_g²}\text{).}
                                                               \tag{H60.5}
\]

The sign `s<0` gives increasing spatial volume for positive lapse: with `pi^{ij}=s delta^{ij}` at the base, `dot q_ij=−2 kappa_g s delta_ij` and `dot sigma=−2 kappa_g s`. This is the **same negative homogeneous scale direction** identified in H56 and oriented in H57. It balances positive TT gradient energy; it is not derived from H25's information metric for the inhomogeneous wave.

## 4. H60-T4: an explicit local constraint jet through second order

The integral condition alone does not solve the local constraint. Select `s` by (H60.5) and set

\[
 \psi(x)=\frac{7a²}{64}\cos(2kx),\quad
 q_{ij}(\epsilon,x)=\operatorname{diag}(1,1+\epsilon f,1-\epsilon f)
                  +2\epsilon²\psi(x)\delta_{ij},\quad
 \pi^{ij}(\epsilon,x)=\epsilon s\delta^{ij}.
                                                               \tag{H60.6}
\]

For `A=1+epsilon f`, `B=1−epsilon f`, the uncorrected order-two **local** Hamiltonian density is

\[
 -3\kappa_gs²-\frac1{\kappa_g}ff''-
              \frac{3}{4\kappa_g}(f')²
 =\frac{7a²k²}{8\kappa_g}\cos(2kx)
 \quad\text{after imposing (H60.5).}                 \tag{H60.7}
\]

The second-order conformal metric term adds the linear constraint `(2/kappa_g) psi''=−7 a² k² cos(2kx)/(8 kappa_g)`. These terms cancel **pointwise**. In (H60.6) the density-covariant divergence of the constant diagonal `pi^{ij}` has no order-two term: the TT first-order metric has `partial_j h_ij=tr h=0`, so its contracted connection vanishes to first order. Therefore

\[
 \mathcal H(q_\epsilon,\pi_\epsilon)=O(\epsilon³),
 \qquad \mathcal D_i(q_\epsilon,\pi_\epsilon)=O(\epsilon³)
                                                               \tag{H60.8}
\]

as smooth periodic functions for fixed `a,k,s,kappa_g`. The coefficient `7/64` is fixed by the nonconstant Fourier source, up to an irrelevant constant/zero-mode second-order conformal choice. This is a constructive **second-order jet**, not an exact solution for finite `epsilon`, a proof of convergence to all orders or a unique cosmological background.

## 5. H60-T5: why metric-only or untyped EMK readings cannot certify the jet

Keep the **same corrected metric** in (H60.6) and compare the two canonical data `pi_A^{ij}=0` and `pi_B^{ij}=epsilon s delta^{ij}` with tuned `s` from (H60.5). Every q-only functional has the same value on A and B, including a kinematic H24 rod-frame metric/field law when rods and the selected Gaussian field preparation are held fixed. Nevertheless, at order `epsilon²`, A has the positive local Hamiltonian density `a² k²/(8 kappa_g)` while B has zero local constraint by (H60.8). Therefore **no geometry-only observation of this one slice** can decide whether this second-order Einstein constraint is satisfied. A clock/normal momentum channel, or a justified dynamical reconstruction of it, is mathematically necessary for this comparison. This is a two-input underdetermination witness, not a restriction on every possible experiment.

The native sources sharpen that requirement. H21's **selected fixed-field Gaussian family** has no finite Fisher tangent in the nonconformal TT direction; H25's homogeneous flat-shape information metric does not repair that local singular comparison. H21 expressly allows inter-fiber field transport or different statistics, so this is not a ban on native TT geometry. H24 supplies a spatially invariant rod chart but no `pi^{ij}`. EMK tensor calculus retains typed carrier and sheet/return data; the Quantum–EMK response invariant `chi=det A/det G` selects only a **declared two-dimensional local seam jet** after a scale is supplied, and can change under a cut that preserves its represented complex structure. It has no derived map to this three-dimensional TT amplitude or normal momentum. LCF's native local 1+1 calculation explicitly needs geometry normal evolution for its normal–normal bracket, while RMG's positive material-geometry POVM lives in a separate one-dimensional physical model. These results offer concrete ingredients and failure controls; none may be substituted for the missing 3+1 source-to-operator and measurement maps.

## 6. Quantum-gravity implication and next gate

The linearly constrained TT oscillator sector alone can be a mathematically valid **free** quantum field; it is not automatically an approximation to physical states of the compact full vacuum theory. The second-order zero-mode constraint couples its positive TT contribution to a negative volume momentum, matching the direction H57 kept and H51's positive bare metric Hamiltonian omitted. Quantizing that coupled zero-mode/TT condition requires a declared ordering, physical measure, regularization and a test of the *local* H59 quantum commutators. An operational native adapter must additionally preserve the relevant EMK return/sector data while reading both metric and normal-momentum information. Normal-ordering a finite TT energy is a possible selected model, not a derivation of a continuum graviton vacuum or full quantum gravity.

The foundational compact-torus instability is established prior work; see [source map](SOURCE_MAP.md). The next constructive packet can quantize a **finite Fourier cutoff** of this second-order constraint and check its positivity/clock branch, but must not claim that a cutoff closes the nonlinear 3+1 algebra. Ultimately one needs spatially varying quantum constraints on a common domain, an anomaly check, a stable continuum/renormalization limit and a calibrated local metric readout.
