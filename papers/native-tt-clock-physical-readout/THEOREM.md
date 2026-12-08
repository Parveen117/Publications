# QG-H65 — A positive finite-resolution TT readout in the volume-clock sector

8 December 2026. H61 supplied a positive expanding-volume physical Hilbert space for a selected one-mode integrated quadratic constraint, but left a physical amplitude/momentum readout unspecified. RMG and RPM demonstrate how a declared positive instrument can act on an already reduced space. Here we build such an instrument for H61's **own** weighted space, quantify its resolution and give a same-amplitude/different-momentum witness. No actual apparatus, native EMK source map or local quantum Einstein observable is claimed.

## 1. H65-T1: transport from the group-averaged physical space

In H61's declared \(\hbar_{\rm eff}=1\) tangent units, fix \(\Omega=|k|/(4\kappa_g)>0\), \(\lambda_n=(2n+1)\Omega\), and normalized oscillator Hermite functions \(\phi_n(a)\). The selected expanding branch is

\[
 \mathcal H_{\rm exp}
 =\left\{A:\sum_{n\ge0}\frac{|A_n|^2}{2\sqrt{\lambda_n}}<\infty\right\},
 \quad [U(\tau)A]_n=e^{-i\tau\sqrt{\lambda_n}}A_n.
                                                               \tag{H65.1}
\]

Its exact unitary identification with ordinary amplitude wavefunctions is

\[
 J:\mathcal H_{\rm exp}\longrightarrow L^2(\mathbb R,da),
 \qquad JA=\sum_{n\ge0}\frac{A_n}{\sqrt{2\sqrt{\lambda_n}}}\phi_n(a).
                                                               \tag{H65.2}
\]

The factor in (H65.2) is required by the group-averaging shell Jacobian; using raw \(A_n\) as ordinary normalized oscillator coefficients would give wrong probabilities. In the \(J\) representation, \(a\) is multiplication and \(b=-i\partial_a\) is its self-adjoint conjugate on the standard domain. These are *selected reduced* variables, not independently calibrated metric and normal-momentum detectors.

## 2. H65-T2: normalized joint POVM and instrument

For real outcome labels \((u,v)\), select normalized Gaussian coherent vectors

\[
 \chi_{u,v}(a)=\left(\frac{\Omega}{\pi}\right)^{1/4}
       \exp\left[-\frac{\Omega}{2}(a-u)^2+i v a\right].
                                                               \tag{H65.3}
\]

For a Borel outcome set \(B\subset\mathbb R^2\), define on the **physical** space

\[
 E(B)=J^*\left[\int_B|\chi_{u,v}\rangle\langle\chi_{u,v}|
                         \frac{du\,dv}{2\pi}\right]J.
                                                               \tag{H65.4}
\]

The integral is weak. Integrating \(v\) in its kernel gives \(\delta(a-a')\); integrating \(u\) then gives \(\int(\Omega/\pi)^{1/2}e^{-\Omega(a-u)^2}du=1\). Hence \(E\) is countably additive, positive, \(0\le E(B)\le I\), and \(E(\mathbb R^2)=I\). The analysis map \((VA)(u,v)=\langle\chi_{u,v},JA\rangle\) is an isometry into \(L^2(du\,dv/(2\pi))\), with \(E(B)=V^*1_BV\). This proves normalization on the H61 physical completion, not merely on an auxiliary kinematic \(L^2\).

The selected rank-one Kraus density

\[
 K_{u,v}=J^*|\chi_{u,v}\rangle\langle\chi_{u,v}|J,\qquad
 \mathcal I_B(\rho)=\int_B K_{u,v}\rho K_{u,v}\frac{du\,dv}{2\pi}
                                                               \tag{H65.5}
\]

is a completely positive instrument for trace-class physical states. Since \(K_{u,v}^2=K_{u,v}\), \(\int K_{u,v}^*K_{u,v}\,du\,dv/(2\pi)=I\) weakly, so the total instrument preserves trace. At selected clock value \(\tau\), conjugate both effects and Kraus densities by \(U(\tau)\): \(E_\tau(B)=U(\tau)^*E(B)U(\tau)\). This is a relational readout in the **one global constraint** model. The square-root oscillator evolution generally does not keep a coherent state coherent; the conjugation, not a guessed moving Gaussian center, defines its later effects.

## 3. H65-T3: exact resolution and a momentum-sensitive witness

The \(u\) marginal is a sharp amplitude distribution convolved with \(N(0,1/(2\Omega))\). The \(v\) marginal is the sharp conjugate-momentum distribution convolved with \(N(0,\Omega/2)\). Thus on states with finite second moments the measurement adds variances \(1/(2\Omega)\) and \(\Omega/2\), whose product is \(1/4\). This is a finite-resolution joint measurement, not a joint sharp spectral measure of noncommuting \(a,b\).

Prepare two **physical** normalized states \(A_\pm=J^*\chi_{u_0,\pm v_0}\) with \(v_0>0\). Their sharp amplitude densities are identical:

\[
 |JA_\pm(a)|^2=\left(\frac{\Omega}{\pi}\right)^{1/2}
                         e^{-\Omega(a-u_0)^2}.
                                                               \tag{H65.6}
\]

Yet their POVM outcome densities are

\[
 p_\pm(u,v)=\frac{|\langle\chi_{u,v},\chi_{u_0,\pm v_0}\rangle|^2}{2\pi}
 =\frac1{2\pi}
    \exp\left[-\frac{\Omega}{2}(u-u_0)^2
              -\frac{(v\mp v_0)^2}{2\Omega}\right].
                                                               \tag{H65.7}
\]

In particular \(v\sim N(\pm v_0,\Omega)\), so

\[
 {\Pr}_+(v>0)-{\Pr}_-(v>0)
   =\operatorname{erf}\left(\frac{v_0}{\sqrt{2\Omega}}\right)>0.
                                                               \tag{H65.8}
\]

Any same-slice observable that is only a function of \(a\) has equal distributions on these states, while the conjugate-sensitive readout distinguishes them. This mathematical control parallels H60's metric-only underdetermination, but both \(A_\pm\) here live in the **selected physical** sector; it does not declare H60's off-shell failing datum physical.

## 4. Native and local boundary

H62 restores translation phase covariance and projects to zero angular momentum. The present direct \(a,b\) readout belongs to H61's **marked fixed-cosine** chart; it does not automatically descend to H62's radial gauge-invariant space. H63's one leading nonconstant-lapse commutator and H64's cubic mode-projection failure likewise remain unresolved by any POVM on the global H61 branch.

The EMK tensor/cut geometry may offer a more native carrier, and H24 rods could conditionally register spatial metric on two calibrated slices. A physical EMK adapter must still specify typed transport, cut/return and clock statistics that yield signed normal momentum, preserve relevant spatial covariance, and pass local bracket/mode-product gates. The positive instrument above is a concrete target probability law, not evidence that the existing EMK response invariant or a one-dimensional material instrument already realizes it. [Source map](SOURCE_MAP.md).
