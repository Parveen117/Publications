# QG-H143 — Smooth cumulative-energy windows for signed Maxwell source relations

9 December 2026. H142 mapped H138's paired-event zero record to two
field-strength integrals on an exact H137 wave, but selected the first
and third connected components of positive source intensity. Component
labels can split when a source is perturbed. This packet replaces that
discrete selection with **fixed smooth functions of cumulative
positive field energy**. The resulting spatially covariant vectors
are differentiable on a specified positive-energy classical chart;
they retain the signed angle on a whole positive slab of the same
two-packet exact wave. Smoothness here is a classical local statement,
not a claim that a physical quantum observable exists.

## 1. Relational windows on the positive reduced chart

On H87/H137's oriented x-line and fixed oriented transverse
comparison frame, let \(A(x)>0\) and let the real column
\(\boldsymbol u=(F_{xy},F_{xz})^T\) be smooth and compactly supported.
Assume its total selected energy is nonzero. Define

\[
 \rho(x)=\frac{|\boldsymbol u(x)|^2}{e^2\sqrt{A(x)}},\quad
 E=\int_{\mathbb R}\rho(x)dx>0,\quad
 S(x)=\frac1E\int_{-\infty}^{x}\rho(z)dz\in[0,1].
                                                        \tag{H143.1}
\]

The two ends and their order are part of this noncompact preparation;
\(S\) uses the local source itself rather than a fixed coordinate
threshold. Choose in advance two bounded smooth real functions
\(w_1,w_2\in C_c^\infty((0,1))\). The source-event vectors are

\[
 \boxed{\boldsymbol v_i[A,\boldsymbol u]
  =\int_{\mathbb R}w_i(S(x))\boldsymbol u(x)dx,
  \quad i=1,2.}                               \tag{H143.2}
\]

These are finite integrals of the **Maxwell field strength**, so
Maxwell \(U(1)\) gauge changes do not change them. Under a compact
orientation-preserving x-relabeling, \(u_a dx\) and \(\rho dx\) are
weight-one densities, \(E\) is unchanged and \(S\) transforms as a
scalar. Therefore each \(\boldsymbol v_i\) is exactly invariant
under the admitted longitudinal spatial relabeling. A common proper
orthonormal transverse frame change acts covariantly on both vectors;
their dot and oriented wedge are frame scalars once the transverse
orientation is fixed. This does not require an arbitrary SO(2)
rotation to be a global isometry of the marked torus.

## 2. H143-T1: differentiability and classical normal-square test

Fix a compact x-support set and a positive lower bound for \(A\);
work in a smooth-data neighborhood with \(E>0\). For variations
\((\delta A,\delta\boldsymbol u)\), ordinary differentiation under
the compact integral gives

\[
 \begin{split}
 \delta\rho&=\frac{2\boldsymbol u\cdot\delta\boldsymbol u}
                       {e^2\sqrt A}
        -\frac{\rho}{2A}\,\delta A,\qquad
 \delta E=\int\delta\rho,\\
 \delta S(x)&=\frac1E\int_{-\infty}^{x}\delta\rho(z)dz
             -\frac{S(x)}E\delta E,\\
 \boxed{\delta\boldsymbol v_i
   =\int\big[w_i(S)\delta\boldsymbol u
        +w_i'(S)\boldsymbol u\,\delta S\big]dx.}
 \end{split}                                           \tag{H143.3}
\]

Thus the two vectors are differentiable (and continuous under small
fixed-support smooth-data perturbations) even if the number of
positivity components of \(|\boldsymbol u|^2/A\) changes. This
removes H142's **component-counting discontinuity**. The normalized
phase below is likewise differentiable wherever both vectors remain
nonzero; it may be undefined when either vanishes.

In H87's independent classical canonical chart, \(\boldsymbol v_i\)
depends on configuration \(A,\boldsymbol\alpha\), but not the momentum
conjugate to \(A\). Consequently \(\{\boldsymbol v_i,A(x)\}=0\).
Spatial invariance and the off-shell reduced classical H87.13
constraint bracket yield, for fixed lapses \(N,M\),

\[
 \boxed{[\delta_N,\delta_M]\boldsymbol v_i
 =-\{\boldsymbol v_i,D_0[\beta(A)]\}=0,
 \qquad \beta(A)=\frac{NM'-MN'}{A}.}         \tag{H143.4}
\]

The field-dependent-smearing correction vanishes because
\(\{\boldsymbol v_i,A\}=0\). This is a **two-normal-square** statement
in the selected reduced classical chart. It does not say
\(\{\boldsymbol v_i,H_0[N]\}=0\) for individual normal moves.

## 3. H143-T2: stable signed-angle windows on H137's exact wave

Use H142.1's smooth bumps \(\phi=a h(x+2)\) and
\(\psi=b h(x-2)\), with \(a,b>0\), and H137.5's exact source family
\(\boldsymbol u_0^{(\theta)}=(\phi'+\cos\theta\psi',
\sin\theta\psi')\). At the initial flat slice let

\[
 K_\phi=\frac1{e^2}\int\phi'^2dx,
 \quad K_\psi=\frac1{e^2}\int\psi'^2dx,
 \quad T=K_\phi+K_\psi,
 \quad r_1=\frac{K_\phi}{2T},\quad
 r_2=\frac{K_\phi}{T},\quad
 r_3=\frac{K_\phi+K_\psi/2}{T}.           \tag{H143.5}
\]

Symmetry of \(h'^2\) makes \(r_1\) the cumulative-energy value at
the first crest, \(r_2\) the value between packets and \(r_3\) the
value at the second crest. Choose **one fixed pair** of nonnegative
nonzero smooth weights with compact supports strictly inside
\((0,r_1)\) and \((r_2,r_3)\), respectively. The thresholds depend on
the prepared packet amplitudes, but not on \(\theta\). Leave positive
margins to all four endpoints. On a possibly shorter common positive
H137 slab, continuity of the cumulative-energy values at the packet
crests keeps these fixed weights inside the rising flanks.

The exact solution has \(\boldsymbol u(t,x)=\boldsymbol u_0(x-t)\).
Its positive \(A(t,x)\) and \(|\boldsymbol u_0|^2=\phi'^2+\psi'^2\)
are independent of \(\theta\). Hence \(S(t,x)\) is independent of
\(\theta\), and (H143.2) becomes

\[
 \boxed{\boldsymbol v_1(t)=C_1(t)(1,0)^T,
 \quad\boldsymbol v_2(t)=C_2(t)
      (\cos\theta,\sin\theta)^T,
 \quad C_1(t),C_2(t)>0,}                    \tag{H143.6}
\]

where \(C_1=\int w_1(S)\phi'(x-t)dx\) and
\(C_2=\int w_2(S)\psi'(x-t)dx\). Positivity follows because each
nonzero nonnegative weight samples a strict rising flank. The
two-vector dot/wedge record therefore obeys

\[
 \begin{split}
 N_1&=C_1^2,\quad N_2=C_2^2,\\
 D&=C_1C_2\cos\theta,
 \quad W=C_1C_2\sin\theta,\\
 \boxed{\chi=\frac{D+\mathrm iW}{\sqrt{N_1N_2}}
        =\exp(\mathrm i\theta).}
 \end{split}                                           \tag{H143.7}
\]

This signed relation persists when the individual magnitudes
\(C_i(t)\) respond to the moving metric. Opposite generic angles
give different \(W\) even though the **entire** classical metric,
H136 area history, H141 matrix trace and determinant agree.

## 4. H143-T3: exact finite boundary-area graph

Set \(b_-(t)=1-2\kappa_gP_0t\) and
\(\Delta=(1-b_-)/(\kappa_gP_0)=2t\). With H137's \(P\) and
\(f_0(a)=|\boldsymbol u_0(a)|^2/e^2\), define the positive H135.7
weight

\[
 R_\Delta(a)=\sqrt{\frac{P(a)}{P(a+\Delta)}}
  \left[1-\kappa_g\int_a^{a+\Delta}P(z)dz\right]^{1/4},
 \quad E_\Delta=\int f_0(a)R_\Delta(a)da,
 \quad S_\Delta(a)=\frac1{E_\Delta}
       \int_{-\infty}^{a}f_0(z)R_\Delta(z)dz.
                                                        \tag{H143.8}
\]

On H137's exact positive slab \(R_\Delta=1/\sqrt{A(t,a+t)}\), and
\(E_\Delta\) is H141's matrix trace. Changing variable \(a=x-t\)
in (H143.2) supplies the **exact finite relation**

\[
 \boxed{\boldsymbol v_i(b_-)
   =\int_{\mathbb R}w_i(S_\Delta(a))
      \boldsymbol u_0(a)da,
 \qquad \chi(b_-)=\exp(\mathrm i\theta).}    \tag{H143.9}
\]

The first equality gives the changing amplitudes, and the second
isolates a constant signed relation even as boundary area and the
positive-energy matrix change. It is exact for the **selected
foliation and prepared two-packet family**. No arbitrary-refoliation
Dirac condition follows from eliminating the display parameter.

## 5. Native and quantum obligations

The continuum map \((A,F)\mapsto(\boldsymbol v_1,\boldsymbol v_2)\)
is a smooth spatially covariant input to H138's *real zero chart* on
the stated positive-energy neighborhood. Its signed complementary
slot resolves H141's even-in-\(\theta\) reading for the chosen
source, while H138's full free-residue carrier remains separately
formal. The weights use calibrated source-energy intervals, a chosen
orientation and the two noncompact ends. A full physical observer
would need operational windows and robustness under refoliation;
native lambda/compass dynamics must map the continuum source and
metric without imposing a fixed classical time. H139/H140's coupled
quantum constraint mismatch, joint ordering, common domain and
physical states remain open. [Sources and review](SOURCE_MAP.md).
