# NS-20 — Projected Lamb balance and a geometric defect gate

9 December 2026. The zero-source pair of NS-18 distinguishes a
vanishing scalar stretching reading from an absent nonlinear
driver. This stage retains the *actual* projected driver and derives
two source-specific continuation conditions, followed by an
energy-only negative control. The Lamb-vector identity and the
Sobolev estimates are classical; the contribution here is their
typed use in the cut-memory programme and their exact stress test.

## 1. The full driver behind a balanced reading

On the unit torus let m be the spatial mean of a smooth
divergence-free velocity u, set v=u-m, omega=curl u, and define

\[
 {\cal L}(u)=\mathbb P(\omega\times v),\qquad
 Z(t)=\|{\cal L}(u(t))\|_2.                    \tag{1}
\]

The vector identity
(v·grad)v=omega×v+grad(|v|²/2) and the Leray projection give

\[
 \mathbb P[(u\cdot\nabla)u]
 =m\cdot\nabla v+{\cal L}(u).
                                                        \tag{2}
\]

The constant-mean transport term has zero pairing with -Delta u.
Consequently the **complete** full-source identity is

\[
 \boxed{M(t)=-\langle-\Delta u,{\cal L}(u)\rangle,
 \qquad |M(t)|\le\sqrt{V(t)}Z(t),\quad
 V=\|\Delta u\|_2^2.}                         \tag{3}
\]

In particular M=0 is a scalar orthogonality, not the assertion
L=0. NS-18 supplies two data with equal E,W,V,H,M=0, but
L_quiet=0 and ||L_active||²=pi². The quiet shear has a Lamb
vector that is a pure gradient before projection; the active
field's Lamb vector is divergence free. The projected force,
not a bare cross product, is the relevant zero test.

## 2. NS20-T1 — driver and misalignment continuation docks

Write W=||omega||_2²/2. Insert (3) in the exact
W'+nu*V=M law and apply Young:

\[
 \boxed{W'+\tfrac{\nu}{2}V
       \le\frac{Z(t)^2}{2\nu}.}               \tag{4}
\]

Thus if T_*<infinity and integral_0^T_* Z(t)² dt is finite,
W remains bounded and the smooth solution continues through
T_*. Equivalently, a hypothetical finite maximal smooth time
requires this complete-driver integral to diverge. This is a
source-specific condition, not an energy-law estimate.

There is a geometric sufficient condition. At v(x,t)≠0
let

\[
 d_\perp=\omega-
 \frac{\omega\cdot v}{|v|^2}v,\qquad
 d_\perp=0\ \hbox{where }v=0.                 \tag{5}
\]

Pointwise omega×v=d_perp×v. Projection is an L2
contraction; the mean-zero torus embedding gives

\[
 Z\le\|d_\perp\times v\|_2
   \le\|d_\perp\|_3\|v\|_6
   \le C\|d_\perp\|_3\sqrt{2W}.               \tag{6}
\]

Hence (4) and Gronwall imply the conditional criterion

\[
 \boxed{\int_0^{T_*}\|d_\perp(t)\|_3^2dt<\infty
       \quad\Longrightarrow\quad
       \sup_{t<T_*}W(t)<\infty.}              \tag{7}
\]

The L²-time, L³-space size of a vorticity component is critical
under the usual local Navier–Stokes rescaling in R³. Only the
component perpendicular to the mean-relative velocity is
charged here. This condition includes arbitrarily large
single-shell Beltrami fields (d_perp=0); it is only sufficient:
a projected-gradient shear may have d_perp nonzero yet L=0.
The velocity mean is removed so the construction is stated in
a Galilean-compatible periodic frame.

The energy identity controls integral ||omega||_2² dt,
not the L³ spatial size in (7) or the L² norm of the nonlinear
driver in (4). A proof of either finite integral for every
datum would itself close the all-data continuation problem.

## 3. NS20-T2 — fixed energy does not pay for the driver

Take the NS-15 concentrated smooth family u_ell on
0<=t<=t_ell=delta*ell^(-5/2), with the fixed energy E_U.
There M(u_ell(t)) is positive and

\[
 \int_0^{t_\ell}M(u_\ell(t))dt\ge c_U\ell^2,
 \qquad\int_0^{t_\ell}V(u_\ell(t))dt
       \le C_U\ell^{3/2}.                    \tag{8}
\]

By (3), Cauchy–Schwarz in time gives

\[
 \boxed{\int_0^{t_\ell}Z_\ell(t)^2dt
   \ge\frac{\bigl(\int_0^{t_\ell}M(u_\ell(t))dt\bigr)^2}
            {\int_0^{t_\ell}V(u_\ell(t))dt}
   \ge c'_U\ell^{5/2}\longrightarrow\infty.} \tag{9}
\]

The denominator is positive: M>0 implies V>0.
Every individual solution is smooth on its stated interval,
while the family has identical initial kinetic energy.
Thus no finite universal upper bound for this complete-driver
time integral can depend only on energy, viscosity and a
fixed horizon. Allowing the complete initial scale profile
is not contradicted.

## 4. The remaining balance question

The exact relation M=-<-Delta u,L> does not control its own
positive part. A universal argument must bound the actual
projected driver or a signed temporal compensation with enough
scale-dependent information, including the high/high returns.
The defect gates above neither prove all-data regularity nor
construct a singular solution or native TVSP map.

| Claim | Status |
| --- | --- |
| Full-driver identity and criteria (2)–(7) | Classical identities with written source-specific proof |
| Fixed-energy driver obstruction (8)–(9) | NS-15 scaling and Cauchy–Schwarz |
| Finite driver/defect integral for all smooth data | Open |
