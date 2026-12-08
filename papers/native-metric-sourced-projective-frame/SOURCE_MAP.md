# Source and verification map — QG-H104

| Source | Input | Boundary |
| --- | --- | --- |
| [H86](../native-thermo-adm-cotangent-bridge/THEOREM.md) | Positive diagonal \(A=a(v_x)\), ADM cotangent one-form, exact x-shift action \(\delta_fA=fA'+2Af'\) | Admitted Einstein action remains the source; no new gravitational action is selected |
| [H103](../native-moving-projective-frame/THEOREM.md) | Candidate circle projective connection and conditional stress covariance | H104 supplies metric-sourced \(X_A\), but no quantum closure |
| [H97](../native-silent-current-local-return/THEOREM.md) | Periodic matter current, \(c=1\) stress, and \(m=2\) witness | H93 gravity was not periodized; H104's joint metric circle is a new kinematic regulator |
| [H93](../native-balanced-seed-exact-development/THEOREM.md) | Positive short-slab nonperiodic balanced family | Its exact two-end wave is not a periodic ADM solution here |

**Verification.** For \(r=\sqrt A\), \(X_A'=r/\bar r\), with \(\bar r\) the circle mean of \(r\). Substitution into H103.1 gives (H104.3). For arbitrary smooth periodic \(f\), direct symbolic differentiation gives \(\delta_f\mathfrak S[A]-f\mathfrak S'[A]-2f'\mathfrak S[A]-f'''-f'=0\). At \(A=(1+\epsilon\cos 2x)^2\), the linear response is \(-3\cos2x\). The canonical identity (H104.9) follows by integration by parts with anchored \(X_A\).

**Open.** Quantize the positive-metric chart with the anchored/zero-mean bracket on a common domain; derive composite stress ordering from the ADM action; check mixed/local constraints and Gauss; test whether a regulator of nonperiodic H93 has the same local response at fixed physical action.
