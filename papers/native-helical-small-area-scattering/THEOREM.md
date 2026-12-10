# H243. Incoming shape packets and their spatial spin phase at small helical area

In H233–H234 the transverse metric has eigenvalues \(\rho e^{\pm r}\), where \(r\) is the hyperbolic shape radius. Put \(t=-\log\rho\), so that \(t\to+\infty\) approaches small area. In the specified quantum theory **both eigenvalues tend to zero in probability** for every normalized physical packet. On explicit incoming scattering channels the exponents of contraction have distributions determined by a free radial velocity \(0<v<1\). On those same states, the spatial-circle spin phase approaches normalized Haar measure on the unit circle, independently of that velocity and of a fixed polarization analyzer. The statements refer to the internal area clock of this helical sector.

## 1. Energy monotonicity and the boundary in shape radius

Fix H234's nonzero winding \(k\), \(\eta=\hbar/(2\pi)>0\), \(\kappa>0\), longitudinal momentum \(\lambda=p_{\log A}\ne0\), and any allowed finite even occupation \(n\). Use H234's invariant radial Hilbert space and Friedrichs realization at the pole. If \(U_\lambda\) is its propagator in \(u=\log\rho\), define \(G(t,s)=U_\lambda(-t,-s)\). A solution satisfies
\[
 i\eta\partial_t\psi=H(t)\psi,\qquad
 H(t)=\lambda/2+B_n(-t)/\lambda .
\]
The direction of the area clock in this equation fixes the velocity signs below. Write \(B_n(-t)=T+V_M(t)+V_h(t)\), where \(T=-\eta^2\Delta_{\rm H}/2\) restricted to the invariant space,
\[
 V_M(t)={e^{-t}\eta|k|\over2\kappa}[d\Gamma_n(S)+\cosh r],\qquad
 V_h(t)={k^2 e^{-2t}\over2\kappa^2}\sinh^2 r .
\]
All three forms are nonnegative. Let \(E(t)=b_{-t}[\psi(t)]\) for the form \(b_u\) of \(B_n(u)\). For strong initial data in the operator domain,
\[
 E(t)+\int_0^t\langle V_M(s)+2V_h(s)\rangle_{\psi(s)}\,ds=E(0).
 \tag{1}
\]
Indeed \(B_n(-t)\) commutes with the instantaneous generator on its domain and \(\partial_t b_{-t}=-V_M-2V_h\) as forms. To justify the chain rule, write the form increment at times \(s,t\) as the real part of two Hilbert pairings of \(\psi(t)-\psi(s)\) with \(B_n(-t)\psi(t),B_n(-s)\psi(s)\), plus the mixed-form difference \((b_{-t}-b_{-s})(\psi(t),\psi(s))\). H234's common-domain evolution is continuous in form norm and its strong solutions have continuous \(B_n(-t)\psi(t)\). Dividing by \(t-s\) gives the identity. Approximation by operator-domain data in form norm extends (1) to all finite initial form-energy data. On bounded time intervals the common form propagator is bounded in form norm, and the two potential forms are bounded there in that norm.

There is a strict boundary statement for any real, fixed offset \(R\):
\[
 \boxed{\quad
 \lim_{t\to\infty}\left\|\mathbf1_{\{r\ge t+R\}}G(t,0)\psi_0\right\|=0 .
 \quad}                                                            \tag{2}
\]
For finite energy, (1) first makes the squared norm integrable in \(t\) at large times. For \(r\ge t+R\ge1\), \(e^{-2t}\sinh^2r\ge(1-e^{-2})^2e^{2R}/4\). To infer the pointwise limit, take a smooth \(0\le g\le1\) equal to zero on \(({-}\infty,-1]\) and to one on \([0,\infty)\), and set \(g_t(r)=g(r-t-R)\). The same integrated estimate at offset \(R-1\) makes \(\langle g_t\rangle\) integrable. Its derivative is uniformly bounded for large \(t\):
\[
 \left|{d\over dt}\langle g_t\rangle\right|
 \le \|g'\|_\infty
 \left(\|\psi_0\|^2+{\sqrt{2E(0)}\over|\lambda|}\|\psi_0\|\right).
\]
The explicit clock derivative contributes the first term; the kinetic commutator contributes the radial current \((\eta/\lambda)\int g_t'\operatorname{Im}\langle\psi,\partial_r\psi\rangle\,d\mu\), and (1) bounds the radial kinetic norm. For large \(t\) the multiplier is constant near the pole. One may prove the estimate for operator-domain data and pass to form-domain data by the same approximation. A nonnegative, integrable Lipschitz function on a half-line tends to zero. Thus (2) holds first on the form domain and then, by the uniform projection norm and time unitarity, on the whole Hilbert space.

The same conclusion follows by dominated convergence on H237's physical direct integral with measure \(d\lambda/|\lambda|\), summed over all invariant even blocks. No uniform lower cutoff in \(|\lambda|\) or finite total expected energy is needed for this probability limit. It implies \(\Pr(r/t>1+\epsilon)\to0\) for every \(\epsilon>0\). Since \(\rho e^r=e^{r-t}\) and (2) holds at every fixed offset, the larger transverse metric eigenvalue tends to zero in probability. The smaller eigenvalue satisfies \(\rho e^{-r}\le e^{-t}\). For finite initial form energy, (1) also bounds the second moment of the larger eigenvalue uniformly since \(e^{r-t}=2e^{-t}\sinh r+e^{-r-t}\). Uniform integrability and (2) give convergence of its moments of every order strictly between zero and two to zero. These are statements about area-clock measurements of metric coefficients. Rates exactly at \(r/t\to1\) with \(t-r\to\infty\) are not excluded by (2).

## 2. Isometric incoming channels at every subcritical speed band

Pass from the invariant radial measure \(2\pi\sinh r\,dr\) to \(dr\) by \(Jf=\sqrt{2\pi\sinh r}\,f\). In the principal-axis occupation basis of H234 write \(L\) for its dimensionless rotation generator and \(D=n_1-n_2\). On smooth sections supported in \(r>0\), the exact flattened operator is
\[
 \begin{split}
 JB_n(-t)J^\dagger={}&-\tfrac12\eta^2\partial_r^2+\tfrac18\eta^2
 +{\eta^2(L^2-I)\over8\sinh^2r}\\
 &+{\eta |k|e^{-t}\over2\kappa}[(n+1)\cosh r+D\sinh r]
 +{k^2e^{-2t}\over2\kappa^2}\sinh^2r .
 \end{split}                                                        \tag{3}
\]
The term \(-I\) is produced by the radial measure change. The Friedrichs condition at \(r=0\) is inherited from H234. The comparison vectors used below vanish near the pole.

On the full real line take the scalar dispersion
\[
 \epsilon_\lambda(p)=\lambda/2+(p^2/2+\eta^2/8)/\lambda,
 \qquad v=\epsilon'_\lambda(p)=p/\lambda .
\]
For a vector-valued amplitude \(a(p)\) define the unitary free packet
\[
 h_t(r)=(2\pi\eta)^{-1/2}\int
 e^{i(pr-t\epsilon_\lambda(p))/\eta}a(p)\,dp .
\]
Let \(\mathcal A_{\lambda n}=L^2(\{p:0<p/\lambda<1\},dp;\operatorname{Sym}^n\mathbb C^2)\). Both signs of \(\lambda\) occur. Positive escaping speed uses \(p\) of the same sign as \(\lambda\). There is an isometry \(\Omega_{\lambda n}:\mathcal A_{\lambda n}\to\mathcal K_{\lambda n}^{\rm inv}\) with the actual norm asymptote
\[
 \lim_{t\to\infty}
 \big\|JG(t,0)\Omega_{\lambda n}a-h_t|_{r>0}\big\|_{L^2(dr)}=0 .
                                                                    \tag{4}
\]
Consequently any compactly supported speed law strictly inside \((0,1)\) with a square-integrable momentum amplitude and a chosen allowed finite polarization vector can be prepared as an incoming channel. The upper speed bound \(1\) in \(r/|\log\rho|\) is optimal.

To prove (4), begin with smooth compact momentum amplitudes in that open band. Take \(\chi\in C_c^\infty((0,1))\), equal to one near their velocity support, with \(\operatorname{supp}\chi\subset[\alpha,\beta]\subset(0,1)\). Choose its transition regions separated from that support. Put \(f_t=\chi(r/t)h_t|_{r>0}\) for \(t\ge1\); these comparison data are smooth compactly supported in \(r>0\). On the complement of any velocity neighborhood, repeated integration by parts in \(p\) gives, for \(j=0,1\) and every \(N\),
\[
 |\partial_r^j h_t(r)|\le C_{jN}(1+t+|r|)^{-N}.
\]
Indeed the phase derivative is \((r-tp/\lambda)/\eta\), with magnitude at least \(c(t+|r|)\) there. In particular the discarded full-line mass and all transition-region cutoff terms decay faster than any inverse power of \(t\).

On the support of \(f_t\), the three nonconstant potential terms in (3) have norms bounded for large \(t\) by a constant depending on the block and parameters times
\[
 e^{-2\alpha t}+e^{-(1-\beta)t}+e^{-2(1-\beta)t}.
\]
The commutator of the free second derivative with the cutoff involves \(\chi'\partial_r h_t/t\) and \(\chi''h_t/t^2\), and \(\partial_t\chi(r/t)=-(r/t^2)\chi'(r/t)\). Their \(L^2\) norms are integrable by the preceding nonstationary estimate. Thus the residual \((i\eta\partial_t-JH(t)J^\dagger)f_t\) has integrable norm. Differentiating \(G(0,t)J^\dagger f_t\) on each compact clock interval and integrating the error proves that its norm limit \(\Omega_{\lambda n}a\) exists. Unitarity gives (4) and \(\|\Omega_{\lambda n}a\|=\|a\|\). Different cutoffs equal to one near the velocity support give the same limit; a common cutoff proves linearity on these smooth amplitudes. Isometry and density extend (4) to \(\mathcal A_{\lambda n}\). The exact limit can equivalently use \(h_t|_{r>0}\) without the cutoff; the cutoff was needed for the operator-domain estimate.

Summing orthogonal number blocks and integrating in \(\lambda\) gives an isometric channel on the corresponding direct integral. Measurability follows from the last cutoff-independent limit along integer \(t\), since the free multipliers, half-line restriction and H234 propagators are measurable. Dominated convergence gives the direct-integral counterpart of (4). Explicit uniform error rates are only used on each fixed smooth packet. The construction proves neither surjectivity of these wave operators nor the fate of separate threshold channels at speeds zero and one.

## 3. Joint speed, polarization and wrapped spin

For normalized data in the image of (4), write \(\langle\cdot\rangle_t\) for measurement after propagation to \(u=-t\). Use H235's intrinsic spin phase \(W(r)=e^{-2\pi i k(\cosh r-1)}\) and a fixed bounded matrix \(M\) on the allowed polarization space, expressed in the principal-axis frame. At \(r>0\), conjugation by \(e^{-i\phi L/2}\) gives its residual-gauge-invariant realization; for even \(n\) it is single valued. The pole has zero measure. For every bounded continuous \(q\) on the real line and continuous \(F\) on the circle,
\[
 \boxed{\ 
 \lim_{t\to\infty}\langle q(r/t)F(W(r))M\rangle_t =
 \left(\int_{S^1} F(z)\,d\mu_{\rm Haar}(z)\right)
 \int q(p/\lambda)\langle a(p),M a(p)\rangle\,dp .
 \ }                                                               \tag{5}
\]
The polarization can stay correlated with the speed through \(a(p)\). Formula (5) gives uniform spin phase conditionally on their joint measurements in this limit. In particular, the negative logarithms of the larger and smaller transverse eigenvalues, divided by \(t\), have limiting laws \(1-v\) and \(1+v\), respectively.

For the zeroth Fourier moment \(F=1\), use (4) and the full-line free packet. For \(q(x)=e^{izx}\), its free expectation is the momentum integral with translated amplitude \(a(p-\eta z/t)\) and phase
\[
 \exp\!\left\{it[\epsilon_\lambda(p)-\epsilon_\lambda(p-\eta z/t)]/\eta\right\}.
\]
It tends to the desired \(e^{izp/\lambda}\) moment. Smooth compact data, their velocity concentration and approximation by finite sums of exponentials on compact velocity intervals give the claim for bounded continuous \(q\). The same proof works with the constant matrix \(M\).

For a nonzero integer Fourier moment \(F(W)=W^m\), return to compact velocity data and the cutoff \(f_t\) above. The phase in \(W^m\) has derivative \(-2\pi mk\sinh r\). On \(\alpha t\le r\le\beta t\) the reciprocal of its derivative and the derivative of that reciprocal have absolute value at most \(C_{m,k}e^{-\alpha t}\). For smooth \(q\) on this interval of velocities the amplitude
\[
 A_t(r)= q(r/t)\langle f_t(r),M f_t(r)\rangle
\]
has uniformly bounded \(L^1\) norm and first derivative \(L^1\) norm. Indeed the free \(L^2\) norms of \(h_t,\partial_r h_t\) are fixed by the compact momentum data and the cutoff has bounded derivative. One integration by parts in \(r\) now bounds the nonzero free moment by \(C e^{-\alpha t}\). Norm comparison (4) transfers its zero limit to the interacting solution. Approximation of \(q\) on the compact velocity interval, trigonometric approximation of \(F\) on the circle, and density of the smooth momentum data give (5). For a direct integral of channel states, the right side is also integrated in the H237 measure and summed over the occupied blocks, using bounded analyzers. A measurement of a single packet at a fixed finite clock can have a nonuniform phase.

## 4. The large-area phase for every physical state

Return to the increasing area clock \(u=\log\rho\) and write \(E(u)=b_u[\psi(u)]\) on a normalized fixed \(n,\lambda\) fiber. The signs in (1) reverse, so \(E'=\langle V_M+2V_h\rangle\), where here the potential coefficients grow with \(\rho\). A virial estimate gives, for fixed initial \(s\) and finite initial form energy,
\[
 E(u)\le C_{n,\lambda,\eta,E(s)} e^{u-s},\qquad
 \sup_{u\ge s}\rho\,\langle\sinh^2 r\rangle_u<\infty .            \tag{6}
\]
The constants can be taken locally uniform on a compact nonzero \(\lambda\) band at bounded occupation and initial energy.

Use the smooth radial function \(f=\log\cosh r\) on the full hyperbolic shape plane, \(Y=\nabla f=\tanh r\,\partial_r\), and its symmetric first-order generator
\[
 A=-i\eta(Y\cdot\nabla+\Delta f/2).
\]
It preserves the compact symmetry. The Hessian of \(f\) has radial and angular eigenvalues \(\operatorname{sech}^2r\) and \(1\). Also \(\Delta f=1+\operatorname{sech}^2r\) and \(\Delta^2f=2\operatorname{sech}^2r-6\operatorname{sech}^4r\). On smooth compact sections, integration by parts gives the kinetic term in \((i/\eta)[B,A]\) as the real form
\[
 K[\psi]=\eta^2\int\!\operatorname{Hess}f(\nabla\overline\psi,\nabla\psi)
       -{\eta^2\over4}\int (\Delta^2 f)|\psi|^2
       \le 2\langle T\rangle+\eta^2 .
\]
Both integrals use hyperbolic volume and the polarization inner product. The potential term is \(-Y(V_M+V_h)\). The area-clock generator is \(-\lambda/2-B(u)/\lambda\). Therefore
\[
 \lambda {d\over du}\langle A\rangle_u
     =-K[\psi]+\langle YV_M+2V_h\rangle,\qquad YV_h=2V_h.          \tag{7}
\]

For the domain justification, let \(S_h\) be pullback by the complete flow of \(Y\) times the square root of its volume Jacobian. The radial flow sends \(\sinh r\) to \(e^h\sinh r\), keeping the angle. Its uniformly bounded derivative for bounded \(h\) follows from the bounded Hessian of \(f\); the Jacobian and its logarithmic gradient are bounded there by the bounded \(\Delta f,\nabla\Delta f\) and the flow derivative. Thus these unitaries act continuously on the common form domain \(H^1\cap D(\sinh r)\), by density of compact sections and the explicit weight transformation. This gives the self-adjoint flow generator with \(S_h=e^{ihA/\eta}\); all form vectors lie in \(D(A)\) since \(Y\) and \(\Delta f\) are bounded. The commutator form \(Q=K-YV_M-YV_h\) is continuous on that form domain. Indeed the kinetic coefficients are bounded and the potential derivatives have at most \(C(1+\sinh^2r)\) growth, locally uniformly in the clock.

More explicitly, the difference \(b_u(S_h z,S_h w)-b_u(z,w)\) is the integral from zero to \(h\) of \(Q(S_a z,S_a w)\), by differentiation first on the compact core and then by form continuity. Use the bounded operators \(A_h=\eta(S_h-S_{-h})/(2ih)\) in the integrated evolution of \(\langle A_h\rangle\) on strong solutions. The commutator for \(S_h\) uses the preceding difference at \((z,w)=(S_{-h}\psi,\psi)\). After division by \(h\) it tends to \(Q(\psi,\psi)\); the negative-step term has the same limit. The difference quotients are uniformly form-bounded on compact clock intervals and \(A_h\psi\to A\psi\) in Hilbert norm on the form domain. Passing to the limit gives the integrated (7), then approximation in initial form norm extends it to finite-energy solutions. This argument uses the smooth global shape plane and introduces no boundary form at the radial pole.

For normalized data \(|\langle A\rangle|\le\eta\|\nabla\psi\|\le\sqrt{2E}\). In the principal frame,
\[
 YV_M={\rho\eta|k|\over2\kappa}
        [(n+1)\sinh^2r/\cosh r+D\sinh r]
       \ \ge\ -{n\eta|k|\over2\kappa}\rho\sinh r .
\]
Consequently \(-\langle YV_M\rangle\le (n\eta/\sqrt2)\sqrt E\) by the positive \(V_h\) term. Put \(F=E-\lambda\langle A\rangle/2\). Equations (1) with the reversed clock and (7) give
\[
 F'=\langle V_M+V_h-YV_M/2\rangle+K/2
 \le E+C_n\sqrt E+C,\qquad |F-E|\le |\lambda|\sqrt{E/2}.
\]
Taking \(L=F+1+\lambda^2/4\) gives \(L\ge1+E/2\) and \(E\le L+|\lambda|\sqrt L\). Hence \((\sqrt L)'\le \sqrt L/2+C_{n,\lambda,\eta}\). Integration gives (6), since \(E\ge k^2\rho^2\langle\sinh^2r\rangle/(2\kappa^2)\).

In particular \(r\to0\) in probability at large area. The lifted angle satisfies \(|\Theta|=2\pi|k|(\cosh r-1)\le\pi|k|\sinh^2r\). Thus \(\rho|\Theta|\) has bounded expectation for these finite-energy data. On each fiber \(\|(W-I)\psi(u)\|\to0\) because \(|W-1|^2\le2|\Theta|\). Density then gives this norm limit on the entire fiber; boundedness and dominated convergence extend it over both longitudinal branches and all even blocks. The clock-conditioned spin observable of H237 therefore converges strongly to the identity on the physical Hilbert space as \(\rho\to\infty\). On **the same incoming preparations** described by (4), its small-area spectral distribution tends to Haar measure by (5), whereas its large-area distribution tends to a point mass at \(1\). H239 identifies a specific scaled exponential law on its asymptotically prepared ground channel. The present bound establishes concentration for general physical data and leaves their individual scaled laws open.

The speed unit in (2)–(5) is shape radius per unit logarithmic transverse area. The result uses the positive helical gradient potential, H234's specific constraint and the marked spatial circle. It concerns asymptotic quantum metric and spin distributions in the reduced sector; proper-time singularities, arbitrary local constraints and a derivation of the Einstein–Maxwell dynamics from the native flow remain separate questions.

[Sources and exact controls](SOURCE_MAP.md)
