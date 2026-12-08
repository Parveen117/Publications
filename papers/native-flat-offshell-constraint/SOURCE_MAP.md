# Source and verification map — QG-H115

| Source | Reused input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Canonical brackets, curvature term, reduced ADM–Maxwell Hamiltonian and classical H–H algebra | Flat metric evaluation; not full four-dimensional nonnull evolution |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md), [H112](../native-normal-response-frame/THEOREM.md) | Projective functional, linear response and \(W_1=D\mathfrak S_A[\Gamma]\) | Chosen circle and fixed branch label |
| [H113](../native-cubic-normal-rate-curl/THEOREM.md), [H114](../native-transverse-response-frame/THEOREM.md) | Cubic shape curl, transverse \(P^2\) channel and formal trial | H115 removes the classical Hamiltonian constraint from the bracket premises |

**Derivation check.** Differentiate \(\Gamma=\kappa_g(2A^{3/2}\Pi/B-4\sqrt A\,\mathcal R)\) along H86/H87's flat Hamiltonian flow. The difference between H114.2 and the off-constraint response is exactly \(\kappa_g\mathcal H_0\). The extra projective response is \(L[N\kappa_g\mathcal H_0]\). Periodic self-adjointness of \(L\) yields (H115.5), which expresses the bracket defect as a Hamiltonian constraint with an explicit lapse smearing.

**Independent check.** The scratch numerical code uses periodic spectral derivatives at 2048 points on arbitrary nonconstant off-constraint data. It evaluates the four cross functionals directly from \(D^2\mathfrak S_1\), \(L\), the cubic and transverse variations, and evaluates both forms of the predicted residual independently. Defect \(-0.10911622666494875\), prediction \(-0.10911622666479673\), discrepancy \(1.6\times10^{-13}\). This is a finite-dimensional check of the continuum identity, not a quantization test.

**Open.** A dynamical mean rate, covariant nonflat continuation, classical \(D\)–\(H\) mixed term versus quantum matter anomaly, full four-dimensional sector, higher-order correction brackets, ordered operator algebra, physical state and boundaries.
