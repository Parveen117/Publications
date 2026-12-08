# QG-H61 — Coupled TT/volume perturbative constraint and a positive clock sector

8 December 2026. H60 showed that one linearly allowed TT wave on a flat compact torus has positive second-order integrated Einstein constraint and cannot be kept with zero homogeneous volume momentum. Here the standing wave also carries its canonical TT momentum. We explicitly solve the **classical local constraints through order two** and then quantize the resulting **single integrated quadratic constraint as a selected finite-mode model**. The oscillator and group-averaging methods are established. Neither this construction nor its positive physical space establishes the full 3+1 quantum constraint algebra. No Yang–Mills assumption enters.

## 1. H61-T1: canonical tangent chart and quadratic constraint

Use H59's smooth vacuum ADM data with coupling \(\kappa_g>0\), \(\Lambda=0\) on the unit-coordinate-volume marked flat \(T^3\); let \(k=2\pi n\), \(n\) a nonzero integer, and \(c(x)=\cos(kx)\) along \(x=x_1\). To first order take

\[
 q_{ij}=\delta_{ij}+\epsilon[\sigma\delta_{ij}
                 +a\operatorname{diag}(0,c,-c)_{ij}]+O(\epsilon^2),
 \quad
 \pi^{ij}=\epsilon[s\delta^{ij}
                 +b\operatorname{diag}(0,c,-c)^{ij}]+O(\epsilon^2).
                                                               \tag{H61.1}
\]

The real \(\sigma,a,s,b\) are first-order tangent coordinates. The cosine fixes an origin on the marked torus; a translation-covariant mode chart would retain its sine partner. Both first-order constraints vanish for every such datum. Since \(\int_0^1c^2dx=1/2\), the integrated ADM one-form at quadratic tangent order is

\[
 \int\pi^{ij}\delta q_{ij}d^3x
 =\epsilon^2(3s\,\delta\sigma+b\,\delta a)+O(\epsilon^3).
                                                               \tag{H61.2}
\]

After **declaring division by the common \(\epsilon^2\) factor in the tangent action**, define \(Q_0=\sqrt6\sigma\), \(P_0=3s/\sqrt6=\sqrt{3/2}s\). Thus \(\{Q_0,P_0\}=\{a,b\}=1\) in this *rescaled tangent model*. In the unrescaled ADM theory the prefactor instead affects the effective action quantum; identifying \(\hbar_{\rm eff}=1\) with a physical Planck scale is an additional choice, not a result of this expansion.

H60's curvature computation gives the integrated gradient term \(a^2k^2/(8\kappa_g)\). Orthogonality of trace and TT momenta at the flat base gives \(-3\kappa_gs^2+2\kappa_gb^2\). Consequently the coefficient of \(\epsilon^2\) in the integrated unit-lapse Hamiltonian is

\[
 H_2=-3\kappa_gs^2+2\kappa_gb^2+\frac{k^2a^2}{8\kappa_g}
     =2\kappa_g C,\qquad
 \boxed{C=-P_0^2+b^2+\Omega^2a^2},\quad
 \Omega=\frac{|k|}{4\kappa_g}>0.
                                                               \tag{H61.3}
\]

For \(b=0\) this returns H60's \(s^2=a^2k^2/(24\kappa_g^2)\). The unit-lapse tangent equations \(\dot a=4\kappa_gb\), \(\dot b=-ak^2/(4\kappa_g)\) yield \(\ddot a=-k^2a\), while \(\dot Q_0=-4\kappa_gP_0\); hence \(P_0<0\) is the expanding-volume clock orientation. These are equations of the **quadratic tangent action**, not a finite-amplitude Einstein evolution.

## 2. H61-T2: a local classical repair for arbitrary balanced TT data

The single equation \(C=0\) is necessary but not by itself every local constraint. It does, however, have an explicit *order-two* local completion for this standing-mode family. Write \(f=a\cos(kx)\) and choose any \(a,b,s\) satisfying

\[
 -3\kappa_gs^2+2\kappa_gb^2+\frac{a^2k^2}{8\kappa_g}=0,\quad
 \psi(x)=\left(\frac{7a^2}{64}+\frac{\kappa_g^2b^2}{4k^2}\right)\cos(2kx),
 \qquad t=\frac{ab}{4}.
                                                               \tag{H61.4}
\]

Select the smooth finite-\(\epsilon\) data, for sufficiently small \(\epsilon\),

\[
 q=\operatorname{diag}(1,1+\epsilon f,1-\epsilon f)
                   +\epsilon\sigma I+2\epsilon^2\psi I,
 \quad
 \pi^{ij}=\epsilon\operatorname{diag}(s,s+bc,s-bc)
                   +\epsilon^2\operatorname{diag}(t\cos(2kx),0,0).
                                                               \tag{H61.5}
\]

The constant first-order \(\sigma\) contributes no second-order spatial derivative, curvature or momentum-constraint term: its cross with the TT first-order scalar curvature vanishes. At order two the local Hamiltonian density, before the \(\psi\) correction, is

\[
 \mathcal H^{(2)}_{\nabla+\pi}
 =\underbrace{-3\kappa_gs^2+2\kappa_gb^2
                  +\frac{a^2k^2}{8\kappa_g}}_{=0}
 +\left(\frac{7a^2k^2}{8\kappa_g}+2\kappa_gb^2\right)\cos(2kx).
                                                               \tag{H61.6}
\]

The linearized curvature of \(2\psi I\) contributes \(2\psi''/\kappa_g\), the negative of the second term in (H61.6). The \(\pi_2\) correction enters the Hamiltonian only from third order. For the momentum constraint, use the density-covariant identity

\[
 \mathcal D_x=\pi^{jk}\partial_xq_{jk}
                         -2\partial_j(q_{xk}\pi^{jk}).
                                                               \tag{H61.7}
\]

Its order-two coefficient is \(-2ab k\cos(kx)\sin(kx)-2\partial_x[t\cos(2kx)]\), which vanishes for \(t=ab/4\); the other components vanish. Therefore **pointwise**

\[
 \boxed{\mathcal H(q_\epsilon,\pi_\epsilon)=O(\epsilon^3),
        \quad \mathcal D_i(q_\epsilon,\pi_\epsilon)=O(\epsilon^3)}.
                                                               \tag{H61.8}
\]

At \(b=0\) and \(\sigma=0\), (H61.5) is H60's jet. Nothing here proves an exact solution family to all orders near a background with Killing fields, convergence or preservation of this one-mode ansatz by full evolution.

## 3. H61-T3: self-adjoint one-constraint representation

For the **selected rescaled tangent model**, choose action quantum \(\hbar_{\rm eff}=1\), product ordering and \(\mathcal H_{\rm kin}=L^2(\mathbb R_{Q_0}\times\mathbb R_a,dQ_0da)\). Set \(P_0=-i\partial_{Q_0}\), \(b=-i\partial_a\). The closure of the oscillator on Schwartz functions is

\[
 h_{\rm osc}=-\partial_a^2+\Omega^2a^2,\quad
 h_{\rm osc}\phi_n=\lambda_n\phi_n,\quad
 \lambda_n=(2n+1)\Omega>0,\qquad n=0,1,\ldots,
                                                               \tag{H61.9}
\]

with normalized Hermite basis. The quadratic constraint operator is \(\widehat C=-P_0^2+h_{\rm osc}=\partial_{Q_0}^2+h_{\rm osc}\). Fourier transform in \(Q_0\) and Hermite expansion in \(a\) identify it with *maximal real multiplication* by \(-p_0^2+\lambda_n\), on the exact domain

\[
 D(\widehat C)=\left\{f:\sum_n\int_{\mathbb R}
   |-p_0^2+\lambda_n|^2|\widetilde f_n(p_0)|^2dp_0<\infty\right\}.
                                                               \tag{H61.10}
\]

It is self-adjoint. Its quantized constraint is **only** the integrated order-two lapse equation; it represents neither \(H[N(x)]\) for all lapses nor \(D[\xi]\) on a common 3+1 domain. The positive oscillator floor \(\lambda_0=\Omega\) is an ordering property of this selected finite-mode model. Subtracting it by normal ordering changes the constraint and its clock apex; it is not an observed vacuum energy.

## 4. H61-T4: positive group average and expanding clock

Let the test space consist of finite Hermite sums with smooth compactly supported \(p_0\) coefficients, supported away from \(p_0=0\) near the mass shells. The oscillatory group average \(\int ds/(2\pi)\langle f,e^{is\widehat C}g\rangle\) has the positive form

\[
 \mathcal B(f,g)=\sum_{n\geq0}
 \frac{\overline{\widetilde f_n(-\sqrt{\lambda_n})}
                  \widetilde g_n(-\sqrt{\lambda_n})
       +\overline{\widetilde f_n(+\sqrt{\lambda_n})}
                  \widetilde g_n(+\sqrt{\lambda_n})}
             {2\sqrt{\lambda_n}}.
                                                               \tag{H61.11}
\]

Indeed \(\delta(\lambda_n-p_0^2)\) is the sum of the two shell delta functions divided by \(2\sqrt{\lambda_n}\); \(\lambda_0>0\) eliminates a shell apex in this ordering. Quotienting zero-norm tests and completing gives two copies of weighted \(\ell^2\). The \(p_0=-\sqrt{\lambda_n}\) summand has \(\dot Q_0>0\) for positive ADM lapse and is the selected expanding branch

\[
 \boxed{\mathcal H_{\rm exp}=\ell^2\!\left(\mathbb N_0,
                            \frac1{2\sqrt{\lambda_n}}\right)},\quad
 \|A\|_{\rm phys}^2=\sum_n\frac{|A_n|^2}{2\sqrt{\lambda_n}}.
                                                               \tag{H61.12}
\]

Its clock evolution \(U(\tau)A_n=e^{-i\tau\sqrt{\lambda_n}}A_n\) is unitary. The positive self-adjoint generator \(\sqrt{h_{\rm osc}}\) has maximal domain \(\sum_n\sqrt{\lambda_n}|A_n|^2/2<\infty\) in the weighted space. The unitary map \(A_n\mapsto A_n/\sqrt{2\sqrt{\lambda_n}}\) carries it to standard \(\ell^2\); raw coefficients \(A_n\) in \(\sum A_ne^{-i\tau\sqrt{\lambda_n}}\phi_n(a)\) do **not** have unweighted Schrödinger norm. Conditional oscillator position probabilities, if selected, must use this transported normalization. This clock is a first-order *volume tangent*, not a calibrated physical detector or an all-order clock observable.

## 5. Boundary and next decisive gate

The classical second-order local repair and the positive quantum space answer different questions. The former is a constraint jet around a compact flat solution; the latter averages **one** global quadratic equation. No quantum local normal–normal commutator with the H59 structure function has been constructed, and no nonlinear torus Killing charges or cutoff/continuum limit are certified. Quantization does not retroactively prove the jet extends to exact vacuum solutions. Full translation covariance would add the sine mode and impose the relevant spatial constraint, rather than treating a chosen cosine phase as a universal geometry.

The EMK tensor/measurement sources retain typed return and sector data. H21's fixed-field Gaussian Fisher chart is singular in this TT direction; H24's selected rods observe a spatial metric, while the H60 same-metric/different-momentum witness requires an additional normal channel. A native map must specify how its carrier, cut, observer and measurement statistics produce \(a,b,Q_0,P_0\), and preserve the corresponding constraint and probability law. Its absence is an actionable adapter gate, not an argument that only classical ADM geometry is possible. The source distinctions and established precedents appear in the [source map](SOURCE_MAP.md).
