# Source and verification map — QG-H107

| Source | Input | Boundary |
| --- | --- | --- |
| [H97](../native-silent-current-local-return/THEOREM.md) | Normal-ordered **silent chiral** current with nonzero \(c=1\) Virasoro return | Its coefficient \(a\) here is convention-dependent but nonzero; the opposite Maxwell chirality is omitted |
| [H103](../native-moving-projective-frame/THEOREM.md), [H104](../native-metric-sourced-projective-frame/THEOREM.md) | \(K(f)=f'''+f'\) projective transformation, positive metric frame and \(m=2\) deformation | The quantum \(D_X\) representation is assumed anomaly-free for this test |
| [H106](../native-two-frame-wave-reading/THEOREM.md) | A homogeneous spatial scalar can be made by subtracting two projective connections | Scalar covariance is weaker than first-class constraint closure |
| [Kuchař, *Dirac constraint quantization of a parametrized field theory by anomaly-free operator representations of spacetime diffeomorphisms*](https://doi.org/10.1103/PhysRevD.39.2263) | Primary precedent for embedding-dependent anomaly potential in \(1+1\) parametrized free field | It does not supply the ADM/Maxwell \(p_X\) coupling in H107 |

**Algebra check.** Under the declared factorization,
\(\int g(fS'+2f'S)=S[gf'-fg']\), and \(C(f,g)=-C(g,f)\). Hence cross terms yield \(2S[h]+2C(g,f)\), leaving the exact defect \(bS[h]+(a+2b)C(g,f)\). The \(m=2\) pair at \(X=x\) makes the central coefficient necessary; the constant/sine pair at \(X=x+\epsilon\sin2x/2\) makes the field-dependent coefficient necessary. No \(b\) satisfies both when \(a\ne0\).

**Open.** Check both Maxwell chiralities in the sourced ADM \(D\) and null combinations; derive any anomaly potential involving canonical geometry, mixed brackets and ordering; establish a positive operator metric, common boundary regulator, full local \(H,D,\mathrm{Gauss}\) algebra and physical states. The no-go is limited to this single-chirality toy generator and a simple multiplicative shift.
