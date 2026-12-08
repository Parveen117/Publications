# Source and verification map — QG-H96

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H87-T4](../native-maxwell-thermo-balance/THEOREM.md) | \(h_g=-u_0^2/e^2\), \(h_m=+u_0^2/e^2\), compact source and positive \(P_0\) | Classical noncompact gravity, no periodization |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Exact local classical development from the same datum | H96 uses its initial slice and common short-time end patch |
| [H94](../native-balanced-seed-end-response/THEOREM.md) | Exact two-end thermo histories fixed by \(P_0,\mathcal I\) | Selected clock and coordinate response |
| [H95](../native-coherent-minimum-balance/THEOREM.md) | Coherent wave with \(\sum E_n=\mathcal I\) and minimum off-balance cost | Matter test-field regulator with classical metric |
| [H84](../native-formal-weyl-contact-cancellation/THEOREM.md) | Quantum gravitational covariance obstruction | Remains unaddressed by a one-smear variance test |

**Independent algebra checks.** Two independent coherent harmonic
oscillators of frequency \(k\) have total occupation mean
\(E_n/(\hbar_*k)\) and variance equal to that mean. Multiplication
by \((\hbar_*k)^2\) gives
\(\operatorname{Var}H_n=\hbar_*kE_n\).
Parseval on the regulator cell gives \(\sum E_n=\mathcal I\).
The nonzero compact seed makes the lower bound strict. The
unitary Fourier scaling
\(\widehat\alpha_\lambda=\lambda^{-3/2}
\widehat\alpha_0(k/\lambda)\) preserves the \(k^2\) integral
and multiplies the \(|k|^3\) integral by \(\lambda\).
For a genuine zero-eigenvalue joint constraint, subtraction
of expectations gives \(\Delta G|\Psi\rangle
=-\Delta M|\Psi\rangle\), proving (H96.6) without assuming
the two parts commute.

**Gate.** The periodic box regulates Maxwell, not H87's
nonperiodic gravity. The chosen vacuum subtraction aligns the
classical mean; it does not produce a covariant renormalized
stress tensor. The one unit-lapse smear is necessary, not
sufficient, for a local quantum Dirac state. Operator-valued
coframe/lapse, Gauss compatibility, all ADM commutators,
common domains, boundary selection and native-to-Maxwell
identification remain open.
