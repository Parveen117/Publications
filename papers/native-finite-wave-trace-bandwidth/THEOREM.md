# QG-H212 — An exact bandwidth obstruction for the electrovac trace

H211 extends any analytic, marked H199 trace locally into the two-direction R36 leading equation. Finite native waves can fit every prescribed finite jet. Here one accessible Gram derivative separates those finite fits from exact agreement on an open patch, even in the vacuum calibration. The distinction has a quantitative Fourier signature.

## 1. A local observable with an exact obstruction

Retain H199's actual labels \(u,v\), \(0<|a|,|b|<1/2\), the affine observation slice of H211 and the fixed real Gram adapter. Let \(x=a\sin u,\ y=b\sin v\) denote the two incident area increments from H206. For real finite calibrations \(p,q\), put \(\nu=p/\sqrt2\) and \(h(z)=\cos(\nu z)-\sqrt2 q\sin(\nu z)\). H210's off-diagonal first transverse response gives, on a neighborhood of the crossing,
\[
 F(u):=b^{-1}\partial_vG_{12}(u,0)=
 \sqrt{1+a\sin u}\ h(a\sin u).                         \tag{H212.1}
\]
The positive square root is chosen on the real axis. This formula also follows by transporting \(((G_y)_{12}/\sqrt{1+x},\sqrt{2(1+x)}(\beta_y)_2)\) as a two-component rotation of frequency \(\nu\) along the first incoming axis, with initial value \((1,\sqrt2 q)\).

**Theorem.** No finite superposition of R36 leading plane waves, with real spatial frequencies, can have the H199 Gram on an open neighborhood of the marked corner under this readout and affine slice. In fact, no candidate for which \(b^{-1}\partial_vG_{12}(u,0)\) extends to an entire function of complex \(u\) can reproduce even (H212.1) as a real germ.

**Proof.** A finite mode and its first transverse derivative on the slice and axis are finite sums of exponentials of affine functions of \(u\). Their products and sums are entire. For complex preparations with a Hermitian Gram on the real axis the analytic continuation of a conjugated factor is \(\overline{f(\bar u)}\), which is likewise entire. This observation requires a fixed linear observation and fixed Gram map.

Suppose an entire function \(T\) agrees with (H212.1) near zero. The identity theorem implies the global identity
\[
 T(u)^2=(1+a\sin u)\,h(a\sin u)^2 .                     \tag{H212.2}
\]
Set \(A=|a|\) and \(s=\operatorname{arcosh}(1/A)>0\). At
\(u_*=-\operatorname{sgn}(a)\pi/2+i s\), the factor \(1+a\sin u\) has a simple zero. Its derivative is nonzero since \(|a|<1\). The function \(h\) is entire and \(h(0)=1\). Write \(k\) for the order of its zero at \(-1\), taking \(k=0\) for a nonzero value. When \(\nu=0\), \(h=1\); otherwise \(h^2+(h'/\nu)^2=1+2q^2\) and each zero is simple. The right side of (H212.2) therefore has odd vanishing order \(1+2k\), either one or three. The square of a holomorphic function has even vanishing order. This contradiction proves the result. It also excludes a candidate holomorphic throughout any full strip \(|\Im u|<s+\delta\), \(\delta>0\). ∎

The proof uses complex continuation to distinguish real analytic germs. It does not require either spacetime or an experiment to reach a complex event. It applies to each fixed preparation, with no uniform cutoff imposed across preparations. A nonlinear or position-dependent observation would need a new analyticity analysis.

## 2. How a finite harmonic approximation approaches the axial signal

Continue the right side of (H212.1) periodically along the whole real axis as a scalar function. This use of the explicit axis formula makes no assumption about a global electrovac interaction region. Let \(E_N\) be its best uniform approximation error by trigonometric polynomials with integer harmonics \(|n|\le N\) in the original label \(u\). Put
\[
 r=e^{-s}=\frac{A}{1+\sqrt{1-A^2}},\qquad \alpha=k+\tfrac12 .
\]
Then for each fixed \(a,p,q\)
\[
 \boxed{\quad E_N=\Theta_{a,p,q}\!\big(r^N N^{-\alpha-1}\big),
 \qquad \lim_{N\to\infty} E_N^{1/N}=r .\quad}          \tag{H212.3}
\]
The constants in the two-sided comparison are positive and can depend on the calibration. In particular no uniform comparison across a change in \(k\) is asserted. The cutoff in (H212.3) belongs to the scalar axial readout. A two-dimensional preparation has a different frequency budget.

**Proof.** Translate the phase to \(u=-\operatorname{sgn}(a)\pi/2+\theta\), so \(a\sin u=-A\cos\theta\). Set \(w=e^{i\theta}\), \(c=1/(1+r^2)\), and write \(h(z)=(1+z)^k g(z)\), where \(g\) is entire and \(g(-1)\ne0\). The factorization
\[
 1-A\cos\theta=c(1-rw)(1-r/w)
\]
gives the shifted axial signal on the unit circle as \((1-rw)^\alpha B(w)\), with
\[
 B(w)=c^\alpha(1-r/w)^\alpha
       g\!\left(-A(w+w^{-1})/2\right).
\]
Take the powers with their binomial branches. The product has the required positive branch on the circle. \(B\) is holomorphic for \(|w|>r\), including a neighborhood of \(1/r\), and
\[
 B(1/r)=(\sqrt{1-A^2})^\alpha g(-1)\ne0 .
\]
Let \(B_j\) be its Laurent coefficients. The coefficient \(d_m\) of \((1-rw)^\alpha\) is zero for \(m<0\) and satisfies
\[
 d_m=r^m\frac{\Gamma(m-\alpha)}{\Gamma(-\alpha)\Gamma(m+1)}
 \sim \frac{r^m m^{-\alpha-1}}{\Gamma(-\alpha)}
\]
by the binomial formula and Stirling's ratio. Thus the \(n\)-th coefficient of the shifted response is \(\sum_{j\le n} B_j d_{n-j}\). In the sum for \(j\le n/2\), division by \(r^n n^{-\alpha-1}\) leaves terms dominated by a constant times \(|B_j|r^{-j}\). These are summable by absolute Laurent convergence at \(1/r\). For \(n/2<j\le n\) use \(|d_{n-j}|\le C r^{n-j}\). Cauchy's estimate on any circle of radius \(R>1/r\) bounds \(|B_j|r^{-j}\) by a constant times \((Rr)^{-j}\), so this part tends to zero even after multiplication by \(n^{\alpha+1}\). It follows that the coefficient satisfies
\[
 \widehat F_n^{\,\rm shifted}\sim
 \frac{B(1/r)}{\Gamma(-\alpha)}r^n n^{-\alpha-1}.
\]
The phase translation preserves its absolute value. A lower bound for \(E_N\) is \(|\widehat F_{N+1}|\), by subtracting any degree-\(N\) polynomial and taking that Fourier coefficient. The absolute tail \(2\sum_{n>N}|\widehat F_n|\) bounds \(E_N\) from above by Fourier truncation. These estimates give (H212.3). ∎

For H204's \(a=b=1/4,\ p=1,\ q=-1/2\), \(r=4-\sqrt{15}\) and \(k=0\). Indeed on the sharp family \(pq=-1/2\), \(0<|p|\le1\), one has
\[
 h(-1)=\cos\nu-\frac{\sin\nu}{2\nu}\ge 1-\frac{\nu^2}{2}-\frac12\ge\frac14.
\]
Hence this explicit spin-carrying example has the rate \(\Theta((4-\sqrt{15})^N N^{-3/2})\).

H211's local analytic solution and its finite-jet interpolation remain available. H212 diagnoses the exact whole-germ finite-spectrum gate. In an experiment one can measure finite-accuracy data on a finite interval; the whole-period asymptotic here supplies neither a universal interval error bound nor a way to distinguish arbitrarily accurate finite fits using finite-precision data. Selecting a native preparation and establishing the coupled quantum constraints remain open.

[Sources and exact controls](SOURCE_MAP.md)
