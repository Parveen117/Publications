# Source and verification map — QG-H121

| Source | Reused input | Boundary |
| --- | --- | --- |
| [H93](../native-balanced-seed-exact-development/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Smooth compact null-wave Cauchy data, full four-dimensional Einstein–Maxwell development and active balanced stress | Existing **classical** solution; the corrected trial has no new proven evolution |
| [H117](../native-boundary-null-first-hh-gate/THEOREM.md), [H118](../native-null-boundary-rate-area-balance/THEOREM.md) | Unnormalized line projective trial and conserved left-end reference | Compact-support lapse tests; noncompact boundary generators open |
| [H119](../native-nonflat-transverse-hh-obstruction/THEOREM.md), [H120](../native-linear-transverse-curl-repair/THEOREM.md) | Full reduced canonical normal flow and a separate nonnull transverse gate | H121 is an analytic calculation on the **physical null** H93 sector, not a transfer from H119's nonnull family |

**Exact symbolic check.** [SYMBOLIC_CHECK.py](SYMBOLIC_CHECK.py) uses eight square-free coefficients for wave intensity \(\eta\), time \(t\) and normal variation \(s\). It builds H93's first time jets from the flat null constraint data, then inserts the full H119 canonical normal flow into the H117 correction. For arbitrary symbolic functions \(p(x),v(x)\), arbitrary first-order left boundary shift \(d\), and a generic lapse \(M(x)\), it integrates the four-derivative operator by parts and applies \(p'=-v\). The asserted result is \(-11v'-(2/3)v''\). It runs with SymPy and no finite-grid approximation.

**Smooth realization.** Prescribe \(u_0=\sqrt{2\eta(1+x)}\) on a small open interval and extend with a smooth cutoff plus a disjoint opposite-integral lobe. Then \(\alpha_0\in C_c^\infty\), \(P'= -u_0^2/2\), \(P>0\) for small \(\eta\), and the exact H93 solution exists on its positive short-time slab. Choose compact \(M\ge0\) inside the interval and compact \(N=1\) near its support. Equation H121.6 is nonzero at order \(a\eta t\). The local ODE H121.7 supplies a nearby first-order corrected constraint datum without changing Maxwell null balance.

**Independent numerical check.** A global smooth compact wave with \(u_0^2=2\eta(1+x)\) in the selected patch and a compensating opposite lobe was constructed on a large line grid. At \(\eta=0.001,t=0.01,0.005,0.0025\), the measured H–H cross divided by \(-11\eta t\int M\) was \(1.01099,1.00396,1.00053\) on a 4096-point fourth-order grid. Local classical Hamiltonian residuals were below \(4.1\times10^{-9}\) at the smallest time and momentum residuals below \(6\times10^{-13}\). This checks the analytic leading coefficient; it is not evidence of an ordered quantum anomaly.

**Open.** A sourced wave-gradient response, full arbitrary-smear nonflat closure, joint quantum matter/metric \(D\)–\(H\) matching and \(H\)–\(H\) at \(O(a^2)\), boundary charges, positive operator domain and nonzero physical states.
