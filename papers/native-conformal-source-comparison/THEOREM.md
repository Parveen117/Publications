# QG-H30 — Source mismatch under positive conformal field comparison

8 December 2026. H29's positive Radon–Nikodym unitary compares equivalent conformal Gaussian field laws and defines a selected metric-sector coherence algebra. Does it also carry H16's positive metric-dependent Wick source into the other sector's source? The answer is no automatic intertwining. The covariance difference has a continuous kernel, permitting an exact cross-vacuum source expectation and a controlled source comparison. A field-law identification alone does not supply a metric-source coupling or dynamics.

## 1. H30-T1: continuous covariance difference and cross source

Let q_0,q_1 be smooth conformal unit-volume three-torus metrics with the same selected 0<h<1/2. Use H19's scalar-coordinate covariance operators B_j on L^2(dx), and write K_j(x,y) for their Schwartz kernels as scalar point-covariance kernels. Individually each kernel has a logarithmic diagonal singularity. H19 proves
\[
B_0-B_1\in\Psi^{-5}(\mathbb T^3).
                                                        \tag{H30.1}
\]
Since -5 is below minus the spatial dimension -3, the difference has a continuous kernel
\[
D_{01}(x,y)=K_0(x,y)-K_1(x,y)
\quad\text{including the diagonal }D_{01}(x,x).
                                                        \tag{H30.2}
\]
For a bounded nonnegative continuous window w, H16's q_1-Wick source \(M_{1,h}(w;s)\), defined by q_1 heat smoothing and its **q_1** diagonal subtraction, also belongs to L^2(mu_0). Its cross-vacuum mean is
\[
\boxed{\mathbb E_{\mu_0}M_{1,h}(w)
=\int_{\mathbb T^3}w(x)
     \exp\!\left[\frac h2 D_{01}(x,x)\right]dV_{q_1}(x).}
                                                        \tag{H30.3}
\]
Under its own vacuum law, \(\mathbb E_{\mu_1}M_{1,h}(w)=\int w\,dV_{q_1}\). Formula (H30.3) is a finite response to replacing the field law while retaining the other metric's source calibration; it is not an Einstein stress tensor.

*Proof.* Smooth q_1-heat regularization of the scalar field at x is a smooth linear functional. Its variance under mu_0 equals its mu_1 variance plus h times the q_1-heat smoothing of D_{01} in both variables. Gaussian exponential expectation cancels the mu_1 diagonal Wick subtraction, leaving the exponential of half this variance difference. The smoothed D_{01} converges uniformly to the continuous D_{01} on the compact manifold, giving (H30.3) by bounded convergence. For L^2 convergence under mu_0, the mixed second moment of two q_1-regularized sources has the same H16 form, multiplied by the exponential of a bounded mixed smoothing of D_{01}. H16's integrable logarithmic bound, valid for h<1/2, dominates all mixed moments. The three terms in an L^2 Cauchy difference converge to the same finite limit. \(\square\)

The continuity claim uses the smoothing order -5. Equivalence of measures alone would not imply this L^2 cross-vacuum bound.

## 2. H30-T2: what the positive comparison intertwines

Let V_{0 to 1}:L^2(mu_0) to L^2(mu_1) be H19's positive RN unitary, as used in H29. For the maximal positive multiplication source operator J_1(w), conjugation gives
\[
V_{0\to1}^*J_1(w)V_{0\to1}
=\operatorname{Mult}_{L^2(\mu_0)}[M_{1,h}(w;s)],
                                                        \tag{H30.4}
\]
with its transported maximal domain. This is **the q_1-Wick functional read under mu_0**, not generally H16's q_0 source \(J_0(w)=\operatorname{Mult}[M_{0,h}(w;s)]\). In particular,
\[
\langle V1_0,J_1(w)V1_0\rangle_{\mu_1}
=\mathbb E_{\mu_0}M_{1,h}(w)
\quad\text{as in (H30.3)},\qquad
\langle1_0,J_0(w)1_0\rangle_{\mu_0}
=\int w\,dV_{q_0}.
                                                        \tag{H30.5}
\]
The two right sides use different volume measures and a continuous diagonal covariance correction. Equality, if it occurs for a special w or metric pair, needs a separate proof. H29's canonical same-field comparison is not automatically a source-preserving dynamical map.

## 3. Spatial covariance and boundary

Under simultaneous smooth spatial pullback f, the scalar kernels transform as \(K_{f^*q_j}(x,y)=K_{q_j}(f(x),f(y))\). Therefore the continuous difference and its diagonal transform by composition, while dV and the rod window transform as in H16/H24. Equation (H30.3) is invariant when the field, both metric labels and rod windows are transported together.

The result applies within the same-field conformal equivalence class and the selected h window. No physical metric transition, common fixed detector, source stress tensor, quantum rod, backreaction, Hamiltonian constraint or 3+1 gravity equation follows. For nonconformal metrics, the order-minus-five kernel difference and the positive RN comparison are absent; no extension of (H30.3) is asserted.

- [H16](../native-3d-smooth-wick-source/THEOREM.md): positive heat-Wick source and logarithmic L^2 bound.
- [H19](../native-3d-conformal-gaussian-sectors/THEOREM.md): order-minus-five conformal covariance difference and positive same-field comparison.
- [H24](../native-relational-rod-observables/THEOREM.md): source window in a spatial rod frame.
- [H29](../native-conformal-metric-coherence/THEOREM.md): selected sector coherence built from the same V.

Review the direction of V, pointwise kernel difference, q_1 heat subtraction, mixed second-moment domination and operator-domain statement. Written analytic consequence with finite Gaussian regression.
