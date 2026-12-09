# NS-33 — Positive corner kernel, signed transport memory

9 December 2026. NS-32 proves that a special globally smooth planar
Navier–Stokes family keeps positive middle strain at the origin. The
missing logarithmic time lower bound needs **magnitude**, not just a
sign. This stage writes the origin's horizontal hyperbolic coefficient
as an exact positive vorticity reading and isolates the transport
source that prevents an immediate heat comparison. All formulas here
are for the NS-32 2D-plus-passive-scalar reduction, not arbitrary 3D
solutions.

## 1. An explicit positive kernel for the corner coefficient

Let `Q=(0,L)^2`, `L=1/2`. Write `D_tau(x,xi)` for the Dirichlet heat
kernel of `partial_tau-Delta` on `(0,L)`; its strictly positive
interior kernel has zero values at the endpoints. Its one-sided
boundary derivative

\[
 d_\tau(\xi):=\partial_xD_\tau(0,\xi)>0
 \qquad(\tau>0,\ 0<\xi<L)                         \tag{1}
\]

is positive by the heat-kernel boundary-point principle. The
Dirichlet Green kernel for `-Delta` on `Q` is the integral of the
product heat kernel,

\[
 G_Q((x,y),(\xi,\eta))
 =\int_0^\infty D_\tau(x,\xi)D_\tau(y,\eta)\,d\tau.
                                                        \tag{2}
\]

Define

\[
 W(\xi,\eta)=\int_0^\infty
      d_\tau(\xi)d_\tau(\eta)\,d\tau>0
 \qquad((\xi,\eta)\in Q).                           \tag{3}
\]

The integral converges for each interior source point: the
short-time kernels are Gaussian-small at positive distance
from the origin, and the long-time kernels decay by the first
Dirichlet eigenvalue. If `omega` is any smooth periodic
odd-in-`x`, odd-in-`y` vorticity, its zero-mean streamfunction
`psi=(-Delta)^(-1)omega` restricts to the zero-Dirichlet solution
on `Q`. Thus

\[
 A[\omega]=\partial_x\partial_y\psi(0,0)
 =\int_Q W(\xi,\eta)\omega(\xi,\eta)
       \,d\xi d\eta.                                \tag{4}
\]

One can first differentiate (2) at an interior observation
point and then pass to the corner for smooth odd-odd data;
`omega(x,y)=O(xy)` there makes the Green-kernel singularity
integrable. Formula (4) proves `A>0` whenever `omega>=0`
and is nonzero in `Q`, independently of the separate corner
comparison argument in NS-32. It supplies a **positive
observer kernel**, but it has no monotonicity in time built in.

## 2. Exact nonlinear source term

For the actual horizontal Navier–Stokes velocity `v`, the
vorticity equation is
`omega_t+v·grad omega=nu*Delta omega`. Set
`R=partial_x partial_y (-Delta)^(-1)` on mean-zero periodic
odd-odd fields. At every positive smooth time,

\[
 A(t)=(R e^{\nu t\Delta}\omega_0)(0)
 -\int_0^t
   \big(R e^{\nu(t-s)\Delta}
        (v(s)\cdot\nabla\omega(s))\big)(0)\,ds.
                                                        \tag{5}
\]

The first term is precisely the explicit NS-32 Stokes
coefficient. The second is a **complete** advective memory;
there is no discarded pressure term in the scalar vorticity
equation. Since `v` is divergence free and tangent to
`partial Q`, the instantaneous transport contribution also has
the weak form

\[
 -\int_Q W(v\cdot\nabla\omega)
   =\int_Q\omega\,v\cdot\nabla W.              \tag{6}
\]

The identity follows by integration by parts away from the
corner and then taking the corner cutoff to zero. Smooth odd-odd
`omega=O(xy)`, tangent `v=O(|(x,y)|)` and the local
`W=O(|(x,y)|^(-2))` make the removed boundary term vanish.
The right side of (6) has **no fixed sign** from `omega>=0`.
For the local quadrant Green kernel the leading corner term is
positive and proportional to

\[
 W(\xi,\eta)\sim {4\over\pi}
   {\xi\eta\over(\xi^2+\eta^2)^2}.                  \tag{7}
\]

The coefficient follows by reflecting the fundamental planar
Green function across both axes; the other square boundaries
contribute lower-order terms near this corner. For a local
hyperbolic tangent drift `v=(a*xi,-a*eta)` with `a>0`,
the leading transport multiplier satisfies

\[
 (v\cdot\nabla W)_{\rm lead}
 =4a{\eta^2-\xi^2\over\xi^2+\eta^2}W_{\rm lead}.
                                                        \tag{8}
\]

It is positive on one side of the diagonal and negative on the
other. Equation (8) is a **local sign diagnostic**, not a
periodic Navier–Stokes counterexample or a statement about the
full velocity field. Positivity of vorticity and of `W` proves
`A(t)>0`; it does not imply `A(t)>=A_heat(t)`.

For the NS-32 vertical scalar, the analogous exact Duhamel
formula for its origin derivative `C(t)=partial_y theta(t,0)` is

\[
 C(t)=\partial_y e^{\nu t\Delta}\theta_0(0)
 -\int_0^t\partial_y e^{\nu(t-s)\Delta}
        (v(s)\cdot\nabla\theta(s))(0)\,ds.            \tag{9}
\]

The maximum principle yields `C(t)<0`, but no lower bound on
`|C(t)|` compared with its heat term. With `A>0`, the actual
middle eigenvalue is

\[
 \lambda_2(t,0)=\min\left\{A(t),
     {\sqrt{A(t)^2+C(t)^2}-A(t)\over2}\right\}.
                                                        \tag{10}
\]

Hence a lower bound for `A(t)` **alone** is insufficient if
`|C(t)|/A(t)` collapses.

## 3. A precise scale-persistence target

Use the normalized fixed-energy NS-32 family and select disjoint
viscous windows `I_j=[s_j/(2*nu),s_j/nu]`, with `s_j=4^(-j)`.
The Stokes coefficient from the `j`th packet is at least
`c*a_j/(s_j)` on `I_j`. If one can prove, uniformly in the
finite-family length `n`, that for all sufficiently large
included `j` and all `t` in `I_j`,

\[
 A_n(t)\ge c_1{a_j\over s_j},\qquad
 |C_n(t)|\ge c_2 A_n(t)                      \tag{11}
\]

with fixed positive constants (after the bounded energy
normalization), then (10) and `|I_j|=s_j/(2*nu)` give

\[
 \int_0^T\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge {c_3\over\nu}\sum_{j=j_0}^{j_0+n-1}a_j
 \longrightarrow\infty.                            \tag{12}
\]

This is a conditional implication, **not** a proof of (11).
Equations (5) and (9) identify the two nonlinear memories that
must be bounded; (6)–(8) show why a sign argument alone cannot
bound the first one. Even an established (12) would obstruct
only an energy-only endpoint bound across this globally smooth
planar class. It would not settle unforced 3D global regularity,
produce a singular solution, or close NS-26's full-source gate.

| Claim | Status |
| --- | --- |
| Positive elliptic corner kernel (1)–(4) | Exact Dirichlet heat representation |
| Complete nonlinear memory (5), (9) | Exact Duhamel identities |
| Indefinite local transport sign (6)–(8) | Exact local differentiation, diagnostic only |
| Uniform scale persistence (11) | Open |
| All-data 3D Navier–Stokes proof | Not established |
