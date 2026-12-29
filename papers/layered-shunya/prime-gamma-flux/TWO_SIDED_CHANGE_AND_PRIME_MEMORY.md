# TCM — Two-sided change, retained memory and prime transport

29 December 2026 (IST). Written mathematical development; not a new certificate run or a claim of RH. This note extends the source-faithful comparison carrier of [RPT](RELATIVE_SHUNYA_PRIME_TRANSPORT.md), the [prime change object](PRIME_CHANGE_OBJECT.md), [LTN](../../lambda-tower-necessity/THEOREM.md) and the [cut-topology guide](../../../EMK_CUT_TOPOLOGY.md). It explicitly distinguishes a returned recognition, the retained common channel, positive radial defect and topological charge. No off-critical zero is asserted to exist. No new arithmetic cancellation hypothesis is introduced.

## TCM-1 — Two-sided change is a typed object

Let V be a real or complex inner-product carrier with a specified identification of the two sides. The ordered observation is (u_plus,u_minus) in V⊕V, not its difference. The symbols 0^+,0^- label sides of a cut; they are not new scalar numbers, and a common carrier identification must be declared before adding them. Set

    M=(u_plus+u_minus)/2, D=(u_plus-u_minus)/2.
    u_plus=M+D, u_minus=M-D.
    ||u_plus||²+||u_minus||²=2(||M||²+||D||²).

Proof: expand and cancel the opposite cross terms. The difference map has diagonal kernel {(v,v):v in V}. Thus for finite dim V=d, every linear supplement making D injective must have rank at least d on that kernel; M achieves the bound. In arbitrary V the pair is recovered by the displayed inverse, without a finite-rank claim. For ordered paths one must also keep source IDs, direction and relevant path memory; this identity alone does not reconstruct a path from its endpoints. Forgetting M is many-to-one when V is nonzero, not proof that all native evolution is irreversible.

Example: (1,1) and (2,2) have identical D=0 but different M. The former is not the latter and neither is the empty object. Nonzero common memory is harmless only for targets that factor through D.

## TCM-2 — Geometry: distinguish signed return from radial neutrality

Use exactly RPT-T1's bounded normal comparison generator K, its positive comparison adjoint † and selfadjoint unitary Z with ZKZ=-K. These are inherited RPT hypotheses, not properties assumed for arbitrary cuts. Define A=(K-K†)/2, H=K+K†. Normality gives [A,H]=0, A†=-A and H†=H; conjugation by Z reverses both. Put U(t)=exp(tK), C(t)=U(t)Z, with t a log-scale parameter.

    C(t)^2=I,
    C(t)†C(t)=exp(-tH),
    |C(t)|=exp(-tH/2),
    J(t)=exp(tA)Z,   C(t)=J(t)|C(t)|.

Proof: use Z exp(tK) Z=exp(-tK) and U†U=exp(tH). For the factorization, Z exp(-tH/2)=exp(tH/2)Z. J is selfadjoint and involutive, since Z reverses A. The positive operator factor is unique and invertible. Differentiation gives J'(t)J(t)=A; this is the orientation generator of this particular polar transport, not an identification with a finite SGC generator bank.

For a retained seed x, strip the unitary orientation only in the common comparison frame, recording A and t separately:

    u_plus=exp(-tA)U(t)x=exp(tH/2)x,
    u_minus=exp(tA)U(-t)x=exp(-tH/2)x,
    M=cosh(tH/2)x, D=sinh(tH/2)x,
    ||M||²-||D||²=||x||².

The identity follows by selfadjoint functional calculus and cosh²-sinh²=1. For t≠0, D=0 iff Hx=0 (the real function sinh(tλ/2) vanishes only at λ=0). The cut may be an involution even when H≠0. A signed bilinear invariant, or C²=I, is not positive isometry. Explicit control on R²: K=diag(h,-h), h≠0, Z swaps the coordinates and B has off-diagonal matrix Z. Then U(t)^T Z U(t)=Z, C²=I, A=0 and H=2K≠0. This is a model counterexample to the implication, not an RH counterexample.

By the existing actual RPT criterion, H=0 iff RH. No estimate of a small positive radial defect, vanishing global signed moment, or exact involutivity implies H=0. In particular neither the common channel M nor the unsigned bound should be called an adverse radial residue; the latter is read by D or its squared norm, on this declared carrier.

## TCM-3 — Actual consecutive prime refinements (no model prime weights)

Use the RPT actual arithmetic weight Lambda_vM(n)=log p for n=p^k, zero otherwise. Write psi(X)=sum_{n≤X} Lambda_vM(n). For X≥2,

    P_X(z)=sum_{n≤X} Lambda_vM(n)n^z / psi(X), z real,
    P_X(H) by bounded selfadjoint functional calculus.

These positive finite sums use the existing RPT comparison metric; psi is the exact total mass, not a fitted normalization or an arithmetic sign assumption. For consecutive primes p<q set B=P_q(H)P_p(H)^(-1). P_X is strictly positive on the compact real spectrum of H; B is positive invertible. For every real z>0, every new n in (p,q] has n^z> every old term m^z, and new mass is nonzero (q contributes log q). Hence P_q(z)>P_p(z). For z<0 the inequalities reverse, and z=0 gives equality. Prime powers in (p,q] are included.

Take the ordered sides B^(1/2)x and B^(-1/2)x. Their half-difference D has

    ||D||² = <x,[(B+B^(-1))/2-I]x>/2,
    ||M||² = ||x||²+||D||².

The scalar function sqrt(B(z))-1/sqrt(B(z)) has its unique real zero at z=0; the spectral theorem gives ker D_operator=ker H exactly for EACH consecutive prime refinement. No lower bound uniform in p,q is asserted. A vanishing local defect on a seed faithful to all actual modes would force H=0 by RPT's criterion. Proving that vanishing is still a mathematical obligation; smallness is not enough.

## TCM-4 — An exact unnormalized arithmetic separation

Let I(n)=-mu(n), with mu the ordinary Möbius function. At an actual prime power exponent a=v_p(n)≥2, write n=p^a m, p∤m. In the full Dirichlet convolution (I*Lambda_vM)(n), the possible nonzero terms from this p are k=a and k=a-1. They are I(m) log p and I(pm) log p=-I(m) log p. Terms with k≤a-2 vanish by the square factor. If m is squareful both terms vanish; otherwise the positive and negative masses each equal log p. Their signed sum is zero, while their common absolute mass is log p. The two ordered term IDs (p^a,m) and (p^(a-1),pm) must be retained to recover the pair. This is exact arithmetic, not a fitted cancellation.

At a cutoff X≥2 let K_p=max{k≥1:p^k≤X} for p≤X and Lambda_X(n)=1_{n≤X} Lambda_vM(n). Directly,

    (I*Lambda_X)(n)
      = -I(n) sum_{p|n, p≤X} log p + B_X(n),
    B_X(n) = -sum_{p≤X : v_p(n)=K_p+1} I(n/p^(K_p+1)) log p.

Proof: for a=1 the only term is I(n/p)log p=-I(n)log p, including squareful m. For 2≤a≤K_p both surviving terms are present and cancel; I(n)=0. For a=K_p+1 only k=a-1 remains, giving -I(m)log p. For a>K_p+1 neither survives. Sum over actual p≤X. The formula includes n=1 (both sides zero). Thus truncated boundary memory is precisely the unpaired prime-power channel. Its sign is not generally fixed, and it is not the spectral radial D of TCM-2/3 without a new faithful map. No implication from this local identity to all-scale Möbius square-root cancellation is asserted.

Finite controls: n=12,p=2 gives I(3)log 2 and I(6)log 2, opposite signs. At X=2 only the term k=1 survives and B_2(12)=-log 2. With X=4 the pair cancels. For n=6,X=3 there is no boundary term and the convolution is -I(6)(log 2+log 3). These symbolic checks do not constitute a new CI or executable certificate.

## TCM-5 — Topology and calculus adapters

* Singularity: for an admitted piecewise smooth scalar or tangential process trace, the distributional seam term depends on the jump u_plus-u_minus=2D, not the average M. A common nonzero trace does not create a singular jump. The distributional derivative, bulk curvature and independent topological periods remain separately typed.
* Morphic recognition: D is a quotient observation; M repairs its linear endpoint blindness at minimum rank as in TCM-1. Path distinctions need their own MR-02/MR-04 target-appropriate memory. Ordered histories are not scalar signed sums.
* Recognition seam calculus: pairing the two traces refines the recognition record without replacing the existing cut-projector differential, transition composition or complementary-residue law. The extra coordinate is retained only after the same-carrier identification is justified.
* EMK cut topology: signed return and angular winding are different. For a continuous nonvanishing closed loop z:S¹→C\\{0}, multiplication by a continuous positive scalar function r preserves degree by the nonvanishing homotopy ((1-s)+sr)z. It may change radial size. Conversely a returned endpoint does not determine winding: z_k(θ)=exp(ikθ) has endpoints 1 and degree k for integral k. The positive radial factor and orientation path must be carried separately. No winding charge is defined across a vanished phase without a valid punctured carrier and a chosen loop. No identification of this scalar degree with the full RPT generator is made.
* EMK seam curvature: a flat one-parameter transport square is not positive-metric neutrality. Since U(t+s)=U(t)U(s), the rectangular loop U(t)U(s)U(-t)U(-s)=I even for H≠0. This is compatible with the already-distinct cut-loop, connection, distributional and memory-relative curvature definitions; it does not set every curvature channel to zero.

## TCM-6 — Actual divisibility cut cube and unnormalized signed refinement

Here the cut-cube is constructed directly from the actual source, without an invented sector distribution. This complements the signed prime-correlation and sieve-memory developments [ATC #385](https://github.com/Parveen117/Publications/pull/385) (head 88bfe98af7b55c7fd69a2f588b39a2b70d990131) and [PSM #393](https://github.com/Parveen117/Publications/pull/393) (head d7a36309817ccff8e8141d3ac2f68b0cd6760c92), both still draft at this writing. The following finite identity is independently proved, not dependent on either draft being merged.

For a finite set P of distinct actual primes, define the causal raw source

    F_P(t) = sum_{n≤exp(t), gcd(n,prod P)=1} I(n)/n,
    F_P(t)=0 for t<0; I=-mu.

For S⊆P the actual sector F_(P,S)(t) is the sum of I(n)/n for n≤exp(t) with precisely S as the set of prime divisors of n belonging to P (other primes unrestricted). Let d_S=prod_{p in S}p. Since I(n)=0 for nonsquarefree n, every contributing n in this sector has the unique form d_S m with gcd(m,prod P)=1. Therefore

    F_(P,S)(t)=mu(d_S)/d_S F_P(t-log d_S).

This is an exact partition of the raw source F_empty, retaining actual divisibility labels. No uniform sector weights are imposed. Define the causal delay A_p f(t)=f(t-log p)/p. The delays commute. For a sign pattern T⊆P, use unnormalized cut-cube coefficients

    C_(P,T)=sum_{S⊆P} prod_{p in T} s_p(S) F_(P,S),
    s_p(S)=+1 if p in S, -1 otherwise.

Expanding the product using the actual sector formula gives

    C_(P,T)=(-1)^|T| prod_{p in T}(Iop+A_p)
                       prod_{p in P minus T}(Iop-A_p) F_P,
    C_(P,empty)=F_empty.

Here Iop is the identity operator, not the arithmetic function I(n). Proof: for a prime outside T the absent and present factors are Iop and -A_p; inside T the absent sign is -1 and the present sign +1, giving -Iop and -A_p. Multiply, using commuting delays. Inversion is the finite sign-character orthogonality law: every sector F_(P,S) equals 2^(-|P|) sum_T prod_{p in T}s_p(S) C_(P,T). That inverse coordinate factor is not a normalization of the arithmetic source.

Add the next actual prime q not in P. Splitting each old sector into q-absent and q-present gives F_P=(Iop-A_q)F_(P union q). The inverse on causal functions exists exactly: (Iop-A_q)^(-1)f(t)=sum_{j=0}^{floor(t/log q)}q^(-j)f(t-j log q) for t≥0. Telescoping proves both inverse identities on every finite t, with zero extension for t<0; no limiting assumption is required. Hence

    C_(P union q,T)=C_(P,T)                    for T⊆P,
    C_(P union q,T union q)=-(Iop+A_q)(Iop-A_q)^(-1) C_(P,T).

The old correlations are preserved exactly as old readings of the refined cube, while the new signed interaction has an explicit arithmetic delay transport. This holds for actual consecutive primes and every finite cutoff, including intervening prime powers through the original Möbius source. It is not an assertion that new signed channels vanish. For the first q=2 at t=log 2, the sectors are -1 and +1/2; the old coefficient is -1/2 and the new signed coefficient (present minus absent) is 3/2. A scalar cancellation criterion alone therefore misses the signed interaction channels. Sector labels distinguish divisibility, not the sign of an arbitrary sector sum.

This establishes the concrete arithmetic-to-cut-cube map and refinement law. The remaining bridge is to prove that the actual adverse RPT radial channel is controlled by, or is a faithful image of, these coefficients with sufficient all-depth control. The identity is a new algebraic reading of actual arithmetic, not a new RH bound. In particular a signed moment or old-channel preservation cannot be substituted for that bridge.

## TCM-7 — Separate carried sign memory from newly generated causal innovation

The shared [calculus development 01](https://github.com/Parveen117/Recognition-Kernel-Framework/tree/f4805ed0111539bb09ae3d9fdb4109de677ec115/calculus) derives general multi-cut composition and typed adapters. Its [actual prime CPI-1–4](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/f4805ed0111539bb09ae3d9fdb4109de677ec115/calculus/12-prime-change/CAUSAL_INNOVATION.md) applies TCM-6 without normalizing the signed arithmetic source.

Writing C=C_(P,T), C_new=C_(P union q,T union q), A_q f(t)=f(t-log q)/q, the exact TCM-6 law gives

    C_new=-C+J_q,
    J_q=-2 A_q (Iop-A_q)^(-1) C.

The inverse is pointwise finite: J_q(t)=-2 sum_{k≥1:k log q≤t} q^(-k) C(t-k log q). Therefore J_q=0 before log q. For log q≤t<log q+log 2, just the first delay contributes, and only n=1 contributes to its input. Since I(1)=-1 and all old divisibility labels are absent there,

    J_q(t)=2 (-1)^|T| / q.

This is the exact nonzero first innovation on the actual source for each next prime q. It is not an adverse radial mode. On any finite horizon with causal zero extension, the shift norm on L^p (1≤p≤infinity) is ≤1/q. The finite inverse geometric sums show both the transfer (Iop+A_q)(Iop-A_q)^(-1) and its inverse have norm ≤(q+1)/(q-1), while ||J_q||≤2/(q-1)||C||. Neither the raw new signed channel nor its first innovation is compelled to vanish. No all-depth cancellation or bound on the RPT radial generator follows.

Thus the calculus has identified a compulsory causal arithmetic memory: any proposed arithmetic-to-radial identification must not mistakenly declare this raw innovation identically zero. The faithful radial readout itself and its vanishing remain open. Neither the smallness of a bound nor a returned old signed coefficient supplies that step.

## Remaining questions

TCM-4 is an exact native arithmetic boundary separation, TCM-6 constructs the actual divisibility-sector refinement law, and TCM-3 is an exact radial-defect detector for actual prime mass. The missing step is a source-faithful, all-depth implication from signed arithmetic memory to vanishing D on the actual RPT seed, or a different complete proof of RH. Distinguish these targets rather than equating their vanishing. No positivity theorem, new prime-distribution estimate, external validation, or resolution of RH is claimed here.
