# NS-41 — Global rank-three endpoint counterfamily by a late-time handoff

9 December 2026. NS-39 added a genuinely coupled third-direction
wave to the NS-35 endpoint family but established smoothness only
through a prescribed finite interval. NS-40's planar estimates
also force each mean-zero base to decay to a small `H^1` state.
Choose each transverse perturbation small enough to stay close
until that base reaches the standard small-data regime. This
upgrades **each** rank-three member to a globally smooth
unforced three-dimensional solution. The amplitude may depend
on the member; the large endpoint integral is still a family
statement, not a singular trajectory or an all-data theorem.

## 1. The planar base reaches a small-data state

Let `U_n=(v_n,theta_n)` be any one of the globally smooth,
mean-zero NS-35 solutions. Set `lambda_1=(2*pi)^2`, the first
positive eigenvalue of `-Delta` on the unit torus. Let
`Z_n=||grad v_n||_2^2`, `X_n=||grad theta_n||_2^2` and
`E_(v,n)=||v_n(0)||_2^2`. The exact two-dimensional
vorticity balance and Poincare yield

\[
 Z_n'(t)+2\nu\lambda_1 Z_n(t)\le0,
 \qquad Z_n(t)\le Z_n(0)e^{-2\nu\lambda_1t}.
                                                        \tag{1}
\]

NS-40 (8) and `||Delta theta_n||_2^2>=lambda_1 X_n`
give

\[
 X_n'(t)+\nu\lambda_1 X_n(t)
 \le {C\over\nu}Z_n(t)X_n(t),
 \qquad
 X_n(t)\le X_n(0)
     \exp\!\left({C E_{v,n}\over\nu^2}
                    -\nu\lambda_1t\right).       \tag{2}
\]

The estimates also apply when one component is identically
zero. Thus `||grad U_n(t)||_2 -> 0` as `t -> infinity` for
each fixed `n`, even though `||grad U_n(0)||_2` grows with
`n`. Given the target horizon `T>0`, pick one finite time
`t_n>T` for which

\[
 \|\nabla U_n(t_n)\|_2^2<\kappa_\nu/16,        \tag{3}
\]

where `kappa_nu>0` is the small `H^1` threshold in Section 2.
No upper bound on `t_n` uniform in the family is asserted.

## 2. A self-contained small-`H^1` final gate

For a smooth mean-zero three-dimensional periodic solution `a`,
write `A=||grad a||_2^2`, `B=||Delta a||_2^2`. Testing the
equation against `-Delta a`, Sobolev `H^1 -> L^6`,
interpolation `||grad a||_3<=C A^(1/4)B^(1/4)`, and
Holder give

\[
 \frac12A'+\nu B
 \le C A^{3/4}B^{3/4}
 \le C\lambda_1^{-1/4}A^{1/2}B,
                                                        \tag{4}
\]

where the last step uses `B>=lambda_1 A`. Choose
`kappa_nu>0` so that
`C lambda_1^(-1/4) sqrt(kappa_nu)<=nu/2`.
Reduce this threshold further if needed so the standard
NS-26 critical interpolation also gives
`|M(Q_Na)|<=nu*||Delta Q_Na||_2^2/2` whenever
`||grad a||_2^2<=kappa_nu`, simultaneously for every
Fourier cut `N`. Indeed
`||Q_Na||_(Hdot^(1/2))<=C||grad a||_2`, and
NS-26 (before its equation (4)) bounds
`|M(w)|<=C||w||_(Hdot^(1/2))*||Delta w||_2^2`.
If `A(t_*)<kappa_nu`, a first-exit bootstrap in (4)
implies

\[
 A'(t)+\nu B(t)\le0,
 \quad A(t)\le A(t_*)e^{-\nu\lambda_1(t-t_*)}
 \quad(t\ge t_*).                                \tag{5}
\]

The `H^1` continuation criterion gives a unique smooth
solution for every later finite time. This is the standard
small-data argument written to show exactly what the handoff
needs; it does not require the rank-three datum to be small
at its initial time.

## 3. NS41-T1 — globally smooth, genuinely coupled 3D family

Use the NS-39 perturbed datum `f_(n,epsilon)` with its exact
energy adjustment, and let `u_(n,epsilon)` be its solution.
Smooth `H^m` continuous dependence, `m>=4`, around the fixed
smooth base `U_n` on the **finite** interval `[0,t_n]` gives
a sufficiently small, strictly positive `epsilon_n` such that

\[
 \sup_{0\le t\le t_n}
  \|u_{n,\epsilon_n}(t)-U_n(t)\|_{H^m}<\eta_n,
 \quad
 \int_0^T\|S(u_{n,\epsilon_n}(t)-U_n(t))\|_\infty dt
 \le1,                                               \tag{6}
\]

where `eta_n` is chosen so that the gradient norm of the
difference at `t_n` is less than `sqrt(kappa_nu)/4`.
The choice can be made quantitative in terms of the known
base trajectory. With `m>=4`, define

\[
 K_{n,m}=\sup_{0\le t\le t_n}\|U_n(t)\|_{H^{m+1}},
 \quad
 d_n=\min\left\{1,\frac{\sqrt{\kappa_\nu}}{4},
                    \frac1{C_m(1+T)}\right\}.
                                                        \tag{6a}
\]

The energy-reservoir square root in NS-39 stays uniformly
away from zero, so `||f_(n,epsilon)-f_n||_(H^m)<=C_0*epsilon`
for a fixed `C_0` and all sufficiently small `epsilon`,
independently of `n`. The standard commutator estimate for
the difference equation, using `H^m -> W^(1,infinity)`, is

\[
 \frac{d}{dt}\|z\|_{H^m}
 \le C_m(\|U_n(t)\|_{H^{m+1}}+\|z\|_{H^m})
        \|z\|_{H^m},
 \quad z=u_{n,\epsilon}-U_n.                   \tag{6b}
\]

For example take any nonzero `epsilon_n` below a sufficiently
small fixed multiple of
`d_n*C_0^(-1)*exp[-C_m*(1+K_(n,m))*t_n]` and below the
square-root admissibility threshold in NS-39. A first-exit
bootstrap in (6b) gives `sup_[0,t_n]||z||_(H^m)<=d_n`;
the Sobolev embedding and the last term in `d_n` give
the integral inequality in (6), while its middle term
gives the required gradient bound at `t_n`. No uniform
lower bound on `epsilon_n` is inferred.

By (3), the triangle inequality makes
`||grad u_(n,epsilon_n)(t_n)||_2<sqrt(kappa_nu)/2`,
so (5) continues the genuine 3D solution globally.
The initial energy remains exactly `E_0` by NS-39 (3).
The isolated projected cross-plane coefficient NS-39
(4)–(6) remains nonzero for every `epsilon_n>0`.

Weyl's eigenvalue inequality, (6) and NS-35 yield

\[
 \int_0^T
 \|\lambda_2^+(S(u_{n,\epsilon_n}(t)))\|_\infty dt
 \ge c_{E_0,\nu,T}\log n-O(1)-1
 \longrightarrow\infty.                           \tag{7}
\]

Thus (7) is an **actual nonlinear globally smooth** family
with nonzero three-dimensional wavevectors and nonzero
projected cross-plane nonlinear interaction at fixed
initial energy. Its perturbation sizes and handoff times
depend on `n`; none of its individual endpoint integrals
is asserted infinite.

**All-time finite-observer corollary.** Fix any Fourier cut
`N`, total energy `E_0`, `nu>0` and horizon `T>0`. Choose
integer `M>N` and perform the entire preceding construction
at base energy `E_0/M^2` and base horizon `M^2*T`. Apply
NS-38's exact covering map `C_M` to the resulting global
rank-three solutions and to an equal-energy pure vertical
reference. Both covered solutions are globally smooth,
mean zero and supported on the invariant nonzero frequency
sublattice `M*Z^3`. Their retained velocity and projected
low-source histories are therefore zero for **all** times,
the reference endpoint cost is zero, and the rank-three
endpoint cost tends to infinity across the family on `[0,T]`.
The covariance (NS-38 (3)) preserves the integral exactly.

## 4. The complete compensated source is finite for each member

For each constructed global rank-three datum, choose its
handoff time `t_n` as above. Equation (5) and the smaller
choice of `kappa_nu` imply, **for every cut at once**,

\[
 \Gamma_N(u_{n,\epsilon_n}(t))
 =\mathcal M(Q_Nu_{n,\epsilon_n}(t))
       -\nu\|\Delta Q_Nu_{n,\epsilon_n}(t)\|_2^2
 \le0\quad(t\ge t_n).                         \tag{8}
\]

On the finite interval `[0,t_n]`, the solution is smooth
in `H^m`, `m>=4`. Orthogonal Fourier projection and the
Sobolev/Fourier bound
`||grad Q_Nu||_infinity<=C_m||u||_(H^m)` give

\[
 (\Gamma_N(u(t)))_+
 \le |\mathcal M(Q_Nu(t))|
 \le C_m\|u(t)\|_{H^m}\|\nabla u(t)\|_2^2
 \quad\text{uniformly in }N.                       \tag{9}
\]

The last quantity has a finite integral on `[0,t_n]`.
Combining (8)–(9) yields

\[
 \sup_{N\ge1}\int_0^\infty
   (\Gamma_N(u_{n,\epsilon_n}(t)))_+dt<\infty
 \qquad\text{for each fixed }n.                 \tag{10}
\]

The estimates in (8)–(9) do not require an integer
cutoff; they hold uniformly for every real Fourier
radius `r>=0`. This matters for the covered observer
pair. For any integer `M>=1`, exact Fourier covariance
and the cubic/viscous scaling give

\[
 Q_N(\mathcal C_Mu)=\mathcal C_M(Q_{N/M}u),
 \quad
 \Gamma_N(\mathcal C_Mu)(t)
    =M^6\Gamma_{N/M}(u)(M^2t),
 \quad
 \int_0^\infty(\Gamma_N(\mathcal C_Mu))_+dt
    =M^4\int_0^\infty(\Gamma_{N/M}(u))_+d\tau.
                                                        \tag{11}
\]

Thus every **covered** rank-three member in the all-time
blind observer corollary also has a finite positive
compensated-source budget uniformly over its cuts.
Its source is nonpositive after covered time `t_n/M^2`,
even if its covered `H^1` norm is not small in the
unit-torus normalization; the signed source scales
exactly as in (11).

The bound depends on that member's full smooth profile
and handoff time. It is **not** uniform over the growing
endpoint family. The endpoint integral in (7) can be
large across these globally smooth 3D flows while their
complete compensated-source budget (10) stays finite
for every individual datum. This distinguishes an
unsigned pointwise-strain diagnostic from NS-26's signed
source and viscous balance without proving an all-data
continuation estimate.

This global stability mechanism has prior theory: see
Zajączkowski–Zadrzyńska, [*Stability of two-dimensional
Navier–Stokes motions in the periodic case*](https://arxiv.org/abs/1406.0693),
and Zajączkowski, [*Some stability problems to the
Navier–Stokes equations in the periodic case*](https://arxiv.org/abs/1606.04701).
The contribution here is the explicit late-time handoff
for the NS-35 endpoint family and the exact observer
corollary. Neither the prior stability work nor this
construction supplies an all-data three-dimensional
regularity or blowup proof.

| Claim | Status |
| --- | --- |
| Exponential planar `H^1` decay (1)–(2) | NS-40 balances and Poincare |
| Small 3D `H^1` continuation (4)–(5) | Written Sobolev and first-exit proof |
| Global rank-three counterfamily (6)–(7) | Finite-interval stability plus small-data handoff |
| All-time zero finite observer | Exact NS-38 covering and mean conservation |
| Each member's all-cut net-source budget (8)–(10) | Small-H1 absorption after handoff and smooth compact interval |
| Covered member's all-cut budget (11) | Exact cutoff covariance and source/viscosity scaling |
| Any all-data Clay alternative | Not established |
