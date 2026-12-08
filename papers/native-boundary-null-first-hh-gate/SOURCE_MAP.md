# Source and verification map — QG-H117

| Source | Input | Boundary |
| --- | --- | --- |
| [H87](../native-maxwell-thermo-balance/THEOREM.md), [H93](../native-balanced-seed-exact-development/THEOREM.md) | Nonperiodic null Maxwell datum, full classical Einstein–Maxwell constraints and exact short-time development | The new formal correction is only tested on its flat initial slice |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), [H115](../native-flat-offshell-constraint/THEOREM.md) | Reduced canonical normal rates and off-constraint \(\kappa_g\mathcal H_0\) response | Compact-support smears and fixed boundary data |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md), [H113](../native-cubic-normal-rate-curl/THEOREM.md), [H114](../native-transverse-response-frame/THEOREM.md), [H116](../native-moving-reference-obstruction/THEOREM.md) | Circle projective contrast, cubic and transverse cancellation, moving-reference failure | Line Schwarzian omits the circle normalization and \(f'\) term; the boundary rate is preserved only under compact-support variations |

**Analytic verification.** Schwarzian composition proves H117.2. At flat metric its first and second variations are \(L_{\mathbb R}[h]=h''/2\) and \(D^2S_1[h,k]=-(h''k+k''h)/2-5h'k'/4\). Using H115.3, integration by parts with compact smears gives the two derivative identities in H117.7. The cubic and transverse variations cancel the \(\gamma'\) shape and \(q_0\) terms for \(b=-2/(3g_-)\), \(c_{\rm tr}=2/(3g_-)\); the residual is a Hamiltonian constraint smearing. The left asymptotic rate \(g_-=\kappa_gP_0\) is unchanged by compact-support Hamiltonian and diffeomorphism flows.

**Independent check.** For a smooth compact electromagnetic bump and compact multi-mode lapse pair, three grids of 4097, 8193 and 16385 points gave residuals \(1.05\times10^{-7}\), \(2.62\times10^{-8}\), \(6.56\times10^{-9}\), respectively, consistent with second-order finite differences. The numerically integrated H93 momentum constraint residual also decreases by fourfold with grid refinement. This tests the identities on a nonzero null-wave seed, not an ordered quantum algebra.

**Open.** Matter anomaly coefficient and mixed \(D\)–\(H\), nonflat time development, boundary symplectic and charge terms for noncompact smears, \(O(a^2)\), unique action and positive metric quantum domain, physical states.
