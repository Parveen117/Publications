# Prime-indexed recognition completion and directional stability

29 December 2026 · Research note · Conditional dependencies stated below

**Result.** Seven Euler terms suffice to preserve two positive order-eight moment matrices at the actual anchor, with exact dyadic lower bounds obtained from the archived intervals. A growing sequence of prime cuts recovers the signed source and exposes a specific missing sign estimate. Exact comparison-metric flatness remains open.

## 1. Two coordinates of a cut

For integer X ≥ 2 take M(X) = lcm(1,...,X). Its p-coordinate has depth floor(log_p X) for p ≤ X, zero otherwise. This is a cofinal refinement of the earlier tower (product of the first N primes)^N, since any fixed modulus eventually divides either tower. At a moving origin u read x−u modulo M(X). Reduction from larger X commutes with the readout and simultaneous translations preserve it. If two integers have identical readings at all depths their difference is divisible by every positive integer and is zero. The Chinese remainder theorem identifies the inverse limit with the product of the p-adic integer rings. Indeed each compatible family gives exactly one compatible residue sequence per prime and conversely CRT combines any finite list. The image of ordinary integers is dense. Most compatible families need not represent ordinary integers.

**Arithmetic interpretation.** The selected prime powers are exactly those dividing M(X). Their labels and ordinary magnitudes are retained. The real Euler weights require extra data beyond a residue coordinate. At X=9, M=2520 and the prime powers are 2,3,4,5,7,8,9. No new prime enumeration is inferred.

## 2. Reciprocal seam and what EMK supplies

The RCS-T2 cost for positive matrices A,B on the same fibre is
(x−u)*A(x−u)+(y−u)*B(y−u). Minimization gives u=(A+B)^−1(Ax+By). Substitution gives the effective form on x−y with matrix
A−A(A+B)^−1 A = (A^−1+B^−1)^−1, by multiplication. Thus a chain of j equal costs A has effective stiffness A/j, additive inverse stiffness j A^−1, and second difference 2A/[j(j²−1)] at j≥2. The reciprocal coordinate is affine. This uses the declared quadratic cost and a common fibre. Unequal actual curvature increments are not assumed identical.

In particular a chain of identity costs has effective norm 1/j even if an independent retained comparison defect is diag(1,−1) at every j. This is a logical control only. To make the EMK step applicable to the Euler data we now construct the two positive forms required by its compression rather than assigning a stiffness to each prime.

## 3. Actual prime–Gamma source and uniform cut error

Use the signed source in SIF and RHS. Write b=57/2, a=b², u=b sqrt(1+z) on the principal branch, s=1/2+u. Define

    q(a(1+z)) = (xi'/xi)(s)/(2u),    q0=q(a)>1/100,
    f(z)=q(a(1+z))/q0 = sum_{j≥0} c_j (−z)^j.

The paired-zero logarithmic derivative gives q(t)=sum_mu nu_mu/(t+mu), with mu=(gamma−i delta)^2 for positive height and delta=Re rho−1/2. This is the inherited paired expansion (pair ±(rho−1/2) in the even completed product). Thus c_j=sum w_mu y_mu^j, y_mu=a/(a+mu), w_mu=nu_mu/[q0(a+mu)]. We use the inherited absolute summability, |y_mu|<1 and conjugate pairing. These moments can be signed. The positive comparison metric uses absolute weights.

Form f_X by retaining in xi'/xi the exact terms

    1/s + 1/(s−1) − log(pi)/2 + digamma(s/2)/2
        − sum_{p^k≤X} log(p) p^(−ks).

Keep the same 2u q0 denominator. The external positive q0 is convenient for bounding errors. Removing it rescales all cut matrices by q0 and preserves signs. This is a cut in the Euler term only. Denote the coefficients in powers of −z by c_j(X).

**Proof of the tail bound.** On |z|≤1/2, Re u≥b/sqrt(2)>20, hence Re s>20. Every omitted von Mangoldt coefficient is at most log n ≤ n. Absolute convergence and integration give

    |f−f_X| ≤ (100/40) sum_{n>X} n^(−19)
            ≤ 5/(36 X^18) < 1/(7 X^18).
    |c_j−c_j(X)| ≤ 2^j/(7 X^18).

The second line is Cauchy's coefficient estimate. The same statement holds for any larger selection containing all these prime powers. This proves stable recovery of each fixed signed moment and even uniform recovery for j≤16 log_2 X. Equality of the full moment germs determines the meromorphic q by uniqueness of continuation, hence its poles and multiplicities. This last step is uniqueness, with no bounded inverse claim for finite noisy data.

## 4. Directional positivity with explicit loss

At dimension m use indices 0≤i,j<m. Set

    Y_m=[c_(i+j+1)],    Z_m=[c_(i+j)−c_(i+j+1)],
    H_m=Y_m+Z_m.

Use suffix X for their cut versions. In coefficient Euclidean norm the errors for Y,Z respectively are bounded by E and 2E where

    E=m 2^(2m−1)/(7 X^18).

Indeed each entry is bounded by the corresponding coefficient estimate and a matrix with entry bound h has norm ≤ mh. This bound covers every direction. The y and 1−y forms control the generalized multiplication operator: if both are positive definite, H is positive definite and T=H^(−1/2) Y H^(−1/2) lies strictly between zero and identity. Nested polynomial spaces use the same H inner product. The seed 1 is cyclic because compressed multiplication takes y^j to y^(j+1) up through degree m−1. These are the finite positivity and cyclicity hypotheses of RCS-T1. Hence the EMK squared-turn compression increment for F(x)=4 arcsin² sqrt(x) is strictly positive for adjacent dimensions up to 7→8, separately within each fixed source. This invokes the prior curvature theorem. The operator there and the signed moment matrices here have different metrics.

**Exact finite certificate.** The repository source_intervals.json is the pinned 16-moment extract, not a fresh computation of xi. For each interval midpoint bank A the script checks positive elimination pivots and computes 1/||A^−1||_infinity, a lower bound for the least eigenvalue by symmetry. Subtract m times the maximum interval radius for Y, twice that for Z, then subtract the cut losses above. These subtractions are justified by the Rayleigh quotient. All operations are rational. At m=8 the lower bounds are

| Form | Full | Every X ≥ 9 |
|---|---:|---:|
| Y | 2^−41 | 2^−42 |
| Z | 2^−39 | 2^−39 |

These are lower bounds in the monomial basis with the common normalization. No claim of minimal cutoff. The method transfers a full-source certificate to cuts using an analytic bound. It does not independently reconstruct the intervals from seven terms.

## 5. A growing prime-cut test for the actual metric

Take m=floor(8 log_2 X). Define

    eta_X=max(0,−lambda_min(Y_m,X),−lambda_min(Z_m,X)).

Then E≤m/(14 X²). Under the above source hypotheses the following are equivalent:

1. The actual comparison defect D=W*W−(W^−1)*W^−1 vanishes.
2. eta_X ≤ m/(7 X²) for all integer X≥2.
3. liminf eta_X = 0.

**Proof.** In RHS-T1 each mode has D eigenvalues ±(r²−r^−2), where r²=((b+delta)²+gamma²)/((b−delta)²+gamma²). Thus D=0 forces delta=0. All y then lie in (0,1) with positive weights, so both full forms are positive semidefinite at every order. The perturbation bound proves 2, which implies 3.

Along a subsequence in 3 every fixed polynomial fits in the increasing dimension by zero padding. Its two cut readings converge to the full readings and have lower bound −eta_X times its squared coefficient norm. Thus both full forms are positive semidefinite on every polynomial. To see the implication without assuming the conclusion, complete polynomials modulo null vectors for H(P,Q)=L(PQ) on real polynomials. The form L(yPQ) lies between zero and H. Cauchy–Schwarz for this positive form makes it well-defined and bounded on the quotient. It represents a positive contraction T, acting on polynomials by multiplication by y. Therefore

    f(z)=<1,(I+zT)^−1 1>

near zero by its moments, with an analytic continuation off the real ray (−infinity,−1]. The actual paired expansion is meromorphic with a nonzero residue at every distinct pole z=−1/y_mu. Absolute summability and y_mu→0 give local normal convergence away from poles. By uniqueness a nonreal pole is impossible. Since Im mu=−2 gamma delta and gamma>0, delta=0 at every mode. Hence D=0. This proves 1 and the equivalence.

**Stronger obstruction.** If D is nonzero, some fixed unit coefficient polynomial has negative full reading −h<0 in one of the forms by the same argument. If its degree is d then every cut with m≥d+1 and 2(d+1)2^(2d+1)/(7X^18)≤h/2 has eta_X≥h/2. A bad direction persists even as the moving cut grows. No sign estimate for that direction follows from coefficient convergence alone. This is a reformulation of the RH obstacle, not its solution.

## 6. Actual unconditional scale of the comparison defect

Import the verified height T0=3×10^12 from Platt–Trudgian. Below it the strain is zero. For gamma>T0 put H=a+gamma²+delta². From the modal formula,

    |d|=8b H |delta|/(H²−4a delta²)
       ≤ 4b/[T0²(1−a/T0^4)] < 1.27×10^−23.

Here |delta|≤1/2 and H≥T0². Normality gives the same bound on ||D|| and hence on the absolute difference of the two squared information norms for every comparison-unit vector. This is inherited finite-height information, independent of the prime-cut positivity computation. It gives no zero certificate or uniform bound for arbitrarily many repeated transports.

## Replay and provenance

Run python verify.py --check here. Only standard-library Python is used. The synthetic negative control has conjugate atoms 1/2 ± i/8 with equal weights. Its centered square is −1/64. The verifier checks rational consequences and finite controls. It does not verify analytical continuation or the imported height by computation.

- [RHS-T1–2, modes and anchor](https://github.com/Parveen117/Publications/blob/2d3732955c69853fda89a4d65b2d606dc6b0ac89/papers/retained-head-strain/THEOREM.md)
- [RCS-T1–2, EMK and reciprocal costs](https://github.com/Parveen117/Publications/blob/8646d35333355e97799fbd9bf920b2ae146a4faa/papers/relational-cut-dynamics/SOURCE_STIFFNESS.md)
- [SIF, signed and comparison metrics](https://github.com/Parveen117/Publications/blob/970f434a161f64b701db47aa35c936f6e2381c09/papers/layered-shunya/prime-gamma-flux/SHUNYA_INFORMATION_FLATNESS.md)
- [Original ILC certificate](https://github.com/Parveen117/Publications/blob/07dc290add2577dd9f95d27d352f4cf00e0c8f70/papers/native-infinite-layer-cut/CERTIFICATE.json)
- [Platt and Trudgian, verified height](https://arxiv.org/abs/2004.09765)
- Conceptual starting points: Foundational (2), §6.4 and Foundational 4, §3. The lcm filtration, cutoff schedule and sign test are choices of this note.
