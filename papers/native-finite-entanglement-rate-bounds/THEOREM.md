# QG-H48 — Finite-rate certificates from geometry entanglement

8 December 2026. H47's full ideal transition-rate curve determines the finite SU(2) shape-stress spectral measure, but a real analysis would use finitely many positive rates. H48 derives exact **interval bounds** for the matter-vacuum quantum metric from one rate and for the stress relaxation from a finite rate window. H38/YM82's isotropic fixed-spacing gap makes the metric interval's multiplicative factor independent of lattice volume. The geometry-qubit ground gap closes as the rate approaches zero, making the model's precision/gap tradeoff explicit. These are mathematical certificates for selected ground-entanglement curvatures, not a device or statistical error model.

## 1. H48-T1: one-rate vacuum-metric interval

Fix H47's finite positive spectral measure \(\mu\), fiber gap \(\delta>0\), scan \(R(\Omega)=\int(\lambda+2\Omega)^{-2}d\mu\), and vacuum metric \(g=\int\lambda^{-2}d\mu\). For any single \(\Omega>0\) and every \(\lambda\ge\delta\),

\[
 \frac1{(\lambda+2\Omega)^2}
 \le\frac1{\lambda^2}
 \le\left(1+\frac{2\Omega}{\delta}\right)^2
       \frac1{(\lambda+2\Omega)^2}.
\]

Integrating yields the **sharp given only a gap and one rate** interval

\[
 \boxed{R(\Omega)\le g\le
   \left(1+\frac{2\Omega}{\delta}\right)^2R(\Omega).}
                                                        \tag{H48.1}
\]

The upper factor is attained by a measure concentrated at \(\lambda=\delta\); the lower factor is approached by measures at arbitrarily high energy. For H38's isotropic pure-quadratic SU(2) family with \(0<\theta<1/4000\), one may use the explicit YM82/H38 gap lower bound \(\delta=\gamma(\theta)>0\), **uniform in finite lattice volume at fixed spacing**. The interval is relative to the measured/calculated \(R\); it does not bound the extensive value of \(g\) uniformly in volume.

For a desired upper multiplicative factor \(1+\varepsilon\), choose

\[
 \Omega\le\frac{\delta}{2}(\sqrt{1+\varepsilon}-1).
                                                        \tag{H48.2}
\]

At zero shape separation H38's selected two-label Hamiltonian has exact gap \(\min(\operatorname{gap}K,2\Omega)\). For \(0<\varepsilon\le3\), (H48.2) places \(\Omega\le\delta/2\), so this gap is \(2\Omega\), tending to zero with the requested interval width. This is a **spectral preparation tradeoff within the chosen model**, not a proven experimental runtime law.

The later [H49 weighted-link theorem](../native-diagonal-anisotropic-ym-uniform-gap/THEOREM.md) gives a uniform fiber-gap input \(\delta_T\) also along a constant diagonal anisotropic shape interval, within its stated small-coupling window. A rate scan around a non-isotropic reference still requires its own two-label perturbation calculation.

## 2. H48-T2: finite-window stress-relaxation interval

Let \(0<\Omega_0<\cdots<\Omega_N\) be exact positive scan rates, \(R_i=R(\Omega_i)\), \(\Delta_i=\Omega_{i+1}-\Omega_i\), and let \(\overline V\ge V=\int d\mu\) be an independently certified variance upper bound. Put \(c_0=(1+2\Omega_0/\delta)^2\). H47's \(\chi=4\int_0^\infty R(\Omega)d\Omega\), monotonicity of \(R\), H48.1, and the exact high-rate tail identity give

\[
 \boxed{
 4\left[\Omega_0R_0+
      \sum_{i=0}^{N-1}\Delta_iR_{i+1}\right]
 +2(\delta+2\Omega_N)R_N
 \le\chi}
                                                        \tag{H48.3}
\]

and

\[
 \boxed{\chi\le
 4\left[\Omega_0c_0R_0+
      \sum_{i=0}^{N-1}\Delta_iR_i\right]
 +\frac{2\overline V}{\delta+2\Omega_N}.}
                                                        \tag{H48.4}
\]

Indeed, the first unmeasured interval obeys \(\Omega_0R_0\le\int_0^{\Omega_0}R\le\Omega_0c_0R_0\); each middle interval is bracketed by its endpoint rectangles. The exact remaining tail is

\[
 4\int_{\Omega_N}^\infty R(\Omega)d\Omega
 =2\int_\delta^\infty\frac{d\mu(\lambda)}{\lambda+2\Omega_N}.
                                                        \tag{H48.5}
\]

Since \(\lambda+2\Omega_N\ge\delta+2\Omega_N\), it lies between \(2(\delta+2\Omega_N)R_N\) and \(2\overline V/(\delta+2\Omega_N)\). No fitted spectral density or finite-dimensional truncation is used. With interval-valued rate readings, replace each lower occurrence by a certified lower reading and upper occurrence by a certified upper reading; consistent monotonicity can tighten the result. Calibration/statistical error bounds themselves remain to be supplied.

## 3. H48-T3: why a variance input is needed

A single exact rate \(R(\Omega_*)=r>0\) and gap bound alone cannot upper-bound \(V\) or \(\chi\). For any \(\Lambda\ge\delta\), the positive one-point measure \(\mu_\Lambda=r(\Lambda+2\Omega_*)^2\delta_\Lambda\) has that same rate value, while \(V_\Lambda=r(\Lambda+2\Omega_*)^2\to\infty\) and \(\chi_\Lambda=2V_\Lambda/\Lambda\to\infty\). It still obeys the one-rate metric interval. Thus the independent \(\overline V\) in (H48.4), or another high-energy tail contract, is a real input rather than an artifact of the proof.

For the selected SU(2) family, H46 defines \(V=\|Q A'_0h\|^2\) directly and gives its fixed-volume small-coupling coefficient; proving a useful **uniform** variance bound is a separate gate. H48 does not infer a finite-cost entropy experiment from the algebraic intervals.

## 4. Boundary and sources

The volume-uniform quantity here is only the relative **factor** based on the isotropic YM82 gap at fixed spacing. The actual scan requires a tunable two-label geometry transition, ground-state preparation and linear-entropy curvature measurements as shape separation tends to zero. H48 supplies no device error budget, continuum Yang–Mills mass gap, physical gravitational constraint or renormalized stress source.

- [H47](../native-ym-geometry-entanglement-spectroscopy/THEOREM.md): exact resolvent scan and ideal moment sum rules.
- [H46](../native-ym-shape-stress-sum-rules/THEOREM.md): stress variance, relaxation, vacuum metric and scalar-counterterm invariance.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md) / [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): isotropic finite-spacing volume-uniform gap \(\gamma(\theta)\).

Review the sharp one-rate factors, rectangle orientation for decreasing \(R\), factor two in the tail, independent variance bound, and the distinction between a uniform relative certificate and a uniform value. The finite spectral tests cover these inequalities, not a physical readout.
