# Prime arithmetic with moving origins and units

29 December 2026 IST. Companion to the [prime innovation estimate](https://github.com/Parveen117/Publications/blob/77941518100390d30c0008bbfd20f337ae44671f/papers/prime-innovation/README.md). This note is self-contained for the block sign theorem. It distinguishes motion of the arithmetic cut from a change of polynomial basis and from changing the underlying metric.

## 1. Arithmetic transport

At a cut A>0 choose a positive log unit l_A. Read an event n by
r_A(n)=log(n/A)/l_A. Then

    r_B(n) = (l_A/l_B) r_A(n) + log(A/B)/l_B.

The translations and ratios compose exactly on any three cuts by substitution. The prime-power ladder of p has step log(p)/l_A. Relative step ratios log(p)/log(q) and equality of events survive any such chart change. The labels p,k and the frame must be retained to recover the Euler weights. In particular resetting an origin does not discard the old winding. This models a moving affine log chart, not every possible change of number system.

## 2. Consecutive block theorem

Fix the actual completed source anchor b=57/2. In the Taylor variable h the spectral parameter is s=1/2+b sqrt(1−h). For the Euler log derivative divided by 2b sqrt(1−h), the term added by n=p^k is

    −w_n g_t(h),    w_n=log(p)n^(−29)/(2b),   t=b log n,
    g_t(h)=exp(t(1−sqrt(1−h)))/sqrt(1−h).

A common positive normalization does not affect signs. Gamma and pole corrections cancel in differences at this same anchor. For a nonempty block of prime powers in increasing order, finite or continuing to infinity, let c_j denote the coefficients of the sum of these signed terms. At any common dimension m≥2 define H=[c_(i+j)], Y=[c_(i+j+1)], Z=H−Y with indices starting at zero. **Each of these three increment forms has a strictly positive and a strictly negative direction.** This holds even for any subselection having a first event, with each event used at most once.

Proof. Write N for the first prime power, a=b log N. Then a≥19 since log 2≥2/3 by integrating 1/x on [1,2] and using the midpoint lower bound. Recover t for each event in its moving chart via t=a+b l_N r_N(n). Choose the common test polynomial P(y)=y−a/4, adapted to this block. Its coordinate y is the formal moment variable, distinct from n. The first coefficients of g_t are

    g0=1, g1=(1+t)/2, g2=(3+3t+t²)/8, g3=(15+15t+6t²+t³)/48.

These follow by Taylor expansion at zero. Set

    Q_j=48 (g_(j+2)−a g_(j+1)/2+a² g_j/16), j=0,1.

For a≤t≤3a/2 we have Q_0≤−a²/4, Q_1≤−a³/4 and Q_1−Q_0≤−a³/4. Here is a finite polynomial certificate for the entire continuum. For each Q with exponent d=2,3,3 respectively, substitute a=18+x and t=a(1+v/(2+2v)). Expand

    −(1+v)^3 (Q+a^d/4).

All coefficients are nonnegative in x,v. The three rational coefficient tables are in [certificate.json](certificate.json), rows indexed by powers of v and columns by powers of x from zero. [verify.py](verify.py) reconstructs each polynomial exactly by interpolation on {0,1,2,3}². Clearing the denominator leaves degree at most three in each variable, so these values determine the full polynomial. Its Newton basis starts at 1 and multiplies by (X−k+1)/k at step k. The endpoint t=3a/2 follows by continuity.

For t≥a≥18 the triangle inequality gives |Q|≤30 t^d. Indeed bound g_j/t^j by g_j(18)/18^j (nonnegative coefficients), use a/t≤1 and for the difference add the Q_0 bound divided by 18 in cubic units. These rational inequalities are also checked by the verifier.

The near region N≤n≤N^(3/2) therefore contributes at most −w_N a^d/4 to each weighted Q sum. In the remote region, divide the absolute contribution by w_N a^d. Since log(p)≤log n, log of the first prime is ≥2/3, and log n≤sqrt(n) (maximize log x/sqrt x), we get the bound

    30 (3/2)^4 N^29 sum_{n>N^(3/2)} n^(−27)
    ≤ 30 (3/2)^4 (27/26) N^(−10) < 1/4.

Indeed the first omitted term plus the integral gives at most L^(−27)+L^(−26)/26 for L=N^(3/2). The last strict inequality already holds at N=2. This proves negativity of all three weighted Q sums, without any assumption on successive prime gaps. Absolute convergence at each fixed order follows from n^(−29) times a fixed polynomial in log n.

Restoring the Euler minus sign makes H(P,P), Y(P,P) positive and Z(P,P) negative. On the constant 1 the signs are reversed because g1>g0>0. Zero padding gives the conclusion at every larger dimension. This is a statement about differences of banks, not the sign of either complete bank.

## 3. What survives a moving number line

At each cut allow a second frame for polynomial readings, z=(y−c)/s with s>0. Let B have columns the coefficients of z^j in the y basis. Its diagonal s^(−j) is nonzero. For any fixed physical form Q and positive comparison G the readings are B' Q B and B' G B. Their generalized minimum Rayleigh quotient is unchanged because B maps the nonzero vectors bijectively. In particular the two signs above persist. Before differencing two readings align their bases using B_old^−1 B_new on old coordinates. For localizing factors keep y=c+s z and 1−y=1−c−s z. Replacing these by z and 1−z changes the question.

If instead one resets G to identity in every frame the measured negative magnitude can vanish spuriously. In the basis 1,y take Q=diag(1,−1) and c=0. The transformed Q is diag(1,−1/s²). With a reset Euclidean norm the negative magnitude tends to zero as s grows, whereas with transported G=diag(1,1/s²) it stays one. Thus moving coordinates alone cannot erase a retained direction. A genuinely changing physical metric would require an independently specified transport law.

Run python -B verify.py --check here. The proof excludes a monotone-increment argument for RH. It neither rules out cancellation in the complete source nor establishes a zero limit for its negative part.
