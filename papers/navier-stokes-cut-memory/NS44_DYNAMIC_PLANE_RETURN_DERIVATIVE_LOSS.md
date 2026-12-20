# NS-44 — The plane-return derivative loss persists over a smooth time interval

9 December 2026. NS-42 proves that vertical averaging of a three-dimensional
solution pays the off-plane Reynolds stress in `L^2_t L^2_h` from kinetic
energy, hence its divergence in `L^2_t H^{-1}_h`. Its two-wave witness shows
that the missing derivative cannot be inserted into an **instantaneous**
energy estimate. This note makes that failure dynamic. It uses the NS-15
period-uniform local solution to construct a fixed-energy family of *actual
unforced smooth solutions* with an unbounded `L^2_t L^2_h` plane-return
force on shrinking, certified smooth intervals. It makes no assertion of
singularity for any one member.

## 1. A compact solenoidal seed with a visible plane return

Work first in `R^3`. Let `U` be the compact smooth divergence-free seed of
NS-10/15, with `M(U)>0`. In a horizontal region disjoint from the entire
horizontal support of `U`, choose a smooth compactly supported planar
function `psi` equal to `x^2 y` on a neighborhood of a point where `xy!=0`.
Put `V=(partial_y psi,-partial_x psi)` and let `chi` be a nonzero smooth
compactly supported function of the vertical coordinate. Then

\[
 W(x,y,z)=\chi(z)(V_1(x,y),V_2(x,y),0)
                                                        \tag{1}
\]

is smooth, compactly supported and divergence-free. On the selected
neighborhood, its horizontal vorticity is `omega_V=-Delta_h psi=-2y`, so

\[
 \operatorname{curl}_h((V\cdot\nabla_h)V)
 =V\cdot\nabla_h\omega_V=4xy\ne0.
                                                        \tag{2}
\]

Consequently one can fix a compactly supported smooth planar solenoidal
test field `phi`, with support in that horizontal region, for which

\[
 d:=\int_{\mathbb R^2}(V\cdot\nabla_h)V\cdot\phi\,dx_h\ne0.
                                                        \tag{3}
\]

For example take `phi=grad_h^perp zeta` with `zeta` supported where the
right side of (2) has one sign, choosing its sign accordingly. The
definition of `grad_h^perp` only changes the sign of `d`.

Pick a fixed sufficiently small `epsilon>0` and put
`G=alpha*(U+epsilon*W)`, where `alpha>0` is fixed to give any prescribed
energy `E=||G||_2^2`. The supports of `U,W` are horizontally disjoint,
so local cubic stretching satisfies

\[
 M(G)=\alpha^3[M(U)+\epsilon^3M(W)]>0
                                                        \tag{4}
\]

after reducing `epsilon` if necessary. All constants below may depend on
this fixed seed, `E`, `nu` and `phi`, never on the concentration integer.

## 2. Uniform lower bound on the expanding torus

For large integers `ell`, periodically extend `G` to the side-`ell`
torus and let `w_ell(y,s)` solve the NS-15 rescaled equation with viscosity
`nu/sqrt(ell)`. NS-15's uniform `H^6` energy estimate gives numbers
`delta>0`, `C<infinity` independent of `ell` such that

\[
 \sup_{0\le s\le\delta}
 \bigl(\|w_\ell(s)\|_{H^6}
       +\|\partial_s w_\ell(s)\|_{H^4}\bigr)\le C.
                                                        \tag{5}
\]

Reduce `delta` once so NS-15's `H^4` continuity and (4) also give
`M(w_ell(s))>=M(G)/2` for every `0<=s<=delta` and all large `ell`.
The `H^6` bound then controls the vorticity dissipation throughout
the very same interval. Reducing `delta` does not affect any of the
subsequent lower bounds except their fixed constants.

Let `P_{0,ell}` average in the vertical direction with factor `1/ell`,
put `z_ell=(I-P_{0,ell})w_ell`, and define the horizontal part of the
projected planar return

\[
 F_\ell(s)
 =\bigl[P_{0,\ell}\mathbb P\nabla\cdot
                 (z_\ell\otimes z_\ell)\bigr]_h.
                                                        \tag{6}
\]

Pair it with the fixed divergence-free planar `phi`:

\[
 J_\ell(s)=\int_{\mathbb T_\ell^2}F_\ell(s)\cdot\phi\,dy_h
 =-\frac1\ell\int_{\mathbb T_\ell^3}
           (z_\ell\otimes z_\ell):\nabla_h\phi\,dy.
                                                        \tag{7}
\]

The full Leray projection disappears from the pairing since the
three-dimensional extension `(phi,0)` is divergence-free. At `s=0`, the
`U` terms and every `U/W` cross term have horizontal support disjoint
from `phi`. Write `c_1=int chi` and `c_2=int chi^2>0`. On the region of
`phi`, the initial off-plane field is
`alpha*epsilon*(chi(z)-c_1/ell)(V,0)`. Hence, exactly for sufficiently
large `ell`,

\[
 J_\ell(0)
 =\alpha^2\epsilon^2
     \left(\frac{c_2}{\ell}-\frac{c_1^2}{\ell^2}\right)d,
 \qquad |J_\ell(0)|\ge\frac{c_0}{\ell}.
                                                        \tag{8}
\]

The sign convention in (7) and the definition of `d` in (3) agree by
integration by parts. Vertical averaging is an orthogonal `L^2`
projection on the side-`ell` torus. Differentiating (7), using (5),
and applying Cauchy–Schwarz over the full three-torus gives

\[
 |J_\ell'(s)|
 \le\frac{2\|\nabla_h\phi\|_\infty}{\ell}
       \|z_\ell(s)\|_2\|\partial_s z_\ell(s)\|_2
 \le\frac{C_1}{\ell}.                         \tag{9}
\]

Choose once and for all `0<delta_1<=delta` with
`delta_1*C_1<=c_0/2`. Then (8)–(9) and duality with the
fixed `||phi||_2` yield

\[
 \|F_\ell(s)\|_{L^2(\mathbb T_\ell^2)}
 \ge\frac{|J_\ell(s)|}{\|\phi\|_2}
 \ge\frac{c}{\ell}
 \quad(0\le s\le\delta_1).                   \tag{10}
\]

This step uses the actual nonlinear solution, not its frozen initial
datum or a linear heat approximation.

## 3. NS44-T1 — dynamic failure of an energy-only `L^2_t L^2_h` force budget

Center the seed in a unit-torus cell and perform NS-15's exact scaling

\[
 u_\ell(x,t)=\ell^{3/2}
 w_\ell(\ell(x-x_*),\ell^{5/2}t),
 \qquad 0\le t\le t_\ell:=\delta_1\ell^{-5/2}.
                                                        \tag{11}
\]

This is an actual, unforced, smooth solution at the original viscosity
`nu`, with `||u_ell(0)||_2^2=E` independent of `ell`. Let
`Z_ell=(I-P_0)u_ell` and denote its projected planar return by
`f_ell=[P_0 B(Z_ell,Z_ell)]_h`. Vertical averaging commutes with
the periodic covering in (11). Its pointwise force scales by `ell^4`,
so the two-dimensional spatial `L^2` norm scales by `ell^3`:

\[
 \|f_\ell(t)\|_{L^2(\mathbb T^2)}
 =\ell^3\|F_\ell(\ell^{5/2}t)\|_{L^2(\mathbb T_\ell^2)}
 \ge c\ell^2.
                                                        \tag{12}
\]

Integrating (12) through its certified smooth interval proves

\[
 \boxed{\displaystyle
 \int_0^{t_\ell}
       \|[P_0 B((I-P_0)u_\ell(t),(I-P_0)u_\ell(t))]_h\|_2^2dt
 \ge c^2\delta_1\ell^{3/2}\longrightarrow\infty.}
                                                        \tag{13}
\]

There is a precise initial-profile cost. At `t=0`, the compact seed
and the same change of variables give

\[
 K_\ell:=1+\|\nabla u_\ell(0)\|_2
 =1+\ell\|\nabla G\|_{L^2(\mathbb R^3)}\asymp\ell.
                                                        \tag{14}
\]

Accordingly an all-data allowance for the squared `L²_tL²_h` force
budget that depends on `(E,nu,T,K)` must permit growth of at least
`c*K^(3/2)` **along this family**. This is a necessary lower growth
calibration, not a matching upper estimate or a claim about every
profile having that size.

For every fixed horizon `T>0`, eventually `t_ell<T`. Therefore no
finite function of only `(E,nu,T)` can bound the full-plane return in
`L^2(0,t;L^2_h)` for all smooth periodic unforced initial data and
all `t<min(T,T_max)`. NS-42's **positive** estimate
`int ||P_0(Z_ell tensor Z_ell)||_2^2 dt<=CE^2/nu` remains valid;
its divergence is paid in `L^2_t H^{-1}_h`. The force in (13) loses
the spatial derivative even after integrating over an authentic
smooth time interval. The intervals shrink, the data change with
`ell`, and a profile-dependent bound is not excluded.

For any preassigned finite Fourier observer `N`, NS-38's covering
with fixed integer `M>N` takes the base energy `E/M^2` to `E` and
keeps the covered solutions in the nonzero frequency sublattice
`M*Z^3`. Their retained velocity and projected low source histories
are zero during the smooth interval. The `L^2_tL^2_h` return
integral scales by `M^4` and still diverges across the family.
This observer statement is local in time, as is (13).

## 4. The same smooth family activates both residual channels

The extra wave in (1) was chosen **in addition** to NS-10's positive
stretching seed, and (4) preserves a strictly positive `M(G)`.
Consequently the NS-15 local argument applied to this *same* seed
also gives, with constants depending on `G`,

\[
 \int_0^{t_\ell}\Gamma(u_\ell(t))\,dt
 \ge c_G\ell^2-C_{G,\nu}\ell^{3/2}.
                                                        \tag{15}
\]

Let `A_ell=P_0u_ell`, `b_(ell,N)=Q_N(I-P_0)u_ell`.
NS-42 (17)–(22) require only the common `H^6` bound and a
positive seed source; both hold for `G`. The planar and mixed
terms have integrated absolute cost `O(ell^(3/2))`, and
removing finitely many off-plane modes costs only
`O_(N,E,nu)(ell^(-1/2))` in the time-integrated net source.
Thus for every fixed finite cut `N`, on exactly the same
certified interval as (13),

\[
 \boxed{\displaystyle
 \int_0^{t_\ell}
  [\mathcal M(b_{\ell,N}(t))
     -\nu\|\Delta b_{\ell,N}(t)\|_2^2]_+dt
 \ge c_G\ell^2-C_{G,\nu,N}\ell^{3/2}.}
                                                        \tag{16}
\]

Equations (13) and (16) show that one fixed-energy smooth
rank-three family simultaneously carries a dynamic planar
force derivative loss and a growing pure off-plane *signed*
net-source excess. These are two different diagnostics;
their growth does not show that either repeats indefinitely
along a single smooth datum. In particular neither diagnostic
is a singularity certificate or a proof that no
profile-dependent cancellation can control the full equation.

| Claim | Status |
| --- | --- |
| Compact seed with positive stretching and visible plane return | NS-10 seed plus disjoint explicit solenoidal perturbation (1)–(4) |
| Common nonlinear interval and return lower bound | NS-15 period-uniform `H^6` estimate and test pairing (5)–(10) |
| Fixed-energy dynamic derivative-loss witness (11)–(13) | Exact NS-15 scaling and two-dimensional norm conversion |
| Necessary initial-gradient allowance (14) | Exact compact-seed scaling and (13) |
| Simultaneous pure off-plane net source (15)–(16) | Positive seed source plus NS-15 and NS-42 fixed-cut split |
| Energy-only `L^2_tH^{-1}_h` stress return | Available by NS-42 (9) |
| Full-data or singularity theorem | Not established |
