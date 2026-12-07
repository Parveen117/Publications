# QG-H46 — Shape-stress fluctuations survive scalar counterterms

8 December 2026. H45's unshifted finite-link Yang–Mills vacuum exerts a selected restoring shape response, while a shape-dependent scalar subtraction can change that mean force. The nontrivial **vacuum stress fluctuation**, its spectral relaxation and the vacuum quantum metric do not change under such scalar counterterms. H46 gives exact fixed-volume sum rules, evaluates their leading SU(2) coefficients, and proves that isotropic energy/first-derivative calibration alone cannot select the sign of a physical shape force. This identifies a counterterm-robust bridge from matter response to H40's geometry entanglement, without claiming a derived gravitational stress tensor.

## 1. H46-T1: spectral shape-stress sum rules

On H38's original finite SU(2) link Hilbert space take its analytic diagonal shape path \(A_t=A_{C_t}\), simple positive normalized matter ground \(h_t\), energy \(E_t\), \(K_t=A_t-E_t\ge0\), and \(Q_t=I-|h_t\rangle\langle h_t|\). At a fixed shape \(t\), define the gauge-invariant quadratic-form derivative \(S_t=\partial_t A_t\), its centered vacuum vector \(v_t=Q_tS_th_t\), and

\[
 V_t=\|v_t\|^2,
 \qquad \chi_t=2\langle v_t,K_t^{-1,\perp}v_t\rangle,
 \qquad g_t=\langle v_t,K_t^{-2,\perp}v_t\rangle.
                                                        \tag{H46.1}
\]

The fixed finite-graph elliptic ground is smooth enough that these vectors and inverse-gap expressions are well defined. \(V_t\) is the variance of the unbounded stress form on that ground, defined through its finite vector norm. The Hellmann–Feynman and differentiated ground equations give

\[
 E_t'=\langle h_t,S_th_t\rangle,\quad
 \dot h_t=-K_t^{-1,\perp}v_t
 \text{ in the real positive gauge},\quad
 \|\dot h_t\|^2=g_t,
 \quad E_t''=\langle h_t,A_t''h_t\rangle-\chi_t.
                                                        \tag{H46.2}
\]

Let \(\mu_t\) be the positive spectral measure of \(K_t|_{Q_t\mathcal K}\) in \(v_t\). With a fixed-volume fiber gap \(\delta_t>0\), these quantities obey the exact moment representation and inequalities

\[
 V_t=\int_{\delta_t}^\infty d\mu_t(\lambda),\qquad
 \frac{\chi_t}{2}=\int_{\delta_t}^\infty\lambda^{-1}d\mu_t,
 \qquad g_t=\int_{\delta_t}^\infty\lambda^{-2}d\mu_t,
                                                        \tag{H46.3}
\]

\[
 0\le\chi_t\le\frac{2V_t}{\delta_t},\qquad
 0\le g_t\le\frac{V_t}{\delta_t^2},\qquad
 \boxed{\chi_t^2\le4V_tg_t.}                          \tag{H46.4}
\]

The last inequality is Cauchy–Schwarz for the spectral measure and becomes an equality for a single excitation energy. These are response identities in H38's selected matter family, not a new universal positivity theorem.

## 2. H46-T2: leading SU(2) coefficients at isotropic shape

At \(t=0\) H38-T4 gives \(v_0=3\theta D_Y+O_L(\theta^2)\), where the centered orientation-difference plaquette mode satisfies \(L_ED_Y=8D_Y\) and \(\|D_Y\|^2=L^3/8\). For the ordered limit \(\theta\downarrow0\) at fixed \(L\), the spectral measure concentrates at free electric energy eight to leading order. Therefore

\[
 \boxed{V_0=\frac{9\theta^2L^3}{8}+O_L(\theta^3),\quad
 \chi_0=\frac{9\theta^2L^3}{32}+O_L(\theta^3),\quad
 g_0=\frac{9\theta^2L^3}{512}+O_L(\theta^3).}
                                                        \tag{H46.5}
\]

In particular \(\chi_0/(2V_0)\to1/8\) and \(g_0/V_0\to1/64\), while \(\chi_0^2/(4V_0g_0)\to1\). The last \(g_0\) is precisely H40's vacuum-bundle quantum metric coefficient; H38's two-label geometry ground entropy probes a resolvent-shifted version \(\|(K_0+2\Omega)^{-1}v_0\|^2\). These are fixed-volume, small-coupling responses, not volume-uniform results at fixed \(\theta\).

## 3. H46-T3: scalar-counterterm invariance and mean-force no-go

For any smooth real bounded shape function \(w(t)\) on the interval, replace the unshifted matter family by \(A_t^w=A_t+w(t)I\). This does not change \(h_t\), \(Q_t\), the fiber gaps or \(K_t=A_t-E_t\), since \(E_t^w=E_t+w(t)\). Its stress changes by \(S_t^w=S_t+w'(t)I\), but \(Q_tS_t^wh_t=v_t\). Thus **\(V_t,\chi_t,g_t\), H40–H44's fiber-normalized model and its entanglement results are exactly unchanged**, whereas

\[
 (E_t^w)'=E_t'+w'(t),\qquad
 (E_t^w)''=E_t''+w''(t).
                                                        \tag{H46.6}
\]

The unshifted *joint* H45 dynamics does change because \(w(t)\) is a geometry potential. To exhibit the ambiguity even after calibrating the isotropic energy and symmetric first derivative, take H45's leading \(v(t)=3L^3(e^{2t}+e^{-2t}+1)/4\) and

\[
 w_c(t,\theta)=-c\theta\,[v(t)-v(0)],
 \qquad w_c(0,\theta)=\partial_tw_c(0,\theta)=0.
                                                        \tag{H46.7}
\]

For fixed \(L,T\), this bounded smooth scalar preserves the entire normalized SU(2) family and the two isotropic calibration values, but

\[
 (E^{w_c})''(0,\theta)
 =6(1-c)\theta L^3+O_L(\theta^2),\qquad
 \left.\frac d{d\theta}\langle t\rangle_{{\rm raw}+w_c}
 \right|_{\theta=0}
 =(1-c)\left.\frac d{d\theta}\langle t\rangle_{\rm raw}
 \right|_{\theta=0}.
                                                        \tag{H46.8}
\]

The H45 derivative on the right is strictly negative. Taking \(c=0\) gives its restoring bias, \(c=1\) removes the first-order bias, and \(c>1\) reverses it. A bounded scalar preserves self-adjointness and a lower-bounded finite-volume spectrum; an overall constant can reset the absolute energy origin without affecting shape response. Hence the normalized YM family, isotropic value and symmetry-enforced first derivative do **not** identify a unique physical shape force. The missing datum is a counterterm/renormalization condition at least at the shape-curvature level, or an independently calibrated shape-energy difference. A finite number of such calibrations does not determine an unrestricted whole function \(w(t)\).

## 4. Scope and sources

The counterterm-invariant stress fluctuation and vacuum metric are useful conditional matter responses in the fixed-link/H44 transport class. They do not by themselves give an Einstein stress tensor or a universal restoring force. To turn the mean force into a physical prediction requires a specified bare action and a renormalization/measurement prescription that controls shape-dependent scalar terms. The extensive \(L^3\) leading coefficients cannot be promoted to continuum quantities without scaling analysis.

- [H45](../native-ym-vacuum-shape-force/THEOREM.md): unshifted shape surface and joint distribution bias.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): centered plaquette mode, free energy eight, norm and finite fiber gap.
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md) / [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): vacuum-bundle metric and normalized joint energy.
- [H42](../native-covariant-shape-transport/THEOREM.md) / [H44](../native-physical-algebra-transport-rigidity/THEOREM.md): connection choice and conditional invariant-algebra transport.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): original finite-link Casimir and plaquette norms.

Review domain of the shape derivative on the elliptic ground, spectral inverse powers, factor two in \(\chi\), ordered coefficients 9/8, 9/32 and 9/512, and exact scalar-counterterm invariance. The finite surrogate checks these identities and the force reversal but does not prove the untruncated SU(2) expansion.
