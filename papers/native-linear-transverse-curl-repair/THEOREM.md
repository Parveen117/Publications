# QG-H120 — A transverse curvature response repairs the linear nonflat curl, with a nonuniversal coefficient

8 December 2026. H119 found an exact first-order H–H defect for the four-term projective trial on a nonflat reduced constraint family. The entire leading transverse-mode defect is now derived for **arbitrary smooth periodic lapse pairs and arbitrary smooth transverse profile**, not just one Fourier mode. A covariant quadratic relation between the transverse metric and its proper-length curvature cancels that defect while leaving every flat \(B=1\) result untouched. Its coefficient depends on the homogeneous reference state. The calculation supplies a useful local response channel and an explicit universality gate; it does not close the full nonflat or quantum constraint algebra.

## 1. H120-T1: arbitrary-profile and arbitrary-smear first-order defect

Work in the dimensionless reduced x-circle ADM–Maxwell chart with \(\kappa_g>0\), \(p_0>0\), and
\[
\frac{p_0}{4}<r_0<\frac{p_0}{2},\qquad
g=\kappa_g(2p_0-4r_0)>0,\qquad
Q_0=\kappa_g(4p_0r_0-p_0^2)>0.                     \tag{H120.1}
\]
Let \(c(x)\) be any smooth periodic real profile, \(\epsilon\) sufficiently small, and take
\[
A=1,\quad B=1+\epsilon c,\quad
P=p_0+r_0\epsilon c,\quad R=r_0,\quad u=0,\quad
Q=-\kappa_g(P^2/B-4PR)-B''/\kappa_g+(B')^2/(4\kappa_gB),
\quad \pi=\sqrt{2Q/e^2}.                           \tag{H120.2}
\]
Here \(Q=(e^2\pi^2+e^{-2}u^2)/2\). Positivity follows from \(Q_0>0\) for small \(\epsilon\); the reduced \(H_0=D_0=\mathrm{Gauss}=0\) exactly, because \(P'=r_0 B'\). H87's nonnull transverse-symmetry caveat applies.

Use H117's **local unnormalized** line Schwarzian density on this auxiliary periodic test, with held-fixed \(g\), \(b=-2/(3g)\) and \(c_{\rm tr}=2/(3g)\). Write
\[
\mathcal F_0(N,M;\epsilon)
=\int_0^{2\pi}\!\bigl[N\delta_MK-M\delta_NK\bigr]dx,
\quad K=A^{-1/2}(-\mathfrak S_{\mathbb R}
+bW_{1,\mathbb R}+T_3+c_{\rm tr}W_{{\rm tr},\mathbb R}).
\]
For every smooth periodic \(N,M,c\), the full canonical normal flow H119.8 gives the **exact first variation in \(\epsilon\)**
\[
\boxed{[\epsilon]\,\mathcal F_0
=-C(p_0,r_0,\kappa_g)
\int_0^{2\pi}c(x)\,[NM''-MN'']\,dx,}               \tag{H120.3}
\]
\[
\boxed{C(p_0,r_0,\kappa_g)
=\frac{\kappa_g p_0(\kappa_g p_0^2+6p_0-4r_0)}
       {6(p_0-2r_0)}.}                              \tag{H120.4}
\]
This is the full **linear transverse shape** result for the displayed reduced constraint family. In particular \(p_0=2,r_0=3/4,\kappa_g=1/10\) gives \(C=47/75\); with \(c=M=\cos2x,N=1\), (H120.3) is H119's \(188\pi/75\). It also gives \(47\pi m^2/75\) for \(c=M=\cos(mx)\), every \(m\ge1\).

**Derivation.** Insert (H120.2) into H119.8, then vary H117's explicit local density. Retain the coefficient linear in \(\epsilon\). Before integration, the resulting antisymmetric differential polynomial \(F(c,N,M)\) can contain \(c,c',\ldots,c^{(4)}\). Exact rational differentiation and simplification of its Euler derivative with respect to the *arbitrary* profile yields
\[
\boxed{\mathsf E_c F
:=\sum_{j=0}^{4}(-\partial_x)^j
\frac{\partial F}{\partial c^{(j)}}
=-C(p_0,r_0,\kappa_g)[NM''-MN''].}                 \tag{H120.5}
\]
Since \(F\) is linear in \(c\) and its derivatives, repeated periodic integration by parts gives (H120.3). No Fourier truncation or selected lapse pair enters this identity. The exact \(m=2,3\) evaluations independently return the predicted \(m^2\) scaling. \(\square\)

## 2. H120-T2: a flat-silent covariant curvature relation

On a positive spatial metric \(A\), define the scalar proper-length Laplacian of transverse \(B\) by
\[
\Delta_A B
=\frac1{\sqrt A}\partial_x\!\left(\frac{B'}{\sqrt A}\right)
=\frac{B''}{A}-\frac{A'B'}{2A^2}.
\]
For a chosen scalar reference \(B=1\), the density
\[
\boxed{K_\perp[\lambda]
=\lambda\,\sqrt A\,(B-1)\Delta_A B
=\lambda\,\frac{B-1}{\sqrt A}
\left(B''-\frac{A'B'}{2A}\right)}                   \tag{H120.6}
\]
has spatial weight one for scalar \(\lambda\). Both its value and its **first normal response** vanish identically on any flat \(B=1\) datum, even with spatially varying \(P,\gamma\). Thus adding \(aK_\perp\) preserves H117's first-order flat H–H identity and does not introduce a new inhomogeneous \(D\)–\(H\) projective term.

On (H120.2), \(\delta_NB|_{\epsilon=0}=-2\kappa_g p_0N\). Consequently
\[
\boxed{[\epsilon]\,\mathcal F_\perp
=-2\kappa_g p_0\,\lambda\,\int_0^{2\pi}
c[NM''-MN'']dx.}                                  \tag{H120.7}
\]
Choosing the fixed coefficient **on one reference branch**
\[
\boxed{\lambda_*=
-\frac{\kappa_g p_0^2+6p_0-4r_0}
       {12(p_0-2r_0)}}                              \tag{H120.8}
\]
makes \(\mathcal F_0+\mathcal F_\perp=O(\epsilon^2)\) for **all** smooth periodic \(c,N,M\) on this branch, at first order in the formal Hamiltonian coupling \(a\). The corresponding \(H\)–\(H\) defect is \(O(a\epsilon^2)+O(a^2)\). The \(\pi_a=\sqrt{2(Q-a[K+K_\perp]) /e^2}\) adjustment makes the full trial \(H_a=D_0=\mathrm{Gauss}=0\) for small \(|a|\), without changing the leading bracket result.

**Proof.** At \(B=1\), \(B-1=0=\Delta_A B\), so the value and product-rule first variation vanish. At \(A=1,B=1+\epsilon c\), the linear normal variation is \([\epsilon]\delta_NK_\perp=-2\kappa_gp_0\lambda(Nc''+cN'')\); antisymmetrizing cancels the \(NM c''\) term and yields (H120.7). Combine (H120.3)–(H120.4). \(\square\)

## 3. H120-T3: why the coefficient is not yet a universal law

The branch value (H120.8) changes with the reference data. For \(\kappa_g=1/10,p_0=2\), the two admissible positive-electric branches
\[
r_0=\frac34:\ \lambda_*=-\frac{47}{30},
\qquad
r_0=\frac35:\ \lambda_*=-\frac{25}{24}              \tag{H120.9}
\]
are different. **No single constant \(\lambda\)** cancels both families under the stated form (H120.6). One could make \(\lambda\) a spatial scalar built from canonical rate and momentum, but differentiating it adds normal-response terms away from homogeneous flat reference data; its action, units and full algebra are not selected here.

Independent periodic finite-difference responses with \(r_0=3/4\), \(\lambda=-47/30\) confirm that several unrelated lapse pairs have no \(O(\epsilon)\) defect; the remaining cross-mode defect scales as \(O(\epsilon^2)\). A naive local extrapolation of \(\lambda_*\) using the instantaneous momentum/rate scalars does **not** cancel a separate numerical probe on H93's exact nonflat \(t>0\) null-wave slice, and in the tested convention increases its residual. This is an adversarial warning, not a theorem about every possible field-dependent completion. [Source and verification map](SOURCE_MAP.md).

A full result now requires a response term selected by a joint action or regulator that works on H93's evolving **full** four-dimensional null sector, on general nonflat reduced data, in mixed \(D\)–\(H\) and \(H\)–\(H\) brackets on one domain, at \(O(a^2)\), with boundary charges and physical states. The linear transverse cancellation is a concrete intermediate integrability condition.
