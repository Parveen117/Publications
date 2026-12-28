# NS-37 — Equal-energy, zero-visible-cut endpoint pair

9 December 2026. The nonlinear NS-35 endpoint family can be
hidden behind **any one prescribed finite initial Fourier
observer**. For each family length there are two globally
smooth unforced three-component Navier–Stokes flows with the
same exact initial energy and zero retained velocity at that
cut. One has identically zero positive middle strain; the
other has an endpoint time integral at least of logarithmic
order. This is a finite-initial-readout distinction, not
equality of the complete time history or a blowup example.

## 1. Remove every observed packet coefficient

On the unit three-torus let `P_N` retain Fourier modes
`|k|<=N`, with one arbitrarily fixed finite `N>=1`, and
write `Q_N=I-P_N`. Apply it to the NS-32 planar packet:

\[
 F_s^N=Q_N F_s,\qquad F_s=s(v_s,\theta_s),
 \qquad s>0.                                      \tag{1}
\]

It remains smooth, divergence free, mean zero and independent
of `x_3`. The removed set of modes is finite. NS-32's
Gaussian annulus and Parseval arguments, with the sums
restricted to `|k|>N`, give for small `s`

\[
 c_N\le\|F_s^N\|_2^2\le C_N,
 \quad
 \|\nabla^m F_s^N\|_\infty
 \le C_{N,m}s^{-(m+1)/2}\quad(0\le m\le3).
                                                        \tag{2}
\]

The Fourier cross pairings remain nonnegative and are at
most `C_N*sr/(s+r)^2`; restricting a positive sum can only
lower the NS-32 bound. At the origin, the Stokes strain of
`s*Q_N(v_r,theta_r)` still has the matrix pattern

\[
 \begin{pmatrix}
  sA_r^N&0&0\\0&-sA_r^N&sB_r^N\\0&sB_r^N&0
 \end{pmatrix},\quad
 A_r^N=(2\pi)^2\sum_{|k|>N}
      {k_1^2k_2^2\over|k|^2}e^{-4\pi^2r|k|^2}>0,
 \quad
 B_r^N=-(2\pi)^2\sum_{|k|>N}
      k_2^2e^{-4\pi^2r|k|^2}<0.               \tag{3}
\]

Term by term, `|B_r^N|>=A_r^N`. For fixed `N`, finite
mode removal leaves `A_r^N>=c_N*r^(-2)` when `r` is
sufficiently small. Thus the same-sign heat signal used
in NS-35 survives the observer projection.

## 2. Two exactly matched initial records

Choose an integer `M>N` and the two smooth high-frequency
vertical spectators

\[
 b_N=(0,0,\cos(2\pi Mx)\cos(2\pi My)),\qquad
 d_N=(0,0,\sin(2\pi Mx)\cos(2\pi My)).       \tag{4}
\]

Both spectators have `P_N=0`, are
orthogonal, and have squared `L^2` norm `1/4`.
The packet's vertical scalar is odd in `y`, including after
the symmetric Fourier projection `Q_N`, so it is orthogonal
to `b_N`.

With `s_j=4^(-j)`, `a_j=1/j`, and `j_0` chosen large
relative to the fixed `N`, put

\[
 H_n^N=\sum_{j=j_0}^{j_0+n-1}a_j F_{s_j}^N,
 \qquad
 0<c'_N\le\|H_n^N\|_2^2\le C'_N.              \tag{5}
\]

Fix `nu,T,E_0>0`. Choose a small fixed `rho>0` with
`rho^2*C'_N<E_0/2`, to be reduced further in Section 3.
Define

\[
 \beta_n=2\sqrt{E_0-\rho^2\|H_n^N\|_2^2},
 \quad \gamma_n=2\rho\|H_n^N\|_2,\quad
 f_n=\rho H_n^N+\beta_n b_N,\quad
 \bar f_n=\beta_n b_N+\gamma_n d_N.             \tag{6}
\]

Exact orthogonality and (4) give

\[
 \|f_n\|_2^2=\|\bar f_n\|_2^2=E_0,
 \qquad P_N f_n=P_N\bar f_n=0.                   \tag{7}
\]

Both data are mean-zero, periodic, smooth and divergence
free. Their actual unforced Navier–Stokes evolutions
`u_n` and `bar u_n` are globally smooth. In fact `bar f_n`
has only a vertical component independent of `x_3`, so
`bar u_n(t)=e^(nu*t*Delta)bar f_n` exactly: its advection
is zero. At every point and time its symmetric strain
has spectrum
`{-|grad_xy bar_theta_n|/2,0,|grad_xy bar_theta_n|/2}`.
Hence

\[
 \lambda_2^+(S(\bar u_n(t,x)))=0
 \quad\text{for all }x,t.                          \tag{8}
\]

## 3. NS37-T1 — the hidden member has logarithmic cost

The active member's reservoir `b_N` has zero Stokes strain
at the origin because its gradient vanishes there, and
heat preserves its single Fourier shell. NS-35's positive packet
argument, now using the restricted sums (3), gives on
`I_j=[s_j/2,s_j]` for any included sufficiently large `j`

\[
 \lambda_2(S(e^{\nu t\Delta}f_n,0))
 \ge c_{N,\nu}{\rho\over j s_j}.
                                                        \tag{9}
\]

Rescale the actual `u_n` at scale `ell_j=sqrt(s_j)` as in
NS-34/35. The microscopic low datum contains `beta_n*b_N`
and the `k<j` packets; the tail contains `k>=j`. Equations
(2), (5) and the period-invariant planar `L^2` norm give

\[
 \|g_{n,j}\|_{C^3}\le C_{N,E_0}
       (\sqrt{s_j}+\rho/j),\qquad
 \|h_{n,j}\|_2^2\le C_N\rho^2/j.              \tag{10}
\]

For every sufficiently large `j`, uniformly in `n`, the
NS-34 period-uniform microscopic perturbation lemma
therefore makes the actual-minus-heat strain at rescaled
times `1/2<=tau<=1` at most
`C_(N,nu,E_0)*rho^2/j`. Choose the fixed `rho` small
enough that this is less than half the rescaled signal
`c_(N,nu)*rho/j`. Weyl's inequality and rescaling give

\[
 \int_0^T\|\lambda_2^+(S(u_n(t)))\|_\infty dt
 \ge c_{N,E_0,\nu,T}\sum_{j=J}^{j_0+n-1}{1\over j}
 \ge c'_{N,E_0,\nu,T}\log n-O(1)
 \longrightarrow\infty.                            \tag{11}
\]

The choice of `J` may depend on `N,E_0,nu,T,rho`, but
not on `n`. The projected packet need not retain NS-32's
positive vorticity *everywhere* in the quadrant; (11)
uses the surviving **Fourier origin heat sign** and the
proved perturbation estimate, not a maximum-principle
claim after high-pass projection.

Equations (7)–(8) and (11) exhibit two equal-energy,
equal-initial-cut sequences with radically different
positive-middle-strain histories. A finite initial
readout cannot determine or uniformly bound that
endpoint cost from energy, viscosity and horizon alone.
The complete initial data differ, and the **future** low
readings are not asserted equal. This does not close
NS-26's full-datum compensated high-pass source gate or
establish any 3D Clay alternative.

| Claim | Status |
| --- | --- |
| High-pass packet sign and size (1)–(3) | Restricted positive Fourier sums |
| Exact matched energy and zero initial cut (4)–(7) | Orthogonal passive modes |
| Zero middle strain of the reference flow (8) | Exact vertical heat evolution |
| Logarithmic endpoint for the hidden flow (9)–(11) | NS-34 quadratic microscopic lemma |
| Equality of future low histories or all-data 3D proof | Not established |
