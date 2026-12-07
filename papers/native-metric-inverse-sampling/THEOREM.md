# QG-H28 — Finite-preparation controls for the metric inverse

8 December 2026. H27's two-channel local metric inverse is algebraically exact but uses ideal high-frequency probes and an ensemble source mean. Here the selected model gives a concrete statistical control for repeated preparations. The positive source's shrinking-window variance grows at most by a small power fixed by H16's logarithmic kernel. Real Gaussian field quadratures have an exact relative sample-variance law. These bounds make the inverse statistically consistent in a staged limit; they do not price physical detectors, high frequencies or quantum rods.

## 1. H28-T1: source mean bias and sampling variance

Fix a smooth unit-volume q, 0<h<1/2 and a rod point y_0 in a coordinate patch. Choose a nonnegative smooth compactly supported bump chi with
\[
\int_{\mathbb R^3}\chi(z)\,dz=1,\qquad
\int_{\mathbb R^3}z_i\chi(z)\,dz=0
\quad(i=1,2,3).
                                                        \tag{H28.1}
\]
For small epsilon, put \(w_\epsilon(y)=\epsilon^{-3}
\chi((y-y_0)/\epsilon)\), and let
\(W_\epsilon=M_{q,h}(w_\epsilon)\) be H16's positive random source. The logarithmic kernel bound in H16 has exponent
\[
\gamma=\frac{h}{2\pi^2}<\frac1{4\pi^2}<3.
                                                        \tag{H28.2}
\]
There are constants C_1,C_2 depending on q,h,chi and the local patch, but not epsilon, such that
\[
\boxed{|\mathbb EW_\epsilon-m_q(y_0)|\le C_1\epsilon^2,
\qquad \operatorname{Var}(W_\epsilon)\le C_2\epsilon^{-\gamma}.}
                                                        \tag{H28.3}
\]
For n independent preparations and their sample mean
\(\widehat D_{n,\epsilon}=n^{-1}\sum_{j=1}^n W_\epsilon^{(j)}\),
\[
\boxed{\mathbb P\{|\widehat D_{n,\epsilon}-m_q(y_0)|
>C_1\epsilon^2+t\}
\le \frac{C_2\epsilon^{-\gamma}}{nt^2}
\qquad(t>0).}                                   \tag{H28.4}
\]
In particular a target absolute error delta at failure probability eta can be obtained within this mathematical model by taking epsilon proportional to sqrt(delta) and n at least a constant times eta^{-1} delta^{-2-\gamma/2}. This is an upper bound, not an optimal estimator or a hardware budget.

*Proof.* H16's mean is the metric-volume integral. With \(dV_q=m_qdy\), substitute \(y=y_0+\epsilon z\), Taylor expand smooth m_q, and use the vanishing first moments of chi. For the second moment, H16 gives
\[
\mathbb EW_\epsilon^2
\le e^{hA_q}\iint w_\epsilon(y)w_\epsilon(z)
    \bigl(1+d_q(y,z)^{-\gamma}\bigr)dV_q(y)dV_q(z).
                                                        \tag{H28.5}
\]
On a fixed small patch, d_q(y,z) is bounded below by a positive constant times |y-z|. Rescale both variables; the singular part is bounded by a constant times
\(\epsilon^{-\gamma}\iint\chi(u)\chi(v)|u-v|^{-\gamma}dudv\).
This integral is finite because gamma<3. The bounded part is absorbed for epsilon<=1. Variance is at most the second moment. Independence divides the variance of the sample mean by n; Chebyshev and the bias bound prove (H28.4). \(\square\)

Nothing in this proof says the random source has a pointwise density or that a single highly localized sample approaches m_q(y_0). Repeated preparation is essential.

## 2. H28-T2: finite Gaussian quadratures and a staged inverse

For H26's localized test density, use the **real** quadrature
\[
a^R_{N,\epsilon,\omega}(y)
=\sqrt2\,\chi_\epsilon(y)
  \cos[N\omega\cdot(y-y_0)],
\quad Z_{N,\epsilon,\omega}
=\langle s,a^R_{N,\epsilon,\omega}\rangle_{dy}.
                                                        \tag{H28.6}
\]
It is a centered real normal variable with variance
\(\sigma_{N,\epsilon,\omega}^2>0\). The two oscillatory signs and the factor sqrt(2) give the same principal variance as H26's complex probe:
\[
\lim_{\epsilon\downarrow0}\lim_{N\to\infty}
 N^3\sigma_{N,\epsilon,\omega}^2
=V_q(y_0,\omega).
                                                        \tag{H28.7}
\]
For n independent field preparations let
\(\widehat\sigma^2=n^{-1}\sum_{j=1}^n Z_j^2\). Exactly,
\[
\mathbb E\widehat\sigma^2=\sigma^2,\quad
\operatorname{Var}(\widehat\sigma^2)=\frac{2\sigma^4}{n},
\quad
\boxed{\mathbb P\{|\widehat\sigma^2/\sigma^2-1|>r\}
\le\frac{2}{nr^2}.}                              \tag{H28.8}
\]
The relative sampling requirement is independent of the variance's N^{-3} size *inside the ideal mathematical readout*. Additive detector noise would change this conclusion and is not included.

Choose a sequence of windows epsilon_j tending to zero. For each fixed window, choose N_j large enough that all six normalized real-variance biases in (H28.7) are small, then choose n_j large enough for their sampling errors and the source bound (H28.4) to vanish in probability. On the open set where the reconstructed polarization matrix stays positive and the source mean stays positive, H27's inverse is continuous. The plug-in reconstructed (q(y_0),h) therefore converges in probability to the selected truth. This is **existence of a staged consistent protocol**, without an explicit uniform frequency cost N(epsilon).

## 3. Scope and dependencies

The source sample count grows mildly with spatial resolution because the selected h<1/2 gives gamma<1/(4 pi^2). The constants can depend strongly on the metric, bump and location. This model assumes independent identical state preparations and exact field/source readouts; no amplifier noise, detector response, destructive measurement protocol, simultaneous incompatible-channel readout, rod fluctuations or backreaction is modeled. One can use separate ensembles for the two channels.

- [H16](../native-3d-smooth-wick-source/THEOREM.md): positive source, second moment and logarithmic kernel bound.
- [H26](../native-local-shape-tomography/THEOREM.md): iterated angular variance symbol.
- [H27](../native-two-channel-metric-reconstruction/THEOREM.md): continuous algebraic local inverse from shape and source-volume data.

Review the gamma coefficient, centered-bump bias, three-dimensional diagonal integrability, factor two in Gaussian sample variance, and order of limits. Analytic statistical control with finite regressions, not an experimentally certified gravity measurement.
