# QG-H45 — A selected Yang–Mills vacuum shape response

8 December 2026. H40–H44 work with H38's fiber-wise vacuum-normalized \(K_{C_t}=A_{C_t}-E_{\rm fib}(t)I\). That subtraction removes a shape-dependent scalar from the joint geometry equation. H45 retains H38's **unshifted positive** finite-link operator \(A_{C_t}\), computes the small-coupling vacuum energy surface, and derives the first-order shift of the selected continuous-shape ground distribution. In this explicit model the matter term favors the isotropic end of a non-isometric flat-torus shape interval. The force depends on H38's bare potential normalization and H40's selected kinetic term; it is not an Einstein equation or a physical cosmological constant.

## 1. H45-T1: finite-link vacuum energy surface

Fix H38's periodic SU(2) graph of side \(L\ge4\), with \(L^3\) vertices and three plaquettes per vertex. Let \(q_t=C_t=\operatorname{diag}(e^{2t},e^{-2t},1)\) for \(0\le t\le T<\infty\), and write \(A_{C_t}(\theta)=\mathfrak e_{C_t}+\theta V_{C_t}^{(1)}\) for H38.1–H38.3. At \(\theta=0\), the unique normalized vacuum is the Haar constant \(1\), with energy zero and a positive finite-link gap uniformly for \(t\) in this compact interval. Since each normalized plaquette trace has Haar mean \(\langle W_p^2\rangle=1/4\), analytic perturbation at every fixed \(L,T\) gives

\[
 E_{\rm fib}(t,\theta)
 =\frac{3\theta L^3}{4}
   \bigl(e^{2t}+e^{-2t}+1\bigr)
   +O_{L,T}(\theta^2)\quad\text{in }C^2([0,T]).
                                                        \tag{H45.1}
\]

The analytic remainder is uniform with two shape derivatives on each fixed finite interval and lattice; no volume-uniform small-\(\theta\) radius is asserted. The periodic graph's exchange of axes 1 and 2 maps \(t\) to \(-t\), so \(E_{\rm fib}(t,\theta)\) is even under its analytic extension through zero. Consequently

\[
 E'_{\rm fib}(0,\theta)=0,\qquad
 E''_{\rm fib}(0,\theta)=6\theta L^3+O_L(\theta^2)>0
                                                        \tag{H45.2}
\]

for sufficiently small \(\theta>0\) at fixed \(L\). In fact the leading \(C^2\) term is strictly convex throughout \([0,T]\); shrinking the fixed-volume \(\theta\) window if necessary makes \(E_{\rm fib}(t,\theta)>E_{\rm fib}(0,\theta)\) for every \(t>0\) in that interval. In H38's ground-state perturbation notation, the standard Feynman–Hellmann curvature identity separates direct metric dependence from vacuum relaxation:

\[
 E''_{\rm fib}(0)=
 \langle h_0,A''_0h_0\rangle
 -2\langle Q_0A'_0h_0,
 (A_0-E_{\rm fib}(0))^{-1}_{Q_0}Q_0A'_0h_0\rangle.
                                                        \tag{H45.3}
\]

Here \(Q_0=I-|h_0\rangle\langle h_0|\), \(A'_0h_0\) is interpreted on the smooth ground-state domain, and H38's response makes the relaxation term \(O_L(\theta^2)\). Thus the positive \(6\theta L^3\) leading curvature is the explicit **bare-H38 normalization** effect. A different shape-dependent counterterm could change it.

## 2. H45-T2: joint geometry response before fiber subtraction

Keep H40's chosen information-metric kinetic coefficient \(\alpha=5/(16\pi M)\), its ordinary fixed-link derivative and Neumann interval. Compare

\[
 \mathsf H_{\rm raw}(\theta)=-\alpha\partial_t^2+A_{C_t}(\theta),
 \qquad
 \mathsf H_{\rm sub}(\theta)
 =\mathsf H_{\rm raw}(\theta)-E_{\rm fib}(t,\theta)I.
                                                        \tag{H45.4}
\]

The second is exactly H40's fiber-normalized model; the first retains the shape potential in (H45.1). At \(\theta=0\), both have the simple product ground \(\Psi_0(t,U)=T^{-1/2}\cdot1\), and a positive joint gap at each fixed \(L,T,M\). The free electric form bounds the orthogonal matter sector below by \(3e^{-2T}/4\), while the constant-Haar shape sector has Neumann gap \(\alpha\pi^2/T^2\). Hence the joint gap is at least their minimum at \(\theta=0\), allowing ordinary fixed-volume perturbation in \(\theta\).

Put \(v(t)=\frac{3L^3}{4}(e^{2t}+e^{-2t}+1)\) and \(\overline v=T^{-1}\int_0^Tv(t)dt\). The first-order joint ground energy is

\[
 E_{\rm raw}(\theta)
 =\theta\overline v+O_{L,T,M}(\theta^2)
 =\frac{3\theta L^3}{4}
 \left(1+\frac{\sinh(2T)}T\right)+O(\theta^2).
                                                        \tag{H45.5}
\]

Let \(\rho_\theta(t)=\|\Psi_\theta(t,\cdot)\|_{\mathcal K}^2\) be the exact normalized ground shape density of \(\mathsf H_{\rm raw}\). Its first-order Haar component has the form \(T^{-1/2}+\theta f_1(t)\), with zero-mean \(f_1\) and

\[
 \alpha f_1''(t)=T^{-1/2}(v(t)-\overline v),\quad
 f_1'(0)=f_1'(T)=0,\quad
 f_1'(t)=\frac1{\alpha\sqrt T}
             \int_0^t(v(s)-\overline v)ds<0
 \quad(0<t<T).                                         \tag{H45.6}
\]

The last strict sign follows because \(v\) is strictly increasing for \(t>0\). Excited matter components of the first-order joint vector are orthogonal to Haar, so they do not alter the shape density at first order. In particular

\[
 \boxed{\left.\frac d{d\theta}\langle t\rangle_{\rm raw}
     \right|_{\theta=0}
 =\frac1{\alpha T}\int_0^T t(T-t)
       \left[\int_0^t(v(s)-\overline v)ds\right]dt<0.}
                                                        \tag{H45.7}
\]

Thus the selected unshifted matter coupling moves the joint shape probability **toward smaller anisotropy** already at first order. In \(\mathsf H_{\rm sub}\), the entire first-order Haar diagonal \(v(t)\) is subtracted, so its shape marginal has **zero** first derivative at \(\theta=0\); vacuum variation and H40's positive frustration energy enter at higher order. The two Hamiltonians differ by a shape-dependent potential, not by one harmless common energy zero.

## 3. Boundary and next gate

H45 provides a concrete conditional matter-to-shape response on an untruncated finite SU(2) link Hilbert space. The bare potential \(\theta(1-W_p^2)\), fixed graph/spacing, chosen inertia, fixed-link connection, reflecting interval and no independent gravity potential all matter to the sign. Any admissible shape-dependent renormalization of \(E_{\rm fib}\) changes the response. The extensive coefficient \(L^3\) is not a finite continuum stress tensor or a cosmological constant. A physical backreaction law would need a counterterm/renormalization contract, gravity constraints and an observable calibration.

- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): unshifted positive SU(2) electric/magnetic form, vacuum tangent and shifted \(K_C\).
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md): selected shape kinetic and fiber-normalized joint form.
- [H42](../native-covariant-shape-transport/THEOREM.md) / [H44](../native-physical-algebra-transport-rigidity/THEOREM.md): kinetic transport choice and conditional invariant-algebra rigidity.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): \(\langle W_p^2\rangle=1/4\), Casimir and finite-link normalizations.
- [Born–Huang comparison](https://arxiv.org/abs/2608.08668): vacuum energy surface versus diagonal geometric correction are distinct standard notions; H45 uses a direct perturbation calculation.

Review the three orientation weights, Haar trace-square mean, evenness under axis exchange, \(6\theta L^3\) curvature, free joint gap, average \(1+\sinh(2T)/T\), Neumann sign and negative expectation derivative. Finite-grid regressions check the perturbative structure; the theorem is for the selected original finite-link Hilbert space.
