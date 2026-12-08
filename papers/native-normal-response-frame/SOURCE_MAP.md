# Source and verification map — QG-H112

| Source | Input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Diagonal ADM kinetic/curvature densities and Maxwell reduced stress | \(\Gamma=\{A,H_0[1]\}\) is an ADM normal metric rate, not a new field |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md) | Closed projective functional and finite composition law | \(W_1\) is the homogeneous difference of two metric-like frames |
| [H110](../native-projective-hh-cross-gate/THEOREM.md), [H111](../native-intrinsic-hh-spectrum-gate/THEOREM.md) | Positive constrained electric family and \((1-m^2)\) H–H cross spectrum | H112 cancels only that Fourier pairing at first order |
| [Kuchař, *Dirac constraint quantization of a parametrized field theory*](https://doi.org/10.1103/PhysRevD.39.2263) | Primary embedding-dependent anomaly-potential precedent | Different \(1+1\) theory; no formula imported |
| [Torre, *Functional Time Evolution, Anomaly Potentials, and the Geometric Phase*](https://doi.org/10.1103/PhysRevD.76.125012) | Primary vacuum-bundle connection interpretation | Does not identify this \(\Gamma\) response as the physical anomaly potential |

**Checks.** Differentiating H86's admitted Hamiltonian at \(A=B=1\) gives \(\delta_N A=N\gamma\), \(\delta_N B=-2\kappa_gNP_*\), \(\delta_N\Pi=-NP_*\gamma\), \(\delta_N\mathcal R=\kappa_gNP_*^2/2-N''/(2\kappa_g)\) on H110's constrained electric datum. Substitution in \(\Gamma\) yields \(2N''+N(\gamma^2/2+2\kappa_g^2P_*^2)\). Direct symbolic second variation of H104's projective functional confirms (H112.9) with zero residual. Fourier integration for symbolic integer \(m\ge2\) gives \(\mathcal E_{W_1}=3\pi\gamma_0\epsilon(m^2-1)/4\), exactly in \(\epsilon\). A separate 512-point spectral finite-difference check at \(\kappa_g=0.1,P_*=2,\gamma_0=0.1,\epsilon=0.01\) reproduced the \(m=2,3,4\) cross values with relative error below \(2\times10^{-7}\).

**Open.** The fixed branch coefficient \(b=-2/(3\gamma_0)\) is not universal and fails at \(\gamma_0=0\). Arbitrary lapses and backgrounds, higher orders in \(a\), physical units and action-derived \(a\), operator ordering/domain, H–H/D–H/D–D/Gauss closure, nonperiodic geometry and physical states remain unresolved.
