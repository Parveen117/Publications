# Sampling count, response symmetry and a cyclic matrix obstruction

9 December 2026. A self-contained mathematical audit of a proposed Nyquist–Onsager–EMK detector. This is a repository research paper and correction record. The source prototype is engineering software, not a standalone proved paper; patent claim notes and confidential manuscripts are not reproduced here. The exact results below delimit what can be certified before a physical experiment or a signal-sensitive observable is supplied.

## Abstract

Three matrices have different jobs: finite sampling evaluates a signal, a thermodynamic response matrix maps declared forces to fluxes, and a cyclic sample matrix acts on an n-dimensional complex sample carrier. We prove an algebraic count-gap criterion and its nonidentifiability boundary, the symmetric/skew entropy identity, and an exact formula for the normalized cyclic commutator. The last formula is a negative result: with the prescribed shift and root-of-unity diagonal, the score is independent of every nonzero signal vector at fixed sample count. We give explicit frame and aliasing controls and state the missing physical and reconstruction bridges.

## 1. Typed setup

Let B>0 be a *declared* bandwidth in hertz, T>0 a window in seconds, and n>=1 a count of samples. Define N=ceil(2BT)+1 and K_N=max(0,N-n)/N. This is an engineering count diagnostic. A claim of reconstruction must additionally name the signal class, validated bandwidth, exact sampling times, measurement noise, reconstruction map and target observable.

Let V be a real finite-dimensional force space with its declared force/flux pairing. In one chosen dual coordinate frame write J=LX. For a real square response array, L_s=(L+L^T)/2 and L_a=(L-L^T)/2. A scalar K_O=||L_a||_F/(||L_s||_F+epsilon) is a coordinate-dependent skew diagnostic for a stated epsilon>0, not by itself a universal Onsager–Casimir violation test. Physical reciprocity needs microscopic/time-reversal assumptions, variable parity, field reversal and identified force/flux conjugacy. The original [Onsager papers](https://doi.org/10.1103/PhysRev.37.405) derive reciprocal relations from microscopic reversibility under their physical conditions.

For n>=2, let z=(z_0,...,z_(n-1)) in C^n, S e_k=e_(k+1 mod n), P=diag(z_0,...,z_(n-1)), M=P S, omega=exp(2 pi i/n), and Omega e_k=omega^k e_k. Use Frobenius norm. These are sample-carrier matrices; they are neither L nor the typed EMK KIR matrices. Define K_C=||[M,Omega]||_F/||M||_F only when M!=0. The source implementation adds a small denominator constant; the exact unregularized identity is analyzed first.

## 2. The count criterion and its limit

**Theorem N1.** For n,N positive integers, 0<=K_N<1, and K_N=0 if and only if n>=N. Holding N fixed, K_N is nonincreasing in n.

Proof. If n>=N the positive part is zero. If 1<=n<N, K_N=(N-n)/N lies strictly between zero and one and decreases with n. This proves the count statement and nothing about an actual reconstruction operator.

**Finite-window no-go.** For any B>0 and any finite set of n sample times, the space of continuous L2 signals with Fourier support within [-B,B] contains a nonzero signal vanishing at every sample time. To see this, take n+1 distinct translates of a nonzero bandlimited sinc-type L2 function whose Fourier transform is nonzero on (-B,B). Their Fourier transforms are the same nonzero spectral factor times n+1 distinct exponential phases, and those translates are linearly independent. The n evaluation constraints have a nontrivial null vector. Thus even with a correct B, a finite count without an additional finite-dimensional signal model cannot uniquely reconstruct every bandlimited signal from a finite window. This is compatible with classical infinite-lattice sampling results.

A simpler *wrong-bandwidth control* uses two complex tones at f and f+f_s. At times t_j=j/f_s they have identical samples, even though their true bandwidths differ. A falsely declared B may make K_N=0 while the signal is aliased. Neither example denies the value of K_N as a diagnostic under a validated model.

## 3. Response algebra and coordinate boundary

**Theorem N2.** For every real X and real L,

    X^T L X = X^T L_s X,      X^T L_a X = 0.       (1)

Proof. The scalar X^T L_a X equals its transpose X^T L_a^T X= -X^T L_a X, so it vanishes. Positivity of entropy production follows only if L_s is positive semidefinite in the declared physical pairing. This is the finite Onsager split already source-pinned in RKF theorem 05, not a new physical reciprocity law.

Under a force reframe X'=GX and the conjugate flux reframe J'=G^(-T)J, the response equation J=LX implies L'=G^(-T)L G^(-1). This typed congruence preserves X^T J and its quadratic scalar X^T L X; scalar preservation alone would not determine the skew part of L'. The *Frobenius ratio* K_O is invariant under orthogonal reframe but generally not under arbitrary changes of scale. For L=I+J, J=[[0,1],[-1,0]], its ideal epsilon=0 ratio is 1. With G=diag(2,1), the transformed squared ratio is 8/17. Therefore a reported numerical skew score needs units, frame and metric conventions; nonzero skew does not by itself establish physical curvature or dissipative sign.

## 4. Exact cyclic commutator collapse

**Theorem N3.** For every n>=2 and nonzero z,

    ||[M,Omega]||_F^2
       = |1-omega|^2 ||M||_F^2,
    K_C = |1-omega| = 2 sin(pi/n).                 (2)

Proof. On e_k, M e_k=z_(k+1)e_(k+1), with cyclic indices. Hence [M,Omega]e_k=(omega^k-omega^(k+1))z_(k+1)e_(k+1). All factors omega^k have modulus one, including the wraparound because omega^n=1. Summing squared entry moduli gives (2). If z=0, the unregularized ratio is undefined. Adding a denominator epsilon replaces the exact constant by |1-omega| ||M||_F/(||M||_F+epsilon), so only a near-zero scale effect remains.

At fixed n, any two nonzero signal vectors, including different phases and amplitudes, have the same ideal K_C. At n=4 its square is 2. As n grows K_C changes solely because n changes; a fixed threshold can relabel a sample-count change as a supposed curvature change. The commutator is a valid **off-diagonal algebraic carrier**, but its norm in this prescribed normalization is not a signal-sensitive curvature measurement. This finding is a proof obstruction to the prototype's strong interpretation; a redesigned observable and independent physical calibration are open.

## 5. No automatic Nyquist–Onsager identity

**Theorem N4 (no common physical law from these definitions).** These definitions yield no universal equality of K_N, the skew ratio K_O and K_C, or a shared curvature interpretation. Fix B,T,n,z and vary L_a while keeping L_s fixed: K_N and K_C stay fixed while K_O varies. With fixed N, take two distinct counts n>=N and nonzero z: K_N stays zero, whereas K_C=2 sin(pi/n) changes. There is a genuine *count coupling* between K_N and K_C since both depend on n; equation (2) makes it explicit. An RMS fusion of the three numbers is a chosen decision statistic, not a derived physical law or proof of a common curvature.

A relation among sampling, thermodynamic response and EMK transport requires a typed source map that sends actual measurements into the three carriers, a common target, error transfer under reference changes, and an empirical or constitutive calibration. The [RRP-5 equality rule](../refinement-recognition-proof/ORDERED_EQUALITY_THEOREM.md) cannot lift a zero reading through a nonseparating observer. The public [EMK tensor calculus R7](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/EMK_TENSOR_CALCULUS_R7.md) supplies typed vector/dual transport, and [RKF factorization 12](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/thermodynamics/lambda_geometry/12_admissible_factorization_and_primitivity.md) supplies complete-state ordered product and memory. Neither source identifies the signal matrix M with a thermodynamic L.

## 6. Stress test of the Vault winding and one-form claims

The original private Vault Nyquist–Onsager manuscript at `Parveen117/EMK-UGD-Provisional-Vault@55294a55e9bad98c3c8e4a6b9ec86be3d6c5b478` motivates two additional exact tests. The full [source audit](VAULT_AUDIT.md) records the claim map without transferring that private LaTeX or PCT material.

**Theorem N5 (polar winding and diagonalizability counterexample).** In the manuscript's monic degree-three example `p(z)=z^3+9/10`, all three roots lie strictly inside the unit circle, so the argument-principle winding is `W=3`. At the three cube roots of unity every sample is `19/10`; hence `M=(19/10)S`, and its polar unitary is the three-cycle `U=S`. The eigenvalues of `S` are `1,exp(2πi/3),exp(-2πi/3)`; their principal logarithms sum to zero. Therefore `(2πi)^(-1)Tr(log U)=0`, not `W=3`. Other logarithm branches require an independently specified path. Moreover `S` is unitarily diagonalizable even though `n=3<2W+1=7`. This refutes the stated polar trace-log formula and count/diagonalizability equivalence in their admitted example.

The constant polynomial `q(z)=19/10` produces the same three samples but has winding zero. It is **outside** the monic degree-three class, so it witnesses only the missing prior in a broader claim that `M` alone recovers winding. If monic degree `n` is known, `n` distinct samples determine the lower `n` coefficients by interpolation; that prior can permit a different recovery algorithm, but cannot rescue the proposed trace-log formula.

**Theorem N6 (one-form domain obstruction).** On a one-dimensional phase base, the later proposed sampling form `f(θ)dθ` is always closed because `d(f(θ)dθ)=f'(θ)dθ∧dθ=0`. Equal samples of the distinct modes `1` and `exp(iNθ)` at `N` equally spaced phases show that closedness does not test aliasing. For a variable response matrix, even pointwise symmetry need not close its response form: with `X=(x,y)`, `L(X)=diag(y,0)`, the form is `xy dx` and its exterior derivative is `-x dx∧dy`. The equivalence between closed response form and symmetric `L` holds for constant `L` on the declared force chart, not for every variable constitutive law. These counterexamples block a universal closed-form Nyquist–Onsager equivalence without a new typed construction.

## 7. Certification and next measurements

| Claim | Status |
| --- | --- |
| N1–N4 scoped count, response and matrix results; N5–N6 Vault stress tests | Written proofs and counterexamples under displayed hypotheses |
| Exact finite examples, scale/frame and aliasing controls | Computationally calibrated by verify.py and CERTIFICATE.json |
| Root prototype engine test coverage | Its root engine is not included in its package pytest tests at the pinned source commit; no inherited CI certificate |
| Universal reconstruction from finite count; physical Onsager–Casimir violation; signal-sensitive K_C; cross-carrier curvature identity | Not established |
| Experimental confirmation, hardware or biological signal performance | Not supplied |

A future physical test must preregister force/flux units and reversal parities, independently measured L and B, sampling times and noise, a signal-sensitive revised observable, target error margins and independent out-of-sample controls. The present finite certificate does not claim those observations.

Source lineage: the private Vault Nyquist–Onsager manuscript at commit 55294a55e9bad98c3c8e4a6b9ec86be3d6c5b478 is audited in VAULT_AUDIT.md; the authorized internal nyquist-provisional prototype at commit 420abca37d8f32c5ef61377397af4bc704a0b469 (THEORY.md, the root matrix engine, and its finite generated experiment reports) motivated the audit; no patent claim notes or confidential manuscript text is reproduced. Public dependencies are RKF theorem 05 at 744ec1882d65a32f15fb732109c9f8c42350640b, Extra Ideas R7 at 9b1eaed871e158ad867e6e35bf89ec7744e8ccf7 and Publications native thermodynamic curvature at 4d7c40d61a1fea0d0ccc9844f82eff6171a17c3f. The paper and verifier below are self-contained for public review.
