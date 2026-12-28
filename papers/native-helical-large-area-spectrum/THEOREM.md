# H239. Large-area spectrum and the probability law of a spatial spin return

In H234's quantized helical sector the spatial curvature confines the shape as the orbit area grows. This chapter gives the asymptotic law of every fixed instantaneous level at fixed matter occupation. In the ground state the spatial spin return of H235 approaches the identity. Magnifying its angle by the area gives a signed exponential distribution whose scale is independent of the magnitude of the spatial winding.

## 1. The scaled operator

Keep the same marked circle, integer winding \(k\ne0\), \(\kappa>0\), density Planck constant \(\eta=\hbar/(2\pi)\) and the scalar zero-charge sector of H234. Fix an even Maxwell occupation \(n\ge0\). Work with the instantaneous positive operator \(B_n(u)\) in H234.5 at \(\rho=e^u\); no time evolution of its eigenvectors is assumed. Define
\[
 \nu=|k|/\kappa,\qquad m=-L/2,\qquad D=n_1-n_2 .
\]
Here \(L\) is the dimensionless rotation generator on the \((n+1)\)-dimensional polarization space, with eigenvalues \(l=-n,-n+2,\ldots,n\). The associated shape Fourier weights \(m=-l/2\) are integers, and \(D\) is Hermitian with norm at most \(n\). In the equivariant radial representation the unscaled operator is
\[
 B_\rho={\eta^2\over2}\left[-\partial_r^2-\coth r\,\partial_r
                           +{m^2\over\sinh^2r}\right]
 +{\rho\eta\nu\over2}[(n+1)\cosh r+D\sinh r]
 +{\rho^2\nu^2\over2}\sinh^2r .                                      \tag{1}
\]
The angular term is understood spectrally as a finite matrix; it generally fails to commute with \(D\). The domain is inherited from the global Friedrichs realization on the marked shape plane and its rotation-invariant sections.

For \(R=\sqrt\rho\,r\), transform the hyperbolic measure into the Euclidean radial measure \(2\pi R\,dR\) by the unitary
\[
 (T_\rho f)(R)=\rho^{-1/2}\left({\sinh r\over r}\right)^{1/2}
                 f(r)\big|_{r=R/\sqrt\rho}.
\]
The value of the weight at zero is its smooth extension. Denote by \(H_\rho=T_\rho B_\rho T_\rho^{-1}/\rho\) the scaled operator. The limiting comparison operator is
\[
 H_\infty={\eta^2\over2}\left[-\partial_R^2-{1\over R}\partial_R
                   +{m^2\over R^2}\right]+{\nu^2 R^2\over2}
                        +{\eta\nu\over2}(n+1).                         \tag{2}
\]
It is the two-dimensional Euclidean harmonic oscillator, restricted to the indicated angular weights, plus the constant term shown. Its regularity condition at the origin is the one inherited from the Cartesian plane.

**Kinetic comparison.** Before the radial dilation, multiplication by \(\sqrt{\sinh r/r}\) takes the hyperbolic kinetic differential expression to the Euclidean one plus
\[
 G_m(r)=\tfrac14 I+(m^2-\tfrac14 I)
                \big[(\sinh r)^{-2}-r^{-2}\big] .                    \tag{3}
\]
For example, after the further isometry to measure \(dr\), the hyperbolic kinetic potential is \(1/4+(m^2-1/4)/\sinh^2r\) and the Euclidean one is \((m^2-1/4)/r^2\). Their difference is bounded for fixed \(n\): the scalar in brackets tends to \(-1/3\) at zero and to zero at infinity. The radial isometry is smooth and nonvanishing at the pole before dilation. It maps compactly supported smooth equivariant sections onto their Euclidean counterparts using geodesic polar coordinates. Thus the quadratic-form comparison extends by closure with the specified Friedrichs pole condition, including the weight \(m=0\). In \(H_\rho\) the kinetic error is just \(\eta^2G_m(R/\sqrt\rho)/(2\rho)\).

## 2. Spectrum with multiplicity and concentration of the low clusters

Index the eigenvalues of (1) increasingly with multiplicity starting at zero. For each fixed index \(j\), as \(\rho\to\infty\),
\[
 E_j(B_\rho)=\rho\,\Lambda_j+O_{j,n,k,\kappa,\eta}(\sqrt\rho).
                                                                         \tag{4}
\]
Here \(\Lambda_j\) is the ordered list, including repetitions, of
\[
 \boxed{\quad \eta\nu\left[2d+{|l|\over2}+{n+3\over2}\right],
 \qquad d=0,1,2,\ldots,\qquad l=-n,-n+2,\ldots,n .\quad}             \tag{5}
\]
The radial oscillator energy at angular weight \(m\) is \(\eta\nu(2d+|m|+1)\), obtained by separation of the two-dimensional oscillator (or the circular oscillator occupations). Its normalized radial eigenfunctions are polynomial multiples of \(R^{|m|}e^{-\nu R^2/(2\eta)}\). Each polarization weight occurs once. The lowest value in (5) is simple because \(l=0\) occurs once for every even \(n\).

**Lower comparison.** In the unscaled radial potential, complete the square between a fraction \(\delta\) of \(\rho^2\nu^2\sinh^2r/2\) and the possibly negative term \(\rho\eta\nu D\sinh r/2\). With \(0<\delta<1\), this costs at most \(\eta^2 n^2/(8\delta)\). The remaining terms dominate \((1-\delta)\rho^2\nu^2 r^2/2+\rho\eta\nu(n+1)/2\). From (3),
\[
 H_\rho\ge H_{\rm osc}(\nu\sqrt{1-\delta})+
       {\eta\nu(n+1)\over2}
       -{\eta^2 n^2\over8\delta\rho}
       -{\eta^2\sup_r\|G_m(r)\|\over2\rho},
                                                                         \tag{6}
\]
where \(H_{\rm osc}\) excludes the additive constant. The flat comparison form is finite on the transformed form domain. Taking \(\delta=\rho^{-1/2}\) for \(\rho>1\), the min–max principle proves the lower bound to order \(\rho^{-1/2}\) in scaled units.

**Upper comparison and projections.** On any fixed finite span of eigenvectors of (2) there is a constant \(C\) independent of \(\rho\ge1\) such that
\[
 \|(H_\rho-H_\infty)g\|\le C\rho^{-1/2}\|g\| .                        \tag{7}
\]
The Gaussian-polynomial vectors satisfy the transformed operator-domain condition. The extra coefficients grow at most exponentially in \(R\) for each \(\rho\ge1\), preserving square integrability. At the origin they act by bounded multiplication besides the common angular kinetic term. For the norm estimate set \(t=R/\sqrt\rho\). The curvature potential error obeys \(\rho|\sinh^2t-t^2|\le C_1R^4e^{2R}/\rho\); also \(\cosh t-1\le R^2 e^R/(2\rho)\) and \(|\sinh t|\le R e^R/\sqrt\rho\). Gaussian moments bound all these multipliers uniformly on the fixed finite span. Compact cutoffs followed by closure justify using these vectors in the operator and min–max tests. Equations (6)–(7) give (4).

Fix any eigenvalue cluster \(\Lambda\) of (2) and a small interval isolating it from its neighboring limit levels. Its spectral projector \(P_\rho\) for \(H_\rho\) has, for all sufficiently large \(\rho\), the same rank as the projector \(P_\infty\) at \(\Lambda\). Indeed apply (4) to the cluster and the adjacent enumerated eigenvalues; H234 proves discreteness at every \(\rho\). The spectral theorem and the fixed gap outside the interval give \(\|(I-P_\rho)P_\infty\|=O(\rho^{-1/2})\) by (7). For finite-dimensional subspaces of equal rank this is \(\|P_\rho-P_\infty\|\) once smaller than one, by the principal angles between the subspaces. An individual eigenvector inside a degenerate cluster need not have a preferred limit basis.

For moment statements a uniform tail estimate is useful. Every normalized eigenvector in any fixed bounded-energy part of the scaled spectrum satisfies
\[
 \int e^{2aR^2}|g_\rho(R)|^2\,2\pi R\,dR\le C_a                      \tag{8}
\]
for some \(a>0,C_a<\infty\) independent of sufficiently large \(\rho\). To prove this, write \(H_\rho\) as the Euclidean kinetic operator with angular weights and a matrix potential \(V_\rho\) incorporating (3). Completing the square as in (6), now with \(\delta=1/2\), yields \(V_\rho\ge\nu^2 R^2/4-C_2\) uniformly for \(\rho\ge1\). In the eigenvalue form equation test with \(e^{2\varphi}g_\rho\) where \(\varphi=a\min(R^2,M)\). The bounded radial Lipschitz multiplier preserves the form domain. Taking real parts gives the kinetic form of \(e^\varphi g_\rho\) plus the integral of \(V_\rho-E-\eta^2|\varphi'|^2/2\) against its squared amplitude, equal to zero. Choose \(2\eta^2a^2<\nu^2/4\); outside a fixed disk this last multiplier is at least one. On the disk its negative part and \(e^{2\varphi}\) have uniform bounds. Dropping the nonnegative kinetic form and taking \(M\to\infty\) proves (8). Finite cluster superpositions inherit such a bound with a constant depending on their finite rank.

## 3. Ground-state law of the oriented spatial return

H235's spin return around the actual marked spatial circle is multiplication by
\[
 W(r)=e^{i\Theta(r)},\qquad \Theta(r)=-2\pi k(\cosh r-1).
\]
For any normalized fixed-low-cluster state, (1), (4) and positivity of the unflattened kinetic and matter terms give \(\mathbb E[\sinh^2 r]=O(\rho^{-1})\). In particular \(\mathbb E|1-W|\le\pi |k|\mathbb E[\sinh^2 r]=O(\rho^{-1})\). At fixed \(\rho\) this bound applies to instantaneous states with \(\langle B_\rho\rangle=O(\rho)\) as well. The coefficient of the orbital curvature term is essential for this concentration.

For every fixed even \(n\) the instantaneous ground state is simple for sufficiently large \(\rho\) by the cluster result. Its normalized, rescaled wavefunction converges up to phase to the flat ground vector, with single matter rotation weight \(l=0\); its Cartesian probability density is
\[
 {\nu\over\pi\eta}\exp(-\nu R^2/\eta).
\]
Thus \(R^2\) in the limiting state has an exponential distribution of mean \(\eta/\nu\). The multiplication function \(\rho\Theta(R/\sqrt\rho)\) converges locally uniformly to \(-\pi k R^2\). The same statement holds locally for \(\rho\,\operatorname{Arg}W\), where the principal argument is in \((-\pi,\pi]\). Before the first wrap it equals the continuous signed angle; a wrap requires \(r\) greater than or equal to a fixed positive threshold. Estimate (8) bounds the probability of that event by \(C e^{-c\rho}\).

Consequently the scaled signed return has the following characteristic function, with real Fourier argument \(t\):
\[
 \boxed{\quad
 \lim_{\rho\to\infty}
 \left\langle\exp\!\left(it\rho\,\operatorname{Arg} W\right)\right\rangle_{n,0,\rho}
 ={1\over 1+i\pi t\,\operatorname{sgn}(k)\eta\kappa} .
 \quad}                                                              \tag{9}
\]
Indeed for the continuous lift its limiting integral is that of \(e^{-it\pi k R^2}\) against the radial exponential law. Norm convergence of the ground projection controls any bounded test, and the multiplier converges on compact sets; the tail bounds permit replacing the lifted angle by the principal argument. For every integer \(j\ge0\) the moments of either scaled angle converge to
\[
 j![-\pi\operatorname{sgn}(k)\eta\kappa]^j .
\]
In fact \(\rho(\cosh(R/\sqrt\rho)-1)\le R^2e^R/2\) uniformly for \(\rho\ge1\), and \(|\operatorname{Arg}W|\le |\Theta|\). Every required power is uniformly integrable by (8); norm convergence on compact sets finishes the moment argument. The two endpoint data in (9) are the spin phase and the known **instantaneous** area. The limit is a probability law of this reduced quantum observable; it is not a lower bound on the ability of a physical detector to resolve an angle of size \(1/\rho\).

The scaled law is the same for the ground state of each fixed even occupation because its leading radial Gaussian is the same. The energies (5) retain the occupation dependence. Equations (4)–(9) use the ordering and invariant sector of H234.

## 4. A normalizable expanding history with the same limiting return law

The instantaneous spectral calculation does not imply that an arbitrary initial state follows its ground state. Here an outgoing condition at large area constructs a specific solution of the coupled H234 constraint, including any fixed even matter occupation. It has the law (9) for bounded characteristic tests at its **actual successive clock readings**.

Fix first the negative clock momentum \(\lambda=p_X<0\), and set \(h=-1/\lambda\). Write \(U_\lambda(u,v)\) for H234's unitary on the invariant block of number \(n\). On the common flat radial Hilbert space used above define, for \(\rho,\sigma>0\),
\[
 \mathcal U_\lambda(\rho,\sigma)
 =T_\rho U_\lambda(\log\rho,\log\sigma)T_\sigma^{-1}.
\]
Differentiating on smooth rapidly decaying test sections gives
\[
 i\eta\partial_\rho f=
 \left[hH_\rho+\rho^{-1}(G_{\rm dil}-\lambda/2)\right]f,
 \qquad G_{\rm dil}=-\tfrac{i\eta}{2}(1+R\partial_R).                \tag{10}
\]
In particular the dilation term is required even at fixed \(\lambda\). It comes from \(\rho\partial_\rho T_\rho=-(1+R\partial_R)T_\rho/2\). Existence of the exact propagator in (10) is inherited from H234 by the displayed two-endpoint unitary change.

Let \(g_0\) be the normalized ground vector of (2) and \(\Lambda_0=\eta\nu(n+3)/2\). On every fixed finite span of oscillator eigenvectors, in Hilbert norm as \(\rho\to\infty\),
\[
 H_\rho=H_\infty+\rho^{-1/2}V_1+\rho^{-1}V_2+O(\rho^{-3/2}),\qquad
 V_1=\eta\nu R D/2,\quad
 V_2=\eta^2(I-m^2)/6+\eta\nu(n+1)R^2/4+\nu^2R^4/6 .                 \tag{11}
\]
For (3), \(G_m(0)=(I-m^2)/3\), and \(G_m(t)-G_m(0)=O_n(t^2)\) globally by smoothness at zero and boundedness elsewhere. In the other terms use
\(\sinh t=t+O(t^3e^t)\), \(\cosh t=1+t^2/2+O(t^4e^t)\), and
\(\sinh^2 t=t^2+t^4/3+O(t^6e^{2t})\) for \(t\ge0\). With \(t=R/\sqrt\rho\) and \(\rho\ge1\), the remainders of (11) applied to a fixed Gaussian-polynomial vector are bounded by \(C\rho^{-3/2}\) by its finite exponential moments. This expansion is used on specified vectors only.

The matter ground polarization here has \(L=0\) and \(m=0\). In the circular basis it has occupations \((n/2,n/2)\); the difference of linear-mode numbers \(D\) transfers one circular quantum to the other mode. Thus \(\langle D\rangle=0\), \(\langle D^2\rangle=n(n+2)/2\), and \(Dg_0\) has only weights \(l=\pm2\), or vanishes for \(n=0\). Multiplication by \(R\) then gives a Euclidean shape mode with \(|m|=1,d=0\). Consequently \(V_1 g_0\) is in the level \(\Lambda_0+\eta\nu\) if nonzero. Let
\[
 g_1=-R Dg_0/2,\qquad
 c_2=\langle g_0,hV_1g_1+(hV_2+G_{\rm dil}-\lambda/2)g_0\rangle
     ={h\eta^2(6-n^2)\over8}-{\lambda\over2}.                       \tag{12}
\]
Indeed \(\langle R^2\rangle=\eta/\nu\), \(\langle R^4\rangle=2(\eta/\nu)^2\) and \(\langle G_{\rm dil}\rangle=0\) on the real radial Gaussian. These give \(\langle V_2\rangle=\eta^2(n+3)/4\) and \(\langle V_1g_1\rangle=-\eta^2 n(n+2)/8\), where the latter denotes pairing with \(g_0\).

Choose \(g_2\perp g_0\) by applying the negative reduced inverse of \(h(H_\infty-\Lambda_0)\) to
\[
 hV_1g_1+(hV_2+G_{\rm dil}-\lambda/2-c_2)g_0 .
\]
This vector is orthogonal to \(g_0\) by (12). All terms have finite oscillator expansions. In particular \(R^2D^2g_0\) has weights \(m=0,\pm2\) with the correct regular powers; the radial dilation of the Gaussian is a quadratic polynomial times the same Gaussian. The positive gap on \(g_0^\perp\) makes the inverse well-defined and leaves a finite sum. Every vector used below lies in the appropriate operator domain at every finite positive \(\rho\).

Use reference area \(\rho_*=1\) and the normalized asymptotic phase convention
\[
 f_{\rm app}(\rho)=
 \exp\!\left[-{i\over\eta}
     \big(h\Lambda_0(\rho-1)+c_2\log\rho\big)\right]
 \left(g_0+\rho^{-1/2}g_1+\rho^{-1}g_2\right).
\]
The bracketed vector need only tend to unit norm at infinity. In (10), the orders \(1,\rho^{-1/2},\rho^{-1}\) cancel by (11)–(12) and the definition of \(g_2\). Its amplitude derivative is \(O(\rho^{-3/2})\) as well. Thus, for \(\rho\ge1\),
\[
 \left\|\big(i\eta\partial_\rho-hH_\rho
       -(G_{\rm dil}-\lambda/2)/\rho\big)f_{\rm app}(\rho)\right\|
         \le C\rho^{-3/2}.                                              \tag{13}
\]
For \(\lambda\) in a compact subinterval of \((-\infty,0)\) one constant suffices: the finite matrix elements, \(h\) and its reciprocal are uniformly bounded there.

The actual solution is obtained from the norm limit
\[
 f_{\rm out}(\rho,\lambda)=\lim_{s\to\infty}
            \mathcal U_\lambda(\rho,s) f_{\rm app}(s).
\]
For \(s_2>s_1\ge1\) integrate (13) between these areas using unitarity. The resulting vectors differ by at most
\(\eta^{-1}\int_{s_1}^{s_2}C t^{-3/2}dt\); their norms tend to one. The same Duhamel estimate gives \(\|f_{\rm out}(\rho,\lambda)-f_{\rm app}(\rho)\|\le2C/(\eta\sqrt\rho)\). To justify differentiation, apply the original H234 propagator to \(T_t^{-1}f_{\rm app}(t)\) on a compact positive-area interval. These sections, their time derivatives and the original constraint generator applied to them vary continuously in Hilbert norm, by Gaussian decay and bounded parameter ranges. The variation-of-constants identity first on operator-domain tests and then by density yields the norm estimate. Composition of \(\mathcal U_\lambda\) gives the exact solution property, extending to all \(u\in\mathbb R\) by H234. Changing the reference point of the phase changes the convention for the asymptotic state.

For a genuine packet choose any smooth amplitude \(a(\lambda)\) supported on such a compact negative band with \(\int (-2\lambda)|a(\lambda)|^2d\lambda=1\). At each \(u=\log\rho\) take the fiber vector \(a(\lambda)T_\rho^{-1}f_{\rm out}(\rho,\lambda)\). Strong continuity at finite endpoint and the uniform Cauchy bound show that these fibers are measurable; the normalized H234 flux is exactly one. The compact band also gives an ordinary square-integrable packet. Along this solution, every bounded continuous test of the scaled principal angle has the same limiting expectation as in the ground state of section 3. In fact after removal of its scalar phase, \(f_{\rm out}\) converges to \(g_0\) in norm as \(O(\rho^{-1/2})\), uniformly on the band. This controls bounded multipliers even when the multiplier depends on \(\rho\), and the limiting ground Gaussian evaluates their characteristic function by (9). The packet's phases may depend on \(\lambda\); the area-labelled spin multiplication acts separately in each fiber. No uniform higher-moment bound was proved for the exact propagated packet, so the all-moments assertion of section 3 is reserved for the instantaneous ground states.

The outgoing condition makes a selection of physical solutions in the reduced constraint, without assigning their law to arbitrary initial states or specifying a laboratory preparation. The prescribed initial flux envelope, fixed even occupation, signed spatial holonomy and area clock control the interpretation.

[Sources and exact controls](SOURCE_MAP.md)
