# Source and verification map — QG-H105

| Source | Exact input | Boundary |
| --- | --- | --- |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Nonperiodic Einstein–Maxwell solution \(A=E>0\), flat initial metric, \(\dot E_0=\kappa_gP-u_0^2/(e^2P)\), \(Q=1-\kappa_g\int_{x-t}^{x+t}P\) | Only its short positive slab and fixed interval are used |
| [H87](../native-maxwell-thermo-balance/THEOREM.md) | \(P'=-u_0^2/(2e^2)\), \(P_+-P_-=-\mathcal I/2\) | Momentum ends are not treated as periodic |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md) | Normalized length frame and metric projective functional | On an interval, only endpoint-fixing diffeomorphisms share the finite composition law; H97's circle algebra is not imported |
| [H97](../native-silent-current-local-return/THEOREM.md) | Selected periodic chiral matter \(c=1\) return | No operator cancellation is claimed here |

**Analytic checks.** From \(P'=-u_0^2/(2e^2)\), \(\dot E_0=\kappa_gP+2(\log P)'\). At \(E_0=1\), differentiating the exact metric expression gives \(\dot{\mathfrak S}_0=h''+h-\bar h\). Smooth exterior constancy yields zero integral and \(-\kappa_g\mathcal I/4\) end contrast. In the positive finite-time tails, \(E_\pm=(1-2\kappa_gP_\pm t)^{-1/2}\); integration by parts gives (H105.8).

**Illustrative quadrature.** With \(\alpha_0=0.3\exp[-1/(1-((x-\pi)/0.9)^2)]\) for \(|x-\pi|<0.9\) and zero otherwise, \(e^2=1,\ \kappa_g=0.1,\ P_-=2\), a 20,001-point trapezoidal sample gives \(\mathcal I=0.0409587060753\), end response difference \(-0.0010239675614\), analytic target \(-0.0010239676519\), and net first response \(-8.8\times10^{-17}\). This numerical sample checks signs and factors; the theorem is analytic.

**Open.** Common nonperiodic/periodic local regulator and boundary action, operator geometry, ordering and mixed brackets, full \(H,D,\mathrm{Gauss}\) closure, and a physical state/observable.
