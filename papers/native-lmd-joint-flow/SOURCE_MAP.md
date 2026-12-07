# QG-H5 dependency and orientation audit

Read 7 December 2026. This written result transports a selected
\((u,v_0)\) marginal; it does not construct a new full common parent.

| Source | Used fact | Boundary |
|---|---|---|
| [LMD material unitary](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-logarithmic-material-density/THEOREM.md), blob 3d1e7627083a5b9806add989d72b3277c706265f | T2 unitary \(T_g\), T4 source measure pullback | Active pushforward of configurations uses \(P_g=T_{g^{-1}}\) |
| [LMD common parent](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-lmd-common-parent/THEOREM.md), blob 5ddff0585b20d65ededa07a5acca0f7fcc8c79cd | One joint \((u,v)\) POVM, configuration coupling, \(v_0\) spectral-plus-noise marginal | H5 uses its \((u,v_0)\) marginal only |
| [Radial readout](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-radial-geometric-readout/THEOREM.md), blob 5b6720e38e9514be490396a22ecc34cc15d041fe | Section 5, strong \(T_g\)–\(D_0\) commutation | Does not control nonzero conjugate modes |
| [QG-H2 joint response](https://github.com/Parveen117/Publications/blob/9525c6d297cbe573334da376afc4629bcaf78c37/papers/native-lmd-joint-response/THEOREM.md), blob 8f42614298ef5b156209ef638872bffa57fc3def | H2.10–13, actual physical source pulse and posterior response | Original vacuum and original material chart |
| [QG-H3 raw response](https://github.com/Parveen117/Publications/blob/db5f14877e977c9ab144281f1233db3c62a1f220/papers/native-lmd-raw-shape-response/THEOREM.md), blob 30a88041e4b35258470f0028658efd0e2f717e62 | Raw coefficient and weak-coupling bound | No full-range sign |
| [QG-H4 calibration](https://github.com/Parveen117/Publications/blob/2d4d2de72415a352afb5c1450e2e232ca14fe927/papers/native-lmd-material-calibration/THEOREM.md) | \(u^g=F_g^{1+h}u\), noise drift, posterior and windows | Configuration marginal; full POVM transport remained open |

Review orientation explicitly: \(T_g\psi\) gives the
inverse-pushed configuration law, so the active state with
\(s^g=F_gs\) is \(T_{g^{-1}}\psi\). Check
\(P_g U_t(w)P_g^*=U_t(w\circ g)\), not a window with \(g^{-1}\)
in this convention. The new \(E_g^{(0)}\) is defined by unitary
and outcome pushforward. It is not the old fixed \(E^{(0)}\) and
does not supply physical hardware, all-mode momentum covariance,
spacetime curvature or autonomous gravity.
