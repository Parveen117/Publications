# NS-43 — One rough finite-energy trajectory with infinite initial endpoint cost

9 December 2026. NS-35 has a sequence of **smooth**
fixed-energy data whose nonlinear positive-middle-strain
time integrals grow like `log n`. The positive Fourier
packet coefficients admit an `L^2` limit. This note
constructs **one** finite-energy, nonsmooth initial datum
whose unforced 2D-plus-passive-scalar Navier–Stokes
solution is smooth at every positive time and has an
infinite `L_t^1 L_x^infinity` positive-middle-strain
integral from the initial instant. The divergence is at
the **rough initial trace**; it is not finite-time blowup
from smooth data and does not resolve a Clay alternative.

## 1. The infinite packet exists in `L^2` but not `H^1`

Use NS-32's packets `F_(s_j)`, `s_j=4^(-j)`, and
`a_j=1/j` for all `j>=j_0`. The Gram formula NS-32
(9) and its geometric off-diagonal bound imply, for
finite index sets,

\[
 \left\|\sum_{j=r}^m a_jF_{s_j}\right\|_2^2
 \le C\sum_{j=r}^m a_j^2
 \longrightarrow0\quad(r\longrightarrow\infty).
                                                        \tag{1}
\]

This is Schur's bound for the matrix
`4^(-|i-j|)` on `ell^2`. Thus
`H_infty=sum_(j>=j0) j^(-1)F_(s_j)` converges in
`L^2(T^3)`. Positivity of every Gram pairing and the
first diagonal term give `0<c<=||H_infty||_2^2<=C`.

At each horizontal Fourier index `k`, all packet
coefficients are a **positive scalar**
`s_j*exp(-4*pi^2*s_j*|k|^2)` times one vector `W(k)`
independent of `j`. Hence no frequency can cancel in
the infinite sum. By NS-36 (2), for every `m>=j_0`,

\[
 \|\nabla H_\infty\|_2^2
 \ge a_m^2\|\nabla F_{s_m}\|_2^2
 \ge c\frac{4^m}{m^2}.
                                                        \tag{2}
\]

The right side grows without bound, so `H_infty` is
**not** in `H^1`. The odd-in-`y` packet scalar is `L^2`
orthogonal to NS-35's even-even vertical reservoir `b`.
Choose one sufficiently small `rho>0`, with
`rho^2*||H_infty||_2^2<E_0/2` and the NS-35 perturbation
margin, and put

\[
 \beta_\infty
 =2\sqrt{E_0-\rho^2\|H_\infty\|_2^2},
 \quad f_\infty=\rho H_\infty+\beta_\infty b.
                                                        \tag{3}
\]

Then `f_infty` is mean-zero, divergence free, has exact
energy `||f_infty||_2^2=E_0`, and is not in `H^1`.
The vertical and horizontal packet components retain
their planar 2D-plus-scalar structure.

## 2. A genuine smooth positive-time evolution

Two-dimensional Navier–Stokes from an `L^2` horizontal
datum has a unique global energy-class solution that is
smooth at positive times. The vertical component solves
the corresponding linear passive advection-diffusion
equation from an `L^2` datum and is also smooth for
every positive time. Denote the resulting unforced
three-component solution by `u_infty(t)`. It takes
`f_infty` as its strong `L^2` trace at `t=0` and is
globally smooth on every strip `[tau,infinity)` with
`tau>0`.

For the precise solution class, see the introductory
statement in Cheskidov–Luo,
[*L²-critical nonuniqueness for the 2D Navier–Stokes
equations*](https://arxiv.org/abs/2105.12117): an `L²`
divergence-free torus datum has a global positive-time
smooth solution unique within `C_t L²` weak solutions.
Its nonuniqueness examples lie outside that stated class.

For completeness, truncate `H_infty` at index `m` and
adjust the reservoir coefficient as in NS-35 (2).
Equation (1) gives strong convergence of the smooth
initial data to (3) in `L^2`. The 2D energy stability,
passive-scalar energy stability and positive-time
parabolic smoothing give convergence of these globally
smooth flows in `C^1` on every compact positive-time
strip. This also passes NS-34's period-uniform
positive-time perturbation estimate to the infinite
tail by approximation; no initial `C^m` norm of the
tail is required.

## 3. NS43-T1 — a single infinite endpoint history

At each sufficiently large scale `j`, split the rescaled
initial profile exactly as in NS-35 (4): its low part
is `beta_infty*b` plus all packets with `k<j`, and its
`L^2` tail contains **every** packet with `k>=j`.
NS-35 (5) remains valid without a terminal index:

\[
 \delta_j\le C(\sqrt{s_j}+\rho/j),
 \qquad\varepsilon_j^2
 \le C\rho^2\sum_{k\ge j}k^{-2}
 \le C'\rho^2/j.                              \tag{4}
\]

Heat smoothing makes the origin strain of the infinite
packet sum absolutely convergent at every positive time.
Each packet contributes with the same signs, so the
selected scale on `I_j=[s_j/2,s_j]` still has the
rescaled Stokes signal at least `c_nu*rho/j`.
The NS-34 lemma, passed through the approximations
above, bounds the actual-minus-heat rescaled strain by
`C_nu*rho^2/j`. Choose the fixed `rho` sufficiently
small and then `j` sufficiently large. Weyl's inequality
and the reverse rescaling give

\[
 \int_{I_j}
   \|\lambda_2^+(S(u_\infty(t)))\|_\infty dt
 \ge c_\nu\frac{\rho}{j}
 \quad\text{for every }j\ge J.                 \tag{5}
\]

These disjoint windows accumulate at `t=0` and fit in
any fixed `(0,T)`. Summing (5) proves

\[
 \boxed{\displaystyle
 \int_0^T\|\lambda_2^+(S(u_\infty(t)))\|_\infty dt
 =+\infty\qquad\text{for every }T>0.}        \tag{6}
\]

On every `[tau,T]`, `tau>0`, the same integral is
finite because the trajectory is smooth there. Thus
(6) is an **initial-layer** divergence of one rough
finite-energy solution. It cannot be shifted to a
positive terminal blowup time by time reversal of a
viscous equation, nor does it meet the Clay smooth
initial-datum hypothesis. It shows why the finite-data
NS-35 lower bounds cannot be promoted to a smooth
single-datum singularity by simply taking `n->infinity`.

| Claim | Status |
| --- | --- |
| `L²` limit with infinite initial `H¹` cost (1)–(3) | Positive Gram/Parseval and NS-36 |
| Positive-time smooth unforced flow | Standard 2D Navier–Stokes and passive scalar smoothing |
| Infinite initial endpoint history (4)–(6) | NS-34 microscopic estimate, same-sign heat packets and harmonic sum |
| Positive-time breakdown from a smooth datum | Not established |
