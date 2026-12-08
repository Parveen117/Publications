# NS-15 — A short-time obstruction to energy-only compensated budgets

9 December 2026. NS-10 showed that positive stretching can outrun
viscous enstrophy dissipation *instantaneously* at fixed initial
L2 energy. This stage carries that comparison over a genuine,
uniformly controlled **local smooth time interval**. It rules
out any universal energy-only bound for the integrated positive
source even after subtracting a fixed multiple of viscous
enstrophy dissipation. It is a concentration argument, not a
singularity or an all-data continuation theorem.

## 1. A common rescaled smooth interval

Take the smooth compactly supported divergence-free field `U`
from NS-10 (2)–(3), with
`m_U=M(U)=integral (curl U)^T S(U) (curl U)>0`.
Fix an integer `ell` so large that the support of `U` fits
inside a three-torus of side `ell`, and periodically extend `U`
to that torus `T_ell^3`. Let `w_ell(y,s)` solve

\[
 \partial_s w_\ell+
 \mathbb P[(w_\ell\cdot\nabla)w_\ell]
 =\varepsilon_\ell\Delta w_\ell,
 \quad w_\ell(0)=U,
 \quad\varepsilon_\ell=\nu/\sqrt\ell.           \tag{1}
\]

There are numbers `delta>0`, `ell_0`, and finite `C_U`,
independent of `ell>=ell_0`, for which these solutions are
smooth on `0<=s<=delta` and

\[
 \boxed{M(w_\ell(s))\ge m_U/2>0,
 \quad\|\nabla(\nabla\times w_\ell(s))\|_2^2
 \le C_U\quad(0\le s\le\delta).}             \tag{2}
\]

**Uniform local justification.** Use an inhomogeneous `H^6`
energy estimate on the side-`ell` torus, with unnormalized
physical integrals. The initial norm is exactly the fixed
`H^6(R³)` norm of the compact field `U`. The standard
integer-derivative product estimate and incompressible
transport cancellation give

\[
 \tfrac12\partial_s\|w_\ell\|_{H^6}^2
 +\varepsilon_\ell\|\nabla w_\ell\|_{H^6}^2
 \le C\|w_\ell\|_{H^6}^3.                      \tag{3}
\]

Here `C` may be chosen independently of `ell>=ell_0`:
the Sobolev embedding constants on tori of side at least one
are uniform for these physical `H^6` norms (the Fourier
sum `ell^-3*sum_k(1+|2*pi*k/ell|²)^(-a)` is uniformly
bounded for `a>3/2`), and the Leray projector is an
`H^6` contraction. Standard Galerkin/local smooth theory
and (3) give a common short interval and `H^6` bound.
Equation (1) then bounds `partial_s w_ell` in `H^4`
uniformly; hence `w_ell(s)` stays uniformly close to `U`
in `H^4` for sufficiently small `s`. The cubic functional
`M` is continuous on bounded `H^4` sets, while the second
derivatives in the viscous source are controlled by `H^6`.
Shrink `delta` once to obtain (2). No Euler blowup,
vanishing-viscosity limit or global flow assumption is used.
Choose `delta` strictly inside the common existence interval,
so every physical endpoint used below is `<T_max`.

## 2. NS15-T1 — the integrated comparison fails at fixed energy

Center the compact seed in a unit-torus cell and set

\[
 u_\ell(x,t)=\ell^{3/2}
  w_\ell(\ell(x-x_*),\ell^{5/2}t),
 \quad x_*=(1/2,1/2,1/2).                         \tag{4}
\]

Direct substitution shows that (4) solves the **actual**
unforced Navier–Stokes equation with the original fixed
viscosity `nu`: its time derivative and advection both have
factor `ell^4`, while its Laplacian has factor
`ell^(7/2)` and the viscosity in (1) is `nu/ell^(1/2)`.
At the initial time it is exactly NS-10's concentrated datum,
and `||u_ell(0)||_2²=||U||_2²=:E_U` for every `ell`.

Let `V(u)=||grad(curl u)||_2²`. The exact change of variables is

\[
 M(u_\ell(t))=\ell^{9/2}M(w_\ell(\ell^{5/2}t)),
 \quad V(u_\ell(t))=\ell^4V(w_\ell(\ell^{5/2}t)).
                                                        \tag{5}
\]

Thus (2) gives, on the genuine smooth interval
`0<=t<=delta/ell^(5/2)`, for every fixed finite `a>=0`,

\[
 \begin{split}
 \int_0^{\delta/\ell^{5/2}}
       \big(M(u_\ell(t))\big)_+dt
 &\ge\tfrac12\delta m_U\ell^2,\\
 a\nu\int_0^{\delta/\ell^{5/2}}V(u_\ell(t))dt
 &\le a\nu\delta C_U\ell^{3/2}.
 \end{split}                                         \tag{6}
\]

The first quantity minus the second tends to `+infinity`.
For any fixed horizon `T>0`, these intervals lie below `T`
once `ell` is large. Therefore no finite function
`F(nu,T,E_U)` can make the all-data inequality

\[
 \boxed{\int_0^t(M(u(s)))_+ds
 \le a\nu\int_0^t V(u(s))ds+F(\nu,T,\|u_0\|_2^2)}
                                                        \tag{7}
\]

hold for **every** smooth periodic unforced datum and every
`t<min(T,T_max)`, with any fixed finite `a` at the displayed
energy. As in NS-10, rescaling the seed amplitude gives any
prescribed positive initial energy. The conclusion is an
energy-only obstruction: an allowance depending on the
complete initial scale profile is outside (7).

## 3. Precise limit

The interval used in (6) shrinks like `ell^(-5/2)`; the
initial enstrophy grows like `ell²`. The estimate shows a
large finite short-time source and can give substantial
enstrophy amplification, but it establishes neither a
singularity for any member nor an infinite-time cascade.
It rules out the superficially attractive energy-only
compensation route to NS-1's all-data bound. A viable
source-specific proof must retain critical-scale initial
information or a genuinely dynamic signed mechanism.

| Claim | Status |
| --- | --- |
| Uniform local rescaled control (2)–(3) | Standard H6 local estimate with period-uniform constants |
| Fixed-energy integrated obstruction (4)–(7) | Exact scaling and local lower bound |
| All-data 3D regularity or admissible blowup | Not established |
