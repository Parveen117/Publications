# Source and verification map — QG-H111

| Source | Input | Boundary |
| --- | --- | --- |
| [H110](../native-projective-hh-cross-gate/THEOREM.md) | Exact H–H cross functional and smooth balanced electric datum | H111 varies its Fourier index, with the same canonical assumptions |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) | \(A\) transforms as \(q_{xx}\) with \(\delta_fA=fA'+2Af'\); \(B\) transforms as scalar | Restricted x-diffeomorphisms only |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md), [H109](../native-mixed-projective-hamiltonian/THEOREM.md) | Projective inhomogeneity and matched mixed transformation | Extra \(W\) is stipulated homogeneous, smooth and intrinsic |
| [Torre, *Functional Time Evolution, Anomaly Potentials, and the Geometric Phase*](https://doi.org/10.1103/PhysRevD.76.125012) | Primary precedent for an embedding-dependent anomaly potential as a vacuum-state connection in \(1+1\) free field theory | No anomaly-potential formula is imported to Einstein–Maxwell |
| [Kuchař, *Dirac constraint quantization of a parametrized field theory*](https://doi.org/10.1103/PhysRevD.39.2263) | Primary anomaly-free representation in parametrized \(1+1\) theory | Different dynamics and degrees of freedom |

**Checks.** SymPy integration for integer \(m\ge2\) gives \(\mathcal E_{\gamma_m}(1,\cos mx)=\pi\epsilon(1-m^2)/2\); \(m=2\) gives \(-3\pi\epsilon/2\), \(m=3\) gives \(-4\pi\epsilon\). At \(A=B=1\), homogeneous \(W[1,1]=0\) kills the linear response to every \(2f'\), hence to every zero-mean \(A\) variation. Translation equivariance restricts its remaining \(A\)-response to \(c\langle\delta A\rangle\), independent of \(m\). The constant \(B\)-rate makes the \(L_B\) contribution vanish for constant/cosine smears. The candidate correction uses \(A^{-1/2}W\) as a weight-one density; the prefactor variation vanishes at the marked frame.

**Open.** Momentum/extrinsic and matter-dependent candidates, regulator-derived \(O(\hbar)\) ordering terms, full coupled operator H–H/D–H/D–D/Gauss closure and physical states. The no-go assumes smooth intrinsic covariance and a flat-zero correction.
