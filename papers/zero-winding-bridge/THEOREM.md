# Zero-mode winding recognition and complementary metric bridge

29 December 2026 IST · [Exact replay](verify.py) · [Certificate](certificate.json)

**Result.** The original completed Riemann source determines a nonnegative single-prime winding budget E_2 whose vanishing is equivalent to vanishing of the retained EMK strain. In the previously constructed positive comparison metric,

    (8/9)||D e||_*² ≤ E_2 ≤ ||D e||_*².

The Hardy recognition-completion residual also controls a second arithmetic winding budget, with an exact mode-level recognition identity. Finite spectral heads reconstruct the budgets by contour power sums, with uniform analytic tail bounds. No unconditional exact zero is established for either budget.

Inputs: [SIF](https://github.com/Parveen117/Publications/blob/1af0f5d8ae8f1bd6ef89332355115f6da5061f7f/papers/layered-shunya/prime-gamma-flux/SHUNYA_INFORMATION_FLATNESS.md), [RPT](https://github.com/Parveen117/Publications/pull/378), [PGS](https://github.com/Parveen117/Publications/pull/381), [SCI](https://github.com/Parveen117/Publications/blob/1e660c318abdca6deb156518d1fdcd90f3f4b44d/papers/layered-shunya/prime-gamma-flux/SHUNYA_CONSTRUCTIVE_INVERSE.md), [RHS](https://github.com/Parveen117/Publications/blob/2d3732955c69853fda89a4d65b2d606dc6b0ac89/papers/retained-head-strain/THEOREM.md), [prime innovations](https://github.com/Parveen117/Publications/pull/394), [winding geometry](https://github.com/Parveen117/Publications/blob/1b3b18cced86456abbc09e9c603be71951f51f30/papers/prime-winding-geometry/THEOREM.md). SCI and RHS are pinned research commits, some predecessors are not yet merged. For clarity the precise definitions and identities needed from them are stated here. No assumption of all-depth positive signed moments or any new zero-location premise.

## 1. Source-faithful winding recognition

Fix b=57/2, a=b² and q0=q(a)>1/100 as in LTN/SIF/RHS. Let xi(s) be the unchanged completed Riemann source. At each positive-height nontrivial zero rho=1/2+delta+i gamma define

    mu=(gamma−i delta)², y=a/(a+mu), w=nu/(q0(a+mu)),
    H=a+|mu|=a+gamma²+delta².

Here nu is the positive integer multiplicity. Distinct atoms are counted once with their multiplicities. We use the inherited meromorphic Cauchy representation M(z)=sum_mu w/(z−y), absolute summability sum|w|≤2, y→0 and conjugate symmetry. RHS §T4 reconstructs finite spectral heads from the original analytic source using contour power sums; this requires analytic continuation of the source, not a bare prime series in the critical strip.

The inverse at every nonzero pole is explicit:

    mu=a(1/y−1),
    gamma²=(|mu|+Re mu)/2,
    delta²=(|mu|−Re mu)/2,
    delta=−Im mu/(2 gamma),
    nu=a q0 w/y.

The formula follows by expanding mu, using gamma>0. Thus the source-faithful pole and residue uniquely specify the actual positive-height mode and multiplicity. The absolute weights used below are computed from the retained source, and do not change its signed pairing. For each prime p in the winding geometry, the original rho and its reflection 1−conj(rho) have p-winding squared overlap loss

    d_p(delta)=sinh²(delta log p)/sinh²((log p)/2)
              =4 sinh²(delta log p)/(p(1−1/p)²).

Indeed their normalized p-ladder amplitudes have radial factors p^(−1/2−delta) and p^(−1/2+delta) at the same phase. Both lie in the open unit disk since |delta|<1/2. The formula is the exact overlap expansion of two geometric-series states. It is even in delta. The aggregate winding ray loss at cutoff X is

    L_X(delta)=1−product_(p<=X)(1−d_p(delta)).

Consequently the actual mode's winding observation is determined by the original complex pole, including its off-line displacement. It is not an observation of an unrelated independent prime configuration. In particular d_2 alone detects whether the mode lies on the critical line. The normalized local reflection turn is 4 arcsin² sqrt(d_p); its zero criterion agrees with the overlap loss. No eigenvector identification between the two different Hilbert spaces follows merely from this scalar correspondence.

## 2. Exact single-prime comparison to the native EMK strain

In SIF's positive comparison completion on the original modes let W=JZ, e=(1,0), and D=W*W−(W^−1)*W^−1. The normal W has eigenvalues omega and omega^−1, with

    |omega|²=(H+2b delta)/(H−2b delta).
    t=2b delta/H,
    h=log|omega|=artanh(t),
    d_EMK=|omega|²−|omega|^−2=4t/(1−t²).

Since H>2b|delta|, these identities are exact. In RHS the seed e has equal norm components along the two modal eigenvectors, so

    ||D e||_*² = sum_mu |w| d_EMK²
               = sum_mu |w| 64a delta²/[H²(1−t²)²].           (1)

This is the retained-head strain budget; it is computed in the positive comparison norm and not in the signed bilinear source. T1 gives the following direct source-selected relation, valid at every mode, including reflected signs:

    d_p = sinh²((H/(2b)) log(p) tanh(h)) / sinh²((log p)/2).

In particular the single prime p=2 gives a quantitative equivalence without a limiting prime count. By sinh x≥x for x≥0, log 2≥2/3 (midpoint integral of 1/x from 1 to 2), and convexity of sinh on [0,infinity),

    (32/9) delta² ≤ d_2(delta)=8 sinh²(delta log 2) ≤4 delta².

The upper bound follows from sinh(2|delta| u)≤2|delta| sinh u with u=(log 2)/2. Define the winding energy in the retained comparison scale, for any prime p,

    E_p = sum_mu |w| 16a d_p(delta)/[H²(1−t²)²].             (2)

The normalization is determined by the exact ratio in (1); this is an explicit choice of comparison to native strain, not a new independently derived physical metric. From the local inequalities,

    (8/9)||D e||_*² ≤ E_2 ≤ ||D e||_*².                      (3)

This proves the stated quantitative lower bound. All sums converge because (1) does, and for all primes d_p≤4 delta² by the same convexity argument. Each term of (2) is nonnegative. This gives an exact winding interpretation of retained native strain without averaging or eliminating any detected source mode. The inequality is strict for nonflat modes unless |delta|=1/2, excluded here. Since every |w|>0, E_2=0 iff all actual modes are winding-flat iff D=0 iff RH. The numeric comparison includes absolute widths, not only the common zero set.

## 3. Recognition-completion bridge in the original Hardy source

Use SCI's analytic disk source f(z)=(s−1)zeta(s)/s² with z=(s−1)/s, s=1/(1−z). It is bounded analytic in the disk corresponding to Re s>1/2, f(0)=1. Its factorization is f=I O with Blaschke inner I (no singular inner) and O outer, and B=−log I(0)≥0, with I(0)>0 by normalization. The SCI polynomial inverse iterates converge strongly in H² to exp(B) I. Its exact residual is r=1−exp(B) I and

    ||r||²=exp(2B)−1.

We do not claim r=0. The zeros of f within the disk are exactly the actual right-half critical-strip zeros, with multiplicities; the pole at 1 is removed. Gamma and the remaining completed factors introduce no zeros there. Both heights are counted in this section, and left zeros are recovered by the functional equation. The critical-line boundary is not treated as an interior Hardy eigenvalue.

Let K_I=H² orthogonal complement I H², and A=S* restricted to K_I (S is the shift, multiplication by z). K_I is invariant under S*: for any g in K_I, <S*g,Ih>=<g,Izh>=0. At a right zero rho, put z_rho=(rho−1)/rho and k_z(u)=sqrt(1−|z|²)/(1−conj(z)u). Summation of the geometric Taylor series gives ||k_z||=1 and reproduces evaluation. Since I(z)=0, k_z is orthogonal to I H². Its shifted coefficients show A k_z=conj(z) k_z. The following identities hold exactly:

    R_z = 1−||A k_z||² = 1−|z|² = 2 delta/|rho|²,
    M_z = ||(I_op−A)k_z||² = |1−z|² = 1/|rho|²,
    delta = R_z/(2 M_z),
    |<r,k_z>|² = R_z.

Here I_op is the identity, not the inner function I. The last equality uses r(z)=1. Thus the recognized defect and the complementary shift-distance specify the geometric displacement on an actual zero mode without assigning a location from the winding chart. It follows that

    d_p(delta) = sinh²((log p) R_z/(2 M_z))/sinh²((log p)/2).
    (8/9) R_z²/M_z ≤ M_z d_2(delta) ≤ R_z²/M_z ≤ R_z.       (4)

The last step uses 0<2delta<1. In particular the prime winding mismatch is completely decoded from two source recognition readings on the Hardy eigenmode. These are normalizable eigenvectors of the model shift, not necessarily an orthogonal basis. We do not sum mode projections as if they were mutually orthogonal. For multiplicities, the same normalized eigenvector is counted with its actual algebraic zero multiplicity in the scalar ledger; no claim of independent repeated eigenvectors is needed.

Define the second budget

    C_p = sum_(right rho) nu M_z d_p(delta).
    B = sum_(right rho) nu (−log |z|).

The Blaschke product definition gives the latter identity with both signs of height counted. By (4), the same upper convexity for every p, and 1−u<=−log u at 0<u<=1,

    0≤C_p ≤ sum nu R_z ≤2 B=log(1+||r||²).                   (5)

The right-hand sum converges by the actual inner factor. For every finite normalized polynomial inverse trial p(0)=1, the SCI projection minimum gives ||1−f p||²≥||r||². Hence (5) also implies C_p≤log(1+||1−f p||²) using every certified finite inverse trial. This is an a posteriori bound on actual winding strain before the recognition iteration has converged. Also C_2 bounds from below (8/9) sum nu R_z²/M_z. Therefore C_2=0 iff the model complement is absent iff r=0 iff RH. To see the model complement statement, any right zero gives a unit k_z in it and a strictly positive summand. Conversely absence of right zeros gives I constant because the singular inner factor was excluded in the prior source theorem. Left zeros reflect to right zeros. This supplies an exact quantitative bridge from the constructive inverse's retained complementary ledger to the actual winding defect. It does not provide a positive lower bound independent of the displacement of the first off-line zero.

## 4. Finite-head extraction and uniform full-source recovery

For any spectral head gamma≤R whose boundary contains no zero, choose the conjugation-stable pole contours of RHS §T4. Its multiplicity-weighted power sums p_j are recovered by the original M(z) with residue deweighting aq0/y; p0 is its total multiplicity m. For j=1,...,m recover the monic degree m polynomial with these nodes (with multiplicities) using Newton identities, recursively k e_k=sum_(j=1)^k (−1)^(j−1)e_(k−j) p_j, e_0=1. The finite multiset of roots is unique. Applying §1 reconstructs all magnitudes and weights in (2). The known q0 normalization is retained. The same extraction gives the right-half modes for (4) with both heights supplied by conjugation. Exact algebraic Newton reconstruction from exact power sums requires genuine certified contours and source evaluations. No finite noisy moment table is claimed to compute the actual zeros by this alone.

The real-anchor q0 bound can also be certified directly from the actual Euler–Gamma expression, independently of the modal sign. At s=29,

    57 q0 = 1/29+1/28−(log pi)/2+psi(29/2)/2−sum Lambda_vM(n)n^(−29),
    psi(29/2)=−gamma_E−2 log 2+2 sum_(j=0)^13 1/(2j+1).

The second identity follows by Gamma recurrence and duplication, with psi(1)=−gamma_E. Use gamma_E≤1 (the integral comparison for harmonic sums), pi<22/7, log pi<6/5 and log 2<7/10 (both logarithmic bounds follow from the first five positive Taylor terms of the exponential). The omitted Euler contribution is bounded above by sum_(n≥2) n^(−28)≤2^−28+2^−27/27 using Lambda_vM(n)≤log n≤n. Substitution gives the exact rational lower bound

    q0 ≥ [1/29+1/28−3/5+sum_(j=0)^13 1/(2j+1)−6/5
          −2^−28−2^−27/27]/57 >1/100.

The certificate checks this rational inequality. In particular the normalization used to bound the prime winding budget is obtained from the unchanged real Euler–Gamma source.

There is an unconditional quantitative tail even for the countable full-source recovery. Use the earlier height verification T=3·10^12, zero count N(u)≤u log u for u≥T counting positive heights with multiplicity, and |delta|≤1/2. For gamma≤T every d_p and d_EMK is exactly zero. At gamma>T the ratios obey

    |a+mu|≥gamma², H≥gamma², |t|≤b/gamma²,
    1/(1−t²)²≤1/(1−a/R^4)² for gamma>R≥T.

Hence the same comparison supports a whole-cut winding budget

    E_X^wind=sum_mu |w| 16a L_X(delta)/[H²(1−t²)²].

It is nondecreasing in X and its limit is a countable sum over precisely the off-line modes, by the winding theorem's fixed-displacement limit and monotone convergence. It need not equal E_p or the strain budget. Because 0≤L_X≤1 independently of cutoff, for all X≥2, all primes p, and the infinite-cut limit, the contribution from gamma>R is at most

    U(R)=9600a/(1−a/R^4)² · (log R/5+1/25)/R^5.             (6)

Indeed |w|≤100 nu/gamma² and multiply 16a/gamma^4; use gamma^−6 = integral_gamma^infinity 6 u^−7 du and the counting bound, obtaining sum_(gamma>R) nu gamma^−6 ≤6 (log R/5+1/25)/R^5. Here the inherited bound is used at every R≥T; no appeal to verification at R>T. The rational comparison log T<30 follows from e>8/3 and (8/3)^30>T. This yields U(T)<2·10^−55. Thus one numerical tail precision works for every winding depth simultaneously, including the fully reflected observation. The induced energy is an aggregate in the retained source weights, not the largest modal winding angle (which would be pi at infinite cut for any off-line zero).

For the first comparison in (3) no tail assumption was needed beyond the inherited comparison completion. For the lower bound one can use (8/9)(1−a/T^4)² if the denominator in the selection of E_2 is replaced by 1; the certificate verifies this still exceeds 7/8. We keep the exact denominator in (2).

## 5. Limits of the bridge

The above gives actual source-defined recognition and winding geometry at every zero mode, plus controlled approximation of their integrated loss. It is unconditional given the previously established source identities and the imported verified height/count bounds. It does not establish exact winding-flatness for every actual zero. Neither ordinary norm conservation of the winding shifts nor recognition-completion's convergence to its optimal inner factor forces the residual r to vanish. Moreover, an arbitrarily small fixed positive E_2 can correspond to a zero arbitrarily near the critical line at a sufficiently large height. The upper bound 2e−55 cannot be rounded to zero.

The remaining sufficient condition is an independently verified arithmetic cancellation forcing E_2=0 (or C_2=0), or an independently proved completed-source inverse converging to the constant one with preserved source input. The theorem provides a single-prime equivalent budget, a mode-level decoder from the Hardy recognition operator, and a source-tail enclosure for its spectral version. The winding geometry alone has no zero selector; it distinguishes both reflected rays at every off-line argument, including nonzeros. No analytic off-line exclusion follows from phase change or from eigenvectors of the model contraction without its actual inner factor being shown constant.

## Replay

Run python -B verify.py --check in this directory. The rational certificate checks the algebraic identities and bounds using rational surrogate modes (explicitly not zeta zeros), the exact recovery of moments of a synthetic pole head with multiplicities by Newton identities, the model-shift recovery identities, and uniform tail constants through the imported T. It does not rerun the height computation, infer a global zero condition from a finite bank, or numerically evaluate unknown actual zero modes.
