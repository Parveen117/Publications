# QG-H41 — A quantitative vacuum-overlap energy bound

8 December 2026. H40 proves that its selected continuous shape/SU(2) ground has positive energy relative to fiber-wise vacuum subtraction, but gives no number. The overlap of the matter vacua across the shape interval and the ordinary Neumann Poincaré constant give a computable positive lower bound at every fixed finite lattice. This is an estimate for the selected H40 Hamiltonian, not a physical cosmological energy or a continuum gap theorem.

## 1. H41-T1: an abstract projection bound

Let \(\mathcal K\) be a separable Hilbert space and \(K_t\geq0\), \(0\leq t\leq T\), have normalized continuous rank-one vacua \(h_t\), projection \(P_t=|h_t\rangle\langle h_t|\), and a common lower gap \(K_t\succeq\delta(I-P_t)\), \(\delta>0\). Use the Neumann form

\[
 \mathfrak h[\Psi]=\alpha\int_0^T\|\Psi'_t\|^2dt
       +\int_0^T\langle\Psi_t,K_t\Psi_t\rangle dt,
 \qquad \alpha>0.                                      \tag{H41.1}
\]

Set

\[
 \overline P_T=\frac1T\int_0^TP_tdt,\qquad
 \lambda_T=1-\|\overline P_T\|,\qquad
 A_T=\frac{\alpha\pi^2}{T^2}.                          \tag{H41.2}
\]

The integral is a positive trace-class operator with trace one. If \(h_t\) is not a common ray almost everywhere, its largest eigenvalue is strictly below one and \(\lambda_T>0\). Then

\[
 \boxed{\inf\sigma(\mathsf H)\geq
 \frac{\lambda_T}{2/\delta+(2+\lambda_T)/A_T}>0.}
                                                        \tag{H41.3}
\]

*Proof.* For any normalized form-domain \(\Psi\), let \(c=T^{-1}\int_0^T\Psi_tdt\), \(x^2=\int_0^T\|\Psi_t-c\|^2dt=1-T\|c\|^2\), and \(B=\int_0^T\|(I-P_t)\Psi_t\|^2dt\). The vector-valued Neumann Poincaré inequality and the fiber gap yield \(\mathfrak h[\Psi]\geq A_Tx^2+\delta B\). Applying \(I-P_t\) to \(c=\Psi_t+(c-\Psi_t)\), then \((a+b)^2\leq2a^2+2b^2\), gives

\[
 \lambda_T(1-x^2)
 \leq\int_0^T\|(I-P_t)c\|^2dt
 \leq2B+2x^2,
 \quad\lambda_T\leq2B+(2+\lambda_T)x^2.           \tag{H41.4}
\]

Using \(B\leq\mathfrak h[\Psi]/\delta\) and \(x^2\leq\mathfrak h[\Psi]/A_T\) proves (H41.3) by taking an infimum. For positivity of \(\lambda_T\), equality \(\|\overline P_T\|=1\) would give a unit eigenvector in the range of \(P_t\) for almost every \(t\), making all vacuum rays common. QED.

The vacuum overlap itself can be estimated without choosing a phase for \(h_t\):

\[
 \lambda_T\geq\frac{1-\operatorname{tr}\overline P_T^2}{2}
 =\frac1{2T^2}\int_0^T\!\int_0^T
 \bigl(1-|\langle h_s,h_t\rangle|^2\bigr)\,ds\,dt.
                                                               \tag{H41.5}
\]

Indeed \(\operatorname{tr}\overline P_T^2\geq\|\overline P_T\|^2\), and \(1-\|\overline P_T\|\geq(1-\|\overline P_T\|^2)/2\). The right side is an operationally meaningful *ideal overlap input*; H41 does not supply a finite-cost preparation/readout of these vacua.

## 2. H41-T2: application to the H40 SU(2) shape path

Take H40's \(K_t=K_{C_t}\) on the original untruncated finite-link Hilbert space with \(C_t=\operatorname{diag}(e^{2t},e^{-2t},1)\). At fixed finite \(\Lambda\), H38's compact resolvent, simple positive vacuum and analytic common-form path imply a continuous first fiber gap. Compactness of \([0,T]\) supplies \(\delta_{\Lambda,T,\theta}=\min_{t\in[0,T]}\operatorname{gap}K_{C_t}>0\). For sufficiently small nonzero \(\theta\) in H40's response window, \(\dot h_0\neq0\), so \(\lambda_T>0\) for every \(T>0\). Equation (H41.3) therefore turns H40's strict-energy argument into a **quantitative fixed-volume lower bound**.

For an explicit gap input, put \(\epsilon_T=e^{2T}-1<1\). H38's finite-volume comparison gives

\[
 \delta_{\rm cert}=(1-\epsilon_T)\gamma(\theta)
             -\frac32\epsilon_T\theta|\mathcal P|>0
 \quad\text{if}\quad
 \epsilon_T<\frac{\gamma(\theta)}
                      {\gamma(\theta)+3\theta|\mathcal P|/2}.
                                                               \tag{H41.6}
\]

Here \(\gamma(\theta)\) is H38/YM82's pure-quadratic isotropic gap at fixed spacing. In that explicit small-\(T\) window substitute \(\delta_{\rm cert}\) for \(\delta\) in (H41.3), and use H40's \(\alpha=5/(16\pi M)\) to obtain a bound from a specified inertia, interval, lattice and vacuum-overlap record. It still depends on \(|\mathcal P|\) and does not remain positive uniformly under lattice growth at fixed \(T,\theta\) by this argument.

For a smooth normalized positive vacuum path and fixed \(\theta\), elementary rank-one perturbation of \(\overline P_T\) near \(T=0\) gives

\[
 \lambda_T=\frac{T^2}{12}\|\dot h_0\|^2
                +O_{\Lambda,\theta}(T^3),\qquad
 \lim_{\theta\downarrow0}\lim_{T\downarrow0}
 \frac{\lambda_T}{T^2\theta^2}=\frac{3L^3}{2048}.
                                                               \tag{H41.7}
\]

To see the coefficient, expand \(h_t=h_0+t\dot h_0+O(T^2)\) in the positive normalized gauge, so \(\langle h_0,\dot h_0\rangle=0\). The centered vacuum fluctuations have second moment \(\operatorname{Var}_{[0,T]}(t)\|\dot h_0\|^2=T^2\|\dot h_0\|^2/12\). The top eigenvalue of the rank-one mean projection loses precisely that amount through second order; its isolated eigenvalue at \(T=0\) controls the remainder.

The last coefficient uses H40's ordered \(\|\dot h_0\|^2=9\theta^2L^3/512+O_\Lambda(\theta^3)\). The order of limits and fixed-volume condition are essential. A small-\(T\) vacuum-overlap rate is distinct from the full coupled ground energy, whose upper variational estimate remains H40's Born–Huang restriction.

At \(\theta=0\), every matter vacuum is Haar constant, \(\overline P_T\) is rank one, \(\lambda_T=0\), and the H40 joint energy is exactly zero. The bound respects this control. A nonzero overlap defect does not by itself determine a physical metric inertia, Hamiltonian constraint, 3+1 spacetime or continuum Yang–Mills behavior.

**Later stronger fiber-gap input.** [H49](../native-diagonal-anisotropic-ym-uniform-gap/THEOREM.md) gives an L-independent lower bound \(\delta_T\) for this entire diagonal shape interval when \(\theta(e^{4T}+e^{2T})<1/2000\). Substituting \(\delta_T\) in (H41.3) improves the gap input but does not make the overlap defect, joint energy or joint gap uniform in L.

## 3. Review obligations and sources

- [H40](../native-continuous-shape-ym-coupling/THEOREM.md) defines the selected shape kinetic and matter vacuum family.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md) supplies finite-link positivity, analytic form variation, and the volume-dependent off-isotropic gap window.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md) supplies the isotropic finite-spacing gap input.
- [Born–Huang quantum-metric context](https://arxiv.org/abs/2608.08668) credits the familiar diagonal geometric term; H41's Poincaré/projection inequality is proved above.

Check the trace-one projection average, vector-valued Poincaré constant, factor two in (H41.4), uniform fiber gap on the compact shape interval, and ordered coefficient \(3L^3/2048\). The lower bound is for energy under the **chosen fiber-wise subtraction**, not a prediction of absolute vacuum energy. The finite toy regression checks the inequality, not the infinite-dimensional SU(2) theorem.
