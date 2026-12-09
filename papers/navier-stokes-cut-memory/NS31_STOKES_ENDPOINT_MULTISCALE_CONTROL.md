# NS-31 — A multiscale Stokes stress test at the middle-strain endpoint

9 December 2026. NS-29's **single** fixed-energy concentration
has an order-one `L^1_t L^infinity_x` positive-middle-strain
reading. Several separated scales can accumulate such readings.
This stage proves that accumulation for the **linear Stokes
equation**, at exactly fixed kinetic energy. It is a negative
control on an energy-plus-heat shortcut, **not** a Navier–Stokes
counterexample or an all-data regularity theorem.

## 1. A divergence-free planar-wavevector heat packet

On the unit two-torus let the periodic heat kernel be

\[
 K_s(x_1,x_2)=\sum_{k\in\mathbb Z^2}
 e^{-4\pi^2s|k|^2}e^{2\pi i k\cdot x},\qquad s>0.
                                                        \tag{1}
\]

Extend the following three-component field independently
of `x_3` to the unit three-torus:

\[
 U_s=(\partial_1\partial_2^2K_s,
       -\partial_1^2\partial_2K_s,
       2\partial_2^3K_s),\qquad F_s=s^2U_s.      \tag{2}
\]

The first two components are a planar streamfunction
velocity with streamfunction `partial_1 partial_2 K_s`;
the third is an admitted vertical scalar. Thus `U_s` is
real, smooth, mean zero and exactly divergence free.
The heat semigroup gives

\[
 e^{\nu t\Delta}F_s=s^2 U_{s+\nu t}.          \tag{3}
\]

At `x=(0,0,x_3)`, parity of the Fourier sums makes its
strain matrix

\[
 S(U_s)(0)=
 \begin{pmatrix}A_s&0&0\\0&-A_s&B_s\\0&B_s&0\end{pmatrix},
 \quad
 A_s=\partial_1^2\partial_2^2K_s(0)>0,
 \quad B_s=\partial_2^4K_s(0)>0.             \tag{4}
\]

The equal roles of `k_1,k_2` and Cauchy–Schwarz give
`B_s>=A_s` for every `s>0`. The ordered middle eigenvalue
of (4) is

\[
 \lambda_2(S(U_s)(0))=
 \min\left\{A_s,{\sqrt{A_s^2+4B_s^2}-A_s\over2}\right\}
 \ge {\sqrt5-1\over2}A_s>0.                 \tag{5}
\]

The positive entries and their sign pattern persist under
any positive sum of packets at the **same** spatial point.
For sufficiently small `s`, elementary lattice counting in
the annulus `|k_1|,|k_2|` comparable to `s^(-1/2)` yields
fixed constants `c,C,s_0>0` with

\[
 c s^{-3}\le A_s\le C s^{-3}
 \qquad(0<s\le s_0).                          \tag{6}
\]

The lower bound uses order `s^(-1)` lattice points, each
with `k_1^2 k_2^2` of order `s^(-2)` and a uniformly
positive heat weight; the upper bound is the corresponding
Gaussian sum estimate.

## 2. NS31-T1 — fixed energy, unbounded endpoint heat reading

Fix `nu,T,E_0>0`. Choose `j_0` large enough that
`2s_j<=s_0` and `s_j/nu<=T` for every `j>=j_0`, where
`s_j=4^(-j)`. With `a_j=1/j`, set

\[
 f_n=\sum_{j=j_0}^{j_0+n-1}a_jF_{s_j},
 \qquad z_n(t)=e^{\nu t\Delta}f_n.             \tag{7}
\]

Every `z_n` is a globally smooth, divergence-free
**Stokes** solution. At the origin its strain keeps the
matrix form (4), with
`A(t)=sum_j a_j s_j^2 A_(s_j+nu*t)` and
`B(t)=sum_j a_j s_j^2 B_(s_j+nu*t)>=A(t)`.
Therefore (5)–(6), positivity, and the interval
`0<=t<=s_j/nu` give

\[
 \begin{split}
 \int_0^T\|\lambda_2^+(S(z_n(t)))\|_\infty dt
 &\ge c\int_0^T A(t)dt\\
 &\ge c\sum_{j=j_0}^{j_0+n-1}
   a_j s_j^2\int_0^{s_j/\nu}
                  (s_j+\nu t)^{-3}dt\\
 &\ge {c'\over\nu}\sum_{j=j_0}^{j_0+n-1}{1\over j}
 \longrightarrow\infty.\end{split}                \tag{8}
\]

The unnormalized energies of `f_n` are bounded above and
below uniformly in `n`. Indeed Fourier Parseval gives
`||F_s||_2^2` bounded above and below for small `s`, and

\[
 0\le\langle F_s,F_r\rangle
 \le C {s^2r^2\over(s+r)^4}
 \le C\left({\min(s,r)\over\max(s,r)}\right)^2.
                                                        \tag{9}
\]

All cross pairings are nonnegative because the Fourier
coefficients of the **same** three derivative fields are
paired with positive heat weights. For `s_j=4^(-j)`,
the off-diagonal kernel in (9) decays as `16^(-|i-j|)`.
Thus `0<c_*<=||f_n||_2^2<=C_*<infinity`: the lower
bound uses the first positive packet, and the upper bound
uses `sum_j a_j^2<infinity` and the summable cross kernel.

Finally normalize `\widetilde f_n=\sqrt{E_0}
f_n/||f_n||_2`. Its energy is **exactly** `E_0`,
and its globally smooth Stokes evolution still satisfies
the divergent lower bound (8), up to a fixed factor.
Hence no universal finite function of only `E_0,nu,T`
can bound this endpoint time norm for all smooth
divergence-free **Stokes** data.

## 3. Exact nonlinear lift gate

The initial data (7) have planar wavevectors and thus
generate globally smooth 2D-velocity-plus-passive-scalar
**Navier–Stokes** solutions. But their Navier–Stokes
evolution `u_n` is generally **not** the heat flow `z_n`:
horizontal self-advection and vertical transport remain.
No nonlinear lower bound is asserted here.

The ordered-eigenvalue map is Lipschitz in the strain
matrix. A sufficient route to transfer (8) to the actual
Navier–Stokes family would be a quantitative error estimate

\[
 \int_0^T\|S(u_n(t)-z_n(t))\|_\infty dt
 =o(\log n),                                      \tag{10}
\]

or another direct lower bound that survives transport.
Neither follows from the Stokes proof. Even a successful
nonlinear transfer would rule out only an **energy-only**
endpoint allowance across globally smooth data; it would
not construct a blowup or disprove a bound depending on
the full initial profile. The all-data compensated source
gate of NS-26 remains open.

| Claim | Status |
| --- | --- |
| Positive middle strain of one heat packet (1)–(6) | Exact parity, lattice and eigenvalue argument |
| Fixed-energy Stokes endpoint obstruction (7)–(9) | Exact heat superposition and Parseval estimate |
| Nonlinear Navier–Stokes transfer (10) | Open quantitative error gate |
| Universal Navier–Stokes regularity or admissible blowup | Not established |
