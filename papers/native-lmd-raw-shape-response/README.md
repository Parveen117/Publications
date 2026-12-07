# QG-H3 — Raw measured shape responds at weak coupling

7 December 2026. Continuation of [QG-H2](../native-lmd-joint-response/THEOREM.md).

The nonuniform physical source pulse produces a joint reading of the raw
first harmonic of the selected noisy LMD detector and its conjugate
zero-mode label. QG-H2 left its cross coefficient unevaluated.
Here the *cross numerator* is exact and the random mass denominator
has a quantitative small-\(h\) error bound. The result is

\[
 \operatorname{Cov}_t(g_{\rm raw,\beta}(u),v_0)
   =te\bigl(h/4+O(h^{3/2})\bigr), \qquad h\downarrow0.
\]

The proof gives an explicit, conservative interval on which the sign of
this response is the sign of \(te\). This raw-detector response differs
from the posterior estimator's exact \(teh/8\) response. It is a
dimensionless selected-model result, not an observed gravity effect.

- [Theorem and bound](THEOREM.md)
- [Pinned sources and review obligations](SOURCE_MAP.md)
- [Canonical quantum-gravity research record](../../QUANTUM_GRAVITY_RESEARCH.md)

The [finite first-mode checks](tests/test_cross_response.py) integrate
the same Gaussian outcome in both Wick measures. They verify the cross
numerator, distinguish the random mass denominator and check the leading
small-\(h\) slope. They do not test the continuum fourth-norm proof.
