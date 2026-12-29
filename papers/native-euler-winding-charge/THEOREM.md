# Native Generalized Euler winding charge: exact prime-cut invariance and minimum phase cost

29 December 2026 IST. [Exact replay](verify.py) · [Certificate](certificate.json).

**Result.** On every zero-free boundary of a disk compactly contained in the Riemann critical strip, the original source has an integer Generalized Euler phase-lift charge. Transferring any finite set of prime factors into the complementary source leaves this charge exactly unchanged. The minimum scalar rotation cost over all holomorphic nonvanishing changes of reference on the filled disk equals the **square of its source-zero count**, with no spectral positivity, random phase, or orthogonal prime-state premise. Reflected positively oriented paths have the same charge, not opposite charges. This establishes a height-independent exact phase-energy gap, distinct from the small fixed comparison strain and the adapted Hardy inverse energy. It does not prove that the off-line charge vanishes.

Inputs: the original completed xi and its functional equation; the already completed cut-complex scalar and quarter turn, [GE1](https://github.com/Parveen117/Publications/blob/72d8da5f85ea3623265fdc9184b1cb2ba363c624/papers/generalized-euler-evolution/THEOREM.md), [native GE/EMK dock, theorem 55](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/bffe9f2049805aea16c02184fa934e97f7b77ffc/theorum/55_generalized_euler_emk_dock_theorem.md), [H258 phase versus lifted return](https://github.com/Parveen117/Publications/blob/0c945f3b50cf64b44e9826d635a087f5b907684b/papers/native-generalized-euler-return/SOURCE_MAP.md), [prime winding geometry #396](https://github.com/Parveen117/Publications/pull/396), [source-mode bridge #397](https://github.com/Parveen117/Publications/pull/397) and [moving recognition gap #398](https://github.com/Parveen117/Publications/pull/398). The argument principle, scalar analytic factorization on a disk, and the Riemann functional equation are standard mathematics. The deductions below do not rely on the proposed Hilbert tensor of independent prime ladders. No proof-assistant or priority claim.

## T1. Exact cut transfer for the unchanged arithmetic source

Write the critical strip as S = {0 < Re s < 1}. The completed source is xi(s) = A(s) zeta(s), A(s) = s(s−1) pi^(−s/2) Gamma(s/2)/2; A is holomorphic and nonzero on S. For any finite prime set P, put

    G_P(s) = product_(p in P) (1 − p^(−s)),
    Q_P(s) = xi(s) G_P(s).

This complementary source is defined by exact analytic multiplication, not by a limit of the Euler product inside the strip. All G_P factors are nonzero on S. Indeed |p^(−s)|<1 and

    log G_P(s) = −sum_(p in P) sum_(k>=1) p^(−ks)/k

is a single-valued holomorphic logarithm, since each series converges locally uniformly for Re s>0. Finite prime-winding innovations satisfy

    Q_(P union {p}) = Q_P (1−p^(−s))       (p not in P),
    d log Q_(P union {p}) − d log Q_P
       = [log(p) p^(−s)/(1−p^(−s))] ds

off the source zeros. For any positively oriented simple piecewise smooth boundary C of a domain compactly contained in S and free of zeros on C, define

    n_C(Q) = (1/(2 pi i)) integral_C Q'/Q ds.

By the argument principle n_C(Q_P)=n_C(xi) is the nonnegative integer count of actual zeros with multiplicity. In particular every finite prime innovation gives precisely zero change in n_C, because its logarithm is single-valued on the filled domain. Removing A or replacing xi by the pole-removed F=(s−1)zeta(s)/s² of #398 does not change the count: their ratios are holomorphic nonvanishing on S. This also follows by integrating the log derivative of the ratio. No uncontinued Euler-product limit in S is claimed.

If Q is a nonvanishing continuously differentiable loop reading, the local scalar change c=dQ/Q has imaginary part d theta. Integrating this differential along the path from a chosen initial branch constructs a continuous phase lift; the end minus the start is 2 pi n_C(Q). This uses the real and imaginary parts of the native cut-complex scalar, not a Hilbert state. Multiplication by a holomorphic nonzero factor on the filled domain changes the phase lift by an exact single-valued boundary increment. Thus the integer is a relative winding charge of the actual source, preserved by this specified class of admissible changes of reference. Arbitrary punctured-domain changes of reference need not preserve it.

## T2. Complementary reflection: charge adds, not cancels

Let r(s)=1−conj(s). From the actual functional equation and reality, xi(r(s))=conj(xi(s)). If C(t), 0<=t<=2 pi, is positively oriented, the reflected curve r(C(t)) is negatively oriented. The lifted phase of xi along that curve equals minus the original lift up to an initial multiple of 2 pi. Its winding along the inherited traversal is therefore −n_C. Reversing the traversal to form the positively oriented reflected boundary C* introduces another minus sign. Consequently

    n_(C*)(xi) = n_C(xi),      n_C(xi) + n_(C*)(xi) = 2 n_C(xi).

By T1 the same identity holds with arbitrary finite prime transfers on either contour. For disjoint right and reflected left domains this counts distinct mirrored modes. Cancellation between a forward contour and the inherited negatively oriented reflected contour is automatic for every permitted mode, including a hypothetical off-line mode; it cannot prove RH. Positive orientation is the necessary convention when counting zero multiplicity.

Negative control: the even real polynomial in w=s−1/2,

    P(w) = [(w−d)^2+g²][(w+d)^2+g²],  0<d<1/2, g>0,

satisfies P(−conj w)=conj P(w) and has four off-axis zeros at ±d±ig. Small disjoint positive circles about reflected upper roots both have charge one. This is a control for inference from reflection alone, not a substitute for xi or a claim of an arithmetic counterexample.

## T3. A source-faithful minimum scalar phase cost quantized exactly

Let D={s=c+R z: |z|<1}, R>0, have its closure inside S and no source zero on its boundary. Let q(z)=Q_P(c+Rz). For any function h holomorphic and nonvanishing on a neighborhood of the closed unit disk write

    v_h(t) = Im [(d/dt)(h(e^(it))q(e^(it))) / (h(e^(it))q(e^(it)))],
    K_h(D) = (1/(2 pi)) integral_0^(2 pi) v_h(t)^2 dt.

The real scalar square here is the rotation-rate square in the circular sector R_EMK²=−I (see T4). This definition does not identify it with the original signed spectral metric or PR #396's summed rank-one reflection cost. It requires no assigned positive spectral moment. Since h has no zeros on the filled disk, its logarithmic derivative has integral zero. T1 gives mean(v_h)=N, N=n_boundaryD(xi). Expand the nonnegative real square:

    K_h(D) = N² + (1/(2 pi)) integral_0^(2 pi) (v_h(t)−N)^2 dt >= N².

In fact the minimum is attained within this class. Let the finite multiset of q's zeros in the disk be a_j with multiplicities m_j; let N=sum m_j. Divide out these factors to obtain a holomorphic nonzero H on a neighborhood of the closed disk (there are no zeros on the boundary):

    q(z) = H(z) product_j (z−a_j)^(m_j).
    h_*(z) = H(z)^−1 product_j (1−conj(a_j) z)^(m_j).

Every factor of h_* is holomorphic and nonzero on a sufficiently small neighborhood of the closed disk since |a_j|<1. On |z|=1, the elementary identity

    (z−a)(1−conj(a) z) = z |z−a|²

yields h_* q = z^N times a strictly positive real boundary function. Hence v_(h_*)=N identically, and

    min_(holomorphic nonvanishing h) K_h(D) = N².           (A)

This is an exact minimum, independent of prime cutoff P, disk radius, location/height, zero displacement, and normalization by a nonzero constant. The factors of h_* reconstruct a reference after the source's zeros are known; this is an existence theorem, not an algorithm for obtaining that reference without source information. Allowing a meromorphic h with poles at the zeros would cancel charge but violate the declared reversible nonzero gauge on the filled disk. Neither the amplitude nor the complete source is discarded by the change q -> hq when h is retained.

For arbitrary simple closed contours parametrized periodically on [0,2 pi], the lower bound K_h>=N² still holds for the same zero-free gauges; attainment (A) is asserted here only for disks and their standard angle parameter. For an off-axis disk in the right substrip, the alternatives are exactly minimum =0 or minimum >=1. If any right zero exists, isolate it by a disk in that substrip and obtain the positive gap. Conversely, if the minimum is <1 for every such disk, all right zeros are absent and the functional equation gives RH. The upper bound needed for this conclusion has not been proved. The gap differs from #398's minimum inverse-energy gap 8 and #397's decreasing spectral weights.

## T3b. Constructive complementary cancellation from the boundary itself

The minimizer of T3 need not be specified by a zero list. Because q is holomorphic and boundary-nonzero, there exists a closed annulus lambda^(-1)<=|z|<=lambda, lambda>1, on which q is defined and nonzero (shrink lambda if necessary). On an open neighborhood of the annulus the source-selected logarithmic change is analytic:

    L(z)=z q'(z)/q(z)=sum_(k in Z) l_k z^k.

The Laurent coefficients are read by contour integrals of L, with l_0=N by T1. Let C bound |L| on the two circles |z|=lambda and |z|=lambda^(-1). Cauchy's integral formula for Laurent coefficients gives |l_k|<=C lambda^(-|k|) for k!=0. In particular the series on |z|=1 is absolutely and uniformly convergent, and

    v_1(t) = Re L(e^(it))
           = N+Re sum_(k>=1) b_k e^(ikt),
    b_k=l_k+conj(l_(-k)).

This is the exact complementary pairing of positive and negative *angular Laurent modes*, not a declaration of orthogonality between arithmetic prime factors. Define the finite source-selected gauge and its full analytic completion by

    g_M(z)=−sum_(k=1)^M b_k z^k/k,     h_M(z)=exp(g_M(z)),
    g_infinity(z)=−sum_(k>=1) b_k z^k/k,   h_infinity=exp(g_infinity).

Each h_M is entire nonzero and h_infinity is holomorphic and nonzero for |z|<lambda by its convergent series and the native scalar exponential law. On the unit circle, the logarithmic change from h_M is z g_M'(z). Thus

    v_(h_M)(t)=N+Re sum_(k>M) b_k e^(ikt).

There is no guessed source positivity or assumed closure here: every nonconstant angular mode is canceled by its explicit complementary Laurent reading. The surviving coefficient is exactly the integer charge. Integrating products of the elementary circular exponentials on [0,2 pi] gives the exact tail identity

    K_(h_M)=N²+(1/2) sum_(k>M)|b_k|².                     (A2)

(The finite sums have zero mixed integrals; uniform convergence justifies passage to the limit.) In particular the explicit error bounds are

    sup_t |v_(h_M)(t)−N| <= 2 C lambda^(−M)/(lambda−1),
    0 <= K_(h_M)−N² <= 2 C² lambda^(−2M)/(lambda²−1).

Here the sums of the geometric tails start at M+1. This is a disk-local exponential convergence theorem, not an assumed uniform all-height or all-scale rate. The minimizing gauge h_infinity is defined directly from the actual source's boundary logarithmic derivative; it does not require knowing the interior zero locations. Its construction assumes only that the chosen boundary is source-nonzero, which is needed to define its phase at all. For the actual F or xi with finite prime transfers the same formula uses their exact analytic logarithmic derivatives; different holomorphic nonzero transfers do not change l_0. No original signed source is replaced by a positive-moment system.

Interpretation: all nonconstant complementary change is exactly removable by holomorphic reversible source gauges, but no such gauge can erase the constant branch-memory charge. On an off-line disk the constructive residual in (A2) converges to zero if and only if the disk is zero-free. This identifies the non-removable part of the local Generalized Euler closure without postulating its vanishing.

## T4. The native exchange law does not cancel an integer lift

In the EMK circular sector take the real generator R with R²=−I, R^dagger=−R. For any nonzero scalar boundary reading q(t)=x(t)+i y(t), its transported rotation is

    T_q(t) = [x(t) I + y(t) R]/sqrt(x(t)^2+y(t)^2).

The positive scalar modulus is earned by the scalar cut square. Direct multiplication gives T_q^dagger T_q=I, det T_q=1, and

    T_q^−1 dT_q/dt = v(t) R,
    v(t) = (x y'−y x')/(x²+y²).

Indeed differentiating x²+y² cancels the identity channel, leaving only the signed rotation channel. This is the exact same v as T3 in the circular subalgebra. In this sense (A) is a minimum native scalar rotation-action theorem, not a new EMK curvature tensor identification. The unwrapped phase memory is the integral of v; loop endpoint T_q(2 pi)=T_q(0) does not imply its integral is zero. Example q(t)=exp(i m t), m any integer, yields T_q^dagger T_q=I, exact endpoint return, and v=m. The native involution and scalar norm preservation are insensitive to that integer.

The GE/EMK dock does prove exchange of the two determinant channels with total invariant, and the algebraic mixed bracket [alpha R,i beta K]=2i alpha beta RK. Those facts do not select the actual analytic source's loop charge. In fact the circular and seam generators R and iK are traceless 2x2 matrices: their exponentials have determinant one (differentiate the determinant along the invertible exponential), and finite products of such transports and their inverses also have determinant one. Their determinant loop has zero winding, even when a scalar channel carries nonzero winding as in the rotation example. Thus a determinant-one return or norm conservation alone cannot be promoted to source closure; an independent faithful scalar/branch reconstruction rule is necessary. No identification of an arbitrary ordered EMK exchange word with q's analytic continuation is assumed.

## T5. The actual arithmetic continuation defect cannot be uniformly removed around a charged contour

On S define the finite uncontinued source xi_P(s)=A(s)/G_P(s), which is holomorphic and nonzero. Its exact source ratio is xi/xi_P=Q_P. If n_C(xi)>0, then for **every** finite prime reference P,

    max_(s in C) |xi(s)/xi_P(s)−1| > 1.                  (B)

Proof: the nonvanishing loop Q_P has nonzero winding. If it avoids the strictly negative real axis, it has a continuous principal argument with no increment and winding zero. Therefore at some boundary s, Q_P(s)=−r with r>0, and |Q_P−1|=1+r. This applies also to any holomorphic nonvanishing reference on the filled domain. In particular no sequence of such references can uniformly reconstruct the actual source *in relative error* on a charged boundary with error eventually <=1. The absolute version follows from the homotopy Q=(1−t)xi+t xi_P: if sup_C |xi_P−xi|<min_C |xi| then the zero counts agree, impossible for a zero-free reference on a charged contour. These inequalities concern the actual source, not an artificial model.

Use the pinned actual Euler-summation contour verifier of #398 (replayed by the attached script) on C0=[2/5,3/5] x i[14,57/4]. It certifies source count one, with no boundary zero. By reflection this is a simple critical-line zero. Hence (B) is an unconditional obstruction on this specific actual contour for every finite prime cut, even though this rectangle does not exclude RH. On C1=[3/4,4/5] x i[141/10,283/20] the same replay gives count zero. The latter does not itself give small relative error. Both cases use the original analytic source and finite arithmetic error enclosures. No new high-height verification and no numerical inference of an all-domain theorem.

This shows precisely why source-free prime-winding closure cannot replace the continued signed Euler source. It is not sufficient to bound a correction in the absolute fixed comparison norm: the continuation ratio must retain its actual local winding. A uniform source-relative estimate <=1 using zero-free references on every boundary compactly within the right substrip would settle RH, by (B) and exhaustion. Such a uniform estimate has not been derived.

## T6. What is removed, what is still needed

The constructive proof cancels every nonconstant angular Laurent mode with an explicit geometric error rate on each zero-free boundary. The proofs remove any need for orthogonal prime-state directions, Hilbert-space normalization as a primitive, and the assumption that complementary reflected phase lifts cancel in positive orientation. They rely on exact scalar change, holomorphic zero-free reference transfers, and already proved properties of xi. The proof never sets the fixed weighted strain E_2 to zero from its inherited upper bound 2e−55, nor assumes the minimum energy is small. In this new cost, an off-axis source charge cannot be continuously diminished below 1 by any admissible disk reference. The actual arithmetic challenge is to establish the **upper** bound <1 on this charge cost (or a source-relative error bound <=1 on every right-domain contour), not to manufacture a positivity premise or exploit the false signed cancellation. RH remains open.

Replay: python -B papers/native-euler-winding-charge/verify.py --check from the repository root. Exact rational scalar/algebraic controls validate winding signs, circular closure with retained charge, the minimizing gauge and complementary Laurent tail formulas, prime-innovation logarithmic derivative and nonzero-factor controls in rational local models, and actual arithmetic contour counts through the source-pinned independent replay. These finite controls do not substitute for the written universal arguments.
