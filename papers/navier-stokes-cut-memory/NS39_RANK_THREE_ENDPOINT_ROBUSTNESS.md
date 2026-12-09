# NS-39 — The endpoint negative test survives genuine 3D coupling

9 December 2026. NS-35's nonlinear fixed-energy endpoint family
is globally smooth because it lies in a two-dimensional
wavevector plane. Here each datum receives a nonzero
third-direction wave. Standard finite-interval smooth
stability preserves the endpoint lower bound, and an
isolated Fourier coefficient shows actual cross-plane
nonlinear coupling. This stage proves smoothness through the specified finite
horizon. NS-41 subsequently upgrades each perturbed member
to global smoothness by a late-time small-data handoff.
No 3D singularity follows.

## 1. A transverse wave with a nonzero projected interaction

Use the NS-35 base datum

\[
 f_n=\rho H_n+\beta_n b,
 \qquad b=(0,0,\cos(2\pi x_1)\cos(2\pi x_2)),
                                                        \tag{1}
\]

with squared `L^2` norm exactly `E_0` and a fixed small
`rho>0`. Add the smooth mean-zero solenoidal wave

\[
 h(x)=(0,\sin(2\pi(x_1+x_3)),0),
 \quad p=(1,0,1),\quad \widehat h(p)=-\tfrac{i}{2}e_2.
                                                        \tag{2}
\]

It has `||h||_2^2=1/2` and nonzero `x_3` dependence.
The base datum has no `k_3!=0` coefficient, so it is
orthogonal to `h`. For `epsilon>0` small put

\[
 \beta_{n,\epsilon}
 =2\sqrt{E_0-\rho^2\|H_n\|_2^2-\epsilon^2/2},
 \quad f_{n,\epsilon}
 =\rho H_n+\beta_{n,\epsilon}b+\epsilon h.
                                                        \tag{3}
\]

The vertical part of `H_n` is odd in `x_2` and `b` even
in `x_2`, so all three terms are pairwise orthogonal.
Thus `||f_(n,epsilon)||_2^2=E_0` **exactly**, and
`f_(n,epsilon)->f_n` in every Sobolev norm as
`epsilon->0` for each fixed `n`.

The coupling is explicit. Let `q=(0,1,0)` and
`k=p+q=(1,1,1)`. The horizontal components of
`f_n` at `q` vanish: the NS-32 streamfunction
vorticity multiplier contains `q_1*q_2=0`.
The reservoir `b` has no coefficient at `q`.
The vertical coefficient is

\[
 \widehat f_n(q)=A_ne_3,
 \quad A_n=4\pi i\rho\sum_{j=j_0}^{j_0+n-1}
   a_js_je^{-4\pi^2s_j}\ne0.
                                                        \tag{4}
\]

At output `k`, the mixed terms
`(f_n·grad)h+(h·grad)f_n` have Fourier coefficient

\[
 (2\pi i)A_n\widehat h_2(p)(e_2+e_3)\ne0.
                                                        \tag{5}
\]

The only other sign of the transverse wave has `k_3=-1`
and cannot contribute at this output; the base has
`k_3=0`. The Leray projection of the displayed vector
is nonzero because

\[
 \mathbb P_k(e_2+e_3)
 =(0,1,1)-\tfrac23(1,1,1)
 =(-\tfrac23,\tfrac13,\tfrac13)\ne0.          \tag{6}
\]

The initial `k` coefficient of `f_(n,epsilon)` is zero,
so its time derivative there includes the nonzero
`-epsilon*P_k` of (5). The construction has a genuine
rank-three nonlinear interaction, not a spectator wave
that remains dynamically uncoupled.

## 2. NS39-T1 — finite-horizon endpoint robustness

Let `u_n` be the globally smooth NS-35 planar evolution
and fix `T>0`. Smooth periodic Navier–Stokes local
well-posedness and stability about the **given** smooth
trajectory on `[0,T]` imply: for each fixed `n` there
is `epsilon_n>0` such that the solution `u_(n,epsilon_n)`
from (3) exists smoothly on `[0,T]` and

\[
 \int_0^T\|S(u_{n,\epsilon_n}(t)-u_n(t))\|_\infty dt
 \le1.                                                \tag{7}
\]

For completeness, choose `H^m(T^3)` with integer `m>=4`.
The smooth base has a finite `C([0,T];H^m)` norm. The
standard differentiated difference energy inequality,
Sobolev embedding `H^m -> C^1`, and continuation on
successive short subintervals give
`||u_(n,epsilon)-u_n||_(C_t H^m)=O_n(epsilon)`
on `[0,T]` when the initial difference is small.
Equation (3) has `beta_(n,epsilon)-beta_n=O_n(epsilon^2)`;
therefore (7) follows by taking a sufficiently small
**nonzero** `epsilon_n`. No estimate uniform in `n` is
assumed or needed.

The ordered eigenvalues are 1-Lipschitz under a
symmetric-matrix perturbation in operator norm.
For scalar functions `A,B`,
`||A||_infinity>=||B||_infinity-||A-B||_infinity`.
Consequently NS-35 and (7) give

\[
 \int_0^T
   \|\lambda_2^+(S(u_{n,\epsilon_n}(t)))\|_\infty dt
 \ge c_{E_0,\nu,T}\log n-O(1)-1
 \longrightarrow\infty.                            \tag{8}
\]

All initial energies in (8) equal `E_0` and every datum
has a nonzero `x_3` wave and the explicit active
cross-plane coefficient (6). The `epsilon_n` may shrink
with `n`, and only smoothness on `[0,T]` is established
for the rank-three flows. This remains a counterfamily
to an **energy-only** endpoint allowance; it gives no
single singular datum, no all-data compensated-source
bound, and no solution of a Clay alternative.

**Fixed-observer corollary.** This rank-three variant can
also be made invisible to one prescribed finite Fourier
cut throughout its certified time interval. Given `N`,
choose an integer `M>N`, run the construction above at
base energy `E_0/M^2` and base horizon `M^2*T`, and apply
the exact covering map `C_M` of NS-38 to both its rank-three
flow and a pure vertical reference. The covered flows have
energy `E_0`; all their nonzero wavevectors lie in
`M*Z^3`, so `P_N=0` for **all** `0<=t<=T`. The active flow's
isolated coefficient (6) moves to `M*(1,1,1)` and stays
nonzero; the endpoint integral is invariant under covering
and remains unbounded across the family, while the reference
has middle eigenvalue zero. The active rank-three flows are
certified smooth only through `T`.

| Claim | Status |
| --- | --- |
| Exact energy and nonzero projected coupling (1)–(6) | Parity, Fourier convolution and Leray projection |
| Finite-horizon stability (7) | Standard smooth `H^m` difference estimate |
| Rank-three endpoint negative test (8) | Weyl inequality plus NS-35 |
| All-time invisible rank-three finite-horizon pair | NS-38 exact covering of this construction |
| Global smoothness of perturbed rank-three flows | Not established |
