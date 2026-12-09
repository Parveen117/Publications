# NS-42 — The exact quadratic off-plane defect in the net-source ledger

9 December 2026. NS-40 pays the complete high-pass net
source in a planar 2D-plus-passive-scalar solution. NS-41
shows a sufficiently small genuinely 3D perturbation of
each selected planar trajectory also stays globally smooth.
For a general 3D flow, this note splits the **exact** plane
equation and the NS-26 signed high-pass source. Vertical
averaging eliminates every term *linear* in the off-plane
field; the remaining plane forcing is quadratic, and the
mixed stretching has a concrete quadratic bound. The pure
off-plane cubic source remains unbounded by this identity.

## 1. Plane return has no linear off-plane term

Let `P_0` average over the third periodic coordinate, let
`U=P_0u`, `z=(I-P_0)u`, and let `B(a,b)` be the full
Leray-projected bilinear convection `P((a dot grad)b)`.
Both fields are solenoidal, `U` is independent of `x_3`,
and `P_0z=0`. The Leray projection, Laplacian and `P_0`
commute in Fourier coordinates. Moreover

\[
 P_0B(U,z)=P_0B(z,U)=0.
                                                        \tag{1}
\]

Indeed `U dot grad z` averages to zero because `U` has
no `x_3` dependence and the vertical derivative of a
periodic `z` averages to zero; `z dot grad U` averages to
zero because `P_0 z=0` and `partial_3 U=0`.
Projecting the unforced full equation gives the **exact**
forced planar equation

\[
 \partial_tU-\nu\Delta_hU+B(U,U)
 =-P_0B(z,z),
 \quad
 \partial_tz-\nu\Delta z
 =-(I-P_0)[B(U,z)+B(z,U)+B(z,z)].
                                                        \tag{2}
\]

Thus the planar channel remains autonomous if `z=0`,
but otherwise receives the full complementary-pair
Reynolds forcing. Equation (2) does not estimate the
force; its exact quadratic type matters.

## 2. NS42-L1 — the complete high-pass source split

At any fixed Fourier cut `N`, put `w=Q_Nu`,
`a=P_0w`, `b=(I-P_0)w`. Since `P_0` commutes with
`Q_N`, `a=Q_NU` and `b=Q_Nz`. Write
`Omega=curl a`, `eta=curl b`, and `S(f)` for the
symmetric velocity gradient. The vertical mean of
`b`, `eta` and `S(b)` is zero, so expanding the exact
stretching source and integrating gives

\[
 \boxed{\displaystyle
 \mathcal M(w)
 =\mathcal M(a)+\mathcal M(b)
  +\int_{\mathbb T^3}
       \left[\eta^T S(a)\eta
              +2\Omega^T S(b)\eta\right]dx.}
                                                        \tag{3}
\]

For example, the apparently linear terms
`2 Omega^T S(a) eta` and `Omega^T S(b) Omega`
integrate to zero exactly, rather than being bounded
by an unsigned inequality. The high-pass viscous loss
also splits orthogonally:

\[
 \|\Delta w\|_2^2
  =\|\Delta a\|_2^2+\|\Delta b\|_2^2.
                                                        \tag{4}
\]

Define `Gamma(a)=M(a)-nu*||Delta a||_2^2` and likewise
for `b`. Equations (3)–(4) yield the exact NS-26 net
balance at this cut:

\[
 \Gamma_N(u)=\Gamma(a)+\Gamma(b)+\mathcal D(a,b),
 \quad
 \mathcal D(a,b)=\int
  [\eta^T S(a)\eta+2\Omega^T S(b)\eta]dx.
                                                        \tag{5}
\]

This is a split of one signed source, not three
independent evolution equations. In particular the
planar part `a` is forced by (2), so NS-40's autonomous
planar time budget cannot simply be applied to `a` for
arbitrary `u`.

## 3. NS42-L2 — a quadratic defect with an energy-paid coefficient

Since `a` is planar, `||Omega||_infinity` and
`||S(a)||_infinity` are at most
`C||grad a||_infinity`. Cauchy–Schwarz and the
pointwise strain bound give

\[
 \boxed{\displaystyle
 |\mathcal D(a,b)|
 \le C\|\nabla a\|_\infty
          \|\nabla b\|_2^2.}                  \tag{6}
\]

No smallness of `b` is assumed in (6). It identifies
the first off-plane cost as **quadratic** in its
enstrophy, with an explicitly typed planar Lipschitz
coefficient. In particular

\[
 (\Gamma_N(u))_+
 \le(\Gamma(a))_++(\Gamma(b))_+
   +C\|\nabla a\|_\infty\|\nabla b\|_2^2.
                                                        \tag{7}
\]

There is a stronger **time-useful** estimate. For any
zero-vertical-average vector or tensor `g`, the same
two-dimensional Hilbert-valued Ladyzhenskaya argument
used in Section 4 gives

\[
 \|g\|_{L^4_{x_h}L^2_{x_3}}^2
 \le C\|g\|_2\|\nabla g\|_2.
                                                        \tag{7a}
\]

Apply this to `eta` and `S(b)`. Cauchy–Schwarz in the
vertical variable, Holder in the horizontal variables,
`||Omega||_(L²_h)<=C||grad a||_2`, and (7a) give

\[
 |\mathcal D(a,b)|
 \le C\|\nabla a\|_2
        \|\nabla b\|_2\|\Delta b\|_2
 \le\tfrac\nu2\|\Delta b\|_2^2
       +\frac C\nu\|\nabla a\|_2^2
                     \|\nabla b\|_2^2.
                                                        \tag{7b}
\]

The full kinetic-energy law pays this planar coefficient
uniformly over the Fourier cut:

\[
 \int_0^T\|\nabla a(t)\|_2^2dt
 \le\frac{E}{2\nu}.
                                                        \tag{7c}
\]

Thus the mixed defect is **not** an independent unpaid
time coefficient in the continuation ledger. Define
`Xi_pl=(Gamma(a))_+` and
`Xi_off=[M(b)-(nu/2)*||Delta b||_2^2]_+`. Combining
(5), (7b), `||grad b||_2^2<=2W`, and NS-26's exact
low/mixed ledger yields, at any one fixed cut `N`,

\[
 W'(t)\le |H_N^{\rm low}(t)|
  +\left(A_N+\frac{2C}{\nu}\|\nabla a(t)\|_2^2\right)W(t)
  +\Xi_{\rm pl}(t)+\Xi_{\rm off}(t).
                                                        \tag{7d}
\]

Here `A_N` and the absolute integral of `H_N^low`
are finite by NS-26, while (7c) pays the new
coefficient. **Conditional split continuation:** if
`int_0^(T_*) (Xi_pl+Xi_off)dt<infinity` for one fixed
`N` toward a proposed finite maximal smooth time,
Gronwall bounds `W` and the `H^1` criterion extends
the solution. Conversely any finite breakdown would
force at least one of these two source integrals to
diverge for every fixed cut. This is a sufficient
reorganization of the still open NS-26 gate, not an
estimate of either remaining source.

On the exactly planar manifold `b=z=0`, (2) is
unforced and (5) reduces to the NS-40 source allowance.
For a general three-dimensional datum, (7) requires
new control of the **pure off-plane cubic source**
`Gamma(b)` and the full-plane forcing `P_0B(z,z)`;
(7b)–(7c) pay the mixed product as an enstrophy
coefficient. Kinetic energy alone does not pay the two
remaining sources at the derivatives displayed.
NS-26's complete signed
all-data gate therefore remains open; no sign or
smallness is inferred from the exact cancellation of
the terms linear in `b`.

**Sharper later gate (NS-48).** The `Xi_pl` term in (7d)
can itself be bounded by `C*||grad a||_2²*W/nu` using
NS-40's instantaneous planar estimate (5), without
requiring autonomous planar evolution. Its coefficient
is energy-integrable by (7c). Thus the sufficient
criterion can be reduced to the **single** residual
`int Xi_off<infinity` at one fixed cut. The two-part
criterion above remains valid but is no longer the
sharpest formulation in this research sequence; the
all-data bound for `Xi_off` remains open.

## 4. The part of the plane return already paid by energy

The quadratic forcing in (2) has a stronger energy-class
time budget than a direct three-dimensional interpolation
would suggest. Put `R=P_0(z tensor z)` on the horizontal
two-torus and define
`F(x_h)=(int_0^1 |z(x_h,x_3)|^2 dx_3)^(1/2)`.
Cauchy–Schwarz in the vertical variable gives
`|R(x_h)|<=C F(x_h)^2`. The scalar function `F` lies in
`H^1(T^2)` with `||F||_2=||z||_2` and
`||grad_h F||_2<=||grad_h z||_2` (use a smooth
regularization at its zeros). The **two-dimensional**
Ladyzhenskaya inequality, with its torus lower-order term,
therefore gives

\[
 \|R(t)\|_{L^2(\mathbb T^2)}
 \le C\|F(t)\|_4^2
 \le C\|z(t)\|_2
       (\|z(t)\|_2+\|\nabla_hz(t)\|_2)
 \le C\|z(t)\|_2\|\nabla z(t)\|_2.
                                                        \tag{8}
\]

The last step uses the vertical Poincare inequality,
valid because `P_0 z=0`. The full kinetic-energy law
and orthogonal projection imply
`sup_t||z(t)||_2^2<=E=||u(0)||_2^2` and
`int_0^T||grad z||_2^2dt<=E/(2nu)`. Squaring (8) and
integrating now yields the **whole-plane** bound

\[
 \boxed{\displaystyle
 \int_0^T\|P_0(z\otimes z)(t)\|_2^2dt
 \le C\frac{E^2}{\nu}.}                     \tag{9}
\]

Since the plane forcing is `-P_0 P div(z tensor z)`,
(9) pays it in `L_t^2 H_h^(-1)` with norm at most
`C E/sqrt(nu)`. Vertical averaging improves the time
exponent from the naive three-dimensional estimate
`L_t^(4/3)L_h^2` to `L_t^2L_h^2`. It is a positive
estimate for the **whole plane** return, not merely
one retained mode. The remaining obstruction is **one
spatial derivative**: the stress is in `L_t^2L_h^2`,
but its divergence is only in `L_t^2H_h^(-1)` and cannot
be paired directly with `-Delta_h theta` in the NS-40
scalar-gradient balance. The mixed source is paid only
as a Gronwall coefficient in (7b)–(7d), while the pure
off-plane cubic term remains unpaid. Equation (9) is
not an all-data regularity proof.

## 5. A two-wave audit of the missing spatial derivative

The derivative loss is visible even for smooth, exactly
solenoidal data with fixed energy. Let `K` be a positive
integer, `k=(K,0)`, `l=(K,K)`, `a=(0,1)` and `c=(1,-1)`.
Set on the three-torus

\[
 V_K(x,y)=a\cos(2\pi k\cdot(x,y))
       +c\cos(2\pi l\cdot(x,y)),
 \quad
 z_K(x,y,x_3)=\sqrt2\sin(2\pi x_3)(V_K(x,y),0).
                                                        \tag{10}
\]

The vector `V_K` is horizontally divergence-free since
`k dot a=l dot c=0`. Also `P_0z_K=0`, and orthogonality
of the two waves gives `||z_K||_2^2=3/2` for **every** `K`.
Vertical averaging yields

\[
 P_0(z_K\otimes z_K)
  =(V_K,0)\otimes(V_K,0),
 \qquad
 P_0B(z_K,z_K)
  =P_h[(V_K\cdot\nabla_h)V_K],                \tag{11}
\]

with `P_h` the planar solenoidal projection. At the
horizontal output `m=k+l=(2K,K)`, the two cross terms
of the convection have Fourier coefficient

\[
 \widehat{(V_K\cdot\nabla_h)V_K}(m)
 =\frac{2\pi i}{4}[(a\cdot l)c+(c\cdot k)a]
 =\frac{\pi iK}{2}(1,0).
                                                        \tag{12}
\]

Its planar Leray projection is nonzero because

\[
 P_m(1,0)
 =(1,0)-\frac{(2K,K)(2K)}{5K^2}
 =(\tfrac15,-\tfrac25).
                                                        \tag{13}
\]

Thus `||P_0B(z_K,z_K)||_2>=c*K` while initial kinetic
energy and the stress `||P_0(z_K tensor z_K)||_2` remain
bounded independently of `K`. This is an **instantaneous
static** counterexample to replacing the `H_h^(-1)`
forcing in (9) by an energy-only `L_h^2` forcing estimate.
It makes no claim that the force stays large over a
uniform time interval: viscosity can rapidly damp these
high waves. The time-history/derivative trade remains
the missing all-data step.

## 6. A pure off-plane pointwise stress test

The remaining `Gamma(b)` in (5) cannot be pointwise
absorbed by viscosity using kinetic energy alone, even
when `P_0b=0`. Take the compactly supported smooth
divergence-free seed `U` with `M(U)>0` from NS-10 (2)–(3).
For large integer `ell`, let `v_ell` be its fixed-energy
concentration on the unit torus, as in NS-10 (4), and set

\[
 a_\ell=P_0v_\ell,
 \qquad b_\ell=(I-P_0)v_\ell.
                                                        \tag{14}
\]

The vertical integral of the compactly supported seed is
a fixed smooth horizontal profile
`A(X_h)=int_R U(X_h,X_3)dX_3`. A change of variables
gives `a_ell(x_h)=ell^(1/2)*A(ell*(x_h-x_*h))` on its
small horizontal support. Therefore

\[
 \|a_\ell\|_2^2=O(\ell^{-1}),
 \quad\|\nabla a_\ell\|_\infty=O(\ell^{3/2}),
 \quad\mathcal M(a_\ell)=O(\ell^{5/2}),
 \quad\|\nabla b_\ell\|_2^2=O(\ell^2).
                                                        \tag{15}
\]

NS-10 (6) gives `M(v_ell)=ell^(9/2)*M(U)>0` and
`||Delta v_ell||_2^2=O(ell^4)`. The exact identity
(3) and bound (6) imply

\[
 \mathcal M(b_\ell)
 =\ell^{9/2}\mathcal M(U)
   +O(\ell^{7/2}),
 \quad
 \mathcal M(b_\ell)
      -\nu\|\Delta b_\ell\|_2^2
 \ge c\ell^{9/2}-C_\nu\ell^4
 \longrightarrow+\infty.                           \tag{16}
\]

The energies `||b_ell||_2^2` tend to the fixed positive
`||U||_2^2`; multiplying each `b_ell` by its positive
normalizing factor, which tends to one, makes the energy
**exactly** constant without changing (16)'s conclusion.
This is a static initial-time negative control for the
pure off-plane term in the split continuation criterion.
It does **not** show a divergent *time-integrated* source
along one flow; that remains the central dynamic gate.

## 7. NS42-T1 — the pure off-plane net source carries a real short burst

The NS-15 smooth concentration family makes the residual
in the split gate dynamically nontrivial. Let `u_ell(t)`
be the **actual unforced** fixed-energy solution in
NS-15 (4) on `0<=t<=t_ell=delta*ell^(-5/2)`.
Write `A_ell=P_0u_ell`, `B_ell=(I-P_0)u_ell` at each
time, and define `Gamma(f)=M(f)-nu*||Delta f||_2^2`
for any solenoidal field `f`, autonomous or not.
The period-uniform `H^6` bound NS-15 (2)–(3) and its
change of variables give

\[
 \sup_{0\le t\le t_\ell}\|\nabla u_\ell(t)\|_2^2
 \le C\ell^2,
 \qquad
 \sup_{0\le t\le t_\ell}\|\Delta u_\ell(t)\|_2^2
 \le C\ell^4.                                     \tag{17}
\]

The NS-40 planar algebraic estimate (5), applied to
`A_ell` **at one time** without any autonomous-flow
assumption, gives
`(Gamma(A_ell))_+<=C_nu*||grad A_ell||_2^4`.
By (7b), the mixed defect satisfies
`|D(A_ell,B_ell)|<=nu*||Delta B_ell||_2^2/2
 +C_nu*||grad A_ell||_2^2*||grad B_ell||_2^2`.
Projection orthogonality and (17) therefore yield

\[
 \int_0^{t_\ell}
   \left[(\Gamma(A_\ell))_+
         +|\mathcal D(A_\ell,B_\ell)|\right]dt
 \le C_\nu\ell^4t_\ell
 \le C'_\nu\ell^{3/2}.                     \tag{18}
\]

NS-15 (2),(5)–(6) give the **signed** full-field lower
bound

\[
 \int_0^{t_\ell}\Gamma(u_\ell(t))dt
 \ge c\ell^2-C_\nu\ell^{3/2}.              \tag{19}
\]

The exact plane/off-plane decomposition (5), now with
`w=u_ell`, says
`Gamma(u_ell)=Gamma(A_ell)+Gamma(B_ell)
 +D(A_ell,B_ell)`. Subtract (18) from (19):

\[
 \boxed{\displaystyle
 \int_0^{t_\ell}(\Gamma(B_\ell(t)))_+dt
 \ge\int_0^{t_\ell}\Gamma(B_\ell(t))dt
 \ge c\ell^2-C''_\nu\ell^{3/2}
 \longrightarrow\infty.}                        \tag{20}
\]

Every full datum `u_ell(0)` has the **same** exact
kinetic energy, every `B_ell(t)` has zero vertical
average, and the interval is a genuine smooth
Navier–Stokes interval below its local lifespan.
For any prescribed `T>0`, all sufficiently large
`ell` have `t_ell<T`.
Thus even after the energy-paid mixed coefficient is
removed, the pure off-plane **net** source defeats an
energy-only time budget across smooth data. The
off-plane field is driven by the planar field; (20)
does not posit an autonomous PDE for `B_ell`.
The intervals shrink and the complete initial profiles
vary, so (20) proves neither a single singular flow
nor a contradiction to a profile-dependent source bound.

The same lower bound survives **every prescribed fixed
finite Fourier cut**. Fix `N` and write
`p_N=P_NB_ell`, `q_N=Q_NB_ell`. Since `p_N` has only
finitely many modes, the kinetic-energy bound gives
`||p_N||_(C^2)<=C_N*sqrt(E)` at each time. Expand the
cubic vorticity/strain form of `M(p_N+q_N)`. Every
term other than `M(q_N)` contains at least one `p_N`;
placing that factor in `L^infinity` and the other
gradients in `L²` yields

\[
 |\mathcal M(B_\ell)-\mathcal M(q_N)|
 \le C_{N,E}(1+\|\nabla B_\ell\|_2^2),
 \quad
 \|\Delta B_\ell\|_2^2-\|\Delta q_N\|_2^2
 =\|\Delta p_N\|_2^2\le C_{N,E}.
                                                        \tag{21}
\]

The last identity is Fourier orthogonality. Equations
(17), (20)–(21) imply

\[
 \boxed{\displaystyle
 \int_0^{t_\ell}
 [\mathcal M(Q_N(I-P_0)u_\ell(t))
     -\nu\|\Delta Q_N(I-P_0)u_\ell(t)\|_2^2]_+dt
 \ge c\ell^2-C_{N,\nu,E}\ell^{3/2}
 \longrightarrow\infty.}                       \tag{22}
\]

Indeed the integrated difference in (21) is only
`O_(N,E,nu)(ell^(-1/2))`, while (18) costs
`O(ell^(3/2))`. Formula (22) targets exactly the
pure off-plane part of the fixed-cut NS42 split.
The signed full integral in (19) is at least `c ell²`,
and (18),(21) make its difference from the signed
pure off-plane integral `O_(N,nu,E)(ell^(3/2))`.
Thus, for large `ell`, their ratio tends to one with
relative error `O_(N,nu,E)(ell^(-1/2))`: the leading
short-time compensated burst is genuinely carried by
the unresolved off-plane field.
Its half-viscosity diagnostic `Xi_off` in (7d) is
pointwise at least the full-viscosity positive part
in (22), so that sufficient split gate also has no
energy-only upper allowance across smooth data.
It excludes an **energy-only** time allowance for
that part, while leaving a complete-profile dynamic
allowance and the one-datum blowup question open.

**Finite-observer corollary.** Fix `N,E,nu,T>0`. Choose
integer `M>N`, adjust the NS-10 seed amplitude so that
the NS-15 base solutions have initial energy `E/M²`,
and apply NS-38's covering `C_M` to each member. On the
covered smooth interval `0<=t<=t_ell/M²`, their energy
is exactly `E`; their mean-zero Fourier support lies in
`M*Z³`, so both the retained velocity `P_Nu` and its
projected nonlinear source are **identically zero**
there. Vertical averaging commutes with covering.
The off-plane net source scales as `M^6` pointwise and
its integral as `M^4`, so (20) gives an unbounded
positive off-plane compensated-source integral on
these shrinking intervals. A covered pure vertical
reference of the same energy has the identical zero
low record and zero off-plane net source. The active
flows are certified smooth on these intervals only;
for large `ell` each interval lies inside the prescribed
`[0,T]`. Unlike NS-41's endpoint pair, their global continuation
is not asserted. This strengthens the observer negative
test without building a singular trajectory.

| Claim | Status |
| --- | --- |
| Quadratic off-plane return (1)–(2) | Exact vertical Fourier averaging |
| Source decomposition (3)–(5) | Curl/strain expansion and orthogonality |
| Mixed quadratic bound (6)–(7) | Cauchy–Schwarz and planar Lipschitz rate |
| Energy-paid mixed coefficient and split continuation (7a)–(7d) | 2D Hilbert-valued interpolation, Young and NS-26 Gronwall |
| Energy-class plane stress (8)–(9) | Vertical averaging, 2D Ladyzhenskaya and energy law |
| Instantaneous derivative-loss witness (10)–(13) | Exact two-wave Fourier coefficient and nonzero Leray projection |
| Pure off-plane pointwise stress test (14)–(16) | NS-10 concentration, exact plane split and scaling |
| Dynamic pure off-plane excess (17)–(20) | NS-15 uniform local estimates plus the energy-paid split |
| Fixed-cut pure off-plane excess (21)–(22) | Finite-mode kinetic bound and cubic source expansion |
| Blind finite observer of short off-plane burst | NS-38 covering of NS-15/42 with local-smooth scope |
| All-data bound for pure off-plane source or forcing | Not established |
