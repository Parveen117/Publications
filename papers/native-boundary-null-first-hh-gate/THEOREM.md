# QG-H117 — A boundary-anchored response passes the first H–H gate on the exact null-wave seed

8 December 2026. H116 showed why promoting the circle reference rate to an evolving spatial mean reopens the first-order Hamiltonian bracket. H93 supplies a different setting: an actual smooth Einstein–Maxwell null wave on the unwrapped x-line with compactly supported electromagnetic profile and nonzero gravitational momentum at both ends. For **compactly supported lapse and shift tests**, the left asymptotic normal rate is a fixed boundary reading. Replacing the circle projective response by its unnormalized line Schwarzian then gives an exact first-order weak H–H identity at flat metric, including the H93 initial datum. This is a nonperiodic classical-constraint bridge for a formal correction, not an operator proof or full quantum gravity.

## 1. H117-T1: the positive noncompact projective frame

On the x-line, for smooth positive \(A\) and compact-support spatial diffeomorphisms, take a monotone primitive \(X_A'\!=\sqrt A>0\). Its Schwarzian is the local metric expression
\[
\boxed{\mathfrak S_{\mathbb R}[A]
=\frac{A''}{2A}-\frac{5(A')^2}{8A^2}.}              \tag{H117.1}
\]
It is independent of the primitive's additive constant and scaling. For a compact-support \(\varphi\), the metric rule \(A^\varphi=(\varphi')^2A\circ\varphi\) yields
\[
\mathfrak S_{\mathbb R}[A^\varphi]
=(\varphi')^2\mathfrak S_{\mathbb R}[A]\circ\varphi
+\{\varphi,x\},\qquad
\delta_f\mathfrak S_{\mathbb R}
=f\mathfrak S_{\mathbb R}'+2f'\mathfrak S_{\mathbb R}+f''' . \tag{H117.2}
\]
Thus this line response has the Schwarzian inhomogeneity \(f'''\); H104's circle normalization supplied an additional \(f'\), which is **not carried over**. At \(A=1\),
\[
\mathfrak S_{\mathbb R}[1]=0,\qquad
D\mathfrak S_{\mathbb R,1}[h]=L_{\mathbb R}[h]=\tfrac12h''. \tag{H117.3}
\]
Define \(W_{1,\mathbb R}=D\mathfrak S_{\mathbb R,A}[\Gamma]\) and \(W_{{\rm tr},\mathbb R}=\mathfrak S_{\mathbb R}[C_{\rm tr}]-\mathfrak S_{\mathbb R}[A]\), using H114's positive \(C_{\rm tr}=A\exp[-\kappa_g(\Pi\sqrt A)(B-1)]\). Both are homogeneous weight-two spatial tensors.

## 2. H117-T2: a physical source for a fixed rate

On H93's exact \(\sigma=-1\) null-wave initial slice,
\[
A=B=1,\quad \pi=-u/e^2,\quad
P(x)=P_0-\frac1{2e^2}\int_{-\infty}^{x}u(s)^2ds>0,
\quad R=\frac P4+\frac{u^2}{4\kappa_g e^2P},        \tag{H117.4}
\]
where \(u=\alpha_0'\), \(\alpha_0\in C_c^\infty(\mathbb R)\) is nonconstant and \(P_0>\int u^2/(2e^2)\). H87/H93 prove that the **full** classical initial constraints vanish and that these data have a short-time exact four-dimensional Einstein–Maxwell development. The normal rate is
\[
\gamma(x)=\kappa_gP(x)-\frac{u(x)^2}{e^2P(x)},\qquad
g_-:=\lim_{x\to-\infty}\gamma(x)=\kappa_gP_0>0.      \tag{H117.5}
\]
Although \(P\) and \(\gamma\) generally have different constants at the two ends, the left rate \(g_-\) is preserved by every compactly supported normal lapse and spatial shift in the admitted local canonical algebra: their variations vanish in a whole neighborhood of the left end. It is a **boundary-selected branch label**, not the evolving bulk spatial mean of H116. No assertion is made for lapses with nonzero end values or a change of boundary conditions.

## 3. H117-T3: exact line cross functional and weak closure

For arbitrary smooth compactly supported \(N,M\), let \(\mathcal W_{N,M}=NM'-MN'\), \(\mathcal H_0=\kappa_g(P^2-4PR)+(e^2\pi^2+e^{-2}u^2)/2\), \(q_0=2\kappa_g^2P^2\), and
\[
\mathcal E_q^{\mathbb R}(N,M)
=\int_{\mathbb R}[M L_{\mathbb R}[Nq]-N L_{\mathbb R}[Mq]]dx
=\frac12\int_{\mathbb R}q(NM''-MN'')dx.             \tag{H117.6}
\]
At **any flat** \(A=B=1\) datum of this reduced line system, H115's normal-rate formula remains
\(\delta_N\Gamma=2N''+N(\gamma^2/2+q_0+\kappa_g\mathcal H_0)\). The unnormalized projective variations give
\[
\boxed{\begin{aligned}
\mathcal E_S^{\mathbb R}
&=-\frac12\int\gamma'\mathcal W_{N,M}dx,\\
\mathcal E_1^{\mathbb R}
&=\frac34\int\gamma\gamma'\mathcal W_{N,M}dx
  +\mathcal E_{q_0+\kappa_g\mathcal H_0}^{\mathbb R},\\
\mathcal E_3^{\mathbb R}
&=\frac1{2g_-}\int(\gamma-g_-)\gamma'\mathcal W_{N,M}dx,\qquad
\mathcal E_{\rm tr}^{\mathbb R}
=\mathcal E_{q_0}^{\mathbb R}.
\end{aligned}}                                      \tag{H117.7}
\]
Here \(T_3=A(\Gamma/A-g_-)^3/(24g_-)\). These identities do not require \(\gamma\) to have one common value at the two ends; compact smears kill boundary terms. Put \(b=-2/(3g_-)\), \(c_{\rm tr}=2/(3g_-)\) and define the formal line Hamiltonian
\[
\boxed{H_{a,\mathbb R}[N]=H_0[N]
-a\!\int N A^{-1/2}\mathfrak S_{\mathbb R}[A]
+ab\!\int N A^{-1/2}W_{1,\mathbb R}
+a\!\int N A^{-1/2}T_3
+ac_{\rm tr}\!\int N A^{-1/2}W_{{\rm tr},\mathbb R}.} \tag{H117.8}
\]
With a fixed boundary label under the compact-support brackets,
\[
\boxed{\begin{aligned}
\mathcal E_S^{\mathbb R}-b\mathcal E_1^{\mathbb R}
-\mathcal E_3^{\mathbb R}-c_{\rm tr}\mathcal E_{\rm tr}^{\mathbb R}
&=\frac{2}{3g_-}\mathcal E_{\kappa_g\mathcal H_0}^{\mathbb R},\\
\{H_{a,\mathbb R}[N],H_{a,\mathbb R}[M]\}\big|_{A=B=1}
&=D_0[NM'-MN']
+\frac{a\kappa_g}{3g_-}H_{a,\mathbb R}[NM''-MN'']
+O(a^2).
\end{aligned}}                                      \tag{H117.9}
\]
The first-order cross term **vanishes on H93's nonzero null-wave constraint datum**, and is weakly proportional to \(H_a\) on arbitrary flat reduced data. A small correction \(R_a=R+a(bW_{1,\mathbb R}[1,\gamma]+T_3[1,\gamma])/(4\kappa_gP)\) restores the formal Hamiltonian constraint through \(O(a)\) on the H93 datum, with its null Maxwell balance and flat momentum constraint unchanged. This modified datum is **not** asserted to have H93's exact spacetime evolution under a new corrected theory.

**Proof.** At flat \(A\), \(\delta_N\mathfrak S_{\mathbb R}=L_{\mathbb R}[N\gamma]\). The local second variation is \(-[(N\gamma)''\gamma+\gamma''N\gamma]/2-5(N\gamma)'\gamma'/4\). Insert H115.3 into \(\delta_NW_{1,\mathbb R}\), antisymmetrize in \(N,M\), and integrate by parts to obtain the first two lines of (H117.7). The \(2N''''\) term cancels by self-adjointness. The cubic variation uses \(2F''(\gamma)\gamma'\mathcal W\) with \(F(q)=(q-g_-)^3/(24g_-)\); the transverse frame variation gives \(L_{\mathbb R}[Nq_0]\). Substituting \(b,c_{\rm tr}\) cancels both shape and \(q_0\), leaving only the Hamiltonian-constraint term. Equation (H117.6) gives the explicit smearing. \(\square\)

## 4. Independent check and physical boundary

A compact smooth null-wave bump with \(\kappa_g=0.1,e^2=1,P_0=2\) gives \(g_-=0.2\) and a different right rate near \(0.1967233\). Compact multi-mode lapses yield nonzero individual projective/cubic/transverse cross terms, but their combined first-order residual decreases from \(1.05\times10^{-7}\) to \(2.62\times10^{-8}\) to \(6.56\times10^{-9}\) as the finite-difference grid spacing halves twice. The residual follows second-order discretization error; the analytic equality is (H117.9). [Source and verification map](SOURCE_MAP.md).

This result finally tests the *actual* nonperiodic full four-dimensional classical null-wave seed, and its boundary anchor avoids H116's particular moving-mean error for compact smears. It does not derive the correction from an action or the \(\hbar\)-fixed matter anomaly, establish classical \(D\)–\(H\) closure of the inhomogeneous projective term, control noncompact lapses or end charges, extend to the evolving nonflat H93 metric, calculate \(O(a^2)\), or construct positive ordered gravitational operators and physical Dirac states. Those are the coupled quantum-gravity gates.
