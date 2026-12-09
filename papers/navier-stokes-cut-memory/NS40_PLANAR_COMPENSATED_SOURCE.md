# NS-40 — Complete high-pass compensation in the planar class

9 December 2026. NS-35/38 show that an energy-only bound for
the time integral of positive middle strain fails even for
globally smooth solutions with a zero finite-cut observer.
Here the **complete signed source after its actual viscous
loss** admits a bound, uniform over every fixed Fourier cut,
for an arbitrary two-dimensional-plus-passive-scalar datum.
The bound reads the full initial scalar gradient. This is a
classical planar a priori mechanism expressed in the NS-26
ledger, not an all-data three-dimensional continuation proof.

## 1. Exact planar strain identity

Write `u=(v_1(x,y),v_2(x,y),theta(x,y))` on the unit
three-torus, where `div_(xy)v=0`, and put

\[
 E_v=\|v(0)\|_2^2,\quad
 Z(t)=\|\nabla v(t)\|_2^2,\quad
 X(t)=\|\nabla\theta(t)\|_2^2,\quad
 Y(t)=\|\Delta\theta(t)\|_2^2.                 \tag{1}
\]

The horizontal velocity solves two-dimensional Navier–Stokes;
`theta` solves its passive advection-diffusion equation. The
horizontal vorticity has no stretching, and the differentiated
scalar equation gives the exact balances

\[
 \frac12\frac{d}{dt}\|\omega_v\|_2^2
   +\nu\|\nabla\omega_v\|_2^2=0,
 \qquad
 \frac12 X'(t)+\nu Y(t)
   =-\int_{\mathbb T^2}
       (\nabla\theta)^T S(v)(\nabla\theta)\,dxdy.
                                                        \tag{2}
\]

There is also a direct **pointwise** proof. Let
`J(a,b)=(b,-a)`. Then the three-dimensional vorticity
is `(J grad theta, omega_v)`. The cross term in
`omega^T S(u) omega` is
`omega_v*(J grad theta) dot grad theta=0`, while
`J^T S(v) J=-S(v)` because the planar strain is
trace-free. Thus, pointwise, the stretching density is
`-(grad theta)^T S(v)(grad theta)`. Integrating gives

\[
 \mathcal M(u):=\int_{\mathbb T^3}
   (\nabla\times u)^T S(u)(\nabla\times u)\,dx
 =-\int_{\mathbb T^2}
   (\nabla\theta)^T S(v)(\nabla\theta)\,dxdy.
                                                        \tag{3}
\]

Equation (3) applies to *any* smooth divergence-free planar
field, regardless of whether it independently solves a PDE.
In particular `w=Q_Nu=(v_w,theta_w)` is planar at each time,
so (3) applies to its complete high-pass self-source without
treating `w` as an autonomous solution.

## 2. NS40-T1 — a cut-uniform complete-datum net budget

On the unit two-torus, the mean-zero vector `grad theta_w`
satisfies the Ladyzhenskaya/Gagliardo–Nirenberg estimate

\[
 \|\nabla\theta_w\|_4^2
 \le C\|\nabla\theta_w\|_2
       \|\Delta\theta_w\|_2.                    \tag{4}
\]

The Poincare constant and the Fourier identity between
`||nabla^2 theta_w||_2` and `||Delta theta_w||_2` are
independent of `N`. Holder, (3), (4) and Young give

\[
 \mathcal M(w)
 \le C Z_w^{1/2}X_w^{1/2}Y_w^{1/2}
 \le \tfrac{\nu}{2}Y_w+\frac C\nu Z_w X_w,
                                                        \tag{5}
\]

where `Z_w=||grad v_w||_2^2`, `X_w=||grad theta_w||_2^2`
and `Y_w=||Delta theta_w||_2^2`. Consequently the NS-26
**actual** compensated source satisfies

\[
 \begin{split}
 \Gamma_N
 &=\mathcal M(w)-\nu\|\Delta w\|_2^2\\
 &\le-\nu\|\Delta v_w\|_2^2
      -\tfrac{\nu}{2}Y_w+\frac C\nu Z_w X_w,\\
 (\Gamma_N)_+&\le\frac C\nu Z(t)X(t),
 \end{split}                                        \tag{6}
\]

because the Fourier cut is orthogonal in all Sobolev norms.
The horizontal kinetic-energy law pays

\[
 \int_0^T Z(t)dt\le\frac{E_v}{2\nu}.
                                                        \tag{7}
\]

Applying (4) to the full `theta` equation in (2), and then
Young and Gronwall, yields

\[
 X'(t)+\nu Y(t)\le\frac C\nu Z(t)X(t),
 \qquad
 \sup_{t\ge0}X(t)
 \le X(0)\exp\!\left(\frac{C E_v}{\nu^2}\right).
                                                        \tag{8}
\]

Combining (6)–(8), for every `T>0`, every integer cut
`N>=1`, and **one and the same constant independent of
`T,N`**, gives

\[
 \boxed{\displaystyle
 \sup_{N\ge1}\int_0^T(\Gamma_N(t))_+dt
 \le\frac{C E_v X(0)}{\nu^2}
       \exp\!\left(\frac{C E_v}{\nu^2}\right)<\infty.}
                                                        \tag{9}
\]

Because the right side is independent of `T`, monotone
convergence also gives the same bound with `int_0^infinity`
on the left. This is a global-time cut-uniform allowance
for each smooth planar initial profile.

This explicitly pays the *complete high-pass self-source*
and its actual viscous loss. The distinct mixed and low
channels remain in NS-26's exact full enstrophy ledger;
their separate paid estimates are not folded into (9).
No sign is assigned to individual Fourier rungs.
The estimate is valid for each smooth planar datum and is
uniform in the Fourier cut, but it is **not** an energy-only
bound because `X(0)` can grow without bound at fixed energy.

## 3. The endpoint and net source are different observables

For NS-35's fixed-energy data, `E_v` is bounded uniformly
across the family but `X(0)` grows with the smallest packet
scale (NS-36). NS-38's covering places this class wholly above
any preassigned fixed `N`, so its `Q_Nu=u`: its endpoint
positive-middle-strain integral can grow as `c log n` while
the cut-uniform **net source** still has the finite,
profile-dependent allowance (9) for each datum. The positive
strain integral alone therefore does not measure the signed
source's cancellation against viscosity. Conversely (9)
does not give a uniform-in-data finite endpoint allowance.

The two-dimensional planar reduction is essential: the
horizontal vorticity balance in (2) has no stretching.
For a general three-dimensional flow, its horizontal-like
part develops new out-of-plane components and (2) is no
longer a closed pair. Adding NS-39's nonzero transverse wave
does not inherit (9), even though its endpoint negative test
persists on each chosen finite horizon. The all-data
three-dimensional NS-26 budget remains open.

| Claim | Status |
| --- | --- |
| Planar source identity (3) | Exact enstrophy comparison for any planar field |
| Cut-uniform complete net budget (9) | Two-dimensional interpolation, energy law and Gronwall |
| Energy-only endpoint bound | Refuted by NS-35/38 |
| General 3D complete-datum net budget | Not established |
