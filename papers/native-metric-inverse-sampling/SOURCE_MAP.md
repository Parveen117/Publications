# QG-H28 source and review map

Read 8 December 2026. The new bound uses H16's declared source kernel and standard Gaussian sampling identities; it does not model hardware.

| Input | Used fact | New control and boundary |
|---|---|---|
| [H16](../native-3d-smooth-wick-source/THEOREM.md) | Positive source mean and log-kernel second moment | Centered shrinking window has O(epsilon^2) mean bias and O(epsilon^(-gamma)) variance |
| [H26](../native-local-shape-tomography/THEOREM.md) | Iterated high-frequency/localization variance limit | Real cosine quadrature and its exact normal sample-variance error |
| [H27](../native-two-channel-metric-reconstruction/THEOREM.md) | Algebraic inverse from six angular and one source datum | Staged plug-in consistency; no uniform frequency or detector-noise bound |

Check gamma=h/(2 pi^2), diagonal integrability in dimension three, independent-preparation assumption and the order of limits. The finite regression cannot certify Wick-measure sample paths or a physical instrument.
