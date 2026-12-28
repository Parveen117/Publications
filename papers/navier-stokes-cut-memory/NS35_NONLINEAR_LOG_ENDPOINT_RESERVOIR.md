# NS-35 — Logarithmic nonlinear endpoint growth at any fixed energy

9 December 2026. NS-34 transfers a slowly divergent heat-packet
sum to actual globally smooth planar Navier–Stokes solutions. Here
the original `1/j` packet weights give the sharper **logarithmic**
growth at *any prescribed positive initial energy*. The added
energy sits in a smooth vertical passive mode whose heat strain
vanishes at the observation point. The active packet amplitude
is fixed and small; the total energy is fixed exactly. This is
an energy-only endpoint obstruction, not an all-data 3D proof.

## 1. Exact energy bookkeeping

Use the NS-32 packets `F_s=s(v_s,theta_s)` on the unit torus,
put `s_j=4^(-j)`, `a_j=1/j`, and fix a sufficiently large
`j_0`. Define

\[
 H_n=\sum_{j=j_0}^{j_0+n-1}a_jF_{s_j},
 \qquad b(x,y)=(0,0,\cos(2\pi x)\cos(2\pi y)).       \tag{1}
\]

NS-32 (9) and the positive Fourier Gram form give
`0<c<=||H_n||_2^2<=C` independent of `n`.
The vertical part of every `F_s` is even in `x` and odd
in `y`, whereas `b` is even in both variables. Hence
`<H_n,b>=0` exactly. Also `||b||_2^2=1/4`.

Fix `nu,T,E_0>0`. Choose one small number `rho>0`, independent
of `n`, with `rho^2*C<E_0/2` and the further smallness
specified in Section 3. Set

\[
 \beta_n=2\sqrt{E_0-\rho^2\|H_n\|_2^2},
 \qquad f_n=\rho H_n+\beta_n b.                       \tag{2}
\]

Then every `f_n` is smooth, mean zero, divergence free and
has `||f_n||_2^2=E_0` **exactly**. The numbers `beta_n`
are positive and uniformly bounded. Each actual unforced
Navier–Stokes evolution `u_n` is globally smooth because
all wavevectors remain horizontal: the first two components
solve 2D Navier–Stokes and the third solves passive
advection-diffusion. The vertical energy mode has no
feedback into the horizontal velocity.

## 2. Heat signal on disjoint windows

The base `b` is a Laplacian eigenfield. Its Stokes evolution
is `e^(-8*pi^2*nu*t)*b`, and its full spatial gradient
vanishes at `(x,y)=(0,0)` for every time. Thus the Stokes
strain there comes solely from `rho*H_n`.

For a selected included scale `j` and `t` in the disjoint
window `I_j=[s_j/2,s_j]`, NS-32 (5)–(6) and the same-sign
addition of all packets give

\[
 \lambda_2\!\left(S(e^{\nu t\Delta}f_n,0)\right)
 \ge c_\nu{\rho\over j s_j}.                     \tag{3}
\]

This follows from the `j`th positive diagonal coefficient
`rho*a_j*s_j*A_(s_j+nu*t)>=c_nu*rho*a_j/s_j` and the
negative off-diagonal magnitude at least as large.

## 3. NS35-T1 — microscopic nonlinear error is smaller

Use the NS-34 period-uniform positive-time quadratic
perturbation lemma. At the selected scale, let
`ell_j=sqrt(s_j)` and `U_(n,j)(y,tau)=ell_j*u_n(ell_j*y,s_j*tau)`
on `T_(1/ell_j)^2`. Decompose its initial datum as

\[
 g_{n,j}(y)=\ell_j\bigg[\beta_n b(\ell_j y)
       +\rho\sum_{k<j}a_kF_{s_k}(\ell_j y)\bigg],
 \qquad
 h_{n,j}(y)=\ell_j\rho\sum_{k\ge j}^{j_0+n-1}
       a_kF_{s_k}(\ell_j y).                         \tag{4}
\]

The low heat-packet derivative estimate NS-34 (10),
boundedness of `beta_n`, and the geometric scale ratio give

\[
 \delta_{n,j}:=\|g_{n,j}\|_{C^3}
 \le C(\sqrt{s_j}+\rho/j),
 \qquad
 \varepsilon_{n,j}^2:=\|h_{n,j}\|_2^2
 \le C\rho^2\sum_{k\ge j}k^{-2}
 \le C'\rho^2/j.                                    \tag{5}
\]

The constants can depend on `E_0,j_0` but not on `n,j`.
Planar `L^2` is invariant under this rescaling. For
`j` large enough, `sqrt(s_j)<=rho/j` and
`delta+epsilon` is below the lemma's smallness threshold.
Its strain remainder on `1/2<=tau<=1` is then

\[
 \left\|S(U_{n,j}(\tau))
   -S(e^{\nu\tau\Delta}U_{n,j}(0))\right\|_\infty
 \le C_\nu\rho^2/j.                              \tag{6}
\]

The rescaled form of the Stokes lower bound (3) is
`c_nu*rho/j`. Now choose `rho>0` small enough, in
addition to the energy condition in (2), that
`C_nu*rho<=c_nu/2`. Weyl's eigenvalue inequality and
(6) yield

\[
 \lambda_2(S(U_{n,j}(\tau),0))
 \ge {c_\nu\rho\over2j}
 \quad(1/2\le\tau\le1)                           \tag{7}
\]

for every sufficiently large included `j`, uniformly
in `n`. Scaling the strain back gives

\[
 \int_{I_j}\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge {c_\nu\rho\over4j}.                         \tag{8}
\]

Summing over the disjoint `I_j` contained in `(0,T)` proves

\[
 \int_0^T\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge c_{E_0,\nu,T}\sum_{j=J}^{j_0+n-1}{1\over j}
 \ge c'_{E_0,\nu,T}\log n-O(1)
 \longrightarrow\infty.                            \tag{9}
\]

The constants are positive for **every** prescribed
`E_0,nu,T>0`; the starting index `J` and the chosen
small `rho` can depend on those parameters but never on
`n`. Thus the energy-only endpoint allowance fails for
actual smooth unforced Navier–Stokes solutions, with a
logarithmic quantitative lower bound.

The exact parity also shows that the passive reservoir is
invisible to the origin strain even under nonlinear
advection. The horizontal flow retains its NS-32
reflections. Decompose the vertical scalar into a part
even in both `x,y` (the evolved reservoir) and a part
even in `x`, odd in `y` (the evolved packets); the scalar
equation is linear for the given horizontal velocity, so
both parity types persist. The gradient of the even-even
part vanishes at the origin. The perturbation estimate
above already handles the full coupled evolution and does
not rely on this extra parity observation.

## 4. Scope

NS-35 closes the **energy-only nonlinear endpoint negative
test** left open in NS-31. It does not imply an infinite
endpoint integral for any individual smooth datum: each
`n` gives a finite globally regular trajectory. The
complete initial profile changes with `n`, and the
full-datum high-pass net-source continuation gate of
NS-26 remains open. No 3D singularity or universal
smoothness statement follows.

| Claim | Status |
| --- | --- |
| Fixed energy and passive reservoir orthogonality | Exact parity and (1)–(2) |
| Positive same-sign Stokes strain | NS-32 kernel and (3) |
| Uniform small microscopic nonlinear remainder | NS-34 lemma and (4)–(6) |
| Logarithmic divergence for actual smooth flows | (7)–(9) |
| Any Clay alternative | Not established |
