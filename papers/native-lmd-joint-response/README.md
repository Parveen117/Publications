# QG-H2 — Joint source-pulse response from one LMD detector

7 December 2026. Written continuation of the [QG-H1 bounded harmonic](../native-lmd-harmonic-readout/THEOREM.md).

The selected detector keeps both a noisy configuration label \(u\) and a
conjugate label \(v_0\). QG-H2 proves a bounded, full-\(k\) joint
characteristic for a function of \(u\) and \(e^{ikv_0}\) after the
*actual* nonuniform physical source pulse. The formula reduces to the
existing uniform detector marginal when the shape function is one.

Two directions of Gaussian conditioning must be kept separate.
The physical source given a noisy configuration outcome has a positive
posterior Wick measure. Physical source, posterior estimate and raw
detector have three different exact harmonic laws. A bounded harmonic
of the posterior produces a nonzero **same-outcome** covariance with
the conjugate label:

\[
 \operatorname{Cov}(g_\beta(u),v_0)=t e h/8
 \qquad (0<h<1/2,\ |e|<1)
\]

for the specified vacuum preparation and source pulse. A separate
bound controls removal of the Fourier cutoff without rejecting
low-mass detector outcomes. The raw QG-H1 harmonic has an exact
joint expression but its mixed-exponent coefficient is still open.

- [Theorems, derivations, negative controls and error contract](THEOREM.md)
- [Exact source revisions and primary context](SOURCE_MAP.md)
- [Canonical gravity research status](../../QUANTUM_GRAVITY_RESEARCH.md)

These are written mathematical deductions in a selected dimensionless
LMD model. No numerical validation, independent review, laboratory
measurement, physical spacetime curvature, or autonomous 3+1 dynamics
is claimed.
