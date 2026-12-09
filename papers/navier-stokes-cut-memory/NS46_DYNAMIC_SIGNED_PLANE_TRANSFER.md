# NS-46 — A genuine smooth-time burst of positive plane enstrophy transfer

9 December 2026. NS-45 isolates the **signed** enstrophy transfer
`T_W=<Delta P_0u, P_0B(z,z)>` into the vertical average. It is a
more relevant plane diagnostic than the norm of the quadratic force.
The initial NS-44 single-profile wave has a nonzero force but its
own plane-transfer pairing vanishes by 2D enstrophy cancellation.
Here two different vertical profiles and two different horizontal
velocities make the transfer strictly positive. Period-uniform
local smooth estimates retain its sign on an actual unforced
three-dimensional Navier–Stokes time interval. Its positive time
integral is unbounded across data of exactly fixed kinetic energy.
This is a stress test for an energy-only plane-transfer allowance,
not a singular trajectory or an all-data result.

## 1. Explicit compact two-profile seed

Choose a compactly supported smooth planar streamfunction `psi_2`
equal to `x^3 y` on a neighborhood of `(1,1)` and put
`V_2=(partial_y psi_2,-partial_x psi_2)`. On that neighborhood,

\[
 V_2=(x^3,-3x^2y),\qquad
 \omega_2=\operatorname{curl}_h V_2=-6xy,
 \quad q:=V_2\cdot\nabla_h\omega_2=12x^3y,
 \quad\Delta_h q=72xy>0.                         \tag{1}
\]

Fix a nonzero nonnegative `zeta` compactly supported inside this
neighborhood where `xy>0`, and define
`V_1=(partial_y zeta,-partial_x zeta)`. Both horizontal
fields are smooth, compact and solenoidal. With
`B_h(a,b)=P_h[(a·grad_h)b]`, integration by parts and the
planar curl identity give the strictly positive scalar

\[
 d:=\langle\Delta_h V_1,B_h(V_2,V_2)\rangle
  =\int_{\mathbb R^2}\zeta\,\Delta_h q\,dx_h>0.
                                                        \tag{2}
\]

Choose two nonzero compactly supported smooth functions
`chi_1,chi_2` of the vertical coordinate with **disjoint
vertical supports**, `c_1=int chi_1>0`, `int chi_2=0`,
and `c_22=int chi_2^2>0`. The second profile can be a
difference of separated bumps. Set

\[
 G(x_h,x_3)
 =\alpha\,[\chi_1(x_3)(V_1(x_h),0)
             +\chi_2(x_3)(V_2(x_h),0)],
 \qquad \alpha=\sqrt{E}/\|\chi_1V_1+\chi_2V_2\|_2.
                                                        \tag{3}
\]

For any prescribed `E>0`, `G` is smooth, compact,
divergence-free and has exact energy `E`. Its integral
over `R³` vanishes because a compactly supported
solenoidal field has zero mean. Normalize the
periodic extension on each sufficiently large side-`ell`
torus using the same physical integral convention as NS-15.

## 2. Exact leading signed pairing on an expanding torus

For `ell` sufficiently large, extend `G` periodically
to `T_ell³`. Let `w_ell(s)` solve the NS-15 rescaled
unforced equation with viscosity `epsilon_ell=nu/sqrt(ell)`.
The NS-15 `H^6` local estimate, which does not need a
positive initial stretching source for local existence,
gives a common smooth interval `0<=s<=delta` and

\[
 \sup_{\ell,\,s\le\delta}
   (\|w_\ell(s)\|_{H^6}+\|\partial_s w_\ell(s)\|_{H^4})<\infty.
                                                        \tag{4}
\]

Define the **unnormalized** vertical integrals on the horizontal
side-`ell` torus and the averaged/complement fields by

\[
 A_\ell=\int_0^\ell w_\ell\,dy_3,
 \qquad C_\ell=\int_0^\ell w_\ell\otimes w_\ell\,dy_3,
 \qquad U_\ell=A_\ell/\ell,
 \qquad z_\ell=w_\ell-U_\ell.
                                                        \tag{5}
\]

The exact tensor and force formulas are

\[
 P_{0,\ell}(z_\ell\otimes z_\ell)
   =\frac{C_\ell}{\ell}-\frac{A_\ell\otimes A_\ell}{\ell^2},
 \qquad
 F_\ell=P_{0,\ell}B(z_\ell,z_\ell)
   =\mathbb P_h^{(3)}\nabla_h\cdot
       \left(\frac{C_\ell}{\ell}
                   -\frac{A_\ell\otimes A_\ell}{\ell^2}\right).
                                                        \tag{6}
\]

Here `P_h^(3)` is the planar Leray projection on the first
two components and the identity on the third; the vertical
divergence integrates to zero. The signed NS-45 plane
enstrophy transfer on this expanding torus is therefore

\[
 \mathcal T_{W,\ell}(s)
 =\langle\Delta_hU_\ell,F_\ell\rangle
 =\frac{J_\ell(s)}{\ell^2}
  -\frac{K_\ell(s)}{\ell^3},                 \tag{7}
\]

where `J_ell=<Delta_h A_ell,P_h^(3)div_h C_ell>` and
`K_ell=<Delta_h A_ell,P_h^(3)div_h(A_ell tensor A_ell)>`.
At `s=0`, disjoint vertical supports and zero mean of
`chi_2` give

\[
 A_\ell(0)=\alpha c_1 V_1,
 \quad C_\ell(0)=\alpha^2
   [c_{11}V_1\otimes V_1+c_{22}V_2\otimes V_2].
                                                        \tag{8}
\]

The self-pairing
`<Delta_h V_1,B_h(V_1,V_1)>=0` is the exact
two-dimensional enstrophy cancellation. The cross-profile
pairing is `d>0` by (2), and the Leray projection disappears
against the solenoidal `Delta V_1`. Thus, exactly,

\[
 J_\ell(0)=\alpha^3c_1c_{22}d=:j_0>0,
 \qquad K_\ell(0)=0.                          \tag{9}
\]

This coefficient does **not** depend on the expanding
period `ell` once the compact support fits inside the cell.

## 3. Uniform time persistence of the leading pairing

The integrals in (5) retain a period-uniform bound; no
vertical `L¹` estimate on the velocity is required.
For every integer horizontal `m>=2`, the algebra estimate
on `T_ell²`, with constant uniform for `ell>=1`, and
Cauchy–Schwarz in the vertical variable give

\[
 \|C_\ell(s)\|_{H_h^m}
 \le C_m\int_0^\ell\|w_\ell(s,\cdot,y_3)\|_{H_h^m}^2dy_3
 \le C_m\|w_\ell(s)\|_{H^6(\mathbb T_\ell^3)}^2
 \quad(m\le5).
                                                        \tag{10}
\]

The horizontal algebra constant is independent of `ell`:
the Fourier Sobolev sum on `T_ell²` is at most `C_m ell²`,
while the unnormalized physical `H_h^m` norm carries the
factor `ell` from Parseval. This is the same uniform-period
convention as NS-15's three-dimensional estimate.
Differentiating `C_ell` and using (4) similarly gives
`sup ||partial_s C_ell||_(H_h^2)<=C`, by applying
Cauchy–Schwarz in `y_3` to `w_s tensor w+w tensor w_s`.
Integrating the full velocity equation in the vertical
coordinate, rather than estimating `A_ell` by Cauchy–Schwarz
over the long period, gives the **closed exact identity**

\[
 \partial_s A_\ell-\varepsilon_\ell\Delta_h A_\ell
 =-\mathbb P_h^{(3)}\nabla_h\cdot C_\ell.
                                                        \tag{11}
\]

The planar heat semigroup is contractive in `H_h^4`.
Equation (11), (10) with `m=5`, and the fixed compact
initial `A_ell(0)` show `sup ||A_ell||_(H_h^4)<=C`;
using (11) again gives `sup ||partial_s A_ell||_(H_h^2)<=C`.
All constants are independent of `ell` for `s<=delta`.
The definition of `J_ell` in (7), (10) and the last two
bounds therefore yield

\[
 |J_\ell'(s)|\le C,\qquad |K_\ell(s)|\le C
 \quad(0\le s\le\delta),                   \tag{12}
\]

uniformly in `ell`: in `J'`, one term pairs
`Delta A_s` with `P_h div C`, the other `Delta A`
with `P_h div C_s`. Choose `0<delta_1<=delta` so
`C delta_1<j_0/4`, and then `ell` so large that
`C/ell<j_0/4`. Equations (7),(9),(12) prove

\[
 \boxed{\displaystyle
 \mathcal T_{W,\ell}(s)\ge\frac{j_0}{2\ell^2}>0
 \quad(0\le s\le\delta_1).}                \tag{13}
\]

The persisted sign belongs to the **actual nonlinear
rescaled solution**, not just the static seed.

## 4. NS46-T1 — fixed-energy dynamic positive-transfer excess

Use the exact NS-15 concentration map to the unit torus:

\[
 u_\ell(x,t)=\ell^{3/2}
   w_\ell(\ell(x-x_*),\ell^{5/2}t),
 \qquad 0\le t\le t_\ell:=\delta_1\ell^{-5/2}.
                                                        \tag{14}
\]

Every `u_ell` is a smooth unforced solution at the same
viscosity `nu` with `||u_ell(0)||_2²=E`. The planar
Laplacian of the vertical average scales by `ell^(7/2)`;
the projected quadratic return scales by `ell^4`.
Changing the two-dimensional spatial measure gives the
**exact** signed-transfer conversion

\[
 \mathcal T_W[u_\ell](t)
 =\ell^{11/2}\mathcal T_{W,\ell}(\ell^{5/2}t)
 \ge\frac{j_0}{2}\ell^{7/2}
 \quad(0\le t\le t_\ell).
                                                        \tag{15}
\]

Integrating over the certified smooth interval,

\[
 \boxed{\displaystyle
 \int_0^{t_\ell}(\mathcal T_W[u_\ell](t))_+dt
 \ge\frac{j_0\delta_1}{2}\ell
 \longrightarrow\infty.}                    \tag{16}
\]

At the initial time, `||grad u_ell(0)||_2=ell*||grad G||_2`.
Consequently a profile allowance reading
`K=1+||grad u_0||_2` would need at least linear growth
`cK` along this family. For every preassigned `T>0`,
the intervals in (16) eventually lie below `T` and
strictly below the respective smooth maximal times.
An energy-only upper allowance for the *positive*
plane-transfer integral across all smooth data is
therefore impossible. Each member is smooth on its
given interval, whose length shrinks to zero; the
result does not imply one solution has infinite
transfer, finite-time blowup, or failure of a complete-
profile signed joint-source estimate.

NS-45's absolute **kinetic** transfer budget remains
valid for this same family. The two transfers pair
the same stress with different derivatives of the plane
field. NS-46 rules out a proposed energy-only payment
of (10), while leaving its useful conditional conclusion
and the full coupled cancellation (7) intact.

## 5. Finite-observer version of the signed burst

Fix any finite Fourier cut `N` and prescribed `E,nu,T>0`.
Choose integer `M>N`, run Sections 1–4 with base energy
`E/M²` and viscosity `nu`, and apply the exact NS-38
covering `C_Mu(x,t)=M*u(Mx,M²t)` to each solution.
Vertical averaging commutes with this map. The plane
Laplacian and quadratic return each scale by `M³`, so
the plane enstrophy transfer and its time integral obey

\[
 \mathcal T_W[\mathcal C_Mu](t)
   =M^6\mathcal T_W[u](M^2t),\qquad
 \int_0^{t_\ell/M^2}
    (\mathcal T_W[\mathcal C_Mu_\ell])_+dt
   =M^4\int_0^{t_\ell}(\mathcal T_W[u_\ell])_+dt
   \ge c_M\ell.                               \tag{17}
\]

The compact solenoidal seed is mean zero, and the covered
flow remains in the invariant nonzero Fourier sublattice
`M*Z³`. Thus `P_Nu=0` and its projected low nonlinear
source is zero at every time of this certified interval.
A covered pure vertical heat-flow reference with the same
energy has the identical zero low record and `T_W=0`.
The active flows have only local smoothness established;
the reference is global. This paired finite-observer
statement does not extend the active solution beyond its
known interval or turn the transfer burst into blowup.

| Claim | Status |
| --- | --- |
| Positive compact two-profile seed (1)–(3) | Exact planar curl and streamfunction pairing |
| Initial positive signed transfer (5)–(9) | Vertical integration and 2D self-source cancellation |
| Period-uniform sign persistence (10)–(13) | NS-15 local H6, integrated stress bounds and planar equation for `A_ell` |
| Fixed-energy dynamic excess (14)–(16) | Exact NS-15 scaling and 2D spatial conversion |
| Finite-observer signed burst (17) | NS-38 covering and invariant Fourier sublattice |
| Single-datum singularity or global all-data bound | Not established |
