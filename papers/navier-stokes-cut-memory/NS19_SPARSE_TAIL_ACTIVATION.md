# NS-19 — Sparse high-tail activation under the energy law

9 December 2026. NS-16 gives a sufficient fixed-cut critical-tail
smallness condition for continuation. The ordinary energy law already
makes the *time spent* above such a tail threshold small at high cuts.
The difference between average control and uniform control is the
remaining temporal-intermittency gate. This is an exact estimate for
smooth unforced periodic solutions, not a blowup construction.

## 1. NS19-T1 — an all-data occupation bound

Use NS-16's mean-zero notation

\[
 E=\|u_0\|_2^2,\quad Q_N=I-P_N,\quad
 K_N(t)=\|Q_Nu(t)\|_{\dot H^{1/2}},
 \qquad N\ge1.
\]

For every smooth time, each Fourier mode in Q_N has |k|>N.
Consequently Parseval gives

\[
 \begin{split}
 K_N(t)^2
 &=\sum_{|k|>N}(2\pi|k|)|\widehat u(k,t)|^2\\
 &\le\frac1{2\pi N}
       \sum_{|k|>N}(2\pi|k|)^2|\widehat u(k,t)|^2
 \le\frac{\|\nabla u(t)\|_2^2}{2\pi N}.
 \end{split}                                          \tag{1}
\]

The exact unforced energy identity implies
nu*integral_0^t ||grad u||_2² ds <= E/2. Therefore

\[
 \boxed{\int_0^{t}K_N(s)^2ds
       \le\frac{E}{4\pi\nu N},
       \qquad t<T_{\max}.}                            \tag{2}
\]

For any threshold theta>0 and any interval [0,t] of smooth
evolution, Chebyshev's inequality yields the measurable-time bound

\[
 \boxed{\bigl|\{s\in[0,t]:K_N(s)\ge\theta\}\bigr|
       \le\frac{E}{4\pi\nu N\theta^2}.}               \tag{3}
\]

No low-mode approximation, positive-source sign, or extra
regularity assumption enters (1)–(3). These bounds also hold
for a solution approaching a finite maximal smooth time,
with [0,t] replaced by [0,T_max) through monotone limits.

## 2. The necessary pattern at a hypothetical finite endpoint

Let C be the constant in NS-16 (4), and set
theta=nu/(4C). If the maximal smooth time T_* were finite,
NS-16 (9) would require, for each fixed finite N,

\[
 \limsup_{t\uparrow T_*}K_N(t)\ge\theta.
                                                        \tag{4}
\]

For the weaker threshold theta/2, this forces a time above
theta/2 arbitrarily near T_* at *each fixed* N. Yet (3)
bounds the total duration of those times by

\[
 \bigl|\{t<T_*:K_N(t)\ge\theta/2\}\bigr|
 \le\frac{16C^2E}{\pi\nu^3N}.                  \tag{5}
\]

In particular, choose t_N in (T_*-1/N,T_*) with
K_N(t_N)>theta/2 (adjust the interval's left endpoint if
needed). Then t_N tends to T_* while the required
resolution N tends to infinity, and each fixed-cut
superlevel set has occupation at most O(1/N).

This **necessary needle pattern** is not contradictory:
arbitrarily short, arbitrarily high-frequency bursts can have
small time measure and still violate NS-16's supremum
condition. Proving that the actual Navier–Stokes dynamics
exclude such a pattern would be a new all-data theorem;
(2)–(5) alone do not do so.

## 3. Relation to the compact concentration test

NS-15's concentrated smooth family has a large fixed-cut
critical tail initially while its explicitly controlled
physical interval shrinks like ell^(-5/2). Such short activity
is compatible with (3), which bounds total occupied time
rather than peak height or persistence. An attempted
upgrade from the energy law to a uniform critical-tail
bound must establish a dynamical time-modulus or a
source-specific cancellation, and survive that
concentration family.

| Claim | Status |
| --- | --- |
| Time-integrated high-tail bound (1)–(2) | Exact Parseval plus energy |
| Superlevel occupation (3), (5) | Chebyshev and NS-16 conditional criterion |
| Exclusion of shrinking critical-tail bursts | Open |
| All-data global smoothness or admissible blowup | Not established |
