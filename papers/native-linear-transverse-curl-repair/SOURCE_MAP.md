# Source and verification map — QG-H120

| Source | Input | Scope |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Reduced canonical normal flow, exact constraints and nonnull transverse caveat | Auxiliary periodic reduced chart, not preserved full 4D nonnull evolution |
| [H117](../native-boundary-null-first-hh-gate/THEOREM.md), [H119](../native-nonflat-transverse-hh-obstruction/THEOREM.md) | Local unnormalized Schwarzian trial and one explicit nonflat obstruction | H120 solves only the first transverse shape variation of that trial |
| [H93](../native-balanced-seed-exact-development/THEOREM.md), [H118](../native-null-boundary-rate-area-balance/THEOREM.md) | Actual four-dimensional null wave and conserved end response | The repaired trial is not derived as its nonflat quantum evolution |

**Exact all-smear check.** Treat \(A,B,P,R\) and their normal variations as formal two-parameter jets, retaining coefficients of \(1,\epsilon,s,\epsilon s\). In H119's explicit normal flow, use \(A=1\), \(B=1+\epsilon c\), \(P=p_0+r_0\epsilon c\), \(R=r_0\), \(Q=-h_g\), with arbitrary symbolic functions \(c(x),N(x),M(x)\). The coefficient \(\epsilon s\) of the four-term density produces an antisymmetric differential polynomial \(F\). Its Euler derivative with respect to \(c\) simplifies exactly to
\(-\kappa_g p_0(\kappa_gp_0^2+6p_0-4r_0)(NM''-MN'')/[6(p_0-2r_0)]\). Periodic integration by parts proves H120.3 for every smooth \(c,N,M\). For \(p_0=2,r_0=3/4,\kappa_g=1/10\), exact m=2,3,4,5 constant/cosine pairings yield \(188\pi/75,141\pi/25,752\pi/75,47\pi/3\), respectively.

**Repair check.** \(\Delta_A B\) is a scalar under x-diffeomorphisms, hence \(K_\perp\) is a density. \(K_\perp|_{B=1}=0\) and \(\delta_NK_\perp|_{B=1}=0\). On the family, the antisymmetric normal variation is \(-2\kappa_g p_0\lambda\int c(NM''-MN'')\), giving \(\lambda_*\) exactly. No fixed constant works for the two displayed positive-electric branches.

**Independent finite checks.** Fourth-order periodic finite differences at \(\epsilon=0.002,0.001,0.0005\), with \(\lambda=-47/30\), gave residuals \(-2.94\times10^{-7},-3.67\times10^{-8},-4.54\times10^{-9}\) for \(N=1,M=\cos2x\), consistent with higher-order terms; a cross-mode \((\cos x,\cos3x)\) pairing also lost its \(O(\epsilon)\) term. On H93's actual \(t=0.15\) nonflat null slice, a separate numerical normal-flow reading for the original trial was about \(-2.663\times10^{-5}\). A local \(\lambda\) inferred only from the homogeneous flat formula did not close it. These are diagnostic samples, not proofs of continuum H93 failure or action selection.

**Open.** General nonflat and full null-wave correction, a physically selected coefficient, mixed \(D\)–\(H\), \(O(a^2)\), noncompact boundary charges, ordered positive-metric operator domain and physical states.
