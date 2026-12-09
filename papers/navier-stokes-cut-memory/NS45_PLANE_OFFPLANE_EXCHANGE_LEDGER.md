# NS-45 — Whole-plane exchange: kinetic transfer is paid, enstrophy transfer cancels

9 December 2026. NS-42 splits vertical-average and off-plane stretching,
and NS-44 proves that the quadratic plane force has no energy-only
`L²_tL²_h` budget across smooth three-dimensional data. A force norm is
not the signed transfer actually seen by the plane's enstrophy.
This note writes the paired **exact** energy and enstrophy exchange
ledgers. The kinetic transfer has an absolute, whole-plane time budget
from energy alone; the enstrophy transfer is internal to the two
channels and cancels in their sum. Its positive part, if independently
paid, controls the planar `H¹` component. No such all-data payment is
proved here.

## 1. Exact orthogonal channels and the paired kinetic balance

Let `u` be a smooth mean-zero unforced solution on the unit torus,
`E=||u(0)||_2²`, `U=P_0u`, `z=(I-P_0)u`, and

\[
 R=P_0(z\otimes z),\qquad
 F=P_0B(z,z)=P_0\mathbb P\nabla\cdot(z\otimes z).
                                                        \tag{1}
\]

Here `P_0` averages the third coordinate, `B(a,b)=P[(a·grad)b]`,
and all gradients of `U` are horizontal. By NS-42, `U` satisfies
`partial_t U-nu Delta_h U+B(U,U)=-F`. The full energy splits
orthogonally as `||u||_2²=||U||_2²+||z||_2²`. Define the signed
kinetic transfer into the plane by

\[
 \mathcal T_E=-\langle U,F\rangle
  =\int_{\mathbb T^2}R:\nabla_hU\,dx_h.
                                                        \tag{2}
\]

The Leray projection disappears when paired with solenoidal `U`;
the second equality is periodic integration by parts. Testing
the plane equation with `U` and subtracting from the full
energy identity gives the **paired exact laws**

\[
 \boxed{\begin{aligned}
 \tfrac12\frac{d}{dt}\|U\|_2^2
       +\nu\|\nabla U\|_2^2&=\mathcal T_E,\\
 \tfrac12\frac{d}{dt}\|z\|_2^2
       +\nu\|\nabla z\|_2^2&=-\mathcal T_E.
 \end{aligned}}                                      \tag{3}
\]

No term is dropped or interpreted as external forcing; the
exchange cancels when the channels are recombined.

NS-42 (9) and the full energy law supply, for every smooth
time interval and with a constant independent of its length,

\[
 \int_0^T\|R(t)\|_{L^2_h}^2dt\le C\frac{E^2}{\nu},
 \qquad
 \int_0^T\|\nabla U(t)\|_2^2dt\le\frac E{2\nu}.
                                                        \tag{4}
\]

Consequently Cauchy–Schwarz in time, (2) and (4) give a
**whole-plane, absolute kinetic-exchange budget**

\[
 \boxed{\displaystyle
 \int_0^T|\mathcal T_E(t)|dt
 \le C\frac{E^{3/2}}{\nu}
 \quad\hbox{uniformly in }T.}                    \tag{5}
\]

This result concerns all horizontally resolved modes at once,
not merely a fixed finite Fourier observer. It does not supply
an enstrophy estimate, because the latter pairs the same
force with two additional derivatives of the plane state.

## 2. Exact enstrophy transfer and cancellation

Set `W_U=||grad U||_2²/2`, `W_z=||grad z||_2²/2`,
`V_U=||Delta U||_2²`, `V_z=||Delta z||_2²` and
`M(f)=int (curl f)^T S(f)(curl f)`. With the NS-42 mixed
defect `D(U,z)`, define the **signed enstrophy transfer**

\[
 \mathcal T_W=\langle\Delta U,F\rangle
  =-\int_{\mathbb T^2}R:\nabla_h\Delta_hU\,dx_h.
                                                        \tag{6}
\]

Testing the plane equation with `-Delta U` and subtracting
from the full three-dimensional enstrophy identity gives

\[
 \boxed{\begin{aligned}
 W_U'+\nu V_U&=M(U)+\mathcal T_W,\\
 W_z'+\nu V_z&=M(z)+D(U,z)-\mathcal T_W.
 \end{aligned}}                                      \tag{7}
\]

This identity requires no assumption that `z` obeys an
autonomous equation and no sign assumption on its cubic source.
The sum of (7) is the complete enstrophy law. The two transfer
terms cancel **before** a positive part is taken; separately
bounding the norm of `F` can lose that cancellation.

Formula (6) pairs the energy-paid stress with
`grad_h Delta_h U`, which is not controlled by kinetic
energy. NS-44's diverging `L²_tL²_h` **force norm** alone
does not imply divergence of `int |T_W|`: its force can
point in a direction orthogonal to `Delta U`. One may not
promote that negative force estimate into a blowup claim.

There is an explicit check at the initial instant of NS-44's
off-plane wave `W=chi(x_3)(V_h,0)`. On its horizontal support,
the averaged velocity is proportional to `V`, and its
quadratic return is proportional to
`P_h[(V·grad_h)V]`. Its contribution to (6) therefore
contains

\[
 \langle\Delta_h V,P_h[(V\cdot\nabla_h)V]\rangle=0,
                                                        \tag{7a}
\]

by the two-dimensional vorticity enstrophy cancellation,
although the return itself has a nonzero curl and nonzero
`L²_h` norm. The disjoint positive-source seed in NS-44
may contribute its own signed transfer. Identity (7a)
demonstrates why a large force norm cannot be substituted
for the signed exchange in (7).

## 3. NS45-T1 — a signed plane-transfer continuation dock

There is nevertheless a useful positive conditional result.
The planar algebraic estimate NS-40 (3)–(5) applies to `U`
at each instant even though its evolution is forced. If
`Z=||grad_h U_h||_2²` and `X=||grad_h U_3||_2²`, then
`W_U=(Z+X)/2` and

\[
 M(U)\le\tfrac\nu2\|\Delta U_3\|_2^2
                +\frac C\nu Z X.
                                                        \tag{8}
\]

Combine (7)–(8), use `X<=2W_U`, and discard the
nonpositive part of the exchange. For a universal constant
`C` independent of time,

\[
 W_U'+\tfrac\nu2 V_U
 \le\frac{2C}{\nu}Z W_U+(\mathcal T_W)_+.
                                                        \tag{9}
\]

The full kinetic-energy law gives `int_0^T Z dt<=E/(2nu)`.
Thus, if a hypothetical three-dimensional maximal smooth
time `T_*<infinity` satisfies

\[
 \int_0^{T_*}(\mathcal T_W(t))_+dt<\infty,
                                                        \tag{10}
\]

Gronwall yields the explicit plane bound

\[
 \sup_{t<T_*}W_U(t)
 \le\left[W_U(0)+\int_0^{T_*}(\mathcal T_W)_+dt\right]
      \exp(CE/\nu^2)<\infty,
 \qquad
 \int_0^{T_*}V_U(t)dt<\infty.                 \tag{11}
\]

For the second conclusion, integrate (9), bound `Z W_U`
using the first conclusion and `int Z`, and use `W_U>=0`.
This is continuation of the **planar H¹ component** only.
The off-plane field can still carry the unresolved
three-dimensional cubic source, so (10) is neither necessary
for whole-flow regularity nor a Clay proof. An all-data
bound for `(T_W)_+` has not been established. In fact,
NS-46's two-profile compact family rules out an upper
allowance based on energy alone across smooth data: its
positive transfer integral grows at least `c ell` on
shrinking certified intervals. A complete-profile or
joint-source payment remains open.

## 4. The next signed problem

NS-44 rules out a direct energy-only `L²_tL²_h` bound for
the force `F`, but (5) pays the plane's absolute kinetic
transfer and (7) preserves the higher transfer's cancellation.
A candidate complete-profile proof should bound the positive
*joint* right side of (7), retaining the same `T_W` with
opposite signs until the plane and off-plane sources are
recombined. Any separate proposed payment for (10) must
survive NS-15/42/44/46's concentrated families. The present
identity isolates the signed obligation; it does not solve it.

| Claim | Status |
| --- | --- |
| Paired kinetic exchange (1)–(3) | Orthogonal projection, exact plane equation and energy cancellation |
| Absolute whole-plane kinetic budget (4)–(5) | NS-42 Reynolds estimate and full energy law |
| Paired enstrophy exchange (6)–(7) | Plane test plus subtraction from full NS-42 source split |
| Conditional planar H¹ dock (8)–(11) | Planar algebraic estimate, energy-paid coefficient and Gronwall |
| All-data enstrophy-transfer bound or complete 3D continuation | Not established |
