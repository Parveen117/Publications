# H224. The dynamical shape momentum and the cost of changing the Maxwell vacuum

In H222's matter chart the electric coefficient becomes constant by using a shape-dependent transverse frame. When the shape is itself dynamical, both of its gravitational momenta change. In the spatial shift their corrections cancel the matter connection exactly. In a fixed free Maxwell Fock space even a spatially constant change of shape squeezes infinitely many modes. For constant shapes one obtains an exact finite-cutoff vacuum overlap and momentum covariance. For smooth spatially varying shapes the asymptotic density of squared creation amplitudes is the spatial mean of the hyperbolic cosine of their shape distance minus one.

## 1. An exact coupled canonical chart

Use H170's smooth marked circle, positive longitudinal metric component \(A\), transverse Gram \(G=\rho S\), \(\rho>0\), \(\det S=1\), and transverse Maxwell potential and momentum \(a,\pi\). Write \(\ell=\log\rho\). In H189's upper half-plane variables use \(\chi\in\mathbb R, v=e^{-2s}>0\). The lower-triangular factor
\[
 E=\begin{pmatrix}e^s&0\\ \chi e^s&e^{-s}\end{pmatrix},
 \qquad S=EE^{\mathsf T}
\]
is the inverse transpose of H189's displayed orthonormal frame. Together \(s,\chi\) cover the entire marked positive unimodular shape plane. Set \(q=(s,\chi)\) and
\[
 a=eEb,\qquad \pi=e^{-1}E^{-\mathsf T}p,\qquad
 \Gamma_i=E^{-1}\partial_iE,\quad
 F_i=p^{\mathsf T}\Gamma_i b,\qquad i=s,\chi,
 \quad e>0.
\]
Explicitly \(\Gamma_s=\operatorname{diag}(1,-1)\) and \((\Gamma_\chi)_{21}=e^{2s}\) with other entries zero. Use \(\Pi_A\) for the momentum of \(A\). Denote the old shape momenta by \(P_i=\operatorname{tr}(P\partial_iG)\) with H170's symmetric tensor \(P=(P^{ab})\), and put \(P_\ell=\operatorname{tr}(PG)\). Then
\[
 \pi^{\mathsf T}\delta a=p^{\mathsf T}\delta b+F_i\delta q^i,
 \qquad \mathcal P_i=P_i+F_i .                                      \tag{1}
\]
Repeated shape indices in products are summed. The canonical one-form is unchanged in \((A,\ell,q,b;\Pi_A,P_\ell,\mathcal P,p)\), including variations of both shape coordinates. For example the apparent curvature of the two shifted momenta vanishes in their canonical action: for \(D(B)=p^{\mathsf T}Bb\), \(\{D(B),D(C)\}=D([B,C])\), and \(\partial_i\Gamma_j-\partial_j\Gamma_i+[\Gamma_i,\Gamma_j]=0\). Thus \(\{\mathcal P_i-F_i,\mathcal P_j-F_j\}=0\) in the new canonical variables. This identity concerns the full matrix frame.

For the densitized lapse \(N\) of H222, the **full** constraint density is
\[
 \begin{split}
 c={2\kappa\over\rho}
 \left[{(A\Pi_A)^2\over2}-A\Pi_A P_\ell+
       {(\mathcal P_s-F_s)^2\over8}
       +{e^{-4s}(\mathcal P_\chi-F_\chi)^2\over2}\right]
 -{A\rho\over2\kappa}R^{(3)}
 +\tfrac12\left[|p|^2+|b'+\Gamma_i q^{i\prime} b|^2\right],\\
 D[\xi]=\int \left\{\xi[\Pi_A A'+P_\ell\ell'
      +\mathcal P_i q^{i\prime}+p^{\mathsf T}b']
      +2A\Pi_A\xi'\right\}\,dx .                               \tag{2}
 \end{split}
\]
Here \(C[N]=\int Nc\,dx\) and \(R^{(3)}\) is H170.3, evaluated on the original metric as a function of the new shape. To verify the gravitational coefficients put \(X=\rho E^{\mathsf T}PE\). The two transverse contractions in H170.4 are \(T=\operatorname{tr}X=P_\ell\) and \(U=\operatorname{tr}X^2\), with \(P_s=2(X_{11}-X_{22})\) and \(P_\chi=2e^{2s}X_{12}\). Substitution gives the first line of (2). For the shift, the extra \(F_i q^{i\prime}\) from \(\pi^{\mathsf T}a'\) cancels the one from expressing \(P_iq^{i\prime}\) in (1). Consequently the continuum off-shell Poisson brackets are exactly H222.1 in this canonical chart. This argument does not commute a nonlinear coordinate transformation with projection to a finite Fourier band.

There is a separate consistency test for setting \(\chi=P_\chi=0\) in the original geometric variables. At such data the gravitational \(\chi\)-force is zero (the purely geometric sector is invariant under reflecting the second transverse coordinate). At zero shift the Maxwell contribution gives
\[
 \dot P_\chi=-N e^{2s}\left(e^2\pi_1\pi_2-e^{-2}a'_1a'_2\right).   \tag{3}
\]
Indeed, \(\partial_\chi S\) on the diagonal chart has only the two off-diagonal entries \(e^{2s}\), and \(\partial_\chi S^{-1}\) has the corresponding negatives. Arbitrary two-polarization data can leave the diagonal chart immediately in momentum. In the one-polarization sector \(a_2=\pi_2=0\), the reflection fixes the matter data as well, so the diagonal truncation is consistent there. Equation (3) permits other data with zero instantaneous forcing; preservation along a full evolution needs its own proof. In the new variables the geometric condition \(P_\chi=0\) is \(\mathcal P_\chi=F_\chi\).

## 2. Two constant shapes give inequivalent uniform squeezes in one Fock space

Fix two positive constant shapes \(S_j=E_j E_j^{\mathsf T}\), \(j=0,1\), each of determinant one. Keep \(A\), the matter coupling and the marked circle fixed. Removing the common coupling, the relative configuration matrix is \(L=E_0^{-1}E_1\). Its conjugate momentum matrix is \(L^{-\mathsf T}\). Write its singular values as \(e^t,e^{-t}\), \(t\ge0\). They obey
\[
 2\cosh(2t)=\operatorname{tr}(S_0^{-1}S_1).
\]
Orthogonal factors preserve the two-polarization isotropic vacuum. Use H209's real sine/cosine oscillators for the nonzero harmonics \(1,\dots,K\), with frequency \(n\) in the normalized variables. Treat the finite-dimensional zero mode separately. Each frequency contributes two independent spatial basis functions, each carrying the two polarizations. For a single oscillator the normalized Gaussian overlap under a configuration dilation \(e^t\) is \((\cosh t)^{-1/2}\), by Gaussian integration. Its creation coefficient in the transformed annihilation operator has magnitude \(\sinh t\); the inverse dilation changes its sign. Therefore the overlap amplitude and the mean old particle number in the new vacuum are exactly
\[
 \boxed{\quad
 |\langle0_0^{(K)}|0_1^{(K)}\rangle|
 =(\cosh t)^{-2K}
 =\left({4\over2+\operatorname{tr}(S_0^{-1}S_1)}\right)^K,
 \qquad \langle\mathcal N_0\rangle_{0_1}=4K\sinh^2t .\quad}       \tag{4}
\]
At distinct shapes \(t>0\). No unitary in this **single fixed** infinite free Maxwell vacuum representation implements this modewise linear transformation. To see why, the image of the vacuum would have the pure squeezed-vacuum marginal on each finite group of oscillators. A vector with a pure marginal factors across that group. For a test vector with the ordinary vacuum beyond some finite band \(M\), Cauchy–Schwarz bounds its overlap with the proposed normalized vector by its norm times \((\cosh t)^{-2(K-M)}\) for every \(K>M\). Hence it is orthogonal to the dense union of such tests. This proves the claim directly and gives the constant-shape instance of Shale's implementability criterion. A divergent mean particle number alone would not prove nonexistence of a Fock vector.

For mode-dependent singular parameters \(t_n\) with independent real canonical transformations of this same type, the phase-normalized finite squeezed vacua converge in the reference incomplete tensor product exactly when \(\sum_n\log\cosh t_n<\infty\), equivalently \(\sum_n t_n^2<\infty\). This follows by applying the same overlap product to every tail and using \(\log\cosh t\sim t^2/2\) at zero. When the sum is finite, products of the finite implementing transformations and of their inverses converge strongly on the dense set of finite excitations, where only the vacuum tail is new. Thus this criterion also suffices for the modewise implementation. A high-frequency taper changes the original spatially local uniform frame prescription.

## 3. The required momentum corrections see the full shape metric

For a spatially uniform shape variation let \(\widehat F_i^{(K)}\) be the Weyl ordering of the integrated correction \(\int p^{\mathsf T}\Gamma_i b\,dx\) on the nonzero modes through harmonic \(K\). On the reference Gaussian in the current adapted variables its symmetric covariance is
\[
 \boxed{\quad
 \operatorname{Cov}_0(\widehat F_i^{(K)},\widehat F_j^{(K)})
 =K\hbar^2\operatorname{tr}(\operatorname{sym}\Gamma_i\operatorname{sym}\Gamma_j)
 ={K\hbar^2\over4}\operatorname{tr}(S^{-1}\partial_i S\,S^{-1}\partial_j S).
 \quad}                                                        \tag{5}
\]
For one real spatial oscillator with two polarization coordinates \(b\), the Weyl generator of \(p^{\mathsf T}B b\) is \(-i\hbar[(Bb)\cdot\nabla+\operatorname{tr}B/2]\). Acting on its Gaussian it multiplies by \(i[n b^{\mathsf T}\operatorname{sym}B\,b-\hbar\operatorname{tr}B/2]\). The centered Gaussian quadratic covariance is \(\hbar^2\operatorname{tr}(\operatorname{sym}B\operatorname{sym}C)/2\). There are \(2K\) independent real spatial oscillators; each generator has zero mean. Finally \(\partial_i S=E(\Gamma_i+\Gamma_i^{\mathsf T})E^{\mathsf T}\), giving the invariant trace in (5). In the chosen coordinates the matrix divided by \(K\hbar^2\) is \(\operatorname{diag}(2,e^{4s}/2)\). Under \(E\mapsto EO(q)\) an orthogonal frame change adds a skew term to \(\Gamma_i\) and rotates its symmetric part, leaving (5) unchanged.

Every nonzero shape tangent therefore makes the norm of its Weyl correction applied to this vacuum grow at least as a positive constant times \(\sqrt K\). Subtracting a scalar changes the mean while preserving (5). Already a spatially constant anisotropy requires new representation choices if the coupled change of variables is to be unitary at infinite cutoff. In particular, on an ordinary fixed-fiber product \(L^2(dq)\otimes\mathcal F_0\), a unitary commuting with all bounded multiplication operators in the homogeneous shape \(q\) acts pointwise by fiber unitaries (by the spectral resolution of scalar multiplication). It cannot implement the required nontrivial constant-shape squeeze for almost every shape in a set of positive measure. This statement assumes a single reference Maxwell Fock representation and the same geometry observable on both sides.

Equations (4)–(5) are vacuum and domain tests for the matter part of a proposed canonical quantization. They use homogeneous background comparisons or homogeneous tangents, not a claim that arbitrary spatial Maxwell excitations preserve homogeneous geometry under time evolution. Representations that vary with geometry, a different regularization, or a coupled gravitational contribution require fresh domain and constraint analysis. The finite-dimensional positive-metric spaces in H213 use a different construction.

## 4. Smooth shape changes have an exact density of ultraviolet squeezing

Let \(S_0(x),S_1(x)\) be any two smooth positive unimodular shapes on the same marked \(2\pi\)-circle, with a common coupling \(e\). Choose smooth periodic oriented factors \(S_j=E_j E_j^T\), for example the triangular factors in section 1. At the same physical \((a,\pi)\) the two adapted pairs satisfy \(b_0=T b_1,\ p_0=T^{-T}p_1\) with \(T=E_0^{-1}E_1\). The comparison fixes these physical variables and uses the same free oscillator prescription in each adapted frame.

In the complexified spatial Fourier basis \(e^{inx}/\sqrt{2\pi}\), \(n\in\mathbb Z\), set \(\omega_n=\max(1,|n|)\) and let \(\Lambda e_n=\omega_n e_n\). The assigned zero-mode width is only a finite-dimensional Schrödinger reference convention. The theorem counts nonzero modes. Changing that width affects bounded finite-rank terms, even when a nonconstant transformation mixes the zero mode with other modes. Use the one-particle coordinate \(u=(\Lambda^{1/2}b+i\Lambda^{-1/2}p)/\sqrt{2\hbar}\). For real two-component fields, complex conjugation \(\mathsf C\) sends Fourier mode \(n\) to \(-n\) and conjugates its coefficient. The antilinear part of the canonical change is \(B\mathsf C\), with
\[
 B=\tfrac12(\Lambda^{1/2}M_T\Lambda^{-1/2}
             -\Lambda^{-1/2}M_{T^{-T}}\Lambda^{1/2}),
 \qquad D(x)=\tfrac12(T(x)-T(x)^{-T}),                 \tag{6}
\]
where \(M_F\) denotes multiplication by \(F(x)\). With \(P_K\) the projection to \(0<|n|\le K\) in both polarizations,
\[
 \boxed{\ 
 \lim_{K\to\infty}\frac{\|P_K B P_K\|_{\rm HS}^2}{2K}
 =\frac1{2\pi}\int_0^{2\pi}\|D(x)\|_F^2\,dx
 =\frac1{2\pi}\int_0^{2\pi}
     [\cosh d_{\rm sh}(S_0(x),S_1(x))-1]\,dx .\ }        \tag{7}
\]
Here \(d_{\rm sh}\) is the distance of H187's marked hyperbolic shape metric. Equation (7) is the density of squared creation amplitudes in the compressed full transformation. A cut-down multiplication matrix need not itself be the configuration block of a canonically matched Fourier truncation with the cut-down momentum matrix. The same limit holds if the input restriction on \(B\) is omitted.

**Fourier proof.** Use \(\widehat F_k=(2\pi)^{-1}\int F(x)e^{-ikx}\,dx\). After removing the conjugation, the \((m,n)\) entry of \(B\) is half of
\[
 \sqrt{\omega_m/\omega_n}\,\widehat T_{m-n}
 -
 \sqrt{\omega_n/\omega_m}\,\widehat{T^{-T}}_{m-n}.
\]
In particular the actual creation block uses \(m+n\) when its input is indexed *before* conjugation. The projection commutes with \(\mathsf C\), so the Hilbert–Schmidt sums are the same. The inequality \(|\omega_{n+k}-\omega_n|\le|k|\) gives
\[
 |\sqrt{\omega_{n+k}/\omega_n}-1|\le |k|/\omega_n ,
 \qquad |\sqrt{\omega_n/\omega_{n+k}}-1|\le |k|/\omega_{n+k}.
\]
Consequently \(B=M_D+R\), with \(R\) Hilbert–Schmidt: the squared remainder is bounded by
\[
 \tfrac12\left(\sum_n\omega_n^{-2}\right)
 \sum_k k^2\big(\|\widehat T_k\|_F^2+
                    \|\widehat{T^{-T}}_k\|_F^2\big)<\infty .
\]
For \(I_K=\{n:0<|n|\le K\}\), put \(c_K(k)=\#\{n\in I_K:n+k\in I_K\}\). For each fixed \(k\), \(c_K(k)/(2K)\to1\) and the ratio is at most one. Thus \((2K)^{-1}\|P_KM_DP_K\|_{\rm HS}^2=\sum_k[c_K(k)/(2K)]\|\widehat D_k\|_F^2\) tends to the Parseval integral. For \(P_KM_D\) without an input restriction the formula has ratio one exactly. The Hilbert–Schmidt remainder contributes a bounded squared norm, and its cross term with the compressed multiplier is \(O(\sqrt K)\). This proves the first equality in (7).

Pointwise, \(\|D\|_F^2=[\operatorname{tr}(T^TT)+\operatorname{tr}((T^TT)^{-1})-4]/4=\operatorname{tr}(S_0^{-1}S_1)/2-1\); a determinant-one positive two-dimensional matrix and its inverse have equal traces. This also proves invariance under independent smooth periodic orthogonal changes of the two factors. To see the distance normalization, the congruence isometries of H187 take the first shape to \(I\) and diagonalize the second as \(\operatorname{diag}(e^d,e^{-d})\) with \(d\ge0\). In the upper half-plane these are points on a vertical geodesic separated by hyperbolic length \(d\). Therefore the trace is \(2\cosh d\), proving (7).

**Representation and multiplicity.** Smooth invertible multipliers give bounded symplectic maps on the real \(H^{1/2}\oplus H^{-1/2}\) phase space. Shale's bosonic implementability criterion requires and suffices that the antilinear block be Hilbert–Schmidt. A difference of smooth shapes at any point makes the integral in (7) positive. If the shapes agree, \(T\) is orthogonal everywhere, \(D=0\) and the remainder proof gives implementability, including spatially varying orthogonal frame changes. Thus this particular identification within the prescribed free representations is implementable exactly for identical marked shape fields. The denominator \(2K\) counts spatial basis functions: \(K\) cosines and \(K\) sines, or equivalently the complexified \(\pm n\) basis. The Frobenius trace already counts both polarizations, so there are \(4K\) real oscillators. For constant shapes the integral equals \(2\sinh^2t\) and the unnormalized sum is precisely the \(4K\sinh^2t\) of (4).

**Nonconstant exact control.** Take \(S_0=I\), \(E_1=\left(\begin{smallmatrix}1&0\\\lambda\cos x&1\end{smallmatrix}\right)\) and \(S_1=E_1E_1^T\), with real \(\lambda\). Here \(D=(\lambda\cos x/2)\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\); (7) gives \(\lambda^2/4\). The only nonzero entries of \(B\) connect \(m=n\pm1\). Their squared Frobenius norms are \(\lambda^2(\omega_m/\omega_n+\omega_n/\omega_m)/16\). Between retained nonzero modes each positive adjacent pair occurs in both directions and on both signs. Hence for every \(K\ge1\),
\[
 \|P_K B P_K\|_{\rm HS}^2
 =\frac{\lambda^2}4\sum_{n=1}^{K-1}
   \left(2+\frac1{n(n+1)}\right)
 =\frac{\lambda^2}4\left(2K-1-\frac1K\right).             \tag{8}
\]
This quantifies mixing at a genuinely varying shape. It leaves open a construction of gravity–matter constraints on a physical representation varying with the geometry.

[Sources and exact controls](SOURCE_MAP.md)
