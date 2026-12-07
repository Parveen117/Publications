# QG-H6 source and review map

Read 7 December 2026. The all-mode transport is derived from frozen
mathematical objects; no new source theorem or measured apparatus
is asserted.

| Exact input | Used fact | Boundary |
|---|---|---|
| [LMD material/shift unitaries](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-logarithmic-material-density/THEOREM.md), blob 3d1e7627083a5b9806add989d72b3277c706265f | T2 genuine positive half-density material unitary, Cameron–Martin shift groups, smooth composition on \(H^{1/2}\) | Stone covariance only for smooth shift directions |
| [Common parent](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-lmd-common-parent/THEOREM.md), blob 5ddff0585b20d65ededa07a5acca0f7fcc8c79cd | Countable \(W,E,\kappa_h\), \(u\) and \(v(k)\) Gaussian marginals | Transported family, no pointwise infinite coherent vector |
| [QG-H4](https://github.com/Parveen117/Publications/blob/5bee3fab52d8ee7ebefea2cf0cd882f94acc26fd/papers/native-lmd-material-calibration/THEOREM.md), blob 106f482184c24ed127a15c799cb97ce0f2df177e | Affine \(u^g\), source/noise conditional calibration | New \(g\)-dependent calibration |
| [QG-H5](https://github.com/Parveen117/Publications/blob/34a412d62dc6983be0cee7e4f73aea569722f977/papers/native-lmd-joint-flow/THEOREM.md) | Active state \(P_g=T_{g^{-1}}\), \(v_0\) and physical pulse transport | H6 extends to nonzero \(v(k)\) |

Audit the operator orientation
\(P_gD(L_g^{-1}k)P_g^*=D(k)\), the cotangent outcome rule
\(v^g(k)=v(L_g^{-1}k)\), and the pushed reference covariance.
The conjugate-noise covariance changes with \(g\) and is usually
non-diagonal in old Fourier coordinates. This is a selected POVM
family, not the assertion \(E_g=E\) or a physical apparatus.

The finite-mode [matrix regression](tests/test_all_mode_transport.py)
checks the orientation and transformed covariance with a constant-mode
preserving mixing matrix. It does not prove LMD quasi-invariance or
the infinite countable isometry.
