# NS-23 — The unresolved self-source is the remaining cut gate

9 December 2026. NS-16 bounds interactions with one finite low
observer, and NS-3 bounds a hidden/hidden return to each fixed
low mode. This stage keeps the entire high/high nonlinear
field, separates its low return from its *high-output*
enstrophy contribution, and locates a necessary divergent
channel for any hypothetical finite-time breakdown. It is a
conditional localization of the hard source, not a
singularity construction.

## 1. Exact source split at one fixed cut

Let u be a smooth mean-zero unforced periodic 3D solution.
Fix N>=1, put v=P_Nu, w=Q_Nu, and retain NS-16's
E=||u0||_2², W=||grad u||_2²/2 and V=||Delta u||_2².
Denote B(f,g)=P[(f·grad)g]. The complete source is

\[
 \begin{split}
 M&=H_N^{\rm low}+H_N^{\rm high}+C_N,\\
 H_N^{\rm low}
   &:=-\langle-\Delta v,P_NB(w,w)\rangle,\\
 H_N^{\rm high}
   &:=-\langle-\Delta w,Q_NB(w,w)\rangle,\\
 C_N&:=-\langle-\Delta u,B(v,u)+B(w,v)\rangle.
 \end{split}                                          \tag{1}
\]

No output or mixed interaction has been dropped. The first
channel returns to the observed cut; the second remains
unresolved. They are distinct from NS-1's kinetic-energy
flux R_N.

## 2. NS23-L1 — low-output return has a finite time budget

For each 0<|k|<=N, incompressibility replaces the input
derivative by the output k, and Cauchy–Schwarz on the full
convolution gives

\[
 |\widehat{P_NB(w,w)}(k)|
 \le2\pi |k|\,\|w\|_2^2.                       \tag{2}
\]

The zero coefficient vanishes. With
S_N=(sum_{0<|k|<=N}|k|²)^(1/2)
<=C(1+N)^(5/2), Parseval and energy yield

\[
 \|P_NB(w,w)\|_2\le2\pi S_N\|w\|_2^2,\quad
 \|\Delta v\|_2\le(2\pi N)^2\sqrt E,           \tag{3}
\]
\[
 \int_0^t\|w(s)\|_2^2ds
 \le\frac{1}{(2\pi N)^2}
      \int_0^t\|\nabla u(s)\|_2^2ds
 \le\frac{E}{8\pi^2\nu N^2}.                 \tag{4}
\]

Combining these, for every t<T_max,

\[
 \boxed{\int_0^t|H_N^{\rm low}(s)|ds
 \le\frac{C(1+N)^{5/2}E^{3/2}}{\nu}.}         \tag{5}
\]

The bound grows with N. Its role is finiteness for each
*fixed* observer, not a uniform all-resolution limit.

## 3. NS23-T1 — necessary high-output divergence

The cross/low terms satisfy the transport-commutator
estimate NS-16 (6):

\[
 |C_N(t)|\le A_N W(t),\qquad
 A_N=C(1+N)^{5/2}\sqrt E.                     \tag{6}
\]

Insert (1) and (6) in W'+nu*V=M:

\[
 \boxed{W'+\nu V
 \le(H_N^{\rm high})_+
     +|H_N^{\rm low}|+A_NW.}                  \tag{7}
\]

If T_*<infinity and the positive part of H_N^high has a
finite time integral up to T_* for **one fixed** N, (5)
and Gronwall keep W bounded. H1 continuation extends
the smooth solution through T_*. Equivalently,

\[
 \boxed{T_*<\infty\ \hbox{maximal}
 \Longrightarrow
 \int_0^{T_*}(H_N^{\rm high}(t))_+dt=\infty
 \quad\hbox{for every fixed }N\ge1.}          \tag{8}
\]

This is a necessary condition on the actual complete
high/high-to-high source. It says neither that T_* exists
nor that the converse is sufficient.
For the universal smooth-data class, proving a finite
positive high-output time budget at one fixed cut per datum
and finite horizon would therefore be as hard as the
global-continuation problem: global smoothness itself makes
each such integral finite on compact time intervals. The
value of (8) is **source localization**, not a reduction
of the theorem's logical difficulty.

The high-output source has two further **exact** readings.
For the high-pass field alone put
`S(w)=(grad w+grad w^T)/2` and
`Pi_r[w]=<P_r w,B(w,w)>`. The NS-4 algebra applies to
any smooth divergence-free field, regardless of whether it
separately solves the equation. Thus

\[
 \boxed{H_N^{\rm high}=\mathcal M(w)
   =-4\int_{\mathbb T^3}\det S(w)\,dx
   =4\pi^2\int_N^\infty2r\,\Pi_r[w]\,dr.}   \tag{8a}
\]

There is no contribution below `N`, since `P_r w=0` there.
The boundary at infinity vanishes for smooth `w`. The energy
pairing `<w,B(w,w)>=0` does not force its weighted gradient
pairing, determinant or signed scale moment to vanish. The
high-pass field is **not** claimed to evolve autonomously:
the mixed source remains in `C_N`. Equation (8) consequently
requires divergent positive high-pass strain source at every
fixed cut if a finite breakdown occurs. The low returned
channel still has the energy-paid budget (5).

## 4. Fixed-energy stress test of the remaining channel

Take the NS-15 smooth concentrated family on
0<=t<=t_ell=delta*ell^(-5/2). It has fixed initial
energy, integral M >=c*ell², integral V<=C*ell^(3/2),
and uniform rescaled H6 control. Since
W(u_ell(t))=ell² W(w_ell(ell^(5/2)t)), the last bound
also gives integral_0^t_ell W<=C*ell^(-1/2).

For each **fixed** N, equations (1), (5), (6) imply

\[
 \begin{split}
 \int_0^{t_\ell}(H_N^{\rm high})_+dt
 &\ge\int_0^{t_\ell}M\,dt
       -\int_0^{t_\ell}|H_N^{\rm low}|dt
       -\int_0^{t_\ell}|C_N|dt\\
 &\ge c\ell^2-C_N'\ell^{-1/2}-C_N''
                 \longrightarrow\infty.
 \end{split}                                          \tag{9}
\]

Here C_N',C_N'' may depend on fixed N, nu and the seed,
but not ell. Thus even this isolated high-output source
cannot have a uniform-horizon upper budget from initial
energy alone. The family consists of local smooth flows;
(9) is not a single-solution blowup.

The high-frequency shear of NS-1, by contrast, can have
a large hidden critical norm while B(w,w)=0 and
H_N^high=0. A tail-size reading by itself does not
identify the active nonlinear self-source. The remaining
proof route needs signed or viscosity-compensated
control of H_N^high with sufficient initial-scale or
dynamic information.

| Claim | Status |
| --- | --- |
| Complete cut decomposition (1) | Exact bilinear expansion |
| Low-output budget (2)–(5) | Full convolution, Poincare and energy |
| Necessary high-output divergence (7)–(8) | Conditional H1 continuation |
| High-pass strain/flux readings (8a) | Exact NS-4 identity applied to Q_Nu |
| Fixed-energy high-output stress test (9) | NS-15 scaling and fixed-cut estimates |
| Universal high-output bound or admissible blowup | Open |
