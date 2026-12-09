# NS-32 — Nonlinear quadrant sign for a multiscale middle-strain packet

9 December 2026. NS-31 is an endpoint obstruction for **Stokes**; it does
not control nonlinear transport. Here a different, still explicit
heat-kernel packet has a sign geometry that survives the actual
unforced Navier–Stokes flow. This proves a qualitative nonlinear
middle-strain statement on a globally smooth 2D-plus-scalar class.
It does **not** give the multiscale quantitative lower bound for that
nonlinear flow or settle an all-data three-dimensional problem.

## 1. A packet with quadrant-positive vorticity

Work on `T^3=R^3/Z^3`, with all fields independent of `x_3`. Set

\[
 h_s(x)=\sum_{m\in\mathbb Z}e^{-4\pi^2sm^2}e^{2\pi imx},
 \qquad K_s(x,y)=h_s(x)h_s(y),\qquad s>0.                 \tag{1}
\]

The one-dimensional heat kernel is strictly positive and even.
It is strictly decreasing on `(0,1/2)`: put
`q=e^{-4*pi^2*s}` and use the Jacobi triple product

\[
 h_s(x)=\prod_{r\ge1}(1-q^{2r})
       (1+2q^{2r-1}\cos(2\pi x)+q^{4r-2}).             \tag{2}
\]

Every factor is positive, and its logarithmic derivative is a
strictly negative multiple of `sin(2*pi*x)` on that interval.
The product and logarithmic derivative converge for each `s>0`.
Equivalently, see NIST DLMF 20.5.3 and 20.5.12.

Define the horizontal vorticity, streamfunction, horizontal velocity,
and vertical passive scalar by

\[
 \omega_s=\partial_x\partial_y K_s,
 \quad \psi_s=(-\Delta_{xy})^{-1}\omega_s,
 \quad v_s=(\partial_y\psi_s,-\partial_x\psi_s),
 \quad \theta_s=2\partial_yK_s.                         \tag{3}
\]

The inverse Laplacian means the zero-mean periodic inverse.
The extended three-component packet is
`F_s=s(v_s^1,v_s^2,theta_s)`. It is smooth, mean zero and
divergence free; its horizontal curl is exactly `omega_s`.
For `Q=(0,1/2)^2`, (1)–(3) give

\[
 \omega_s=h_s'(x)h_s'(y)>0,
 \qquad \theta_s=2h_s(x)h_s'(y)<0\quad\hbox{on }Q.       \tag{4}
\]

Vorticity and streamfunction are odd in each horizontal variable;
`v^1` is odd in `x`, even in `y`; `v^2` is even in `x`, odd in
`y`; the scalar is even in `x`, odd in `y`.

## 2. NS32-T1 — the heat endpoint still accumulates at fixed energy

At `(x,y)=(0,0)`, parity gives

\[
 S(v_s^1,v_s^2,\theta_s)=
 \begin{pmatrix} A_s&0&0\\0&-A_s&B_s\\0&B_s&0\end{pmatrix},
 \quad
 A_s=\partial_x\partial_y\psi_s(0)>0,
 \quad B_s=\partial_y^2K_s(0)<0.                       \tag{5}
\]

Writing `k=(k_1,k_2)`, the two entries have the explicit sums

\[
 A_s=(2\pi)^2\sum_{k\ne0}
      {k_1^2k_2^2\over |k|^2}e^{-4\pi^2s|k|^2},
 \quad
 |B_s|=(2\pi)^2\sum_k k_2^2e^{-4\pi^2s|k|^2}\ge A_s. \tag{6}
\]

Thus the ordered middle eigenvalue at the origin is at least
`c_0*A_s`, with `c_0=(sqrt(5)-1)/2`. The sign of `B_s`
does not affect the eigenvalues. Gaussian lattice bounds on the
annulus `|k_1|,|k_2|` comparable to `s^(-1/2)` yield
`c*s^(-2)<=A_s<=C*s^(-2)` when `s` is sufficiently small.

Fix `nu,T,E_0>0`, take `s_j=4^(-j)`, `a_j=1/j`, and a fixed
large `j_0` for which `2*s_j` lies in this small-`s` range and
`s_j/nu<=T`. Put

\[
 f_n=\sum_{j=j_0}^{j_0+n-1}a_js_j(v_{s_j},\theta_{s_j}),
 \qquad z_n(t)=e^{\nu t\Delta}f_n.                    \tag{7}
\]

Heat commutes with the derivatives and periodic inverse Laplacian,
so each Stokes packet becomes
`s_j(v_(s_j+nu*t),theta_(s_j+nu*t))`.
All origin `A` contributions have the same positive sign, and
all `B` contributions the same negative sign with `|B|>=A`.
Therefore

\[
 \int_0^T\|\lambda_2^+(S(z_n(t)))\|_\infty\,dt
 \ge c\sum_{j=j_0}^{j_0+n-1}a_js_j
         \int_0^{s_j/\nu}(s_j+\nu t)^{-2}\,dt
 \ge {c'\over\nu}\sum_{j=j_0}^{j_0+n-1}{1\over j}.
                                                               \tag{8}
\]

These `f_n` have squared `L^2` norms bounded above and away from
zero uniformly in `n`. Parseval gives

\[
 \langle F_s,F_r\rangle
 =sr(2\pi)^2\sum_{k\ne0}
   \left({k_1^2k_2^2\over|k|^2}+4k_2^2\right)
   e^{-4\pi^2(s+r)|k|^2}
 \in\left[0,{Csr\over(s+r)^2}\right].                \tag{9}
\]

For small `s`, the diagonal expression in (9) is between two
positive constants by the same annulus count. For the geometric
scales `s_j`, off-diagonal pairings are at most
`C*4^(-|i-j|)`; `sum_j a_j^2<infinity` gives the uniform
upper bound, and the first packet gives the lower bound because
every cross pairing is nonnegative. Multiplying `f_n` by
`sqrt(E_0)/||f_n||_2` makes `||f_n||_2^2=E_0` exactly,
while preserving the divergent Stokes bound (8).

## 3. NS32-T2 — the *nonlinear* sign geometry survives

Let `u_n=(v_n,theta_n)` be the actual unforced Navier–Stokes
solution with the **normalized** datum from (7). Each is globally
smooth: its wavevectors remain in the horizontal plane, so `v_n`
is a two-dimensional Navier–Stokes velocity and `theta_n` an
advected-diffused passive scalar. No uniform-in-`n` smooth norm
is asserted.

Reflection symmetry and smooth uniqueness preserve the parities
listed after (4). In particular, for the horizontal curl
`omega_n` and the vertical component `theta_n`, the exact equations
are

\[
 \partial_t\omega_n+v_n\cdot\nabla\omega_n
       =\nu\Delta_{xy}\omega_n,
 \qquad
 \partial_t\theta_n+v_n\cdot\nabla\theta_n
       =\nu\Delta_{xy}\theta_n.                      \tag{10}
\]

On the quadrant `Q`, oddness gives zero vorticity on all four
sides. For the scalar, `y=0,1/2` are zero Dirichlet sides and
`x=0,1/2` are zero normal-derivative sides. The horizontal
velocity has zero normal component on each side, by its parity.
The parabolic maximum/strong maximum principles applied to (10)
and (4) therefore give

\[
 \omega_n(t,x,y)>0,
 \qquad \theta_n(t,x,y)<0
 \qquad (t\ge0,\ (x,y)\in Q).                          \tag{11}
\]

Let `psi_n=(-Delta_xy)^(-1)omega_n`. Its odd-odd parity makes
it zero on `partial Q`; `-Delta_xy psi_n=omega_n>0` in `Q`.
The elliptic maximum principle gives `psi_n>0` in `Q`.
In fact its corner coefficient is **strictly** positive:
choose a small square `(0,epsilon)^2`. Hopf's lemma on its
adjacent straight boundary sides and interior positivity give
one `c(t)>0` such that `psi_n>=c(t)*x*y` on the square's
outer two edges; both sides are zero on the axes.
Since `-Delta(psi_n-c(t)*x*y)=omega_n>=0`, comparison gives
`psi_n>=c(t)*x*y` throughout the square. The odd-odd Taylor
expansion at the origin then yields

\[
 A_n(t):=\partial_x\partial_y\psi_n(t,0)>0.
                                                               \tag{12}
\]

The scalar is even in `x`, so reflect it across `x=0`;
it remains strictly negative above the straight side `y=0`.
The parabolic boundary-point lemma (and direct differentiation
of (1) at initial time) gives

\[
 C_n(t):=\partial_y\theta_n(t,0)<0
 \qquad(t\ge0).                                       \tag{13}
\]

Consequently the actual nonlinear strain at the origin is

\[
 S(u_n(t),0)=
  \begin{pmatrix}A_n(t)&0&0\\0&-A_n(t)&C_n(t)/2\\
  0&C_n(t)/2&0\end{pmatrix},
 \qquad
 \lambda_2(S(u_n(t),0))
 =\min\!\left\{A_n(t),
      {\sqrt{A_n(t)^2+C_n(t)^2}-A_n(t)\over2}\right\}>0.
                                                               \tag{14}
\]

This is a genuine **nonlinear** sign and orientation result for
every member of the fixed-energy family and every finite time.
The positive constants `c(t)`, `A_n(t)` and `|C_n(t)|` are
allowed to depend on `n` and `t`; strict positivity alone cannot
be integrated into a uniform multiscale lower bound.

## 4. Quantitative lift still required

Equation (8) holds for the Stokes flow `z_n`, while (14) holds
for the nonlinear flow `u_n`. It has **not** been shown that

\[
 \int_0^T\lambda_2(S(u_n(t),0))\,dt
       \ge c_{E_0,\nu,T}\log n,                         \tag{15}
\]

or that the strain difference from Stokes is `o(log n)` in
`L^1_t L^infinity_x`. Preserving the quadrant signs does not
preserve the size of each heat scale or the ratio
`|C_n(t)|/A_n(t)`. A precise next gate is a scale-resolved
transport estimate for the positive elliptic corner coefficient
**and** the scalar boundary derivative over each viscous time
window. Even (15), if proved, would only refute an energy-only
endpoint allowance across smooth data; it would not prove
three-dimensional blowup or universal regularity. The complete
high-pass compensated-source gate of NS-26 remains open.

| Claim | Status |
| --- | --- |
| Quadrant signs of (3) | Exact theta-product derivation |
| Fixed-energy Stokes endpoint accumulation | Exact heat, lattice and Parseval argument |
| Nonlinear signs and positive middle strain at the origin | Exact 2D maximum principle and corner comparison |
| Nonlinear logarithmic time budget (15) | Open scale-persistence gate |
| An all-data unforced 3D Clay alternative | Not established |

**External formula:** NIST Digital Library of Mathematical Functions,
[20.5.3 and 20.5.12](https://dlmf.nist.gov/20.5), for the Jacobi
product and its logarithmic derivative. Standard parabolic and
elliptic maximum principles are applied to the explicitly stated
periodic 2D reduction; no external 3D regularity claim is imported.
