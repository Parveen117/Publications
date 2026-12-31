# Śūnya Mixed Moment Cancellation (SMMC-1–8): actual folded integrals and higher-order recognition

31 December 2026 IST. Additive continuation of
[PR #434](https://github.com/Monty-Dabas/Publications/pull/434),
pinned head `a088ae6a1ddb17be641094da145690db222c83dd`.
RH and signed radial source closure remain OPEN. No new foundational assumptions.

**Result.** The nonholomorphic radial moment has an exact reconstruction
from the actual prime–Gamma entire product by an angular mean/Mellin
transform, or a real-axis Lambda fold integral with a certified
one-sided error in which all real atoms cancel exactly. A special
two-power fold has an exact absolute imaginary-displacement integral,
with no line contribution. At fixed anchor, nonzero mixed variance
has an exact adjacent-power asymptotic and identifiable dominant
off-real multiplicity. For scaled anchor variation, all alternating
derivative signs through an enormous inherited-height-dependent finite
order are unconditional; any off-line pair forces BOTH signs infinitely
often at higher orders by its nonreal double poles. These are
new analytic readouts and an exact higher-order obstruction,
not proof of vanishing of the actual mixed moment.

## 0. Frozen actual source and separate parameters

Use [SREX](../shunya-relational-exactness/THEOREM.md),
[SEG](../shunya-emergent-geometry/THEOREM.md),
[SUCG](../shunya-uniform-capacity-gap/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md),
[SIMA](../shunya-intrinsic-attainment/THEOREM.md)
and [LTN](../lambda-tower-necessity/THEOREM.md) unchanged.
The actual marked source at anchor a>=3249/4 is

    mu=(gamma-i delta)^2, u=a/(a+mu),
    w=nu_mu u/(a q(a)), c_j=sum_mu w u^j,
    S_k(a)=sum_mu nu_mu u^k=a q(a)c_(k-1)(a).

q is the actual prime–Gamma logarithmic derivative in SUCI;
nu_mu are positive integer multiplicities. Reflection pairs
u with conj(u) and equal multiplicity. |u|<1, Re u>0,
u values accumulate only at 0, sum nu |u|<=2 a q(a).
Write rho_mu=|u| and theta_mu=arg u in (-pi/2,pi/2).
These symbols are modulus/phase, not the original Riemann
zero rho or a thermodynamic parameter. Put for k>=1 and n>=1,

    R_k(a)=sum_mu nu_mu rho_mu^k,
    V_(a,n)=(1/(a q(a))) sum_mu nu_mu (Im u^n)^2,
    2 a q(a) V_(a,n)=R_(2n)(a)-S_(2n)(a).              (1)

The last equality follows by pair summation, so all quantities
are real and V>=0. If a declared narrow injective layer is
used, V=0 iff RH (SREX); otherwise one power may alias a phase.
Adjacent positive powers cannot simultaneously alias a
nonreal u with Re u>0. The fold order m, moment exponent
k, Lambda power n, anchor a, and recognition dimension N
are separate. No limit in one is silently a limit in another.

SUCI-3 gives the original entire product

    P_a(z)=prod_mu (1-z u)^nu_mu = Xcal(a(1-z))/Xcal(a),
    Xcal((s-1/2)^2)=xi(s),
    P_(a,m)(z)=prod_mu (1-z u^m)^nu_mu,
    P_(a,m)(z^m)=prod_(omega^m=1)P_a(omega z).

These are actual analytic continuations of the prime–Gamma
germ, not product fits to finite moments or fabricated atoms.
The existing verified height T=3*10^12 places every hypothetical
nonreal atom above T. The inherited count N(t)<=t log t
and log T<30 give, for p>1,

    sum_(gamma>T) nu_mu gamma^(-p)
       <= B_p := p T^(1-p)[30/(p-1)+1/(p-1)^2],

as in SEG-7. Also |u|<=a/gamma² and |Im u|<=a/gamma³ on that
hypothetical tail. Use the existing outward q intervals at
s=29,31 without fresh prime-moment or zero-location evaluation.

## SMMC-1. Exact radial reconstruction by an angular logarithmic mean

Define the actual angular logarithmic mean

    J_a(R)=(1/(2pi)) int_0^(2pi) log|P_a(R exp(i theta))| dtheta,
    R>0.

For an individual atom of modulus rho, the mean of
log|1-Ru exp(i theta)| is log^+(R rho): expand log(1-z)
on |z|<1 and factor out Rrho on |z|>1. At Rrho=1 the
logarithmic singularity is integrable and the mean is 0
by the circle integral of log(2|sin(theta/2)|), or by
the continuous radial limit. Finite front factors and a normally
convergent tail permit termwise integration for every fixed R.
Thus the Jensen identity here is obtained on the actual entire
product with exact multiplicities:

    J_a(R)=sum_mu nu_mu log^+(R rho_mu).

The sum is locally finite in R because rho_mu->0. Since
rho_mu<1, J_a(R)=0 for R<=1. For k>=1, by nonnegativity
(Tonelli) and elementary integration,

    int_1^infinity J_a(R) R^(-k-1) dR = R_k(a)/k².       (2)

Indeed the atom threshold is R=1/rho, and
int_1^infinity log x x^(-k-1)dx=1/k².
This gives EXACT mixed variance from the actual analytic function:

    V_(a,n)=1/(2 a q(a)) [
        (2n)^2 int_1^infinity J_a(R) R^(-2n-1)dR
          - a q(a)c_(2n-1)(a)].                         (3)

No zero positions need be input to (3); evaluating its integral
requires the actual global analytic product, not a finite
Taylor record. In the power layer,
J_(a,m)(R)=m J_a(R^(1/m)), by the product expression.
This is exact radial power scaling, not cancellation of phases.

## SMMC-2. Actual real-axis folded integral and exact angular correction

For integers m>k>=1 define the higher-order Lambda readout

    I_(m,k)(a) = (1/m) int_0^infinity
                       log|P_(a,m)(R^m)| R^(-k-1)dR.    (4)

This is a continuum real-axis integral of the actual higher-fold
analytic product, not finitely many evaluations. It includes
the interval (0,1): omitting it changes the following exact law.
Each atom factor has only integer multiplicity.

Put tau=log(R rho). Splitting at tau=0,

    (1/m) log|1-(R u)^m|
      = log^+(R rho)+(1/m)log|1-e^(-m|tau|) e^(i m theta)|.

For tau>0 the angle in the last term may be negated;
absolute modulus and its real logarithm are unchanged.
For tau!=0 expand the last logarithm as
-sum_(l>=1) exp(-ml|tau|) cos(lm theta)/l.
Under the change of variable the Mellin weight is
rho^k exp(-k tau)d tau. The absolute error integral
per atom is bounded by

    (rho^k/m) sum_(l>=1) (1/l)
                      [1/(ml+k)+1/(ml-k)]
       <= 4 rho^k/(m²-k²),

because sum l^-2<2. The log^+ contribution has integral
rho^k/k². These summable absolute integrals justify all
series/integral exchanges, including any logarithmic zero
singularity (ignore its measure-zero value in the integral).
We obtain the EXACT recognition-change identity

    I_(m,k) = R_k/k²
           - 2 sum_mu nu_mu rho_mu^k
                  sum_(l>=1) cos(lm theta_mu)/(m² l²-k²). (5)

In particular R_k = lim_(m->infinity) k² I_(m,k),
with absolute error <=4 k² R_k/(m²-k²). All fold orders m are
allowed by SUCI root-of-unity composition; narrow powers are
not required for this integral identity. This recovers the
mixed radial moment from real-axis higher-order source folds.

## SMMC-3. Line-exact, one-sided recovery of the mixed moment

Define the scalar real-line coefficient

    C_(m,k)=1/k²-2 sum_(l>=1) 1/(m² l²-k²).

For m>=3k it is >=1/(2 k²)>0, using the previous
absolute series bound. Rearranging (5) gives

    I_(m,k)-C_(m,k) R_k
       = 2 sum_mu nu_mu rho_mu^k sum_(l>=1)
                [1-cos(lm theta_mu)]/(m² l²-k²) >=0.    (6)

Every REAL line atom contributes exactly zero to the correction,
not just an upper bound. For fixed m the correction can also
vanish on a nonreal phase aliased by m, which is why it is kept
separate from R_k-S_k.

With k=2n define the actual fold estimator

    Vhat_(m,n)=(I_(m,2n)/C_(m,2n)-S_(2n))/(2 a q(a)).

Then Vhat>=V_(a,n)>=0. Since 1-cos<=2 and only nonreal atoms
contribute to (6),

    0<=I_(m,k)/C_(m,k)-R_k
            <= 16 k²/(m²-k²) sum_nonreal nu rho^k
            <= 16 k²/(m²-k²) a^k B_(2k),

    0<=Vhat_(m,n)-V_(a,n)
            <= 8 k²/(m²-k²) a^(k-1) B_(2k)/q_low.     (7)

The bound uses only inherited actual off-line tail information
and the archived actual q interval. It is sharper than a generic
fold error proportional to the entire source mass.
It is valid uniformly for every integer m>=3k at either fixed
archived anchor. No integral value has been numerically
evaluated here. A positive rigorously evaluated lower bound
Vhat-error would establish an off-line atom; an upper bound
however small does not establish zero. This is a new exact
one-sided recovery algorithm for the mixed moment from actual
analytic source folds, not a proof of the needed equality.

## SMMC-4. Special two-power fold: exact nonnegative absolute mark integral

Set m=2k in (5). The telescoping series

    sum_(l>=1) 1/(4 l²-1)=1/2

gives C_(2k,k)=0: ALL real atom contributions cancel identically.
The absolutely convergent Fourier series
|sin phi|=2/pi-(4/pi) sum_(l>=1) cos(2l phi)/(4l²-1)
follows by integrating its even period-pi Fourier coefficients
(the series is absolutely convergent, and Fourier uniqueness
or elementary cosine convergence recovers the continuous function).
Hence (5) becomes the exact absolute-mark identity

    I_(2k,k) = pi/(2 k²) sum_mu nu_mu |Im u^k| >=0.       (8)

Equivalently it is the integral of the log modulus of the
actual two-power fold. Equality iff every u^k is real.
For k=1, Re u>0, hence equality iff RH. A single admitted
narrow k or two consecutive k also suffice.

In particular for k=1 use the actual folded product identity

    P_(a,2)(R²)=P_a(R)P_a(-R)
      = Xcal(a(1-R)) Xcal(a(1+R)) / Xcal(a)^2.

With h=a R, (8) gives a directly accessible original-source
real-axis cancellation test:

    int_0^infinity log|Xcal(a-h) Xcal(a+h)/Xcal(a)^2|
                            dh/h²
        = (pi/a) sum_mu nu_mu |Im u| >=0.                (9)

This is a global actual prime–Gamma/xi identity, including
the side analytic continuation through the critical-line chart.
The numerical integrability is not assumed: it follows
from the absolute-summability estimate of SMMC-2.
The integral need not be of a pointwise nonnegative function.
It is its TOTAL value which has exact sign-coherent
cancellation on the real atoms. The functional equation
alone only supplies the folded Xcal representation, not
the asserted zero of this integral.

For any k>=1 the actual absolute-mark sum is bounded by

    sum_mu nu_mu |Im u^k|
       <= k (a/T²)^(k-1) a B_3.                         (10)

Indeed |Im u^k|<= k |u|^(k-1)|Im u| by factoring
u^k-conj(u)^k, and only the hypothetical off-real tail
contributes. The exact fraction bound (using pi<4) is certified
at both archived anchors for (8) at k=1. For k=n,
integer multiplicity also gives
a q V_(a,n) <= (sum_mu nu_mu |Im u^n|)^2;
use nu>=1 and nonnegativity. Zero of the latter absolute
mark sum is exactly equivalent to zero V for that layer.
No equality of (9) to zero has been derived.

## SMMC-5. Actual higher-power residual spectrum and adjacent-power resolution

Write D_n=2 a q V_(a,n)=R_(2n)-S_(2n).
This is an exact nonnegative sequence. Its ordinary generating
function for n>=1 is

    sum_(n>=1) D_n z^(n-1)
      = sum_nonreal nu_mu [
                rho_mu²/(1-z rho_mu²)-u²/(1-z u²)].      (11)

Real atoms cancel termwise. Both sums extend meromorphically
with normal convergence off their discrete poles (sum nu |u|²
finite). Since Re u>0, the square map is injective and
a nonreal u has nonreal square. Therefore every nonreal
pole at 1/u² is nonremovable and no positive radial pole
cancels with it. Equal-modulus radial terms ADD their
multiplicities. In particular if there is any nonreal atom,
r_*=max_nonreal |u|>0 is attained (only accumulation 0).
The generating radius is exactly 1/r_*²; the positive real
pole there has residue -M_* with
M_*=sum_nonreal, |u|=r_* nu_mu. Under RH (11) is identically zero.

Unconditionally D_n->0, e.g. by dominated convergence from
sum nu|u|²<infinity. Conditionally on a nonreal atom,
the exact adjacent-power rate is

    lim_(n->infinity) (V_(a,n)+V_(a,n+1))^(1/n)=r_*².    (12)

Proof: upper bound both sums by const*r_*^(2n), using
summability at n=1. At a maximum-modulus pair with phase
theta!=0 and |theta|<pi/2, its two squared imaginary parts
are rho^(2n)sin²(n theta) and
rho^(2n+2)sin²((n+1)theta).
Use sin² t+sin²(t+theta)>=1-|cos theta|>0.
The contribution of this pair alone gives a positive constant
times r_*^(2n); all others are nonnegative.
No narrow-layer assumption needed for this adjacent-power
identity, and no moving anchor.

One also recovers the dominant off-real multiplicity exactly:

    lim_(N->infinity) (1/N) sum_(n=1)^N D_n/r_*^(2n)=M_*. (13)

The next smaller radius r'<r_* if any exists (discrete
accumulation 0); its normalized tail is bounded by a
geometrically decreasing sequence using sum nu rho².
At the maximal radius D_n/r_*^(2n)=
sum nu(1-exp(2i n theta)) plus that vanishing tail.
The Cesaro mean of exp(2i n theta) is zero since Re u>0
and the selected atoms nonreal, proving (13).
These are conditional spectral readouts, not a new numerical
measurement of r_* or M_* on actual zeros.
They explain why convergence with higher power is not cancellation.

## SMMC-6. Mixed lattice under actual anchor change

For integers p,q>=0 with p+q>=1 define the unnormalized mixed
lattice M_(p,q)(a)=sum_mu nu_mu u^p conj(u)^q
(q as an index here is distinct from q(a)).
Let tau=log a. Exact marked anchor transport gives
dot u=u(1-u), dot conj(u)=conj(u)(1-conj(u)).
Termwise differentiation is valid locally in positive a:
the finite-anchor image is uniformly bounded by const/gamma²
on the tail and differentiated factors obey the same summability.
Thus

    partial_tau M_(p,q)
      =(p+q)M_(p,q)-p M_(p+1,q)-q M_(p,q+1).             (14)

All higher changes follow by repeating this operation.
The holomorphic boundary q=0 is closed under it (the frozen
LTN transport); the interior mixed lattice is not identified
by any finite selection of those derivatives. In particular
M_(n,n) is R_(2n), not its boundary companion M_(2n,0).
SMMC-1–3 reconstruct the missing interior from the ENTIRE
global analytic source, not from a borrowed material balance.

For n=1 take the invariant scaled mixed variance

    G(a)=q(a) V_(a,1)/a
        =sum_mu nu_mu (Im mu)²/|a+mu|^4.                (15)

This follows from the exact marked u_a transport. Unlike V
it removes the q normalization and a² numerator. For
a>1/4, G'(a)=
-4 sum nu (Im mu)²(a+Re mu)/|a+mu|^6 <=0,
strict if any nonreal pair exists. This positive scaled
defect decreases and tends to zero as a->infinity by dominated
convergence starting at any fixed a>1/4. Thus even monotone
anchor stabilization is not proof of exact zero at finite a.

## SMMC-7. Higher-order sign boundary and exact nonreal double-pole obstruction

Regard G(a) in (15) as the meromorphic function

    G(z)=sum_mu nu_mu (Im mu)² /
                           [(z+mu)^2 (z+conj(mu))^2].

Only nonreal pairs contribute. Normal convergence on
compacta away from poles follows from tail O(nu gamma^-6)
(Im mu)^2<=gamma², |mu| comparable to gamma²; sum
nu gamma^-6 finite. At a distinct nonreal pole z=-mu,
the pair contribution has double-pole coefficient
2 nu (Im mu)^2/(conj(mu)-mu)^2=-nu/2 !=0.
No other distinct pair has this pole. There are no real poles.
This describes the actual scaled mixed variance, not a
postulated complete monotone function.

**Finite all-positive-order window, unconditional.**
At any original admitted anchor a>=3249/4, every hypothetical
nonreal atom has gamma>T, hence |arg(a+mu)|<1/T.
Differentiate exactly for each integer j>=0:

    (-1)^j G^(j)(a) =
      sum_mu nu (Im mu)² sum_(l=0)^j binom(j,l)
              (l+1)!(j-l+1)! /
               [(a+mu)^(l+2) (a+conj(mu))^(j-l+2)].

The real part of the denominator-inverse phase is
cos((j-2l)arg(a+mu)); for 0<=j<=T/2 this is >=7/8.
After conjugate summation every term is nonnegative, and
the total is strictly positive if any nonreal pair exists.
Thus

    (-1)^j G^(j)(a)>=0,       integer 0<=j<=T/2,          (16)

unconditionally, with equality of any one in this range iff RH.
This huge finite sign window is a theorem, not merely sampled
finite derivatives. It is not all-order alternating positivity.

**Every-order obstruction.** Suppose a nonreal pair exists.
At any fixed admitted anchor a0, let R0=min_nonreal |a0+mu|.
It is attained and positive; the nearest poles of
G(a0-z) are w_j=a0+mu_j, |w_j|=R0, none positive real.
These finitely many poles are distinct; the next radius if any
is strictly larger. At each nearest pole the double coefficient
is -nu_j/2 (with sign unchanged under z->a0-z), plus a
finite simple-pole coefficient. Subtract these finite principal
parts; remainder analytic on a disc of radius R1>R0.
For g_j=(-1)^j G^(j)(a0)/j!, Taylor coefficient extraction
from (w-z)^(-2) and Cauchy bounds on the analytic remainder give

    R0^(j+2) g_j/(j+1)
       = -1/2 sum_nearest nu_l exp(-i(j+2) arg w_l) + o(1). (17)

Simple parts contribute O(1/(j+1)), analytic remainder
exponentially small. The finite leading sum is real by conjugation.
Its Cesaro mean is zero (no arg w=0 modulo 2pi).
Its Cesaro mean square is sum_nearest nu_l²/4>0
(distinct angles modulo 2pi). Hence this bounded real sequence
has liminf<0 and limsup>0: if e.g. liminf>=0 then its negative
part would tend to zero, zero mean would force mean absolute
value to zero, contradicting positive mean square by boundedness.
Likewise for limsup<=0. Thus g_j has both positive and negative
signs infinitely often. This proof does not assume knowledge
of the nearest nonreal pole's location or multiplicity.

Consequently the actual scaled mixed variance has alternating
nonnegative derivatives of *every order at one fixed anchor*
iff RH. This is a precise higher-order recognition obstruction,
not a claimed new derivative sign for G. In fact the positive
finite window (16) is consistent with an off-line source that
ultimately oscillates. Exact all-order signs for G are not
provided by the holomorphic q derivative identities: (14)
shows the mixed lattice involved. No appeal to physical
stability, nor a general conjecture of complete monotonicity
as a new premise.

## SMMC-8. Cancellation attempt ledger and conclusion

The actual global analytic source now supplies a direct
real-axis route to the target mixed variance: (2)–(7).
At a special two-power fold (8)–(9), equality to zero is
exactly the reflection condition, with no real-atom residue.
The existing actual count supplies strict quantitative upper
bounds on that signed integral, but not its exact vanishing.
We have no independent identity equating its two sides to zero.
The mixed anchor higher-order signs (17) also give an
explicit boundary to sign-based inference; the required
all-order arithmetic control has not been derived.

Thus we neither introduce a new foundation nor claim RH,
nor claim general unprovability. Finite certificates below
replay the archived actual prime–Gamma source bounds,
check rational constants in (7),(10),(16),
exact fold polynomial and signed correction identities,
mixed-lattice derivatives, pole coefficients and synthetic
higher-order sign countercontrols. Log-integral analytic
identities are proved above by series and absolute
integration, NOT numerically evaluated from actual zeros.
No new prime values or ordinates are claimed.
