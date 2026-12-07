# QG-H4 — Material-flow calibration of the noisy density readout

7 December 2026. Written LMD configuration-marginal continuation of QG-H1–H3. It addresses the non-rigid material-coordinate mismatch identified in the frozen common-parent theorem, without asserting covariance of its *full* \((u,v)\) POVM.

## 1. The mismatch and a transported calibration family

Fix \(0<h<1/2\), a smooth orientation-preserving circle diffeomorphism \(g\) with \(g'>0\), and the LMD Gaussian vacuum coupling
\[
s,\xi\ {\rm independent}\ N(0,hC),\quad u=s+\xi.
\]
For a field distribution \(f\) define \(F_g^a f=f\circ g+a\log g'\); all pullbacks and Wick limits use the regularization-uniqueness convention of LMD-T3/T4. The physical density transforms purely as a material density at \(a_h=1+h/2\), while the raw detector's covariance parameter \(2h\) requires \(a_{2h}=1+h\). Applying \(a_h\) to \(u\) instead yields the explicit \((g')^{-h/2}\) defect in the common parent.

Define the *family* of transformed physical and noise fields by
\[
s^g=F_g^{1+h/2}s,\qquad
\xi^g=\xi\circ g+\frac h2\log g',\qquad
u^g=s^g+\xi^g=F_g^{1+h}u.                         \tag{H4.1}
\]
The transformed noise is independent of \(s^g\), Gaussian with mean \((h/2)\log g'\) and transported covariance \(hC(gz,gw)\). Its affine drift is *unique among* \(\xi\circ g+b\log g'\) if both the physical source and the raw detector are to obey their density pullback laws. This changes the detector calibration with the material chart; it is not a claim that the original fixed, centred noise apparatus is invariant under every \(g\).

## 2. H4-T1: simultaneous source and raw-detector calibration

Let \(M_h(s,dz)\) be the physical positive Wick source and \(\widehat M_{2h}(u,dz)\) the positive raw detector Wick measure. LMD-T4 at parameters \(h\) and \(2h\) gives, for each fixed \(g\), almost surely
\[
M_h(s^g)=g^*M_h(s),\qquad
\widehat M_{2h}(u^g)=g^*\widehat M_{2h}(u).          \tag{H4.2}
\]
The pullback convention is \((g^*M)(B)=M(g(B))\). The identities hold for the measure-valued limits, not by exponentiating a pointwise log field.

The inherited conditional calibration is \(\mathbb E_\xi[\widehat M_{2h}(u,w)\mid s]=M_h(s,w)\). Because the transformed coupling in (H4.1) is invertible and preserves independence, (H4.2) implies for any bounded nonnegative window \(w\)
\[
\boxed{\mathbb E_{\xi^g}[\widehat M_{2h}(u^g,w)\mid s^g]
       =M_h(s^g,w).}                               \tag{H4.3}
\]
The equality extends to bounded signed/complex windows by \(L^2\), under the same \(2h<1\) condition. A fixed chart's noise mismatch has been replaced by a covariant *calibration family*; no sharper law of the raw detector is inferred from a first-moment identity.

There is a direct local normalization check. Under the moved-mollifier
convention of LMD-T4, the noise diagonal variance changes by
\(-h\log g'(z)\). The conditional expectation of the raw Wick
exponential therefore gains
\[
\underbrace{\frac h2\log g'}_{\text{noise mean}}
+\underbrace{\frac12(-h\log g')}_{\text{variance change}}=0.
                                                               \tag{H4.3a}
\]
This cancellation is why the transported drift in (H4.1) retains the
physical source's first moment. It also explains why keeping the
original centred noise law in every chart does not pass this check.

For the transported window \(w^g=w\circ g\), the source and measured masses obey
\[
M_h(s^g,w^g)=M_h(s,w),\qquad
\widehat M_{2h}(u^g,w^g)=\widehat M_{2h}(u,w).       \tag{H4.4}
\]
Thus a prescribed physical multiplication pulse \(\exp[-itM_h(w)/h]\) and its transported counterpart have the same configuration-level phase under (H4.1). This does **not** construct a new autonomous time flow or establish the transformation of the conjugate labels \(v\).

*Proof.* LMD-T4 states for any covariance parameter \(r<1\)
\[
M_r(F_g^a f)=(g')^{a-1-r/2}\,g^*M_r(f).
\]
At \(r=h,a=1+h/2\) and \(r=2h,a=1+h\), the exponents vanish, proving (H4.2). The sum in (H4.1) forces the noise drift to be \(h/2\) and shows independence/covariance. Pullback commutes with conditional expectation of positive finite measures: at finite cutoffs use the inherited \(L^2\) calibration, then pass through the same bounded-window \(L^2\) limits. Since \(s^g\) and \(s\) determine each other, conditioning on either gives (H4.3). Integration of pulled-back measures against \(w\circ g\) proves (H4.4). \(\square\)

## 3. H4-T2: the source posterior needs its own cocycle

QG-H2 defined the vacuum source posterior \(M_*(u)=M_{h/2}(u/2)\), in the original chart. The transformed preparation has the *pushed prior* of \(s^g\) and the noise law of \(\xi^g\), rather than the original centred vacuum prior. Consequently the correct transformed conditional estimator is
\[
M_*^g(u^g):=\mathbb E[M_h(s^g)\mid u^g]
           =g^*M_*(u).                             \tag{H4.5}
\]
Because
\[
\frac{u^g}{2}
=F_g^{(1+h)/2}(u/2),
\]
LMD-T4 applied at covariance parameter \(h/2\) yields
\[
M_{h/2}(u^g/2)
  =(g')^{-1/2+h/4}\,g^*M_{h/2}(u/2).
\]
Hence the posterior estimator expressed in the transformed outcome is
\[
\boxed{M_*^g(u^g)
 =(g')^{1/2-h/4}\,M_{h/2}(u^g/2).}                 \tag{H4.6}
\]
The deterministic factor is an exact prior/calibration cocycle. Simply reusing the original \(u/2\) Wick formula in each chart gives a different estimator under a non-rigid flow. The factor is positive and obeys the derivative chain rule under composition of smooth flows.
Indeed \(\log(g\circ k)'=(\log g')\circ k+\log k'\);
both the noise drift and the posterior factor compose in this order.

For \(w^g=w\circ g\), \(M_*^g(u^g,w^g)=M_*(u,w)\); source prediction therefore agrees with the transported physical and detector windows in (H4.4). No claim is made that the first Fourier harmonic itself is invariant when a coordinate chart is changed: one must transport its window, not hold \(e^{2\pi iz}\) fixed.

*Proof.* Given \(u^g=F_g^{1+h}u\), the original outcome \(u\) is recovered; likewise \(s^g\leftrightarrow s\). Conditional expectation of \(g^*M_h(s)\) therefore equals \(g^*\mathbb E[M_h(s)\mid u]\), proving (H4.5). The covariance parameter of \(u/2\) is \(h/2\), so its density-law exponent at \(a=(1+h)/2\) is \((1+h)/2-1-h/4=-1/2+h/4\). Rearranging proves (H4.6). \(\square\)

## 4. H4-T3: transport the smoothing kernel

For the positive circle heat kernel \(k_\ell\), \(\ell>0\), define the coarse measured density in the original chart by \(\widehat\rho_\ell(z)=(k_\ell*\widehat M_{2h})(z)\). A chart-transported smoothing is
\[
\widehat\rho_\ell^g(z)
:=g'(z)\widehat\rho_\ell(g(z))
=\int g'(z)\,k_\ell(g(z)-g(y))\,\widehat M_{2h}(u^g,dy).
                                                               \tag{H4.7}
\]
This is a positive smooth density with the same total mass. It obeys the exact pullback \(\widehat\rho_\ell^g(z)\,dz=g^*(\widehat\rho_\ell(z)\,dz)\). A fixed translation-invariant \(k_\ell(z-y)\) in both charts would not give this for a general non-rigid \(g\). Formula (H4.7) transports the *calibration kernel* and uses every detector outcome; it neither removes the fixed-\(h\), \(\ell\to0\) domain issue nor defines a quantum spacetime metric.

## 5. Scope and next gate

H4 constructs a configuration-marginal material-flow calibration family and its prior-aware source posterior for each fixed smooth \(g\). It closes the explicit \(a_h\) versus \(a_{2h}\) normalization mismatch at the level of positive density measures and transported windows. The group-compatible affine drift and smoothing kernel are specified.

The selected coherent parent does not automatically become a single \(g\)-invariant \((u,v)\) POVM. Its conjugate-label transformation, physical unitary intertwining, simultaneous laws under the nonuniform source pulse, fixed-resolution and coframe domains, and a local apparatus remain separate gates. No 3+1 gravitational dynamics, spacetime curvature or experimental result is claimed.

## Dependencies

- [Frozen LMD density law](../native-logarithmic-material-density/THEOREM.md), T3/T4: positive Wick measure, material-flow weight and moved-mollifier uniqueness.
- [Frozen LMD common parent](../native-lmd-common-parent/THEOREM.md), sections 1–2 and 8: noisy \(u=s+\xi\), calibration, the non-rigid mismatch (23).
- [QG-H2](../native-lmd-joint-response/THEOREM.md), source posterior conditional expectation.
- [QG-H3](../native-lmd-raw-shape-response/THEOREM.md), distinction between raw and posterior harmonic readings.

Written analytic derivation; no numerical, certificate or hardware validation is asserted.
