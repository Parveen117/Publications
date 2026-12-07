# QG-H26 — Local angular shape tomography and conformal blindness

8 December 2026. H19 identified the principal covariance symbol that makes conformal metric changes equivalent in the selected three-dimensional Gaussian field. Here localized high-frequency scalar probes make that symbol an explicit finite-direction reconstruction tool. Six angular variance readings determine the local conformal metric shape and the common field scale in the calibrated model; a five-direction differential reading recovers every trace-free metric tangent. The conformal factor is invisible at this leading order. This is a mathematical idealization of global field law with shrinking test windows, not a demonstrated local quantum-gravity instrument.

## 1. H26-T1: a local variance symbol from actual field tests

Use H19's common coordinate-density covariance for a smooth unit-volume metric q on the three-torus:

\[
B_q=m_q^{-1/2}L_q^{-3/2}m_q^{-1/2},\qquad
m_q=\sqrt{\det q},\qquad
b_q(x,\xi)=m_q(x)^{-1}
       [\xi^Tq(x)^{-1}\xi]^{-3/2}.                 \tag{H26.1}
\]

The last expression is its homogeneous order-minus-three principal symbol. Select a rod chart from H24 and an interior point x_0 of a coordinate patch. Let chi be a real smooth compactly supported bump with L^2(dx) norm one, and chi_epsilon(x)=epsilon^{-3/2}chi((x-x_0)/epsilon), supported in that patch. For a fixed nonzero cotangent direction omega define the complex test-density coefficient

\[
a_{N,\epsilon,\omega}(x)
 =\chi_\epsilon(x)e^{iN\omega\cdot(x-x_0)},\qquad
V_{N,\epsilon,q}(\omega)
 =\mathbb E_{\mu_{q,h}}
     |\langle s,a_{N,\epsilon,\omega}\rangle_{dx}|^2.
                                                        \tag{H26.2}
\]

The real and imaginary parts are two ordinary real field smearings. For fixed epsilon, the standard oscillatory test of the elliptic pseudodifferential operator B_q yields

\[
\lim_{N\to\infty}N^3 V_{N,\epsilon,q}(\omega)
 =h\int\chi_\epsilon(x)^2b_q(x,\omega)\,dx.
                                                        \tag{H26.3}
\]

Then shrink the window:

\[
\boxed{V_q(x_0,\omega)
 :=\lim_{\epsilon\downarrow0}\lim_{N\to\infty}
       N^3 V_{N,\epsilon,q}(\omega)
 =h\,m_q(x_0)^{-1}
    [\omega^Tq(x_0)^{-1}\omega]^{-3/2}.}          \tag{H26.4}
\]

The order of limits matters; no claim of a uniform instrument with arbitrarily small epsilon and arbitrarily large N is made.

*Proof.* H19 gives the classical order-minus-three symbol (H26.1). Conjugating B_q by the local oscillatory phase evaluates its principal symbol at N omega, so for each fixed smooth bump its quadratic form equals N^{-3} times the right integral plus lower order. The positive symbol gives finite nonzero variance. Approximate identity chi_epsilon squared and smoothness in x give (H26.4). The same proof is locally uniform for smooth one-parameter metric paths, so their first parameter derivatives may be taken before the two stated limits. \(\square\)

## 2. H26-T2: six directions recover shape and calibrated scale

At x_0 define the positive determinant-one contravariant shape matrix

\[
Q_q=(\det q)^{1/3}q^{-1},\qquad \det Q_q=1.
                                                        \tag{H26.5}
\]

Equation (H26.4) is equivalently

\[
V_q(x_0,\omega)
 =h(\omega^TQ_q\omega)^{-3/2},\qquad
T(\omega):=V_q(x_0,\omega)^{-2/3}
 =\omega^T\widetilde Q\omega,\quad
\widetilde Q=h^{-2/3}Q_q.                       \tag{H26.6}
\]

Measure T in six unit directions e_1,e_2,e_3 and
\(e_{ij}=(e_i+e_j)/\sqrt2\) for 12,13,23. Then

\[
\widetilde Q_{ii}=T(e_i),\quad
\widetilde Q_{ij}
 =T(e_{ij})-\frac{T(e_i)+T(e_j)}2,\quad
\boxed{h=(\det\widetilde Q)^{-1/2},\quad
Q_q=(\det\widetilde Q)^{-1/3}\widetilde Q.}      \tag{H26.7}
\]

Thus a calibrated absolute variance model reconstructs its global common h and the five local shape degrees of freedom. If detector gain is unknown, angular ratios still determine the determinant-one Q_q but cannot separately calibrate h. The pointwise conformal factor remains absent: q and e^{2u}q have exactly the same Q_q and leading symbol in three dimensions. H19/H21's lower-order/full-record conformal information is a separate question.

## 3. H26-T3: five directional scores recover a trace-free tangent

For a smooth metric path q_t with H=dot q_0 at x_0, put
\(A=q^{-1/2}Hq^{-1/2}\), \(A_0=A-\frac13(\operatorname{tr}A)I\).
Keep the rod test directions fixed during differentiation. If omega is chosen so that
\(\nu=q^{-1/2}\omega/|q^{-1/2}\omega|\), the limiting log-variance score is

\[
\boxed{\sigma_H(\nu)
 :=\left.\frac d{dt}\log V_{q_t}(x_0,\omega)\right|_0
 =\frac32\nu^TA_0\nu.}                           \tag{H26.8}
\]

Choose the five orthonormal-frame directions e_1,e_2,e_12,e_13,e_23, with omega=q^{1/2}nu for each frozen direction. The first two scores determine
\(A_{0,11}=2\sigma(e_1)/3\), \(A_{0,22}=2\sigma(e_2)/3\), and trace zero gives \(A_{0,33}=-A_{0,11}-A_{0,22}\). For each pair,

\[
A_{0,ij}=\frac23\sigma(e_{ij})
 -\frac12(A_{0,ii}+A_{0,jj}).                    \tag{H26.9}
\]

This recovers all five independent entries of the trace-free tangent. All angular scores vanish if and only if H is conformal to q at that point. In particular H=2u q gives zero even though its pointwise volume changes.

*Proof.* Differentiate log m_q to obtain tr A/2 and differentiate the inverse-metric quadratic form to obtain minus nu^T A nu. Applying these to log (H26.4) gives (3/2)nu^T A nu-(1/2)tr A, which is (H26.8). Polarization gives (H26.9); a symmetric quadratic form vanishing in all directions is zero. \(\square\)

## 4. Boundaries, relation to H25 and credit

The six absolute directions reconstruct the metric's **conformal shape**, not an absolute local length or gravitational potential. The differential five-direction protocol presupposes a base metric and frozen directional calibration. In H24's rod frame the formulas are unchanged by simultaneous spatial pullback, but the rod field itself is a selected classical label. The ideal limits require arbitrarily high frequency and shrinking spatial support; no energy, localization-error, noise, backreaction or quantum-rod cost is supplied.

For a constant unit-volume q and trace-free H, angular averaging the squared score in (H26.8) over a spectral ball reproduces H25's pi/5 information-density tensor. For variable metrics the local shape result does not by itself prove a global spectral-cutoff Fisher trace asymptotic. It does not select a metric action, time, tensor graviton, stress-energy coupling or 3+1 constraints.

- [H19](../native-3d-conformal-gaussian-sectors/THEOREM.md): half-density principal symbol and conformal invariance.
- [H24](../native-relational-rod-observables/THEOREM.md): selected spatial rod-frame adapter.
- [H25](../native-flat-moduli-information/THEOREM.md): exact flat spectral information-density benchmark.
- R. T. Seeley, [*Complex powers of an elliptic operator*](https://www.ams.org/books/pspum/010/): credited complex-power pseudodifferential calculus underlying H19 and the oscillatory symbol test.

Review the half-density m_q factor, two iterated limits, determinant power in (H26.7), and the five-direction score coefficients. Analytic theorem with finite algebraic regressions, not a laboratory device.
