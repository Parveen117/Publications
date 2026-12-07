# QG-H4 dependency and review map

Read 7 December 2026. The result uses the existing LMD measure law
for each fixed smooth material circle flow and the selected common-parent
configuration marginal.

| Exact source | Role | Scope |
|---|---|---|
| [LMD positive source and flow law](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-logarithmic-material-density/THEOREM.md), blob 3d1e7627083a5b9806add989d72b3277c706265f | T3/T4: \(M_r(F_g^a f)=(g')^{a-1-r/2}g^*M_r(f)\) and moved-mollifier uniqueness | Applied separately to \(r=h,2h,h/2\); no new full group implementer |
| [Countable LMD common parent](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-lmd-common-parent/THEOREM.md), blob 5ddff0585b20d65ededa07a5acca0f7fcc8c79cd | \(u=s+\xi\), detector Wick first-moment calibration, mismatch (23), fixed smoothing | Existing fixed chart; H4 transports calibration family |
| [QG-H2 posterior](https://github.com/Parveen117/Publications/blob/9525c6d297cbe573334da376afc4629bcaf78c37/papers/native-lmd-joint-response/THEOREM.md), blob 8f42614298ef5b156209ef638872bffa57fc3def | \(\mathbb E[M_h(s)\mid u]=M_{h/2}(u/2)\) under the original vacuum preparation | Pushed prior changes the posterior chart formula |
| [QG-H3 raw response](https://github.com/Parveen117/Publications/blob/43fbea94b3a9d12ddf9c9e25c3068e685f055805/papers/native-lmd-raw-shape-response/THEOREM.md) | Raw and posterior are distinct outcome functions | No H3 numerical result is input to the flow law |

Review the source, raw and posterior affine coefficients
\(1+h/2,1+h,(1+h)/2\); the resulting deterministic posterior
weight \(1/2-h/4\); and the transported smoothing kernel. The
conditional expectation in H4.3 is under the *transformed* independent
noise law, not the original centred noise in an unchanged chart.
No full \((u,v)\) POVM covariance, material-flow generator for the
detector, spacetime curvature or physical 3+1 dynamics is established.

The [finite chart regression](tests/test_material_calibration.py)
checks the deterministic drift/variance cancellation and the positive
heat-smoothing pullback on a non-rigid chart with a two-atom measure.
It does not rerun LMD's continuum GMC proof.
