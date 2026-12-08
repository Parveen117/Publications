# Source and verification map — QG-H116

| Source | Reused input | Boundary |
| --- | --- | --- |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md), [H112](../native-normal-response-frame/THEOREM.md) | Positive ADM length frame, spatial tensor \(\Gamma\), and \(W_1=D\mathfrak S_A[\Gamma]\) | The mean normal rate is spatially invariant, not a Dirac observable |
| [H113](../native-cubic-normal-rate-curl/THEOREM.md), [H114](../native-transverse-response-frame/THEOREM.md) | Fixed-label first-order trial and smooth constrained electric family | Promotion \(g[A,\Gamma]\) changes its Poisson bracket |
| [H115](../native-flat-offshell-constraint/THEOREM.md) | Flat off-constraint normal response and constraint-proportional fixed-label residual | H116 tests a different, evolving-label functional |

**Analytic verification.** Differentiate \(g=(\int\Gamma/\sqrt A)/(\int\sqrt A)\) using H115.3 and \(\delta_NA=N\gamma\) to obtain (H116.2). At flat \(W_{\rm tr}=0\); differentiate the remaining \(b(g)W_1+T_3(g)\) to obtain (H116.3). The new antisymmetric term is (H116.5). For the constrained sinusoidal family, elementary Fourier means yield the exact (H116.6); with the displayed parameters it is \(-0.4712455739228579\).

**Independent check.** A 2048-point spectral sample reconstructs the positive electric constrained datum, computes both normal variations of \(g\), evaluates \(J_g\) and its two pairings, and obtains \(-0.4712455739228579\), identical to the closed form at shown precision. This confirms algebra on a selected regulator, not an observed physical anomaly.

**Open.** A compensating connection for the moving label, action-selected coupling, nonflat and higher-order brackets, full coupled quantum \(D,H,\mathrm{Gauss}\) algebra and physical states.
