# QG-H56 — The shape/volume signature gate between information geometry and 3+1 gravity

8 December 2026. The earlier H25 spatial information metric, H51 local SPD quantum metric and H53–H55 selected gap are not the programme's entire gravity line. MG/LR already contain a conditional four-dimensional Einstein action, and LNC/LQA/LPS contain a distinct constrained 1+1 quantum route. We compare those sources on the **shared homogeneous flat spatial sector**. The computation identifies the precise direction absent from H25's positive shape metric and the additional constraint H51's positive Hamiltonian does not supply. It uses no Yang–Mills hypothesis.

## 1. H56-T1: exact shape/scale split of the inherited 3+1 kinetic term

Assume MG's nonzero Palatini coefficient, invertible coframe and torsion-free vacuum solution of the independent connection equation, with positive conventional gravitational coupling `kappa_g`. The resulting Einstein–Hilbert action admits the standard ADM decomposition. On a marked flat three-torus of coordinate volume one choose a smooth spatially homogeneous SPD metric `q(t)`, lapse `N(t)>0`, shift zero, and write

\[
 q=e^\sigma\widetilde q,\qquad
 \sigma=\tfrac13\log\det q,\qquad \det\widetilde q=1,
 \qquad T=\widetilde q^{-1}\dot{\widetilde q},\quad\operatorname{tr}T=0.
                                                               \tag{H56.1}
\]

The ADM extrinsic-curvature matrix is `K=q^-1 dot(q)/(2N)=(dot(sigma) I+T)/(2N)`. Thus its kinetic contraction is

\[
 K_{ij}K^{ij}-K^2
 =\frac1{4N^2}\left(\operatorname{tr}T^2-6\dot\sigma^2\right).
                                                               \tag{H56.2}
\]

H25's **separately proved** renormalized Gaussian Fisher metric applies to the unit-volume constant spatial shape `tilde(q)`:

\[
 G_{\rm ren}^{\widetilde q}(\dot{\widetilde q},\dot{\widetilde q})
     =\frac\pi5\operatorname{tr}T^2.
\]

In this common sector the EH kinetic Lagrangian, integrated over the unit coordinate torus, is therefore exactly

\[
 \boxed{L_{\rm kin}
  =\frac{e^{3\sigma/2}}{8\kappa_g N}
     \left[\frac5\pi G_{\rm ren}^{\widetilde q}
       (\dot{\widetilde q},\dot{\widetilde q})-6\dot\sigma^2\right].}
                                                               \tag{H56.3}
\]

The equality is an algebraic **adapter after the Einstein action and the H25 statistical law have each been selected**. It does not mean information theory derives the EH action, `kappa_g`, lapse or physical time. Both terms are invariant under a fixed simultaneous `SL(3,Z)` re-marking, using H25's exact shape covariance. A time-dependent change of rods or a general curved inhomogeneous metric is outside H25's proved domain.

*Proof.* `q^-1 dot(q)=dot(sigma)I+T`; `tr T=0` follows by differentiating `det tilde(q)=1`. Taking the square trace gives `tr T^2+3 dot(sigma)^2` while the squared trace is `9 dot(sigma)^2`. Their difference is (H56.2). The ADM kinetic factor is `N sqrt(det q)/(2 kappa_g)`; `sqrt(det q)=e^{3 sigma/2}` and H25 substitutes for `tr T^2`. This proves (H56.3). The matrix `T` is similar to the symmetric `tilde(q)^(-1/2) dot(tilde(q)) tilde(q)^(-1/2)`, so its square trace is nonnegative. `\square`

## 2. H56-T2: lapse constraint and two exact controls

For a flat homogeneous three-torus, intrinsic spatial scalar curvature vanishes. The vacuum ADM action with cosmological coefficient `Lambda` contains the potential `-2 Lambda N sqrt(det q)/(2 kappa_g)`. Variation of the lapse *before fixing it* gives

\[
 K_{ij}K^{ij}-K^2=-2\Lambda,
 \quad\Longleftrightarrow\quad
 \boxed{\frac5\pi G_{\rm ren}^{\widetilde q}
       (\dot{\widetilde q},\dot{\widetilde q})
       -6\dot\sigma^2=-8\Lambda N^2.}                  \tag{H56.4}
\]

For `Lambda=0`, this is a **null relation in an indefinite shape/scale form**, not a condition that shape and scale individually stop. The Kasner exponents `(2/3,2/3,-1/3)` give a direct control: for `t>0`, `N=1`, `q_ii=t^(2 p_i)`, the shape term `(5/pi)G_ren=8/(3t^2)` and `6 dot(sigma)^2=8/(3t^2)`. It obeys (H56.4). This standard vacuum example validates the normalization; it is not a new Kasner solution.

LR's declared Cartan loop readout sets `Lambda=-3 sigma_C/ell^2`, where `sigma_C` is the **internal algebra sign** (`+1` or `-1`), not the log-volume `sigma` in (H56.1), and `ell>0` is a selected scale. For the `sigma_C=-1` branch, `Lambda=3/ell^2>0`; the isotropic path

\[
 N=1,\quad\widetilde q=I,
 \quad q(t)=e^{2t/\ell}I,
 \quad\dot\sigma=2/\ell                              \tag{H56.5}
\]

satisfies (H56.4) exactly: `-6*(2/ell)^2=-8*(3/ell^2)`. The opposite `sigma_C=+1` branch has negative `Lambda`; a nonstationary real **pure-scale flat** vacuum path cannot satisfy (H56.4) with `G_ren=0`. This distinguishes an allowed isotropic sector of the two admitted LR sign choices, conditional on the same Einstein action and flat slicing. It neither chooses nature's sign nor measures `ell` or the cosmological constant.

## 3. H56-T3: exact H51 chart map and positivity obstruction

H51 defines `C=e^X`, `q=C/det C` using six symmetric entries of `X`. Pointwise matrix logarithms give

\[
 \log q=X-(\operatorname{tr}X)I,
 \quad \sigma=-\tfrac23\operatorname{tr}X,
 \quad \log\widetilde q=X-\tfrac13(\operatorname{tr}X)I.
                                                               \tag{H56.6}
\]

Thus the H51 chart contains both shape and scale, but its selected bare Neumann geometry form `alpha ||grad_X Psi||^2` has a **positive** Euclidean principal metric. At `X=0` the traceless direction `dot X=diag(1,-1,0)` has `dot sigma=0`, `tr T^2=2`, and H25 shape rate `2 pi/5`. In contrast, the pure-volume direction `dot X=-(1/2)I` gives `dot q=q`, `dot sigma=1`, `G_ren=0` and EH kinetic signature `-6`; its H51 coordinate square is `3/4>0`.

Consequently no positive-definite rescaling of H51's **unreduced** metric kinetic quadratic form agrees with the EH kinetic quadratic form on all six tangent directions at the flat base. The scale vector already contradicts such an equality. This is a model-identification obstruction, not a claim that the physical reduced state space must have negative norm. In constrained gravity the lapse equation and spatial gauge reduction change what counts as a physical degree of freedom. H53's uniform gap and H55's metric spectral band remain valid in their *selected positive finite-spacing Hamiltonian*, but cannot be imported as a gap or spectrum for the EH Hamiltonian constraint merely because both employ SPD spatial metrics.

## 4. What this cross-repository result advances

The chain is now explicit: RKF's cut-first programme admits a coframe/readout adapter; MG/LR supply one conditional 3+1 Einstein action and sign/scale coefficient; H24/H25 supply a selected spatial rod frame and **positive trace-free shape statistic**; H51 supplies a full SPD metric representation. Equations (H56.3), (H56.4) and (H56.6) determine the algebraic meeting point and the missing scale/constraint gate. Meanwhile LNC/LQA/LPS already furnish a separately derived **1+1** local constraint/physical-sector route. It cannot be lifted to 3+1 by changing labels. The mature selected LMD/MPQ observer and clock constructions have different representations and require their own source maps before being identified with H51 or MG.

Next constructive gate: start from the MG/LR action with a specified clock/rod sector and full local coframe data; derive the 3+1 normal and spatial constraints, their common domain and closure, then compare a physically reduced shape observable with H25 and its volume/clock complement. Only after that comparison may a positive reduced quantum generator be proposed. The shape-statistical identity here is exact on its stated flat homogeneous sector; it does not supply a lambda/compass intertwiner, a local anomaly-free quantum 3+1 representation, an Einstein graviton, or an experimental prediction.

- [MG](../ugd-kahler-propagation/NATIVE_METRIC_DYNAMICS.md) and [LR](../ugd-kahler-propagation/NATIVE_LOOP_CURVATURE.md): conditional coframe action and loop-derived coefficient.
- [H24](../native-relational-rod-observables/THEOREM.md), [H25](../native-flat-moduli-information/THEOREM.md), [H51](../native-local-spd-quantum-metric-field/THEOREM.md): spatial reference and geometry representations.
- [LNC](../native-local-normal-closure/THEOREM.md), [LQA](../native-local-quantum-anomaly/THEOREM.md), [LPS](../native-local-physical-sector/THEOREM.md): already developed 1+1 constrained quantum route.
- [ADM](https://arxiv.org/abs/gr-qc/0405109): credited standard canonical decomposition.

Review the on-shell/off-shell separation in lapse variation, the independent meanings of `sigma` and `sigma_C`, and the positive-versus-indefinite comparison. The finite matrix tests validate these coefficients and examples; they do not prove an Einstein constraint algebra or a quantum continuum.
