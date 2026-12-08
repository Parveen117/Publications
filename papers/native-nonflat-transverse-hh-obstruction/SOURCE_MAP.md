# Source and verification map — QG-H119

| Source | Input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Reduced ADM–Maxwell Hamiltonian, canonical one-form and momentum constraint | Nonnull Maxwell data need not preserve full transverse-symmetric four-dimensional evolution |
| [H117](../native-boundary-null-first-hh-gate/THEOREM.md), [H118](../native-null-boundary-rate-area-balance/THEOREM.md) | Local line Schwarzian correction with normal, cubic and transverse terms; fixed branch reference | H119 tests its **local density** on an auxiliary periodic nonflat constraint family |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Exact nonperiodic null-wave spacetime | Numerical nonflat H93 probe is corroborative, not the analytic counterexample |

**Exact analytic check.** On \(A=1,B=1+\epsilon\cos2x,P=2+(3/4)\epsilon\cos2x,R=3/4\), H86/H87 give \(\mathcal H_0=D_0=0\) after choosing \(Q\) as H119.2. Insert the full normal flow H119.8 into the H117 local correction, truncate to the mixed lapse/epsilon response and simplify trig polynomials: \([\epsilon]\delta_1K=-12\cos2x/5\), \([\epsilon]\delta_{\cos2x}K=4/75-733\cos4x/150\). Their antisymmetric integral is exactly \(188\pi/75\). The computation can be reproduced by formal two-variable jets retaining coefficients \((1,\epsilon,s,\epsilon s)\) with exact rational arithmetic; only the \(\epsilon s\) coefficient of \(K\) is needed. The cubic has no linear epsilon contribution on this background.

**Independent numerical check.** A fourth-order periodic finite-difference evaluation with complex-directional normal flow at \(\epsilon=0.0005\) gave bracket coefficient divided by \(a\epsilon\) of \(7.874916655660202\); the exact linear coefficient \(188\pi/75=7.874925584998415\), and the difference decreases with epsilon. For \(\epsilon=0.002\), \(Q_{\min}\approx0.11935>0\), with sampled momentum residual below \(6\times10^{-13}\). A separate nonperiodic H93 exact-slice numerical probe gave a stable nonzero first-order cross reading around \(-2.66282\times10^{-5}\) at \(t=0.15\) as grids refined; this does not prove an analytic H93 obstruction, since residual and boundary error control still need a written derivation.

**Open.** Find a sourced nonflat response term and test it against H117's flat null wave, mixed \(D\)–\(H\), arbitrary smears and the full four-dimensional null sector; action-selected coupling, \(O(a^2)\), boundary charges, joint operator domain and physical states.
