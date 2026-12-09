# NS-12 — A proved small-data dock for the full signed source

9 December 2026. The energy-only strategies ruled out in NS-9/10
suggest that the actual balance needs scale-sensitive data. This
stage reproduces the **classical small-critical-data regime** in
the same exact source notation. Its global-smoothness conclusion
is known prior Navier–Stokes theory, not a new solution for all
data. It supplies a rigorous positive control against which a
proposed native/source improvement can be compared.

## 1. Full source absorption at critical size

Assume smooth mean-zero divergence-free periodic data. Put
`Lambda=(-Delta)^(1/2)` on nonzero Fourier modes and
`||u||_{Hdot^s}=||Lambda^s u||_2`. Let
`M=integral omega^T S omega`, `V=||grad omega||²`; by
periodic incompressibility, `V=||Delta u||²=||u||_{Hdot^2}²`.

The unit-torus Sobolev inequalities and interpolation give

\[
 \begin{split}
 \|u\|_6&\le C\|u\|_{\dot H^1},\\
 \|\nabla u\|_3&\le C\|u\|_{\dot H^{3/2}},\\
 \|u\|_{\dot H^1}\|u\|_{\dot H^{3/2}}
 &\le\|u\|_{\dot H^{1/2}}\|u\|_{\dot H^2}.
 \end{split}                                         \tag{1}
\]

The last inequality follows from Holder on the Fourier weights:
the interpolation exponents for `Hdot^1` are `(2/3,1/3)`
between `Hdot^(1/2)` and `Hdot^2`, and those for
`Hdot^(3/2)` are `(1/3,2/3)`. Therefore the **complete**
stretching source, without omitting any triad, obeys

\[
 \boxed{|M(t)|
 =|\langle-\Delta u,B(u,u)\rangle|
 \le C_2\|u(t)\|_{\dot H^{1/2}}V(t).}       \tag{2}
\]

This is an absolute-value estimate, so the equal-radius and
signed triad cancellations of NS-5/11 can only improve it
if an additional valid argument exploits them.

## 2. Propagation of the small critical norm

Pair the unforced Leray equation with `Lambda u`. Because
`Lambda u` is divergence free,

\[
 \tfrac12\partial_t\|u\|_{\dot H^{1/2}}^2
 +\nu\|u\|_{\dot H^{3/2}}^2
 =-\langle\Lambda u,(u\cdot\nabla)u\rangle.
                                                        \tag{3}
\]

Mean-zero Sobolev embedding on the unit three-torus yields
`||u||_3<=C||u||_{Hdot^(1/2)}` and
`||Lambda u||_3+||grad u||_3<=C||u||_{Hdot^(3/2)}`.
Holder with three `L³` factors therefore proves

\[
 \boxed{|\langle\Lambda u,(u\cdot\nabla)u\rangle|
 \le C_1\|u\|_{\dot H^{1/2}}
          \|u\|_{\dot H^{3/2}}^2.}              \tag{4}
\]

Let `C=max(C_1,C_2)` and assume

\[
 \boxed{\|u_0\|_{\dot H^{1/2}}\le\nu/(2C).} \tag{5}
\]

By continuity and (3)–(4), the critical norm is nonincreasing
on the smooth existence interval and
`(nu/2)*integral||u||_{Hdot^(3/2)}²` is bounded by its
initial critical energy. Inserting the same bootstrap bound
into the exact enstrophy equation and (2) gives

\[
 \boxed{\tfrac12\partial_t\|\omega\|_2^2
       +\tfrac\nu2\|\nabla\omega\|_2^2\le0.} \tag{6}
\]

Thus the `H¹` norm remains bounded at every finite time;
standard smooth local continuation gives a global smooth
solution for this small-data class. The mean-zero assumption
can be reached for a nonzero constant mean by an admitted
Galilean shift; it is stated here to keep homogeneous norms
and the torus inequalities unambiguous.

## 3. Why this is a calibration, not the missing proof

NS-10's fixed-energy concentrated family has
`||u_0^(ell)||_{Hdot^(1/2)} ~ ell^(1/2)`, so it lies outside
(5) for large `ell`; NS-9's frequency-covering family also
has a growing critical norm. The new estimate does not remove
the all-data gate. It identifies the precise **known** way
the full source can be absorbed when its critical-scale carrier
is small. An advance beyond this dock must establish a new
signed cancellation or control of the evolving critical profile
for data that need not satisfy (5), while surviving NS-7–10.

For prior context on the established small-`Hdot^(1/2)` regime,
see [Chemin, Gallagher and Paicu, *Global regularity for solutions
of the three dimensional Navier–Stokes equation with almost two
dimensional initial data*](https://arxiv.org/abs/1909.09125),
which explicitly contrasts small critical data with a larger
structured class. The proof above is included so the exact
periodic source and assumptions can be audited directly.

| Claim | Status |
| --- | --- |
| Full-source inequalities (2), (4) | Standard Sobolev estimates, written here |
| Global smoothness under (5) | Classical small-data result, derived here |
| Universal all-data continuation or blowup | Not established |
