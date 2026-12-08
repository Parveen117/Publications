# NS-24 — A moving observer frontier and its exponent gap

9 December 2026. NS-16's sharper finite-cut transport estimate
allows the observer cut to move with physical time without
differentiating a moving projection: the energy being estimated
is the *full* enstrophy. NS-19 independently controls how long
that required cut can be large. Together they locate a
quantitative gap between energy-paid occupation and a
continuation bound. No all-data closure is asserted.

## 1. The smallest cut with an absorbable critical tail

Let u be a smooth mean-zero unforced periodic solution,
E=||u0||_2², and choose the absolute high/high constant C
from NS-16 (4),(7). Fix theta=nu/(4C). At each smooth time set

\[
 N_*(t)=\min\{N\in\mathbb N:N\ge1,\quad
       \|Q_Nu(t)\|_{\dot H^{1/2}}\le\theta\}.
                                                        \tag{1}
\]

The minimum exists: the Fourier tail of a smooth field tends
to zero. It is measurable since each fixed-cut tail is
continuous on the smooth interval and decreases with N.

Apply NS-16 (7) at N=N_*(t) **pointwise in time**. It is
an inequality for the full W=||grad u||_2²/2, so there is
no derivative of P_N or a missing moving-cut boundary term:

\[
 \boxed{W'(t)+\tfrac{3\nu}{4}V(t)
   \le C\sqrt E\,(1+N_*(t))^{5/2}W(t),
   \qquad V=\|\Delta u\|_2^2.}                \tag{2}
\]

The coefficient comes from Bernstein control of the finite
low field and the transport commutator. High/high interaction
is absorbed by its small critical tail. The full field is
retained in W and V.

## 2. NS24-T1 — a time-dependent continuation condition

For a finite putative maximal time T_*, if

\[
 \boxed{\int_0^{T_*}(1+N_*(t))^{5/2}dt<\infty,} \tag{3}
\]

Gronwall in (2) gives a uniform bound on W(t), and H1
continuation extends the smooth solution past T_*.
Consequently any hypothetical finite maximal smooth time
must satisfy

\[
 \boxed{\int_0^{T_*}(1+N_*(t))^{5/2}dt=\infty.} \tag{4}
\]

Condition (3) allows the necessary observer resolution
to grow without bound, provided its total growth cost is
integrable. It is a sufficient regularity criterion, not a
claim that the condition always holds.

## 3. Energy gives only a weaker time-distribution law

For every integer n>=1, the event N_*(t)>n implies
K_n(t)>theta. NS-19 (3) therefore gives, on any smooth
interval and by monotone passage up to a finite T_*,

\[
 \boxed{\bigl|\{t<T_*:N_*(t)>n\}\bigr|
   \le\frac{4C^2E}{\pi\nu^3n}.}              \tag{5}
\]

Thus the required resolution is bounded in weak L¹ in
time by energy and viscosity. A layer-cake sum shows
that its ordinary time moment of every order 0<p<1
is finite on a finite interval, with a constant depending
on p,T_*,E,nu. This does **not** imply the 5/2-power
integrability in (3). A moving cut that becomes very
large on very brief intervals is compatible with (5).

For an elementary comparison, the scalar function
`F(t)=(T_*-t)^(-2/5)` on a finite interval has superlevel
occupation `O(n^(-5/2))`, stronger than (5), while
`integral F(t)^(5/2)dt` diverges logarithmically. This is a
time-profile counterexample to the *logical implication*,
not a Navier–Stokes trajectory.

The exponents 1 and 5/2 quantify the present proof gap.
They are estimates from this particular cutoff/commutator
argument, not a claim of optimality. NS-15/17 rule out a
shortcut using only initial energy to make the high
critical tail uniformly small, and NS-20/23 show why the
signed nonlinear self-source must remain visible.
A fixed-energy concentration has velocity-gradient amplitude
of order `ell^(5/2)` and a controlled advective interval of
order `ell^(-5/2)`. This scale match explains why crude
finite-cut growth can spend order-one amplification in a
single concentrated event; it is not a repeatable cascade
or a singularity mechanism.
A closing argument would need a sharper signed
time-distribution mechanism or a different source-specific
control of the high-pass strain, not just (5).

| Claim | Status |
| --- | --- |
| Moving frontier and inequality (1)–(2) | Pointwise NS-16 estimate; no moving projection derivative |
| Conditional continuation (3)–(4) | Gronwall and H1 continuation |
| Weak-L1 frontier occupation (5) | Exact NS-19 energy bound |
| All-data 5/2 moment or universal high-pass source budget | Open |
