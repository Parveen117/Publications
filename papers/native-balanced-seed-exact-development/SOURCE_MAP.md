# Source and review map — QG-H93

| Source | Imported result | Boundary |
| --- | --- | --- |
| [H87-T4](../native-maxwell-thermo-balance/THEOREM.md) | Smooth noncompact flat-spatial datum, \(P_x=-u_0^2/(2e^2)\), \(\pi_0=-u_0/e^2\) for \(\sigma=-1\) | Gravitational momentum has nondecaying tails |
| [H92](../native-balanced-seed-first-motion/THEOREM.md) | First canonical rates of H87's **same** datum | H93 supplies a uniform short-time continuation, not global regularity |
| [MG-4, MG-5, MG-7](../native-common-cone-limit/sources/MG.md) | Selected Einstein–Maxwell continuum equations and independent coframe/gauge variation | The physical action and couplings remain admitted |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) | Canonical momentum conventions and invertible thermo coframe | Selected pressure variables are metric-coordinate responses |
| [H88](../native-maxwell-thermo-wave/THEOREM.md) | A different Rosen full solution | H93's transverse factor depends on both null coordinates and matches H87-T4 |
| [H89](../native-chiral-balance-quantum-gate/THEOREM.md), [H90](../native-moving-balance-observer/THEOREM.md), [H91](../native-null-constraint-balance/THEOREM.md) | Second-class quantum gate, moving observer and null constraint split | Full classical development does not give a physical quantum state |
| [Harte and Drivas, *Caustics and wave propagation in curved spacetimes*](https://doi.org/10.1103/PhysRevD.85.124039) | Primary electrovac plane-wave and Rosen/Brinkmann context | The claimed result is this exact Cauchy-data match, not general priority over classical solutions |

**New construction.** Build \(W'\) from H87's momentum \(P(x)\),
set \(Z(V)=1-W(-V)\), and choose \(E=Z'/(W'\sqrt Q)\),
\(Q=W+Z\). H87's momentum relation gives
\(W''=-\kappa_g\alpha_U^2/(2e^2)\). Full Ricci and Maxwell
equations reduce to it. At \(t=0\), \(E=Q=1\), and their rates plus
the ADM extrinsic-curvature definition reproduce every H87 datum.
Uniform boundedness of \(W'\) gives a positive short-time slab
over all x; H86's inverse supplies finite-time thermo coordinates.

**Focused independent verification.** Symbolic four-dimensional
Christoffel/Ricci calculation for arbitrary \(W(U),Z(V)\) and
the declared \(E\) gives \(R_{UU}=-2W''/Q\) and all other
Ricci components zero. The Maxwell divergence is
\(\partial_V(-\alpha_U)=0\). Initial metric-rate and canonical
momentum substitution matches H92 and H87. These are scoped
checks on the admitted smooth action; no broad native
certificate replay or quantum simulation is asserted.

**Open.** Global-time patch extension, boundary selection,
uniqueness, native-to-Maxwell physical identification and the
joint quantum Gauss/ADM constraint algebra.
