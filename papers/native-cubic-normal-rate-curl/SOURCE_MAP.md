# Source and verification map — QG-H113

| Source | Imported input | Boundary |
| --- | --- | --- |
| [H110](../native-projective-hh-cross-gate/THEOREM.md) | Projective H–H cross functional and flat positive constrained electric family | H113 closes only the first-order bracket **on this family** |
| [H111](../native-intrinsic-hh-spectrum-gate/THEOREM.md) | Intrinsic metric-only Fourier no-go | \(W_1,T_3\) depend on canonical momentum through \(\Gamma\) |
| [H112](../native-normal-response-frame/THEOREM.md) | \(\Gamma=\{A,H_0[1]\}\), \(\delta_N\Gamma\), projective \(W_1\) and its second variation | H112's constant/cosine matching is challenged by cross-mode smears |
| [H104](../native-metric-sourced-projective-frame/THEOREM.md) | Projective frame transformation and positive metric chart | The fixed \(\gamma_0\) is a chosen branch label, not a native coupling |
| [Kuchař, *Dirac constraint quantization of a parametrized field theory*](https://doi.org/10.1103/PhysRevD.39.2263) | Primary example of an embedding-space anomaly potential/curl equation | Different \(1+1\) theory; no formula is imported |

**Exact algebra.** For any smooth \(\gamma\) of mean \(\gamma_0\) on the flat constrained family and all periodic smears, let \(\mathcal W=NM'-MN'\). Combining H112's second projective variation with \(\delta_N\Gamma=2N''+N(\gamma^2/2+2\kappa_g^2P_*^2)\) gives
\(\mathcal E_1=-3\gamma_0\mathcal E_S/2+3\int(\gamma-\gamma_0)\gamma'\mathcal W/4\).
With \(b=-2/(3\gamma_0)\), the residual is \(\int(\gamma-\gamma_0)\gamma'\mathcal W/(2\gamma_0)\). The homogeneous cubic \(T_3=A(\Gamma/A-\gamma_0)^3/(24\gamma_0)\) has exactly the same cross functional by two integrations by parts.

**Independent checks.** SymPy gave for \(\gamma=\gamma_0+\epsilon\cos2x,\ N=\cos x,\ M=\cos3x\): \(\mathcal E_S=-2\pi\epsilon\), \(\mathcal E_1=3\pi\epsilon(\epsilon+4\gamma_0)/4\), and residual \(\pi\epsilon^2/(2\gamma_0)\). A separate 1024-point spectral finite-difference calculation with \(\gamma_0=0.1,\ \epsilon=0.01,\ \kappa_g=0.1,\ P_*=2\) gave \(\mathcal E_3=0.0015707781\), versus the analytic \(0.0015707963\); the full first-order residual was approximately \(2.3\times10^{-8}\) at that resolution. The analytic identity, not the sample, establishes the result.

**Open.** The branch coefficient is singular at \(\gamma_0=0\), not universal and not action-derived. Full off-family/off-shell and higher-order brackets, operator domains/ordering, both chiralities with gravity, Gauss, positivity, nonperiodic waves and physical states remain open.
