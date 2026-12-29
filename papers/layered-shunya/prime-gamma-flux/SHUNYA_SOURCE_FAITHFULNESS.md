# SSFT-T1–7 — Śūnya source-faithfulness: complementary recognition completion and polynomial recovery decoder

29 December 2026 (IST). Continuation of SCRE-T1–7, Publications PR #375
at exact predecessor `b2c3869c554dd8fe3276b9753b9f666d66a3c146`.
We prove an exact source-faithful complementary memory completion,
an all-depth polynomial decoding cost for actual source rows to prescribed
absolute error from fixed order-one curvature input rows, and exact
infinite reconstruction of the original moment source. This is not a
polynomial bound on the magnitude of those input rows. In fact the
remaining input/aggregate bound is RH-equivalent. We isolate the
missing cancellation in the complementary memory itself. No RH claim.

## 0. Retained source and theorem dependencies

Use ACT, SCRE, SVC, [SCS complementary conserved essence](COMPLEMENTARY_SPLIT.md)
(the exact retained two-branch readout and variation defect),
[SCR complementary residue](COMPLEMENTARY_RESIDUE.md) (orientations and
non-erasure), RKF T28 §§3–6,11 and T54 §§2–4 at the same pin as SVC/SCRE,
[entropic gates Prop. 1](../../entropy-gates/THEOREM.md), and LTN/EMK's
commutator identity `-Omega^2=4y(1-y)I` from ACT. RKF pins:
[T28](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/28_recognition_complete_finite_to_infinite_cut_theorem.md),
[T54](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/2d93a432fa170a5c3d7d4db54ce8b7355c10ccec/theorum/54_infinite_face_recognition_completion_theorem.md).
The common carrier, memory split, tail and distinction between decoder
norm and readout norm are specified below. No assumption of positivity
of the signed infinite original source, no physical selection axiom.

At actual a=3249/4, use the unchanged prime–Gamma/xi source

    mu=(gamma-i delta)^2, delta=Re rho-1/2,
    y=a/(a+mu), w=nu_mu/[q(a)(a+mu)], L_a[p]=sum_mu w p(y),
    v=y(1-y), lambda_mu=w_mu v_mu, K=4v, G=1-K=(1-2y)^2.

Multiplicity nu_mu, conjugate partners and actual nonzero weights
are retained exactly. Sum|w|<=2; y,1-y,K are nonzero; |y|,|1-y|<1;
q(a)>1/100; s_0=L_a[v] in (0.115,0.116).
Write C=sum|lambda|<=1/4+A, with ACT high-tail bound

    T=3*10^12, A=400a(10+1/9)/T^3 < 1.3e-31,
    d=4a/T^2, |K|<=d on gamma>T,
    M_mu=|y|+|1-y|, M=sup M_mu.

Low gamma<=T modes verified on the line by the imported Platt--Trudgian
theorem; high |delta|<1/2, Re mu>0. SCRE certifies at this exact anchor
`|K|<=kappa=1-10^-7` on all actual support. No new zero verification.
The actual ILC 16-moment and q interval archive has SHA-256
`1affc1af472425ebaeffbbdb2c637871bb8227494785d2b7d99b08c1455d186d`;
the interval extract SHA-256 is
`efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d`.
Use B_(n,k)^[m]=binom(n,k)L_a[vK^m y^k(1-y)^(n-k)] and
W_n^[m]=sum_k |B_(n,k)^[m]|. All row readouts are real by conjugation.

## SSFT-T1. Exact EMK complementary curvature contraction on the actual source

SCS's conserved linear essence applied to the squared EMK factor is

    K+G=1;   K=4y(1-y),  G=(1-2y)^2.                (1)

Unlike replacing the original source by K^m, retain both channels.
Put kappa_mu=|K_mu|=k, r_mu=|G_mu|=r; do not confuse scalar k here
with a row index. We prove the following simultaneous modewise bounds:

    0<k<1, 0<r<1,
    1-r >= k/2,
    r M_mu <= 1.                                  (2)

For low modes K real positive, K<1 by SCRE, G=1-K, M_mu=1.
For high modes, k<=d<1/4. The phase of K=4a mu/(a+mu)^2 lies
between minus arg mu and arg mu since arg(a+mu) lies between 0
and arg mu. Hence |arg K|<=|arg mu|=2 arctan(|delta|/gamma)<1/T.
Therefore Re K>=k(1-1/(2T^2))>=3k/4, and

    r^2=1-2Re K+k^2 <= 1-5k/4 <1,
    1-r=(2Re K-k^2)/(1+r) >= 5k/8 >= k/2.

K cannot equal 1 by SCRE, so r>0. The ACT amplification formula gives

    M_mu^2-1 = 4a delta^2/|a+mu|^2
             = k delta^2/|mu| <= k/(4T^2).

Thus M_mu-1<k/2, and r M_mu<=(1-k/2)(1+k/2)<=1.
This proves (2) without RH. This damping comparison is new and
uses the *complementary* squared EMK channel, not the ACT K^m
attenuation alone. No complex curvature is falsely assumed positive.

## SSFT-T2. Both orientations of exact complementary memory; actual entropic cost

For either ordered pair (H,F)=(K,G) or (G,K) define the residual
lambda F^J and released memory packets lambda H F^j, 0<=j<J.
The pointwise telescoping identity is

    lambda = lambda F^J + sum_(j=0)^(J-1) lambda H F^j.  (3)

It preserves every source mode, every phase and every bounded
polynomial readout, including actual curvature spread. For (H,F)=(G,K)
this is precisely the complementary memory missing from SCRE's K^m
retained diagonal. For (K,G) it is the reverse complementary orientation.

Absolute norm of the *entire* memory on the spectral carrier is
finite in either orientation. Indeed for (K,G), k/(1-r)<=2 by (2).
For (G,K), r/(1-k)=1 on low modes and <=(1+k)/(1-k)<=5/3 on high.
Thus in both cases

    sum_(j>=0) sum_mu |lambda H F^j| <= 2C.         (4)

The signed pointwise sum equals lambda because |F|<1. The source
curvature moments s_l=L_a[vK^l] (l=0,1,2) are recovered exactly;
for example in the (G,K) orientation,

    s_l=s_(J+l)+sum_(j<J)(s_(j+l)-s_(j+l+1)).       (5)

The archive proves normalized original spread
(s_0 s_2-s_1^2)/s_0^2>3/50 (SCRE). Formula (5) preserves that spread
instead of replacing K by a single selected maximum. It applies
termwise to all higher polynomials, not just these three moments.

**Spectral entropic preservation with a quantified actual defect.**
Before a release, mass lambda F^j splits as u=lambda F^j H and
z=lambda F^(j+1). Its exact modulus loss is

    ell_(mu,j)=|u|+|z|-|u+z|
              = |lambda| |F|^j (k+r-1) >=0.

Use the entropic gate Lagrange comparison in its Hermitian two-coordinate
version: for R=|u|+|z|>0 take Y=(sqrt|u|,sqrt|z|),
C=(conj(u)/sqrt|u|,conj(z)/sqrt|z|)/sqrt R (zero components set to zero).
Then ||C||=1, C*Y=(u+z)/sqrt R, and the nonnegative squared reserve is

    E_(mu,j)=R-|u+z|^2/R = ell_(mu,j)(1+|u+z|/R),
    ell_(mu,j)<=E_(mu,j)<=2ell_(mu,j).

This is exactly the Gram identity, with moduli; no thermodynamic
interpretation or physical entropy unit is assumed. Low modes have
zero reserve since K,G positive real. For high modes,

    k+r-1 = [2(k-Re K)]/(r+1-k)
            <= (4/3) k/T^2,

using r+1-k>=1-k>=3/4. Divide by 1-r>=k/2 or 1-k>=3/4, respectively,
to sum all geometric releases. In either orientation the total
modulus loss per high mode is <=3|lambda|/T^2. Consequently the total
unnormalized spectral entropic reserve obeys the rigorous all-depth
actual bound

    0 <= E_spec=sum_(mu,j) E_(mu,j)
           <= 6A/T^2 < 9e-56.                       (6)

This finite source-faithful spectral budget is unconditional. Its
**zero condition** is exact: E_spec=0 iff RH. To prove necessity,
any hypothetical off-line mode must be high (imported verification),
and its Im mu=-2gamma delta is nonzero. The identity

    Im K=4a Im mu (a^2-|mu|^2)/|a+mu|^4

then gives Im K!=0 since |mu|>=gamma^2>a. Strict triangle inequality
implies k+r>1, so even its first reserve is strictly positive.
Conversely RH gives every K,G positive real and every reserve zero.
No sum of complex signed residues is being set to zero by this
argument. Tiny positive bound (6) is not equality. Also (6) is a
**spectral-mode** reserve before aggregating source words; it is
not SVC's per-depth aggregate entropic loss. T7 separates them.

## SSFT-T3. Recognition-complete common carrier with original-source readout faithfulness

Use the reverse orientation (H,F)=(K,G). Let
W_{j,mu}=lambda_mu K_mu G_mu^j and define the fixed Hilbert carrier
H=ell^2 of the countable pairs (j,mu). The actual scalar source lift Z
has components sqrt|W_{j,mu}|, which belong to H by (4).
For p bounded on the actual spectral support, define the diagonal
operator D_p with entries phase(W_{j,mu}) p(y_mu) (phase zero if
W=0). Then ||D_p||<=sup_mu |p(y_mu)| and, using the convention
conjugate-linear first slot,

    <Z,D_p Z>=sum_(j,mu) W_{j,mu} p(y_mu)
             = L_a[v p].                            (7)

Equality holds by absolute convergence and (3). Thus the full source
readout is retained, not a tilted finite-mode approximation. This
includes real polynomials, complex phase readouts at finite depth,
and any bounded function on the fixed support. The original unweighted
source L_a itself is reconstructed in T6 using c_1 and conserved mass.

Let P_J select j<J and Q_J=I-P_J. The accepted and memory lifts of a
scalar t are t P_J Z and t Q_J Z. The residual row is fixed by (3),
not an independently chosen correction:

    <Q_J Z,D_p Q_J Z>=sum_mu lambda_mu G_mu^J p(y_mu).

Define R_J=sum_mu |lambda_mu| r_mu^J. By (2), |K|=4|v| and sum|w|<=2,

    sum_(J>=0) R_J = sum_mu |lambda_mu|/(1-r_mu)
                    <= (1/2) sum|w| <= 1.           (8)

Also R_J is decreasing and R_J<=1/(J+1). The complete positive lift
tail satisfies `||Q_J Z||^2 <= 2R_J`, thus tends to zero and its
squared norms are summable. On the same fixed carrier Y_J=P_J Z -> Z
and memory M_J=Q_J Z ->0 in operator norm as maps from the scalar
core; the Cauchy error is <=sqrt(2/(J+1)), with fixed coordinate
identification (zero transport holonomy). For J>=1 the recognized
floor is ||P_1 Z||^2>0. T28 §5 applies to these scalar channels on
this common carrier, and (8) gives the T54-type summable *mass* tail.
We do not assert summability of the square-root norms from (8).
The T28 signed norm form is the declared lift form, not the complex
arithmetic readout D_p; faithfulness of the latter is independently
proved by (7). No target-rank bound for the original-Weil core is
claimed. The scalar source readout and the cut-memory channels are
typed separately. In the forward orientation the analogous tail
is geometric by SCRE's strict kappa<1.

This completes the original curvature source in a specified spectral
carrier, with preserved readout, not merely the K_* tilted law of SCRE.
It does not establish a uniform Bernstein-row readout operator norm
as n varies: that is the subsequent aggregation question.

## SSFT-T4. Polynomial-cost all-depth curvature recovery with a certified actual tail

For n,j>=0 define the memory row

    D_(n,k,j)=binom(n,k)L_a[v K G^j y^k(1-y)^(n-k)].

Use G^j=[(1-y)-y]^(2j). Exact expansion gives, for k=0,...,n,

    D_(n,k,j) = sum_(ell=0)^(2j) (-1)^ell
      [binom(n,k) binom(2j,ell)/binom(n+2j,k+ell)]
                      B_(n+2j,k+ell)^[1].           (9)

Denote the matrix in (9) by T_(n,j). Vandermonde proves every
absolute column sum equals one: for column t, sum_k
binom(n,k)binom(2j,t-k)/binom(n+2j,t)=1. Thus its exact induced l1
norm is one (any coordinate unit vector attains it). There is
no ill-conditioned K^-m pointwise inverse and no order-zero input.
From (3), the original entire curvature row is

    B_n^[0] = sum_(j=0)^(J-1) T_(n,j) B_(n+2j)^[1] + E_(n,J),
    E_(n,J,k)=binom(n,k)L_a[v G^J y^k(1-y)^(n-k)].  (10)

The modewise comparison (2) gives an actual uniform residual bound,
not just a coefficientwise analytic statement. For J>=n,

    ||E_(n,J)||_1 <= sum_mu |lambda_mu| r_mu^J M_mu^n
                  <= R_(J-n) <= 1/(J-n+1).         (11)

More generally for each fixed n the sum of all memory row norms is
finite by (4) multiplied by M^n. Thus J->infinity is an exact l1
reconstruction for every n. The finite formula (10) is exact with
the displayed residual; (11) is an outward absolute truncation
bound for all n, independently of RH or any new enumeration of zeros.

For any requested error eps>0 choose J=n+ceil(1/eps) with exact
input rows. The reconstruction error is strictly below eps.
If the supplied j-th row has l1 error eta_j, then

    ||B_n^[0]-sum_(j<J) T_(n,j) Bhat_(n+2j)^[1]||_1
       <= 1/(J-n+1)+sum_(j<J) eta_j.               (12)

The concatenated-input l1 decoder norm is exactly one; relative to
the maximum input-row l1 norm it is at most J. To get total error
<eps with noisy inputs, take J=n+ceil(2/eps) and eta_j<=eps/(2J).
It reads J rows, J(n+J) scalar coefficients, maximum degree
n+2J-2; direct summation takes O((n+1)J^2) rational arithmetic
operations after the binomial factors are generated. Therefore the
**decoder, number of input coefficients and absolute error budget**
are polynomial in n and 1/eps. This is an actual source-faithful
polynomial recovery cost, in the specified data-access and norm sense.
It is not a bound on input magnitudes or the bit complexity of
arithmetically generating those input rows. Source values may be
specified by exact arithmetic germs/intervals; the theorem does not
magically evaluate an unbounded-depth jet at unit cost.

Unlike SCRE-T3's disproved raw moving-diagonal relative recovery,
(9) uses fixed order-one input rows and full complementary memory.
Those rows have not been bounded at all depths. The normalization
of SCRE has not been silently substituted for the actual source.

## SSFT-T5. Complementary memory contains exactly the missing growth

In the forward orientation (H,F)=(G,K), ACT's retained diagonal
is B_n^[m(n)], and the complementary row is identically

    U_n = sum_(j<m(n)) binom(n,k)L_a[v G K^j y^k(1-y)^(n-k)]
        = B_n^[0]-B_n^[m(n)]                         (13)

(componentwise in k). Its raw spectral packet norm is summable by
T2, and the retained diagonal is unconditionally bounded by ACT.
Nevertheless from (13) and ACT's fixed-order spectral theorem,

    limsup_(n->infty) (1+||U_n||_1)^(1/n)= M.        (14)

Upper bound by triangle and ACT; lower bound when M>1 follows
because the difference from original W_n^[0] is at most the bounded
retained row, and when M=1 the additive 1 gives the lower rate.
Thus the source-faithful memory does not suppress the original
aggregate amplification merely by being complete in spectral mass.

This is true even of the *first* forward memory row

    U_(n,k,0) = binom(n,k)L_a[v G y^k(1-y)^(n-k)].

All lambda G weights are absolutely summable and nonzero (SCRE
K!=1). For any hypothetical mode with M_mu>1, align the phases of
1-y and z y for a unit z!=1. The generating germ of the phase row
is sum_mu lambda G/[1-t(1+(z-1)y_mu)]. Distinct y give distinct
poles, the sole accumulation of the phase points is 1, and at an
isolated pole in |t|<1 its nonzero residue cannot cancel. The
same Cauchy--Hadamard argument as ACT-T3 yields

    limsup (1+||U_(n,.,0)||_1)^(1/n)=M.             (15)

For M=1 use the constant 1 for the lower bound. No off-line zero is
asserted to exist. Formula (15) proves that assigning the hidden
channel to a stable arithmetic norm is exactly as difficult as the
original fixed-order gate; it is not an extra independent problem.

## SSFT-T6. Exact full original moment-source reconstruction, not only curvature

Let the original unweighted SVC row be
`omega_(n,j)=binom(n,j)L_a[y^j(1-y)^(n-j)]`, with c_0=1 and
c_1=L_a[y] fixed at the anchor. For n>=2, SVC's curvature identity
gives for k=0,...,n-2,

    omega_(n,k+1) = h_(n,k) B_(n-2,k)^[0],
    h_(n,k)=n(n-1)/[(k+1)(n-k-1)].                 (16)

It remains to preserve the two boundary components, not throw them
away. Exact total and first factorial moment identities imply

    omega_(n,n) = c_1 - sum_(j=1)^(n-1) (j/n) omega_(n,j),
    omega_(n,0) = 1-c_1 - sum_(j=1)^(n-1) (1-j/n) omega_(n,j).
                                                            (17)

Proof: sum omega=1 and sum j omega/n=c_1 by Bernstein's binomial
identity. Thus one retained original scalar plus the full recovered
curvature row determines every original source coefficient exactly.
The affine linear part for each curvature input k has one positive
interior coefficient h and two negative endpoint coefficients whose
absolute sum is h. Since max h=n at either edge, its exact induced
l1 norm is **2n**. The c_1 error contributes twice its absolute
amount, as (17) shows. These are sharp norms on the coordinate
space. n=0,1 are recovered directly from 1,c_1.

Combining with T4 at N=n-2, for every n>=2 and tolerance eps>0 take
J=N+ceil(4n/eps), eta_j<=eps/(4nJ). With the same c_1 (or its
interval error additionally counted), (12) and (16)-(17) give

    ||omega_n - omegahat_n||_1
       <= 2n [1/(J-N+1)+sum eta_j] < eps.           (18)

Here exact c_1 or a separately budgeted c_1 interval is required;
for nonzero c_1 error choose half eps in the displayed budget and
allocate the other half to twice that error. Thus polynomial
number of fixed order-one curvature coefficients, polynomial
linear decoding gain, and uniform outward additive truncation
recover the **full actual original row**, not merely its aggregate
or a source with K chosen constant. Exact infinite reconstruction
of each row follows as J->infinity with exact inputs. It gives
all original moments c_n=omega_(n,n) and hence the actual original
analytic q germ at the fixed anchor by ILC-T2. The original source
survives this memory completion and decoder. No new external
clock, fitted pole weights, or dropped endpoint terms are used.

## SSFT-T7. Correct aggregate entropic gate and RH status

T2's finite *spectral* reserve (6), the source-faithful completion
(7)-(8), and polynomial decoder (9)-(18) are now proved. The
remaining issue is not existence of the complementary source or
polynomial norm of the decoder. It is bounded aggregate input
material in required signed curvature rows. In particular (10)-(11)
give, with J=n+1, the simple unconditional reduction

    W_n^[0] <= (n+1) max_(0<=j<=n) W_(n+2j)^[1] + 1/2. (19)

If W_d^[1] has a fixed polynomial bound, (19) does give a fixed
polynomial bound on W_n^[0]. But ACT-T3 proves the former is
already equivalent to RH. Conversely RH makes every fixed-order
row positive and its aggregate constant. Thus no uniform aggregate
bound has been smuggled into the definition of the memory.

The *first* forward memory row in T5 is projective in n by y+(1-y)=1
and its signed mass is c=s_0-s_1. The archived moments prove
0.028<c<0.029. Normalize it by c. Its variation V_n^mem starts at
1, is nondecreasing; SVC-T2/T3's exact lost-mass e_n and normalized
entropic reserve E_n^mem apply without assuming a positive row:

    log V_N^mem = sum_(n<N) -log(1-e_n),
    e_n <= E_n^mem <= 2e_n.

By (15), limsup log V_N^mem/N=log M. The exact criterion is

    sum_n E_n^mem < infinity iff RH.                (20)

Indeed summability is equivalent to bounded variation by SVC-T2;
under RH low/actual K,G positive real and the row is nonnegative;
if RH fails (15) prevents bounded variation. In contrast, the
spectral entropic sum E_spec in (6) is always finite and is zero
iff RH. The two are distinct normalizations/carriers, and their
summability cannot be interchanged. This identifies exactly which
source-faithful aggregate entropic bound is missing. Neither an
equilibrium of the recognized diagonal nor completion of its
spectral complement proves the aggregate cancellation. No RH proof.

## Certificate and scope

`python -B verify_shunya_source_faithfulness.py --check` verifies
pinned actual 16-moment source, actual spread and positive memory
mass, exact complementary polynomial identities and full source
endpoint reconstruction, Vandermonde absolute column norms and
row decoder (including actual archived interval evaluations),
exact rational high/low geometry controls (surrogate heights, not
actual zero tests), geometric tail and error budgets, signed
entropic inequalities. Analytic proofs for infinite sums,
operator completion, spectral rate and uniform error appear above.
The certificate is not a finite verification of an infinite RH
criterion. All classical algebraic, Gram, Bernstein, Vandermonde,
analytic and interval methods retain their standard attributions.
