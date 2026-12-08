# QG-H57 — Positive relational quantization of a selected 3+1 spatial-geometry sector

8 December 2026. QG-H56 connected the positive H25 spatial-shape information form to MG's *indefinite* Einstein kinetic term and its lapse constraint. Here we quantize a definite, **matter-free homogeneous submodel of that action**, keeping the constraint and using log-volume as a selected internal clock. The Bianchi-I Wheeler–DeWitt/clock construction is established; the result here is the exact source-pinned adapter, factor normalization, physical inner product and observable domains for this programme's H25/MG coordinates. No Yang–Mills input is used.

## 1. H57-T1: the inherited action and an exact flat superspace chart

Use MG's torsion-free Einstein sector with `kappa_g>0`, a marked flat three-torus of coordinate volume one, homogeneous lapse `N(s)>0`, zero shift, zero matter and the **additional selected choice `Lambda=0`**. Restrict to a diagonal positive spatial metric

\[
 q=e^\sigma\operatorname{diag}
       (e^{2u},e^{2v},e^{-2u-2v}),\qquad \sigma,u,v\in\mathbb R.
                                                               \tag{H57.1}
\]

The diagonal homogeneous subspace is preserved by this vacuum action and its canonical flow. The marking and diagonal frame are retained, without quotienting by the whole `SL(3,Z)` mapping-class action. H25 gives

\[
 \operatorname{tr}(\widetilde q^{-1}\dot{\widetilde q})^2
    =8(\dot u^2+\dot u\dot v+\dot v^2).
\]

Define the globally invertible linear chart

\[
 Q_0=\sqrt6\,\sigma,
 \qquad Q_1=\sqrt2(u-v),
 \qquad Q_2=\sqrt6(u+v).
                                                               \tag{H57.2}
\]

Then `tr(T^2)=dot(Q_1)^2+dot(Q_2)^2`, and **in these exact H25 coordinates**

\[
 G_{\rm ren}(\dot{\widetilde q},\dot{\widetilde q})
   =\frac\pi5(\dot Q_1^2+\dot Q_2^2),
 \quad L=\frac{F(Q_0)}{2N}
       (-\dot Q_0^2+\dot Q_1^2+\dot Q_2^2),
 \quad F=\frac{e^{3Q_0/(2\sqrt6)}}{4\kappa_g}>0.
                                                               \tag{H57.3}
\]

*Proof.* Substitute the three diagonal logarithmic rates into H56.3. Their squared sum is `4[u_dot^2+v_dot^2+(u_dot+v_dot)^2]`; the square of (H57.2) is the same. The shape trace is independent of the conformal rate. The volume prefactor is `sqrt(det q)=exp(3 sigma/2)`. The diagonal subspace remains invariant because the homogeneous flat vacuum Hamiltonian has no shape potential and depends on shape momenta only through the displayed constant quadratic form. `\square`

The Einstein action, H25 statistic and ADM decomposition each retain their own derivation and hypotheses. This chart is an *ordinary admitted representation after the cut-first programme's geometric adapter*, not a deduction of physical seconds, a primitive Hilbert space, or a full lambda carrier.

## 2. H57-T2: lapse constraint, orientation and exact classical relational motion

The canonical momenta and Hamiltonian are

\[
 P_A=\frac FN\operatorname{diag}(-1,1,1)_{AB}\dot Q_B,
 \quad H=N\frac{-P_0^2+P_1^2+P_2^2}{2F}.
                                                               \tag{H57.4}
\]

Varying `N` gives `C:=-P_0^2+P_1^2+P_2^2=0`. Since `F>0`, the multiplier `n=N/(2F)` makes the on-shell gauge flow equivalent to the simpler canonical action

\[
 S=\int [P_A\dot Q_A-nC]ds,
 \qquad C=-P_0^2+|\mathbf k|^2,
 \quad\mathbf k=(P_1,P_2).                             \tag{H57.5}
\]

This **does not** discard the lapse equation. On the branch `|k|>0`, `P_0=-|k|` corresponds to `dot Q_0=-NP_0/F>0`: expanding spatial volume makes `Q_0` a local monotone clock for positive lapse. Reduced solutions satisfy

\[
 \frac{dQ_i}{dQ_0}=\frac{k_i}{|k|},\quad i=1,2;
 \qquad \left|\frac{d\mathbf Q_{\rm shape}}{dQ_0}\right|^2=1,
 \quad G_{\rm ren}\left(\frac{d\widetilde q}{dQ_0},
                       \frac{d\widetilde q}{dQ_0}\right)=\frac\pi5.
                                                               \tag{H57.6}
\]

The fixed last number follows from the vacuum null constraint **in the selected information chart**. It is not a speed of light, an information-transfer velocity or a measurement of gravity. At `k=0` the clock derivative vanishes and this reduction is unavailable. The `Lambda=0` model is distinct from LR's nonzero finite-`ell` cosmological branches; no claim of an LR-to-zero-`Lambda` physical limit is made.

## 3. H57-T3: positive physical space from the actual constraint

Select the kinematic representation `H_kin=L^2(R^3,dQ_0 dQ_1 dQ_2)`, `P_A=-i partial_{Q_A}` and product ordering of (H57.5), in units with selected action parameter `hbar=1`. Its Fourier transform makes `C_hat` maximal real multiplication by `-p_0^2+|k|^2`, on the exact domain

\[
 D(\widehat C)=\{\widehat f:\int |-p_0^2+|k|^2|^2
                        |\widehat f|^2dp_0d^2k<\infty\}.
                                                               \tag{H57.7}
\]

This multiplication operator is self-adjoint; its unitary constraint group is `exp(i s C_hat)`. On smooth compactly supported Fourier tests with `|k|` bounded away from zero, the group average is a well-defined oscillatory integral and its positive sesquilinear form is exactly

\[
 \begin{split}
 \mathcal B(f,g)
 &=\int_{\mathbb R}\frac{ds}{2\pi}
   \langle f,e^{is\widehat C}g\rangle_{\rm kin}\\
 &=\int_{\mathbb R^2\setminus\{0\}}\frac{d^2k}{2|k|}
  [\overline{\widehat f(-|k|,k)}\widehat g(-|k|,k)
  +\overline{\widehat f(+|k|,k)}\widehat g(+|k|,k)].
 \end{split}                                                   \tag{H57.8}
\]

*Proof.* The compact tests exclude the cone apex. The phase gradient of `-p_0^2+|k|^2` has no zero on their support, so integration by parts gives rapid decay in the group parameter; distributional Fourier inversion is justified. The one-variable identity `delta(|k|^2-p_0^2)=[delta(p_0-|k|)+delta(p_0+|k|)]/(2|k|)` fixes the Jacobian and positivity. Traces of test functions on the two cones can be chosen independently and densely. Quotient the null test functions and complete. `\square`

The selected expanding-clock branch is the `p_0=-|k|` direct summand:

\[
 \boxed{\mathcal H_{\rm exp}=
 L^2(\mathbb R^2\setminus\{0\},d^2k/(2|k|)).}
                                                               \tag{H57.9}
\]

Its exact relational evolution in the `Q_0=\tau` clock is

\[
 [U(\tau)A](k)=e^{-i\tau|k|}A(k),\qquad
 i\partial_\tau A_\tau=|k|A_\tau.
                                                               \tag{H57.10}
\]

The generator `|k|` on its maximal multiplication domain is positive and self-adjoint, and `U` preserves (H57.9)'s norm. It is a **reduced clock generator**, not the unreduced Einstein constraint or an energy in SI units. A symmetric test packet with support away from `k=0` has nontrivial shape phase evolution; the free branches do not mix, so no bounce is inferred.

## 4. H57-T4: domains of the shape observations

Define the unitary `J:H_exp -> L^2(R^2,d^2k)` by `JA=A/sqrt(2|k|)` (the point `k=0` has measure zero). Transport the usual self-adjoint momentum-space shape coordinates `i partial_{k_i}` back through `J`. On the transported `H^1(R^2)` domain,

\[
 \boxed{\widehat Q_i(0)A
  =i\left(\partial_{k_i}-\frac{k_i}{2|k|^2}\right)A,
 \qquad\widehat Q_i(\tau)
  =\widehat Q_i(0)+\tau\frac{k_i}{|k|}.}               \tag{H57.11}
\]

The weight term is required by the physical measure. Multiplication by `exp(-i tau|k|)` preserves this domain because `|k|` is Lipschitz; conjugation proves the second formula and self-adjointness. Dropping the weight term or asserting `i partial_k` is symmetric in the weighted measure would misidentify the physical observable. Equation (H57.11) gives a finite, explicit physical shape readout *within this selected homogeneous quantum sector*. It does not identify H24's ideal apparatus or a spatially local 3+1 metric observable.

## 5. Boundary and next quantum-gravity gate

This is a known type of vacuum Bianchi-I Wheeler–DeWitt model, here derived with the programme's MG/H25 coefficients and the H56 signature gate. The marked diagonal/homogeneous truncation removes all spatially varying gravity. The lapse group has **one** constraint; no normal–normal/spatial bracket of the full 3+1 constraint algebra is tested. The choice `Lambda=0`, diagonal frame, product ordering, branch, inner product, unbounded log-volume clock, auxiliary Hilbert representation and action unit are explicit. The physical metric field, matter, clock calibration, singular apex, finite LR cosmological branch, native full lambda/compass lift, quantum local constraint closure and continuum remain open. In particular (H57.6) is a normalized superspace identity, not a prediction of light speed or a novel cosmological solution.

The next decisive task is to retain inhomogeneous coframe/clock fluctuations from MG, calculate at least one *nontrivial local normal–normal bracket* and its quantum domain, and compare its reduced finite observations with H25/H24. The already developed 1+1 LNC/LQA/LPS result supplies techniques and warnings; it cannot substitute for the missing 3+1 result.

- [QG-H56](../native-shape-volume-gravity-gate/THEOREM.md): exact signature and lapse gate.
- [H25](../native-flat-moduli-information/THEOREM.md): selected shape-information coefficient.
- [MG](../ugd-kahler-propagation/NATIVE_METRIC_DYNAMICS.md): conditional Einstein action.
- [HQS](../native-homogeneous-quantum-sector/THEOREM.md): an independent 1+1 positive group-averaging example.
- [Giovannetti–Montani](https://arxiv.org/abs/2203.01062), [Marolf](https://arxiv.org/abs/gr-qc/0011112): credited Bianchi-I and group-averaging methods.

Review the coefficient `F`, lapse rescaling, branch orientation, cone Jacobian, weighted position operator, marked covering and difference between a normalized shape rate and an observable speed. Finite tests check this adapter's factors; functional-analytic domains and continuum limits require the written argument and independent review.
