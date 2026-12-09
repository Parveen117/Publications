# NS-38 — An all-time blind finite observer with divergent endpoint cost

9 December 2026. NS-37 matches a fixed finite observer only at
the **initial** time. Periodic Navier–Stokes has an exact
covering covariance that upgrades the match to its **entire
time history**. Two globally smooth unforced flows can have
the same prescribed kinetic energy and identically zero
retained velocity at every time for any chosen finite Fourier
cut. One has zero positive middle strain; a sequence of the
other flows has an endpoint integral growing at least as
`c log n`. This is a finite-observer blindness result, not
all-data regularity or a singular solution.

## 1. Exact covering covariance

For an integer `M>=1`, let `(u,p)` be a smooth unforced
solution of the three-dimensional incompressible
Navier–Stokes equation on the unit torus with viscosity
`nu>0`. Define

\[
 (\mathcal C_Mu)(x,t)=M u(Mx,M^2t),\qquad
 (\mathcal C_Mp)(x,t)=M^2p(Mx,M^2t).          \tag{1}
\]

The map `x -> Mx mod 1` is measure preserving on the torus.
Chain rule gives `partial_t(C_Mu)=M^3 u_t`,
`(C_Mu)·grad(C_Mu)=M^3(u·grad u)`,
`Delta(C_Mu)=M^3 Delta u`, and
`grad(C_Mp)=M^3 grad p`, all evaluated at `(Mx,M^2t)`.
Thus (1) solves the **same** unforced equation with the
**same** viscosity, and

\[
 \|\mathcal C_Mu(0)\|_2^2=M^2\|u(0)\|_2^2,
 \qquad
 S(\mathcal C_Mu)(x,t)=M^2S(u)(Mx,M^2t).
                                                        \tag{2}
\]

In particular the positive-middle-strain endpoint integral
is exactly covariant:

\[
 \int_0^T\|\lambda_2^+(S(\mathcal C_Mu(t)))\|_\infty dt
 =\int_0^{M^2T}\|\lambda_2^+(S(u(\tau)))\|_\infty d\tau.
                                                        \tag{3}
\]

If `u` is spatially mean zero, then `C_Mu` is also mean
zero and every nonzero Fourier mode of `C_Mu` has
wavevector in `M*Z^3`. The full nonlinear equation
preserves this sublattice because (1) is an exact solution
for all times; equivalently, its Fourier convolutions stay
in `M*Z^3` and its mean velocity is conserved.

## 2. NS38-T1 — equal-energy pair with equal *future* low histories

Fix any finite Fourier cutoff `N>=1`, energy `E_0>0`,
viscosity `nu>0` and horizon `T>0`. Choose an integer
`M>N` and set `e_0=E_0/M^2`, `T_0=M^2 T`.

Apply NS-35 with energy `e_0`, viscosity `nu` and horizon
`T_0`. It supplies a family of mean-zero globally smooth
2D-plus-passive-scalar flows `u_n` such that

\[
 \|u_n(0)\|_2^2=e_0,\qquad
 \int_0^{T_0}\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge c_{e_0,\nu,T_0}\log n-O(1).
                                                        \tag{4}
\]

For a reference take any pure vertical, mean-zero shear
with that same energy, for instance

\[
 \bar u(0,x)=2\sqrt{e_0}
        (0,0,\cos(2\pi x_1)\cos(2\pi x_2)).   \tag{5}
\]

Its unforced evolution is exactly the heat flow. For a
field `(0,0,theta(x_1,x_2,t))` the strain has the
three eigenvalues `-|grad theta|/2,0,|grad theta|/2`,
so `lambda_2^+(S(bar u))=0` identically.

Set `w_n=C_Mu_n` and `bar w=C_Mbar u`. By (2), both
initial squared `L^2` energies are exactly `E_0`.
They are smooth, mean zero and unforced for all time.
For the fixed cutoff `P_N`, every nonzero Fourier
wavevector in both flows has magnitude at least `M>N`;
therefore

\[
 P_N w_n(t)=P_N\bar w(t)=0
 \qquad\text{for every }t\ge0\text{ and every }n. \tag{6}
\]

Their initial and **entire future** retained velocities
agree exactly. In fact the projected nonlinear source
into those retained velocity modes is also zero in
both flows: the time derivative of the zero retained
velocity, its viscosity term and its retained nonlinear
advection term all vanish. Nevertheless (3)–(5) give

\[
 \int_0^T\|\lambda_2^+(S(\bar w(t)))\|_\infty dt=0,
 \qquad
 \int_0^T\|\lambda_2^+(S(w_n(t)))\|_\infty dt
 \ge c_{N,E_0,\nu,T}\log n-O(1)
 \longrightarrow\infty.                           \tag{7}
\]

Since `P_Nw_n=P_Nbar w=0` throughout, their high-pass
fields satisfy `Q_Nw_n=w_n` and `Q_Nbar w=bar w`.
Thus (7) is also the zero-versus-unbounded negative test
for the **fixed-high-pass** `q=infinity, p=1` endpoint
in NS-29, at every preassigned finite `N`, for actual
nonlinear solutions. It does not contradict that endpoint
as a *conditional* continuation criterion for one datum.

Therefore, for this fixed `N`, **no finite-valued bound**
depending only on `E_0,nu,T` and the complete time records
`{(P_Nu(t),R_N(t)):0<=t<=T}` can upper-bound the endpoint
integral across all smooth data. Every such record in this
pair is the same zero record, but the endpoint costs in
(7) are unbounded. A bound that reads the full initial
profile or higher modes is outside this no-go statement.

The conclusion is about a **fixed finite cutoff** and
an endpoint cost of the unresolved field. It does not
say the full states, high-pass sources, or histories
are equal. It does not contradict NS-1's source-complete
law for the retained velocity: that law predicts the
same zero low reading here. Every individual `w_n`
is globally smooth, so (7) neither proves blowup nor
bounds NS-26's complete-datum net high-pass source.

| Claim | Status |
| --- | --- |
| Exact Navier–Stokes covering and endpoint covariance (1)–(3) | Chain rule and measure preservation |
| Full-time zero retained histories (6) | Preserved nonzero `M*Z^3` Fourier sublattice |
| Zero-versus-logarithmic endpoint pair (7) | NS-35 plus exact scaling |
| Equality of complete fields or an all-data 3D proof | Not established |
