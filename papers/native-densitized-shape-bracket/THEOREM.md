# QG-H222 — A lapse choice and the metric information an electric–magnetic pair retains

H213 found a nonzero Maxwell kinetic discrepancy under an additive refinement of the full positive metric. Here we ask which part a local change of matter variables could remove. In H170's full transverse chart, a specific density-valued lapse gives classical generators with field-independent bracket coefficients. With the original scalar lapse the longitudinal metric leaves a sharp local residual under every matter-current transformation preserving the shift. The calculation also gives an adapted canonical chart for a spatially varying transverse shape.

## 1. The full classical algebra with a densitized lapse

On the marked circle use H170's \(A>0,G>0\), \(\rho=\sqrt{\det G}\), \(S=G/\rho\), and \(\det S=1\). Write \(H[\alpha]\) for its scalar-lapse generator and \(D[\xi]\) for spatial diffeomorphisms. For a field-independent test coefficient \(N\) of weight \(-1\), put \(C[N]=H[\sqrt A\,N]\). The original and new Hamiltonian constraint densities have the same zero set. Since \(A\) is a covariant spatial metric component, \(\sqrt A\) has spatial density weight one. The resulting density in \(C[N]\) has weight two. For \([f,g]=fg'-gf'\), the smooth off-shell brackets in this reduced representative are
\[
 \{C[N],C[M]\}=D[[N,M]],\quad
 \{D[\xi],C[N]\}=C[[\xi,N]],\quad
 \{D[\xi],D[\eta]\}=D[[\xi,\eta]] .                    \tag{H222.1}
\]
**Proof.** For fixed scalar lapses H170 has the H–H structure function \(1/A\). Inserting \(fN,fM\) with \(f=\sqrt A\) in its fixed-smearing expression gives \(f^2[N,M]/A=[N,M]\). Terms from differentiating the field-dependent \(f\) must also be accounted for. Here \(f\) is ultralocal in \(A\), and H170's momentum dependence is ultralocal. Thus \(\{h(x),f(y)\}\) is proportional to \(\delta(x-y)\), with no derivative of the delta. The two extra cross terms cancel under antisymmetrization in \(N,M\); \(\{f(x),f(y)\}=0\). The mixed bracket follows by integrating the Lie derivative of a density of weight two, with the sign fixed by H170's \(\{D,H\}\) convention. The D–D bracket is unchanged. The symmetry-reduced Gauss density in this potential representative vanishes. ∎

Equivalently, \(L_\pm[\xi]=(D[\xi]\pm C[\xi])/2\) have \(\{L_\pm[f],L_\pm[g]\}=L_\pm[[f,g]]\) and zero mutual bracket, in the same spatial orientation for both copies. This is a statement about classical generator densities. Field-dependent multiplication, its ordering and its domain require separate choices after quantization. A constant structure coefficient here does not remove H196/H202's finite projection defects. Densitized lapses and related chiral decompositions have precedents, including [LNC-1](../native-local-normal-closure/THEOREM.md) in a different canonical sector.

## 2. A sharp local obstruction at fixed scalar lapse

At a spatial point order the matter currents as \(Y=(\pi,a')\in\mathbb R^4\). In H170's ordering of variables,
\[
 h_{\rm m}=\tfrac12Y^{\mathsf T}B(A,S)Y,\qquad
 d_{\rm m}=\tfrac12Y^{\mathsf T}\eta Y,\quad
 B(A,S)=A^{-1/2}\operatorname{diag}(e^2 S,e^{-2} S^{-1}),\quad
 \eta=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
 \tag{H222.2}
\]
Here \(a\) is the transverse potential and the fixed \(e^2>0\) gives its normalization. Let \(\widetilde A,\widetilde S\) be another positive metric and unimodular shape at the same point. Permit even general real local linear changes \(Y\mapsto TY\) preserving the shift form \(T^{\mathsf T}\eta T=\eta\). Such a change on currents need not integrate to a canonical field transformation.

**Theorem.** With the same scalar lapse on both metrics, the best worst-case relative energy error is
\[
 \boxed{\ \inf_{T^{\mathsf T}\eta T=\eta}\ \sup_{Y\ne0}
 \left|\frac{Y^{\mathsf T}T^{\mathsf T}B(\widetilde A,\widetilde S)TY}
 {Y^{\mathsf T}B(A,S)Y}-1\right|
 =\left|\sqrt{A/\widetilde A}-1\right|.\ }               \tag{H222.3}
\]
To see this, \(|\det T|=1\), and \(\det B(A,S)=A^{-2}\). The geometric mean of the four positive relative eigenvalues is \(c=\sqrt{A/\widetilde A}\). For \(c\ge1\) at least one eigenvalue is at least \(c\); for \(c\le1\) at least one is at most \(c\). Choose \(R=\widetilde S^{-1/2}S^{1/2}\), \(T=\operatorname{diag}(R,R^{-\mathsf T})\). Direct substitution gives \(T^{\mathsf T}B(\widetilde A,\widetilde S)T=cB(A,S)\), attaining the bound. Equivalently \((\eta B)^2=A^{-1}I\); this speed factor is an invariant of shift-preserving congruence. No physical speed calibration is assumed.

With a common densitized \(N\), equation (H222.3) has no longitudinal factor: \(\sqrt A B(A,S)\) is independent of \(A\), and the same \(T\) matches both matter forms pointwise. Replacing scalar-lapse equality by densitized-lapse equality is a change in the comparison itself. For H213's positive harmonic \(A=1\), \(\widetilde A=1+r\cos(kx-\phi)\), \(0<r<1\), the mean over one spatial period of one quarter of the relative tensor trace is at least \(\langle\widetilde A^{-1/2}\rangle_x\ge 1+3r^2/16\), by the arithmetic–geometric mean at each point and H213's binomial bound. This persists even with position-dependent \(T\) preserving the pointwise shift form. The trace here compares **all four** local current directions. It is distinct from H213's compressed quantum electric principal trace, which concerns two canonical momenta in a specified embedding.

## 3. An actual canonical choice at fixed inhomogeneous shape

A pointwise map on \((\pi,a')\) need not preserve the relation between \(a\) and \(a'\). To see the extra term explicitly, fix an external diagonal shape \(S=\operatorname{diag}(e^{2s(x)},e^{-2s(x)})\), with smooth periodic \(s\), and keep \(e>0\). Set
\[
 a=e S^{1/2}b,\qquad \pi=e^{-1}S^{-1/2}p,\qquad
 \Gamma=S^{-1/2}(S^{1/2})' =s'\operatorname{diag}(1,-1).
\]
This is a canonical change on the matter phase space **at fixed geometry**, since \(\int\pi^{\mathsf T}\delta a=\int p^{\mathsf T}\delta b\). The adapted densitized energy and shift are
\[
 C_{\rm m}[N]=\frac12\int N\big(p^{\mathsf T}p+\|b'+\Gamma b\|^2\big)\,dx,
 \qquad
 D_{\rm m}[\xi]=\int \xi\,p^{\mathsf T}(b'+\Gamma b)\,dx.
\]
By symmetry of \(\Gamma\) and periodic integration by parts, the energy also equals
\[
 C_{\rm flat}[N]+\tfrac12\int b^{\mathsf T}
   [N\Gamma^2-(N\Gamma)']b\,dx .                        \tag{H222.4}
\]
Writing \(L=\partial_x+\Gamma\), the gradients of the energy are
\(Np,L^\dagger(NLb)\). Their canonical pairings give exactly
\(\{C_{\rm m}[N],C_{\rm m}[M]\}=D_{\rm m}[[N,M]]\):
after integrating by parts \(L(Mp)=M Lp+M'p\); every term proportional to \(NM\) cancels. This H–H calculation holds with a prescribed inhomogeneous shape. Spatial diffeomorphisms of a fully dynamical shape require its conjugate momentum; a matter-only spatial generator does not act on an externally fixed coefficient. If one varies \(s\) in the canonical transformation above, \(\int\pi^{\mathsf T}\delta a\) also contains \(\int p^{\mathsf T}\operatorname{diag}(1,-1)b\,\delta s\); the geometric momentum must then transform. These facts distinguish the fixed-background quantum test suggested by (H222.4) from the coupled problem.

[Sources and exact controls](SOURCE_MAP.md)
