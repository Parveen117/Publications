# QG-H3 dependency and review map

Read at 7 December 2026. Written continuation in Publications; exact
source revisions are pinned below.

| Input | Use | Boundary |
|---|---|---|
| [LMD common parent](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-lmd-common-parent/THEOREM.md), blob 5ddff0585b20d65ededa07a5acca0f7fcc8c79cd | Gaussian \(u\) covariance, Wick martingale, common parent and physical pulse | Selected LMD carrier |
| [QG-H1](https://github.com/Parveen117/Publications/blob/a3fa072c53b08a92cff0854259584c92e1c7f85c/papers/native-lmd-harmonic-readout/THEOREM.md), blob 5000c6c59e19f3f9296ad1821f33f85a2b095d12 | Bounded raw ratio | Its denominator is random and cannot be omitted |
| [QG-H2](https://github.com/Parveen117/Publications/blob/941bffd8b5766e0ad8f5ca51f83812525538c152/papers/native-lmd-joint-response/THEOREM.md) | Actual joint pulse response, posterior \(L_*\) and exact raw cross expression | H3 bounds, but does not exactly evaluate, the raw coefficient |
| [Circular exact joint law](https://github.com/Parveen117/Publications/blob/c5b69452d554cbaa25db0895a0479b438b24d903/papers/native-lmd-nonuniform-pulse-solver/EXACT_JOINT_LAW.md), blob 0728aa8d80cef49805a176997247f931b118d4e7 | \(I_1(r)\) and inverse-mass moments | Chhaibi–Najnudel source law; no new probability theorem claimed |
| [Gaussian chaos hypercontractivity](https://doi.org/10.1214/22-EJP847), Equation (2.3), Electron. J. Probab. 27 (2022), article 120 | \(\|F_m\|_4\le3^{m/2}\|F_m\|_2\) | Standard established estimate applied to the finite Wick chaoses |

Review (H3.3) by checking the shared-field cross covariance \(hK\), the
centred mass fourth-norm estimate at \(q=1/2\), and the gamma negative
fourth moment. The interval in (H3.5) is a sufficient *proof interval*,
not a universal physical cutoff. No full-range sign, calibrated
gravity signal or numerical certification is implied.

The [finite cutoff test](tests/test_cross_response.py) checks a one-mode
Gaussian quadrature against an independent cross-kernel integral and
the raw mass denominator. It is a model regression, not a proof of
the infinite Fourier limit or an experimental measurement.
