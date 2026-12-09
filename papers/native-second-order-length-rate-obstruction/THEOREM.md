# QG-H177 — The second-order cost of the length-compensated rate

10 December 2026. H173 makes the first normal-normal bracket vanish
for every smooth lapse pair on its mixed constrained \(A=1\) electric
family. H156/H157 separately repaired the original H113 trial through
second order on the flat electric family. This note tests the tempting
combination with **unchanged** H156/H157 order-\(a^2\) terms. On the
original flat family the new H173 term has zero value and zero
first-order bracket, yet its nonzero canonical gradient produces a
second-order residual. An exact Fourier pair rules out the unchanged
combination; it does not rule out a newly derived second-order term.

## 1. Fixed trial and exactly constrained datum

Keep H154's canonical conventions \(\{A,\Pi\}=\delta\) and
\(\{B,\mathcal R\}=\delta/2\). Write \(C\) for H113's
first-order projective/rate/cubic functional, \(C_\ell\) for
H173.3's length-compensated term, and \(G+J\) for the **unchanged**
H156/H157 derivative and proper-mean correction. Test
\[
 H_{\mathrm{mix},2}[N]
 =H_0[N]+a(C+C_\ell)[N]+a^2(G+J)[N].             \tag{H177.1}
\]
Use H157's flat constrained family
\[
 A=B=1,\quad \Pi=P_*>0,\quad
 \Gamma=q=\gamma(x)=g+\epsilon\cos2x,\quad
 \mathcal R={2P_*-\gamma/\kappa\over4},
                                                        \tag{H177.2}
\]
where \(g>0\), \(\kappa=\kappa_g>0\),
\(0<|\epsilon|<\min(g,\kappa P_*-g)\). Set the second Maxwell
pair and magnetic gradient to zero, and choose the positive
electric energy with the same H157 adjustment,
\[
 E_a=P_*(\kappa P_*-\gamma)
       -a C_0-a^2(G_0+J_0),\qquad
 C_0=bL[\gamma]+F(\gamma),\quad J_0=0,           \tag{H177.3}
\]
where \(b=-2/(3g)\),
\(L[f]=(f''+f-\langle f\rangle)/2\) and
\(F(q)=(q-g)^3/(24g)\). H173 has
\(\Delta d=Z=0\) here, so \(C_{\ell,0}=0\) and
the electric adjustment is indeed unchanged. For sufficiently
small \(|a|\), (H177.3) stays positive and makes
\(H_{\mathrm{mix},2}=D=\mathrm{Gauss}=0\) pointwise.

H157 proves that for every smooth periodic \(N,M\), the bracket of
\(H_0+aC+a^2(G+J)\) has no terms through \(a^2\) on
(H177.2–3), including the \(a\)-dependent electric adjustment.
H173 proves the added \(C_\ell\) has zero first-order cross
with \(H_0\) on this family. We compute its next contribution.

## 2. H177-T1: canonical-gradient cross term

At \(A=B=1,\Pi=P_*\), H165/H173's scalar is
\[
 d={2\kappa^2 A\Pi^2\over B^2}
       -{(B')^2\over2AB^2},\quad
 d_0=2\kappa^2P_*^2,\quad Z=0,\quad \Delta d=0.
                                                        \tag{H177.4}
\]
The gradient-square term has zero first variation at \(B'=0\);
both factors of H173's global product \(Z\int N\sqrt A\Delta d\)
also vanish. Differentiating before imposing the datum yields
\[
 \boxed{\begin{aligned}
 (C_\ell)_A[N]&={b\,d_0\over4}N(\gamma-g),&
 (C_\ell)_B[N]&=-{b\,d_0\over2}N(\gamma-g),\\
 (C_\ell)_\Pi[N]&=b\kappa^2P_*N(\gamma-g),&
 (C_\ell)_{\mathcal R}[N]&=0 .
 \end{aligned}}                                      \tag{H177.5}
\]
Here the subscripts are canonical functional derivatives.
In particular \(\{C_\ell[N],C_\ell[M]\}=0\) at this datum
for all lapses: every \(A,\Pi\) product is symmetric in \(NM\),
and the \(B,\mathcal R\) product is zero.

Let \(C_A[N]\), \(C_\Gamma[N]\) denote H154.7's functional
derivatives with \(A,\Gamma\) independent. The chain rule for
\(\Gamma=\kappa(2A^{3/2}\Pi/B-4\sqrt A\mathcal R)\) gives
\[
 \begin{array}{ll}
 C_{\Pi}=2\kappa C_\Gamma,&
 C_{\mathcal R}=-4\kappa C_\Gamma,\\
 C_{A}^{\rm can}=C_A+(2\kappa P_*+\gamma/2)C_\Gamma,&
 C_{B}^{\rm can}=-2\kappa P_*C_\Gamma .
 \end{array}                                         \tag{H177.6}
\]
Therefore the exact extra ordered self-cross is
\[
 \boxed{\begin{aligned}
 R_{\rm extra}(N,M)
 &:=\{C[N],C_\ell[M]\}+\{C_\ell[N],C[M]\}\\
 &=b\kappa^2P_*\!\int(\gamma-g)
  \bigg\{M\left[C_A[N]+(\gamma/2-\kappa P_*)C_\Gamma[N]\right]\\
 &\hspace{105pt}
      -N\left[C_A[M]+(\gamma/2-\kappa P_*)C_\Gamma[M]\right]\bigg\}\,dx .
 \end{aligned}}                                      \tag{H177.7}
\]
The circle-average terms in H154.7 are retained.

The electric shift \(-aC_0\) in H177.3 changes
\(\delta_N\Pi=\{\Pi,H_0[N]\}\) by \(-aNC_0/2\).
At the flat datum this changes \(\delta_Nd\) by
\(-2a\kappa^2P_*NC_0\). In the \(H_0\)–\(C_\ell\)
cross it multiplies \((\gamma-g)M\), hence is
symmetric in \(N,M\) and drops out of the ordered bracket.
The global term has zero first derivative because both its
factors vanish. Thus no extra electric-adjustment contribution
to (H177.7) is omitted at order \(a^2\).

## 3. H177-T2: nonzero exact Fourier witnesses

Insert \(\gamma=g+\epsilon\cos2x\) into H154.7 and take
\(N=\cos x,\ M=\cos3x\). Exact circle integration gives
\[
 \boxed{R_{\rm extra}(\cos x,\cos3x)
  ={\pi\kappa^2P_*\epsilon
           (-8\kappa P_*-3\epsilon+8g)\over9g^2}.}
                                                        \tag{H177.8}
\]
For a second independent pair,
\[
 R_{\rm extra}(\cos3x,\cos5x)
 ={16\pi\kappa^2P_*\epsilon(g-\kappa P_*)\over9g^2}.
                                                        \tag{H177.9}
\]
At \(\kappa=g=1,P_*=3,\epsilon=1/10\), the datum
has a strictly positive electric energy for sufficiently small
\(|a|\), and H177.8 gives
\[
 \boxed{\{H_{\mathrm{mix},2}[\cos x],
              H_{\mathrm{mix},2}[\cos3x]\}
      =-{163\pi\over300}a^2+O(a^3)\ne O(a^3).}
                                                        \tag{H177.10}
\]
This is an exactly constrained second-order failure of **this fixed
combined trial** on the original flat branch. Its needed
additional order-\(a^2\) functional \(G_*\) must have an
antisymmetric \(H_0\) response equal to \(-R_{\rm extra}\)
on this family; a term with zero first functional derivative
there cannot repair it. H177 does not show that such a \(G_*\)
is impossible, unique or compatible with the mixed curved
family. A fresh all-lapse and off-family audit is required
before treating any proposed \(G_*\) as physical.
[Sources and exact replay](SOURCE_MAP.md).
