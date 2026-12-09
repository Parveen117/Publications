# NS-16 — A critical-tail continuation dock for the complete source

9 December 2026. The NS-12 small-data estimate controls the entire
critical norm. Here the finite Fourier cut is treated as an admitted
observer: low modes can be arbitrarily large at a fixed cutoff, while
the *unresolved* critical tail is small. This gives a rigorous
conditional large-low-mode continuation criterion. It is a standard
PDE mechanism written in the NS-1 source notation, not a proof that
the required tail condition holds for every datum.

## 1. Exact split and the high/high balance

Let `u` be a smooth, mean-zero, divergence-free solution of the
unforced periodic three-dimensional equation with viscosity `nu>0`.
Fix one finite Fourier radius `N>=1`, and write

\[
 v=P_Nu,\qquad w=Q_Nu=(I-P_N)u,\qquad
 E=\|u_0\|_2^2,\qquad K_N(t)=\|w(t)\|_{\dot H^{1/2}}.
                                                        \tag{1}
\]

Put `W=||grad u||_2²/2`, `V=||Delta u||_2²`. The energy law gives
`||u(t)||_2<=sqrt(E)`; the complete enstrophy identity is

\[
 W'+\nu V=M,
 \qquad M=-\langle-\Delta u,(u\cdot\nabla)u\rangle.
                                                        \tag{2}
\]

No interaction is thrown away. The exact decomposition is

\[
 (u\cdot\nabla)u=(w\cdot\nabla)w
                   +(v\cdot\nabla)u+(w\cdot\nabla)v.
                                                        \tag{3}
\]

The three-dimensional Sobolev bounds and Fourier interpolation yield

\[
 \begin{split}
 |\langle-\Delta u,(w\cdot\nabla)w\rangle|
 &\le\|\Delta u\|_2\|w\|_6\|\nabla w\|_3\\
 &\le C\|\Delta u\|_2
       \|w\|_{\dot H^1}\|w\|_{\dot H^{3/2}}\\
 &\le C K_N(t)\|\Delta u\|_2\|\Delta w\|_2
 \le C K_N(t)V.
 \end{split}                                         \tag{4}
\]

The interpolation exponents are `2/3,1/3` for `Hdot^1` and
`1/3,2/3` for `Hdot^(3/2)` between `Hdot^(1/2)` and `Hdot^2`.
This estimates the **full high/high interaction**; it is not a
claim that every individual triad has a favorable sign.

## 2. Low modes cost a finite, explicit cutoff constant

Bernstein and the energy law on the unit torus give

\[
 \|\nabla v(t)\|_\infty
 \le C(1+N)^{5/2}\sqrt E,\qquad
 \|\nabla^2v(t)\|_\infty
 \le C(1+N)^{7/2}\sqrt E.                  \tag{5}
\]

Integrate by parts against the divergence-free transport
fields v,w. The leading transport derivative of
|grad u|² vanishes for the v term. For the w term one
derivative lands either on w or on the low field v.
In indices the first pairing reduces exactly to
\(\int(\partial_j u_i)(\partial_j v_k)(\partial_k u_i)\);
the remaining transport integral
\(\int v_k\partial_k|\nabla u|^2/2\) is zero.
The high-mode Poincare estimate
||w||_2<=(2*pi*N)^(-1)||grad w||_2 gives

\[
 \begin{split}
 |\langle-\Delta u,(v\cdot\nabla)u\rangle|
 &\le\|\nabla v\|_\infty\|\nabla u\|_2^2,\\
 |\langle-\Delta u,(w\cdot\nabla)v\rangle|
 &\le\|\nabla u\|_2
   \bigl(\|\nabla w\|_2\|\nabla v\|_\infty
          +\|w\|_2\|\nabla^2v\|_\infty\bigr)\\
 &\le C(1+N)^{5/2}\sqrt E\,\|\nabla u\|_2^2.
 \end{split}                                         \tag{6}
\]

The constants in (4)–(6) are absolute torus Sobolev/Bernstein
constants; they do not depend on the evolving high frequency.
Combining (2)–(6) proves the complete-source inequality

\[
 \boxed{W'+\bigl(\nu-C K_N(t)\bigr)V
 \le C(1+N)^{5/2}\sqrt E\,W.}               \tag{7}
\]

The finite-cut terms need no viscosity tax or additive
forcing in this sharper transport-commutator form.

## 3. NS16-T1 — fixed-cut critical-tail continuation

If a single finite `N` and a single absolute constant chosen as
in (4) obey

\[
 \boxed{\sup_{0\le t<T_*}K_N(t)\le\nu/(4C)}          \tag{8}
\]

on a smooth interval with `T_*<infinity`, (7) leaves at least
`nu*V/2` on its left. Gronwall gives a finite bound on `W(t)`
through `T_*`, depending on `N,E,nu,T_*` and `W(0)`.
The classical `H^1` continuation criterion then extends the
smooth solution past `T_*` if this was its putative maximal time.
There is **no smallness assumption on the low modes** `v`.

Equivalently, a hypothetical finite maximal smooth time `T_*`
requires, for **every fixed finite** `N`,

\[
 \boxed{\limsup_{t\uparrow T_*}
     \|Q_Nu(t)\|_{\dot H^{1/2}}\ge\nu/(4C).} \tag{9}
\]

Indeed, a strict smaller limsup would give (8) on a terminal
subinterval and (7) would continue from its smooth left endpoint.
This describes an unavoidable escape beyond every fixed observer
if blowup occurs; it does not say that such an escape occurs.

The mechanism has a direct balance reading: a fixed observer's
large low modes contribute a finite growth coefficient, while
the unresolved high/high source is absorbable only if its
critical-size carrier stays uniformly below viscosity. NS-15's
fixed-energy concentration family has a critical norm growing
with concentration and does not meet (8) at a fixed cut.

## 4. Open certification gate

For any already smooth *closed* interval, a sufficiently high cut
has a small tail by compactness. The content of (8) is that **one
fixed cut works uniformly up to a proposed finite maximal time**.
Energy alone does not certify it: NS-9/10/15 exhibit unresolved
activity at fixed energy. A genuine all-data solution would have
to prove this criterion for each datum, or establish a different
signed, dynamically compensated bound. No such certification is
given here.

| Claim | Status |
| --- | --- |
| High/high estimate (4), low-mode bounds (5)–(6) | Written complete-source Sobolev proof |
| Conditional fixed-cut continuation (7)–(8) | Classical `H^1` continuation applied to the derived inequality |
| Uniform tail smallness for every large datum | Open |
| A Clay alternative or native TVSP constitutive map | Not established |
