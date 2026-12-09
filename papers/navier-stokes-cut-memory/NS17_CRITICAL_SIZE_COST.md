# NS-17 — Critical-size cost of a compensated source budget

9 December 2026. NS-15 rules out a positive-source budget based only
on initial kinetic energy. This stage quantifies the critical-size
information carried by that counterfamily. The exponents below are
**necessary growth along one family**, not optimal universal rates.

## 1. Critical norm of the compact concentration family

Take NS-10's smooth compact divergence-free field U, with
M(U)=m_U>0, E=||U||_2²>0, and concentrate it on the unit torus:

\[
 u_0^{(\ell)}(x)=\ell^{3/2}U(\ell(x-x_*)),
 \qquad K_\ell=\|u_0^{(\ell)}\|_{\dot H^{1/2}(\mathbb T^3)}.
                                                        \tag{1}
\]

The field U=curl(chi_R A_0) has zero spatial integral, so the
periodic data are mean zero. Homogeneous torus Sobolev embedding
and exact rescaling of L3, followed by Fourier interpolation
between L2 and Hdot^1, yield

\[
 \begin{split}
 K_\ell&\ge c\|u_0^{(\ell)}\|_3
      =c\ell^{1/2}\|U\|_{L^3(\mathbb R^3)},\\
 K_\ell&\le\|u_0^{(\ell)}\|_2^{1/2}
              \|\nabla u_0^{(\ell)}\|_2^{1/2}
      =\ell^{1/2}\|U\|_2^{1/2}\|\nabla U\|_2^{1/2}.
 \end{split}                                           \tag{2}
\]

Hence c_U*sqrt(ell)<=K_ell<=C_U*sqrt(ell), with constants
independent of large integer ell. This avoids assuming a
Fourier-sampling asymptotic. A fixed amplitude multiple of U
sets any other prescribed positive initial energy.

## 2. NS17-T1 — necessary pointwise and integrated growth

Fix nu>0, a finite a>=0, and a horizon T>0. NS-10 gives,
for sufficiently large ell,

\[
 M(u_0^{(\ell)})-a\nu V(u_0^{(\ell)})
 =m_U\ell^{9/2}-a\nu V(U)\ell^4
 \ge\tfrac12m_U\ell^{9/2}
 \ge c_{U,\nu,a}K_\ell^9.                      \tag{3}
\]

The last step uses the upper bound in (2). NS-15 supplies a
common short rescaled smooth interval t_ell=delta*ell^(-5/2)<T.
On that interval its positive-source and dissipation estimates give

\[
 \begin{split}
 &\int_0^{t_\ell}(M(u_\ell(t)))_+dt
       -a\nu\int_0^{t_\ell}V(u_\ell(t))dt\\
 &\qquad\ge\tfrac12\delta m_U\ell^2
          -a\nu\delta C_U\ell^{3/2}
  \ge\tfrac14\delta m_U\ell^2
  \ge c'_{U,\nu,a}K_\ell^4.
 \end{split}                                           \tag{4}
\]

Equation (2) also gives t_ell comparable to K_ell^(-5).
If a universal pointwise excess allowance is expressed solely
as F_pt(nu,E,K(u0)), it must be at least c*K_ell^9 on this
unbounded sequence. For a proposed uniform-horizon estimate

\[
 \int_0^t(M(u(s)))_+ds
 \le a\nu\int_0^t V(u(s))ds
       +F_{\rm int}(\nu,T,E,K(u_0))
 \quad(0\le t<\min(T,T_{\max})),               \tag{5}
\]

the allowance must be at least c'*K_ell^4 at these K_ell.
Its constant cannot depend on the shrinking observation time.
A profile-dependent allowance or one explicitly singular as
t tends to zero is outside (5). The displayed lower growth
does not assert a matching sufficient upper bound.

## 3. Relation to the fixed-cut gate

For each fixed finite N, Fourier orthogonality and energy give

\[
 \|P_Nu_0^{(\ell)}\|_{\dot H^{1/2}}
 \le(2\pi N)^{1/2}\sqrt E,
 \quad\|Q_Nu_0^{(\ell)}\|_{\dot H^{1/2}}
 \asymp K_\ell\longrightarrow\infty.                \tag{6}
\]

Thus the NS-16 fixed-cut tail condition cannot be inferred from
energy on this family. Concentration pushes an increasing
critical-size carrier past every fixed observation cut.

| Claim | Status |
| --- | --- |
| Critical-size equivalence (2) | Sobolev and exact scaling |
| Necessary growth (3)–(5) | NS-10/15 plus (2) |
| Optimal all-data upper estimate | Open |
| Global regularity or admissible blowup | Not established |
