# Source and verification map — QG-H118

| Source | Input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Diagonal ADM canonical pairs, reduced Einstein–Maxwell constraints and active null-wave datum | Homogeneous vacuum end values with \(A,B,P>0\); no global boundary charges |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Exact four-dimensional null-wave metric and end limits | Positive uniform short-time slab; nondecaying end momenta |
| [H116](../native-moving-reference-obstruction/THEOREM.md), [H117](../native-boundary-null-first-hh-gate/THEOREM.md) | Moving-mean obstruction and compact-support line H–H test | Replacing its initial fixed number by \(I_-\) does not extend that bracket to noncompact lapses or nonflat geometry |

**Analytic check.** The homogeneous Poisson bracket gives
\(\{I_\partial,\mathcal H_\partial\}
=-2\kappa_g(AP-BR)\mathcal H_\partial/(A^{3/2}B^{1/4}P)\).
On \(\mathcal H_\partial=0\) it vanishes. H93's exact ends have \(Q_\pm=1-2\kappa_gP_\pm t\), \(A_\pm=Q_\pm^{-1/2}\), \(B_\pm=Q_\pm\), \(N_\pm=Q_\pm^{-1/4}\), so \(q_\pm=\kappa_gP_\pm Q_\pm^{-3/4}\) and \(I_\pm=\kappa_gP_\pm\). H93.1 gives \(I_--I_+=\kappa_g\int u_0^2/(2e^2)\).

**Independent symbolic check.** Direct symbolic canonical differentiation and factorization of the homogeneous \(I_\partial\) and \(\mathcal H_\partial\) reproduces the displayed constraint-proportional bracket; substitution \(R=AP/(4B)\) gives zero. This is an exact algebraic check on the stated boundary model, not a full quantum constraint calculation.

**Open.** End-lapse boundary generators and charges, corrected nonflat spacetime, \(D\)–\(H\) and \(O(a^2)\) quantum brackets, action-selected coefficient and physical states.
