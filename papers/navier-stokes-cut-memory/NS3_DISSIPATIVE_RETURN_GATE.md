# NS-3 — Dissipative return and the collective-scale obstruction

8 December 2026. Builds on [NS-1](THEOREM.md) and
[NS-2](NS2_RETURN_AND_ZERO_READING.md), for smooth unforced
incompressible solutions on the unit three-torus. The estimates below
are direct Fourier and energy arguments. Their purpose is to locate
the exact all-scale gate in the source-preserving research programme;
they do not claim a new general Navier–Stokes regularity theorem.

## 1. NS3-T1 — distant hidden pairs fade at each fixed observed mode

Fix a nonzero integer output wavevector `k` and take an integer cut
`N>=|k|`. Let `h_N=Q_Nu` and `R_N^{HH}=P_NB(h_N,h_N)` as in NS-2.
For every time `t` before the maximal smooth endpoint,

\[
 \boxed{|\widehat{R_N^{HH}}(k,t)|
 \le2\pi|k|\|h_N(t)\|_2^2
 \le\frac{|k|}{2\pi N^2}\|\nabla h_N(t)\|_2^2.}
                                                        \tag{1}
\]

The usual unforced energy identity gives

\[
 \frac12\|u(t)\|_2^2
 +\nu\int_0^t\|\nabla u(s)\|_2^2ds
 =\frac12\|u_0\|_2^2.                           \tag{2}
\]

Consequently, for every `t<T_max`,

\[
 \boxed{\int_0^t|\widehat{R_N^{HH}}(k,s)|\,ds
 \le\frac{|k|\|u_0\|_2^2}{4\pi\nu N^2}.}    \tag{3}
\]

**Proof.** NS-2 (2) replaces the large input frequency by the
returned `k`. Cauchy–Schwarz on the complete convolution gives the
first bound in (1). Every coefficient of `h_N` has `|p|>N`, so
`||h_N||²<=||grad h_N||²/(4*pi²*N²)` by Parseval. This gives the
second bound. Integrate and apply (2); the projection to `h_N`
cannot increase the gradient norm. QED.

The estimate is meaningful if `k` is kept fixed while the hidden
threshold grows: its cumulative high/high forcing vanishes as
`N^-2`. It does **not** sum uniformly over all `|k|<=N`.
Summing the individual coefficient bounds in `L²` only gives

\[
 \int_0^t\|R_N^{HH}(s)\|_2\,ds
 \le\frac{K_N\|u_0\|_2^2}{4\pi\nu N^2},
 \qquad K_N\asymp N^{5/2},                       \tag{4}
\]

whose displayed upper bound grows like `N^(1/2)`.
For the stated lattice count, the cube bound gives `K_N=O(N^(5/2))`;
the annulus of integer points with `N/2<|k|<=N` gives the matching
lower order for large `N`. No numerical fit is used.
Equation (4) is an **insufficient upper bound**, not evidence that
the actual integrated source grows. Replacing the complete source by
only one fixed observed mode would lose the collective all-scale
question; the mixed boundary-band channel must also be retained.

## 2. NS3-T2 — energy cannot give a pointwise bound uniform in cut depth

Here is an exact family of smooth initial states. For each integer
`N>=1`, set `X=2*pi*N*x_1`, `Y=2*pi*N*x_2`, and let

\[
 v_N=(1,-2,0)\cos(2X+Y),\qquad
 z_N=(1,-3,0)\cos(3X+Y),\qquad
 u_0^{(N)}=v_N+z_N.                             \tag{5}
\]

Both waves are divergence free and lie beyond the observer cut
`|k|<=N`. They are orthogonal, and their **full initial energy** is
independent of `N`:

\[
 P_Nu_0^{(N)}=0,\qquad
 \|u_0^{(N)}\|_2^2=\frac{5+10}{2}=\frac{15}{2}.
                                                        \tag{6}
\]

Their difference wavevector is `(N,0,0)`, on the retained boundary.
The same two-interaction calculation as NS-1 (8), now with every
wavevector scaled by `N`, yields

\[
 \boxed{R_N(u_0^{(N)})=5\pi N\sin X\,e_2,
 \quad \|R_N(u_0^{(N)})\|_2=\frac{5\pi N}{\sqrt2}.}
                                                        \tag{7}
\]

The pressure/Leray projection removes the longitudinal component,
leaving the displayed transverse wave. Its numerical coefficient
is independently checked for three cut depths in `check_triad.py`.

Thus there is no bound of the form
`||R_N(u_0)||_2 <= F(nu,||u_0||_2)` for **all** smooth unforced
data and **all** cuts `N`, with finite `F` independent of `N`.
This negates that particular pointwise energy-only proof strategy;
it does not establish blowup. Each member is smooth and has its own
local solution interval, and the scale of that interval may depend
on `N`. It does not contradict the time-integrated fixed-mode
bound (3): the output wavevector also grows with `N` in (5).

## 3. What the next proof must actually control

The three stages now isolate different statements:

| Gate | Current result |
| --- | --- |
| Source at one fixed observer | Exact and energy bounded (NS-2). |
| Distant-pair return to one fixed mode, integrated in time | Bound (3), with full high/high source. |
| Pointwise source bound uniform over all cuts from energy alone | Disproved by (5)–(7). |
| All-scale signed stretching/transport budget with viscosity | Open: NS-1 (13). |
| Unforced global regularity or admissible blowup | Not established here. |

The next viable estimate has to respect the **collective scale**, the
actual sign and the viscous time budget together. An energy-only
pointwise inequality is ruled out; a bound on each fixed mode is too
weak. In native programme language, the full relation includes
complementary mode pairs and ordered physical history before a
finite observer reading. Identifying these resolution cuts with the
full TVSP/lambda operator carrier is still an open bridge.
