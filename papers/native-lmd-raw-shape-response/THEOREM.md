# QG-H3 — Raw-shape response at weak coupling

7 December 2026. Written continuation of QG-H1/H2 in the selected LMD common-parent detector. This is a new result about the *raw measured* first harmonic, not a second physical source or a claim about spacetime gravity.

## Carrier, question and exact coefficient

Under the vacuum, the same noisy configuration label \(u\) has covariance \(2hK\), \(0<h<1/2\). With \(M_{\rm raw}\) the Wick measure of \(u\) at parameter \(2h\), and \(M_*\) the physical-source posterior measure of \(u/2\) at parameter \(h/2\), write
\[
J_{\rm raw}=M_{\rm raw}(1),\quad L_{\rm raw}=M_{\rm raw}(e^{2\pi iz}),\quad
Z_{\rm raw}=L_{\rm raw}/J_{\rm raw},\quad L_*=M_*(e^{2\pi iz}).
\]
Both measures live on the *same Gaussian outcome*; their marginal exact joint-law auxiliaries must not be made independent or identified samplewise.

QG-H2 gave, for \(g_{\rm raw,\beta}(u)=\operatorname{Re}(e^{-i\beta}Z_{\rm raw})\), the exact one-outcome pulse response
\[
\operatorname{Cov}_{U_t1}(g_{\rm raw,\beta}(u),v_0)
 =\frac{te}{2}\,C(h),\quad
C(h):=\mathbb E[Z_{\rm raw}\overline{L_*}]\in\mathbb R.  \tag{H3.1}
\]
Rotation removes the uniform-source term and the dependence on \(\beta\); reflection makes \(C(h)\) real. The response is zero at \(e=0\) or \(t=0\).

## H3-T1: exact cross numerator and controlled denominator

For \(0<h\le1/24\), define
\[
I(r)=e^r\frac{\Gamma(1-r)}{\Gamma(1-r/2)^2},\quad
I_1(r)=I(r)\frac{r}{2-r},\quad A=I(1/2),\quad B=I_1(1/2)=A/3,
\]
\[
N_4=
\left[e^{10/12}\Gamma(1-1/24)^4\Gamma(1+1/6)\right]^{1/4},
\qquad C_0=24\sqrt6\,B\sqrt{A-1}\,N_4.                 \tag{H3.2}
\]
These constants come from established LMD moments and the credited circular total-mass law; no fitted constant is introduced.

Then
\[
\boxed{\left|C(h)-I_1(h)\right|\le C_0h^{3/2}.}       \tag{H3.3}
\]
In particular,
\[
\operatorname{Cov}_{U_t1}(g_{\rm raw,\beta},v_0)
 =te\left(\frac h4+O(h^{3/2})\right)\quad(h\downarrow0), \tag{H3.4}
\]
with a uniform explicit error for \(h\le1/24\) obtained by combining (H3.3) with the displayed gamma formula. As \(I_1(h)>h/2\), the coefficient \(C(h)\) is strictly positive whenever
\[
0<h<\min\{1/24,(2C_0)^{-2}\}.                         \tag{H3.5}
\]
Thus the raw detector shape does respond with the sign of \(te\) on this *explicit weak-coupling interval*. No sign or closed coefficient is asserted for the full \(0<h<1/2\) range. The posterior estimator's exact \(teh/8\) coefficient in H2 is a distinct object.

*Proof of the cross numerator.* At a common finite cutoff, Gaussian Wick multiplication gives
\[
\mathbb E[L_{{\rm raw},N}\overline{L_{*,N}}]
=\int_0^1e^{2\pi ix}e^{hK_N(x)}\,dx.
\]
The cross contraction is \(1\cdot(1/2)\cdot(2hK_N)=hK_N\). Cauchy–Schwarz and the individual \(L^2\) martingale limits pass the equality to the continuum. The resulting Fourier integral is precisely \(I_1(h)=I(h)h/(2-h)\) from the pinned circular source law. In particular \(I_1(h)=h/2+O(h^2)\).

*Proof of the denominator remainder.* Write
\[
C(h)-I_1(h)
=\mathbb E[L_{\rm raw}\overline{L_*}
                 (J_{\rm raw}^{-1}-1)].
\]
Hölder gives
\[
|C(h)-I_1(h)|
\le\|L_{\rm raw}\|_4\|L_*\|_4
    \|J_{\rm raw}-1\|_4\|J_{\rm raw}^{-1}\|_4.         \tag{H3.6}
\]
Here is a uniform \(L^4\) bound that makes (H3.6) quantitative. For a Wick harmonic or centred mass at covariance \(r\), decompose its finite cutoff into homogeneous Gaussian chaoses \(F_m\), \(m\ge1\), with \(\|F_m\|_2^2=a_mr^m\). The standard Gaussian hypercontractive estimate is \(\|F_m\|_4\le3^{m/2}\|F_m\|_2\). Cauchy–Schwarz at comparison parameter \(q=1/2\) gives, when \(r\le1/12\),
\[
\|F(r)\|_4
\le\left(\sum_{m\ge1}a_mq^m\right)^{1/2}
    \left(\sum_{m\ge1}(3r/q)^m\right)^{1/2}
\le \sqrt{12r}\left(\sum_{m\ge1}a_mq^m\right)^{1/2}.
                                                               \tag{H3.7}
\]
The second-moment sum is \(B\) for the first harmonic and \(A-1\) for centred mass. Since the raw parameter is \(r=2h\) and the posterior parameter is \(r=h/2\), (H3.7) yields
\[
\|L_{\rm raw}\|_4\le\sqrt{24Bh},\quad
\|L_*\|_4\le\sqrt{6Bh},\quad
\|J_{\rm raw}-1\|_4\le\sqrt{24(A-1)h}.               \tag{H3.8}
\]
The same-\(V\) exact mass representation, with \(\alpha=r/2\), gives for any \(p>0\)
\[
\mathbb E J_r^{-p}
=e^{(p^2+p)r/2}\Gamma(1-r/2)^p\Gamma(1+pr/2).
                                                               \tag{H3.9}
\]
For \(r=2h\le1/12\), its fourth-root at \(p=4\) is at most \(N_4\): the logarithmic derivative of the fourth moment is \(10+2[\psi(1+2r)-\psi(1-r/2)]>0\), since the digamma function is increasing. Multiply (H3.8) and \(N_4\) in (H3.6): \(\sqrt{24\cdot6\cdot24}=24\sqrt6\), proving (H3.3). Finally \(I(h)\ge1\), so \(I_1(h)>h/2\); (H3.3) proves (H3.5). \(\square\)

## What is and is not closed

This calculation removes the leading-order ambiguity left by H2 for the *raw* first-harmonic/conjugate-label response and gives a rigorous (conservative) positive-sign interval. It uses the same POVM outcome, the actual physical source pulse, an external exact circular chaos law and a standard Gaussian chaos \(L^4\) inequality. It does not turn raw detector noise into physical source fluctuations. Neither the proof's small-\(h\) interval nor \(h\) itself is a measured gravitational constant. The full-range sign, exact \(C(h)\), non-rigid material covariance, nonlinear coframe domain, native \(\lambda\)-lift and physical 3+1 gravitational dynamics remain open.

## Audit dependencies

- QG-H1 bounded raw detector harmonic; QG-H2 exact same-outcome joint response and source posterior.
- Frozen LMD common-parent covariance, Wick \(L^2\) martingale and \(h<1/2\) domain.
- Credited Chhaibi–Najnudel circular mass–first-harmonic law for \(I_1(r)\) and the inverse-mass moment (H3.9).
- Gaussian Wiener-chaos hypercontractivity \(\|F_m\|_4\le3^{m/2}\|F_m\|_2\), for example Equation (2.3) in *Quantitative CLTs for the PAM driven by colored noises*, Electron. J. Probab. 27 (2022), article 120, DOI 10.1214/22-EJP847.

This is a written analytic deduction, not a numerical or experimental certification.
