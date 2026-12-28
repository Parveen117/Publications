# SIC — Śūnya intrinsic convergence and the higher Λ tower

28 December 2026 (IST). Continuation of [PSC](PRIME_SEAM_COHERENCE.md),
[SCS](COMPLEMENTARY_SPLIT.md), [SII](INTRINSIC_REFINEMENT.md) and
[DGT](DIAGONAL_GENERATOR_TRANSPORT.md).

**Status:** Exact transformation of the original integer return
series to a complementary power series, and an unconditional
all-order finite-remainder law for its EMK curvature. Each extra
retained cut increases endpoint regularity by one derivative.
The residual half-power/log singularity is independent of that
integer order. This is an actual prime–Gamma convergence theorem,
not proof of RH or of zero shear. The endpoint is a coordinate
boundary, not an ontological initial or terminal object.

## 1. Source and exact series transformation

Retain the actual canonical-product data, with multiplicities
nu and positive-height grouping (conjugate partners included):

    a=b²>0, Q(s)=xi'(s)/xi(s),
    q(a)=Q(1/2+sqrt(a))/(2 sqrt(a))=sum nu/(a+mu),
    mu=(gamma-i delta)², Re mu>0,
    F=a/(a+mu), G=mu/(a+mu), F+G=1,
    w=nu/[q(a)(a+mu)], c=nu a mu/(a+mu)^3=q(a) w FG.

The inherited finite-height verification and zero count imply
Re mu>0, |Im mu|<=Re mu, sum nu/|a+mu|<=2q(a),
sum |c|<infty, |F|,|G|<1. No new height verification is used.

The uncurved complementary-depth generating function is

    P_a(t)=sum_(n>=0) t^n sum w G^n, |t|<1.

Absolute convergence permits the geometric sum. For real
0<h<=1 (t=1-h), or by local analytic continuation,

    P_a(1-h)=q(a/h)/(h q(a)).                            (1)

Indeed each summand is w/(1-(1-h)G)=nu/[q(a)(a+h mu)].
This is the actual prime–Gamma source at the new anchor a/h,
not a formal identification of sums with different values.

The native Λ wave returns from SDT/DGT are
r_n=sum w T_n(2F-1), with generating function
W_a(z)=1+2 sum_(n>=1)r_n z^n near z=0. The Chebyshev identity

    1+2 sum_(n>=1) T_n(2F-1) z^n
       =(1-z²)/[(1-z)²+4zG]

gives the exact transformation

    W_a(z)=(1+z)/(1-z) P_a(-4z/(1-z)²).                  (2)

Set d=(1+z)/(1-z); then the latter argument is 1-d².
The disk |z|<1 maps under d to Re d>0, and under 1-d²
bijectively onto the complex plane slit along [1,infty).
Thus the ordinary complementary power disk and the complete
Λ wave disk require different analytic domains of the same
generator. In formula (1) the physical cut variable and the
new anchor are linked by the inverse h, not independent ends
of a number line. Formula (2) also agrees with DGT's
Q(1/2+b(1-z)/(1+z))/Q(1/2+b).

The continuation of P_a is meromorphic off t=1, with poles
t=1+a/mu. Distinct nonzero atoms give distinct poles with
nonzero residues, while all poles accumulate only at t=1.
Local normal convergence away from the poles and t=1 follows
from sum nu/|mu|<infty. The Taylor radius at t=0 equals 1:
the disk is regular and the poles accumulate at 1.
Ordinary complementary convergence inside the disk therefore
holds whether or not RH is true. Analyticity on the *whole
slit plane* is equivalent to RH (all poles are real >1 iff
all mu are positive real). Via (2) this is exactly the existing
DGT/CWR wave convergence criterion, not a fresh assumption
or a new proof of that criterion.

## 2. EMK curvature and higher-cut regularity

For each integer m>=0 use the actual SCS curvature bank

    b_(m,n)=sum c F^m G^n,
    C_m(t)=sum_(n>=0) b_(m,n) t^n
          =sum c F^m/(1-tG).

A retained F cut contributes one power of F; successive G
cuts contribute the depth index n. These are the same
actual complementary operators, no new spectral weights.
At t=1 the power series converges absolutely, including its
first m termwise derivatives. To see this, 1-|G| equals

    (a²+2a Re mu) / [|a+mu| (|a+mu|+|mu|)].

Consequently |F|/(1-|G|)=(|a+mu|+|mu|)/(a+2 Re mu)
is uniformly bounded (e.g. by 2 using |mu|<=2 Re mu).
For derivative order ell, summing absolute values gives
ell! sum |c| |F|^m |G|^ell/(1-|G|)^(ell+1).
For ell<=m this is O(sum nu/|mu|) and hence finite.
The derivatives through order m converge uniformly along
the closed real segment 0<=t<=1 by the same bound.

In particular

    C_0(1)=q(a)+a q'(a),
    sum_(n>=0)b_(1,n)=b_(0,0).

The latter also follows from the finite geometric
telescoping law F sum_(n=0)^N G^n=1-G^(N+1) modewise,
with dominated convergence. No assumed sign positivity.

## 3. Exact finite-seam remainder and the half-power law

For h in (0,1), A=a/h and 0<=ell<=m define the finite
endpoint coefficients

    M_(m,ell)=sum c F^(m-ell-1) G^ell
             =C_m^(ell)(1)/ell!.

The apparent F^(-1) at ell=m is allowed by sum nu/|mu|.
Use the elementary finite division identity

    1/(F+hG) = sum_(ell=0)^m (-hG)^ell/F^(ell+1)
               + (-hG)^(m+1)/[F^(m+1)(F+hG)].

Multiplying by cF^m and summing yields exactly

    C_m(1-h)=sum_(ell=0)^m (-h)^ell M_(m,ell)
              +(-1)^(m+1) h^m S_m(A),
    S_m(A)=sum nu G^(m+2)/(A+mu).                        (3)

Every term and the remainder are absolutely convergent.
By telescoping G^(m+2)-1, |G|<1, |A+mu|>=A,

    |S_m(A)-q(A)| <= (m+2)/A sum nu |F|
                  <= 2(m+2)a q(a)/A.                   (4)

This is an explicit exact bound at *each finite seam*, with
no convergence limit necessary to evaluate the error.
It uses the same q as the actual prime–Gamma generator.

For A large on the positive real axis,

    Q(s)=1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
                  -sum_(p,k) log(p)p^(-ks), s>1,
    q(A)= log(sqrt(A)/(2 pi))/(4 sqrt(A)) + O(A^-1).

Use the standard real positive digamma asymptotic
(https://dlmf.nist.gov/5.11.E2) and the absolutely convergent
prime-power sum, exponentially small as s grows. This step
requires neither RH nor an asymptotic count of zeros.
Substituting A=a/h into (3)–(4) gives at fixed a,m

    C_m(1-h) - sum_(ell=0)^m (-h)^ell M_(m,ell)
     = (-1)^(m+1) h^(m+1/2)/(4 sqrt(a))
              log(sqrt(a)/(2 pi sqrt(h))) + O_(a,m)(h^(m+1)).

In particular the remainder divided by
(-1)^(m+1) h^(m+1/2) log(1/h) tends to 1/(8 sqrt(a)).
This nonzero remainder is not O(h^(m+1)): C_m has a finite
mth continuous derivative at the seam but no finite next
one-sided derivative there. Each additional retained F cut
raises the regularity by one integer, preserving the
fractional index 1/2 (with a logarithmic factor).

For the uncurved source (1) instead,
P_a(1-h) ~ (1/(8 sqrt(a)q(a))) h^(-1/2) log(1/h).
Thus the uncurved source diverges as the coordinate seam
closes, while EMK-weighted higher-cut readings converge
and retain a fractional trace of that same source.
The explicit finite error in (4) also gives a quantitative
joint-order regime when m grows with A: relative error is
at most 2(m+2)a q(a)/(A q(A)), tending to zero if
m=o(sqrt(A) log A) for fixed a.

The 1/2 here is an endpoint regularity exponent in the
inherited square-root anchor, not a proof that the real
part beta of every spectral zero equals 1/2. Convergence
along one complementary branch is unconditionally blind
to the nonreal displacement; the full wave/slit geometry
retains that information. This is the exact distinction
between the two forms of convergence.

## 4. Exact replay and negative control

Run python -B verify_intrinsic_convergence.py. It verifies
21 exact polynomial identities after clearing denominators
and compares actual Q-jet partial-fraction readouts with
the exact finite-seam expansion for m=0,...,6 and three
new anchors s=61,121,241, with base s=29. All comparisons
are rigorous rational enclosures of prime powers, Gamma
and omitted tails, not a zero-list replay. The scaled
remainders are positive at the tested parameters and
satisfy (4); no all-parameters positivity follows from
these finite checks.

Simple non-diagonal control: a=1, mu=1+i gives
|F|²=1/5, |G|²=2/5, so F sum G^n=1 converges exactly,
yet |F|+|G|>1 and mu is nonreal. It does not model xi;
it shows why mere convergent geometric repetition cannot
force an on-diagonal generator. The unconditional actual
proofs (1)–(4) already show the same logical distinction.
