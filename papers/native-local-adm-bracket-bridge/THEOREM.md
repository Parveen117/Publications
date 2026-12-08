# QG-H59 — The classical local 3+1 normal–normal bracket and its nonzero witness

8 December 2026. H56–H58 used marked flat homogeneous spatial sectors and one lapse constraint. That truncation cannot test the defining spatially varying constraint bracket. Here we retain smooth spatial fields in the torsion-free vacuum Einstein action already derived conditionally by MG. The bracket is the **standard ADM hypersurface-deformation result**, not a new gravitational law. Its explicit normalization, off-shell witness and comparison contract make the next quantum-gravity gate precise. No Yang–Mills hypothesis is used.

## 1. Source-bound local canonical data

Let the spatial slice be a smooth closed marked three-torus `T³`, with smooth positive metric `q_ij(x)`, smooth symmetric canonical momentum density `pi^{ij}(x)`, lapse `N(x)` and shift `xi^i(x)`. Use MG's invertible torsion-free coframe and the Einstein action `S=(2 kappa_g)^(-1)∫sqrt(-g)(R−2 Lambda)`, where `kappa_g>0`. Include either H57's selected `Lambda=0` or H58's selected positive LR sign/scale; neither choice changes the algebra below. Use `K_ij=(dot q_ij−Lie_xi q_ij)/(2N)` and

\[
 \pi^{ij}=\frac{\sqrt q}{2\kappa_g}(K^{ij}-q^{ij}K),
 \quad \{q_{ij}(x),\pi^{kl}(y)\}=\delta_{(i}^{k}\delta_{j)}^{l}\delta^3(x-y).
                                                               \tag{H59.1}
\]

The Hamiltonian and spatial-diffeomorphism generators on this domain are

\[
 \begin{split}
 H[N]&=\int N\left[\frac{2\kappa_g}{\sqrt q}
      \left(\pi^{ij}\pi_{ij}-\tfrac12\pi^2\right)
      -\frac{\sqrt q}{2\kappa_g}(R(q)-2\Lambda)\right]d^3x,\\
 D[\xi]&=\int\pi^{ij}\mathcal L_\xi q_{ij}\,d^3x
        =-2\int\xi_i\nabla_j\pi^{ij}\,d^3x,\qquad \pi=q_{ij}\pi^{ij}.
 \end{split}                                                    \tag{H59.2}
\]

The density-covariant derivative in the last formula and integration by parts are defined by the metric and the closed slice. These are *conditional consequences of MG's admitted Einstein sector*, not a deduction that H25's spatial information statistic supplies the action. A physical quantum representation has not yet been selected.

## 2. H59-T1: the full classical normal–normal bracket

For any smooth lapses `N,M` and the above smooth fields,

\[
 \boxed{\{H[N],H[M]\}
   =D[v],\qquad v^i=q^{ij}(N\partial_jM-M\partial_jN).}
                                                               \tag{H59.3}
\]

This is an **off-shell identity**; the momentum constraint on the right is not presumed zero while testing closure. It has a field-dependent structure function `q^{ij}(x)`. In particular, one homogeneous lapse gives no test of the spatial derivative term; H57/H58's single-constraint bracket could not supply (H59.3).

*Proof.* Write `A_ij=pi_ij−(pi/2)q_ij`. The two functional derivatives needed for the antisymmetric lapse bracket are

\[
 \frac{\delta H[N]}{\delta\pi^{ij}}
 =\frac{4\kappa_gN}{\sqrt q}A_{ij},\qquad
 \left.\frac{\delta H[N]}{\delta q_{ij}}\right|_{\nabla\nabla N}
 =-\frac{\sqrt q}{2\kappa_g}
  (\nabla^i\nabla^jN-q^{ij}\Delta N).
                                                               \tag{H59.4}
\]

The second formula follows by varying `∫N sqrt(q) R(q)` and integrating derivatives of `delta q_ij` onto `N`; the torus has no boundary. All remaining metric variations of `H[N]`, including the `Lambda` potential, are proportional to `N` with no derivatives of it; they cancel under `N↔M`. In three dimensions `q^{ij}A_ij=−pi/2`, so `A_ij (nabla^i nabla^j M−q^{ij} Delta M)=pi^{ij}nabla_i nabla_j M`. Consequently the canonical bracket is

\[
 \{H[N],H[M]\}
 =2\int\pi^{ij}(N\nabla_i\nabla_jM-M\nabla_i\nabla_jN)d^3x.
                                                               \tag{H59.5}
\]

But `v_j=N nabla_j M−M nabla_j N`, and the symmetric `pi^{ij}` kills the antisymmetric first-gradient cross terms in `nabla_i v_j`. The remainder is exactly `D[v]=2∫pi^{ij}nabla_i v_j`, proving (H59.3). The other standard brackets, `\{D[\xi],D[\eta]\}=D[[\xi,\eta]]` and `\{D[\xi],H[N]\}=H[\mathcal L_\xi N]`, follow because `D` generates spatial Lie derivatives and the Hamiltonian density is a scalar density of weight one. `\square`

## 3. H59-T2: a strictly nonzero spatial control

At one smooth **off-shell** phase-space point on the unit coordinate torus, take `q_ij=delta_ij`, `pi^{11}(x)=cos(2 pi x_1)` with all other momentum components zero, `N=1`, and `M=cos(2 pi x_1)`. Then

\[
 v^1=\partial_1M=-2\pi\sin(2\pi x_1),\qquad
 D[v]=2\int\pi^{11}\partial_1v_1\,d^3x=-4\pi^2.
                                                               \tag{H59.6}
\]

Equation (H59.5) independently gives `2∫cos(2 pi x_1) partial_1² cos(2 pi x_1) d³x=−4 pi²`. It is independent of `kappa_g` and `Lambda`, because the kinetic/potential normalization cancels in the bracket. Setting spatial curvature to zero *before its variation* would incorrectly yield zero and fail this witness: even a flat metric at the evaluation point has nonzero curvature-functional derivatives. The datum does not satisfy the constraints and is deliberately used to test the off-shell algebra; on the full constraint surface `H=0=D`, both sides vanish as they should.

## 4. What this closes and what it does not

The source-specific classical interface is now explicit: MG/LR conditional Einstein dynamics supplies the local 3+1 structure function and all lapse/shift constraints; H57–H58 are strict homogeneous reductions of that system. In the flat homogeneous overlap, H25's shape statistic has coefficient `pi/5` and H56's negative volume direction. H25 proves no information metric for arbitrary curved inhomogeneous `q_ij(x)`, so (H59.3) does **not** promote that statistic into the full Hamiltonian. H51's selected positive metric kinetic and its gap likewise do not become a solution of these constraints.

The next decisive quantum calculation must choose regularized local `H_hat[N]` and `D_hat[xi]` on one common domain and evaluate their commutator, including the metric-dependent structure function and possible anomaly. It then needs an actual physical quotient/inner product and a local observable/readout linked to H24/H25. The 1+1 LNC/LQA/LPS work is a separate model and cannot be lifted by relabelling dimensions. A smooth classical ADM bracket, even with (H59.6), does not prove quantum closure, gravitons, continuum ultraviolet completion, or an experimental prediction.

The pre-existing routes and their different limits are audited in the [cross-repo gravity map](CROSS_REPO_GRAVITY_MAP.md). The standard ADM source is Arnowitt–Deser–Misner, [*The Dynamics of General Relativity*](https://arxiv.org/abs/gr-qc/0405109); the historical superspace context is DeWitt, [*Quantum Theory of Gravity I*](https://doi.org/10.1103/PhysRev.160.1113). No priority claim for (H59.3) is made.
