# Śūnya intrinsic minimum preservation (SIMP-1–7)

31 December 2026 IST. Additive continuation of #424, exact remote head
2b8fd32f417e64a03b298e93530c9a252029964c, tree
137dee7ab4294b219a78414ddc373aaab091fc67. RH and continuum Yang–Mills
remain OPEN. No new foundational assumption.

**Scope.** A conserved balanced presence does not by itself select zero
radial defect or retain finite excitation energy. We prove a compact,
trace-class arithmetic observer with an exact nonnegative obstruction
and certified finite-section recovery. Its actual fixed-anchor negative
trace is <1.82e-79, not zero. A two-parity compression law carries the
observer through the actual sparse Lambda power layers. In Yang–Mills, an
actual bounded phase eliminates soft energy escape at every coupling in
the YM80 weak-coupling window. The actual strong-coupling source gives a
strict positive-energy escape control, so general energy preservation
alone cannot imply finite-energy survival. These are scoped analytic
results, not a new foundational minimum principle imposed on either model.

## 0. Frozen inputs and conventions

Use the actual prime–Gamma source, mark and reciprocal wave of
[LTN](../lambda-tower-necessity/THEOREM.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md) and
[SASP](../shunya-all-order-sparse-positivity/THEOREM.md), with
a=b²>=3249/4, u=a/(a+mu), mu=(gamma-i delta)²,
q_a=q(a)>0, w=nu_mu/[q_a(a+mu)], c_j=sum w u^j, sum w=1,
sum |w|<=2, |u|<1. Real points are positive and weights are
positive there; nonreal points are in conjugate pairs with Re w>0.
Use the already proved [CCI](../../RH_CONJUGATE_CANCELLATION_INDEX.md)
negative-index and pair-variance identity and its finite polynomial
isolation; do not claim the negative-index theorem as new.
The inherited verified height T=3*10^12 and count bound
N(X)<=X log X for X>=T concern the actual positive-height zeros.
No new zero-height verification. q0 intervals for s=29 are from
SASP; s=31 is a fresh outward arithmetic calculation using the
unchanged ILC source adapter. The actual analytic source is NOT
replaced by a positive moment measure.

Use [SCME](../shunya-complementary-minimum/THEOREM.md) (6)–(14)
for the positive comparison energy ledger. The arithmetic operator
below is a new signed observer on a coefficient carrier, NOT the
positive multiplication operator B_R or the physical Hamiltonian.
The physical inputs are [YM78](../yang-mills-certified-benchmark/YM78_STATIONARY_DERIVATIVE_AND_ENERGY_SURVIVAL.md),
[YM80](../yang-mills-certified-benchmark/YM80_BOUNDED_PHASE_ENERGY_CERTIFICATES.md),
and [YM93](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md).
No joint spectral identification is made.

## SIMP-1. Exact negative trace of the actual arithmetic minimum

Fix one finite anchor a and a fixed damping 0<r<1 (take r=1/2
for certificates). For parity s in {0,1} define on real ell²(N_0)
the infinite Hankel observer

    H_s[i,j]=r^(i+j)c_(s+i+j),      i,j>=0.
    V(u)=(1,ru,(ru)^2,...).
    H_s=sum_mu w u^s V(u) V(u)^T.                         (1)

Transpose is bilinear, not adjoint. The conjugate sum is real and
symmetric. On the complexification each rank-one term has trace norm
|w u^s| ||V(u)||² <= |w|/(1-r²), so the series converges absolutely
in trace norm and defines a compact self-adjoint real operator.
The real polynomial form of (1) on finite coefficients is exactly
sum w u^s p(u)^2 with p(u)=sum_i x_i (ru)^i. Damping is an invertible
diagonal operation on each finite bank, not a uniformly invertible
operation on the infinite carrier.

Define the intrinsic arithmetic negative mass

    M_s(a,r)=Tr (H_s)_- = (||H_s||_1-Tr H_s)/2 >=0.        (2)

This is a well-defined, single scalar of the *unchanged* moments. It
is zero exactly when H_s is positive semidefinite, hence iff RH.
Proof for s=0: finite-coefficient positivity iff every finite
ordinary Hankel bank is positive, and CCI proves equivalence to RH.
Proof for s=1: weights w u at real atoms remain positive; at
nonreal atoms weights are nonzero and conjugate. CCI's polynomial
isolation uses finite Lagrange interpolation times a large monomial
to suppress the remaining tail. For a selected one of the pair,
prescribe p(z)=v with w_z z v² negative real (choose any square
root of -1/(w_z z)), prescribe its conjugate at the reflected
point, and zero at the other finitely many atoms outside a smaller
disk. The tail tends to zero by absolute summability and the
isolation estimate. This yields a finite negative square for any
nonreal pair. Conversely RH makes every summand positive on the
real carrier. The same proof works for any nonnegative integer
shift in the moments.

Thus the all-order minimum is zero exactly at RH. The normalized
balanced presence in SCME is still nonzero independently of (2).
The signed trace, a sum of real arithmetic diagonal readings, is
not the negative trace (2).

## SIMP-2. Exact finite-section approach to all-depth negativity

Let P_N retain indices 0,...,N-1, and M_s,N be the negative trace
of the real N-by-N compression. The variational formula for
self-adjoint trace-class A,

    Tr A_- = sup_(0<=C<=I) -Tr(C A),

follows by separating its positive and negative spectral
subspaces (take C the negative spectral projection).
This also implies one-Lipschitz continuity in trace norm.
By inclusion of the finite subspaces, M_s,N is nondecreasing.
A rank-one estimate gives

    ||H_s-P_N H_s P_N||_1
      <= sum |w u^s| (||V||+||P_NV||)||V-P_NV||
      <= 4 r^N/(1-r²).
    0 <= M_s - M_s,N <= 4 r^N/(1-r²).                   (3)

Indeed ||V||<=1/sqrt(1-r²) and the tail norm is bounded by
r^N/sqrt(1-r²). Thus the exact nonnegative budget can be
recovered by a convergent sequence of finite arithmetic
computations with explicit a priori error. Finite interval
moments allow certified negative-eigenvalue brackets, or the
simpler following positive-bank test: if M is the exact symmetric
midpoint of a matrix of interval entries with all radii <=e,
then ||H-M||<=N e. Positive definiteness of M-Ne I implies
positive definiteness of every admissible H (quadratic form).
No one finite PSD bank implies (2) is zero. Formula (3) would
allow arbitrarily small *validated* error if arbitrarily high
source calculations became available; it does not make the
limit identically zero.

## SIMP-3. A stronger actual fixed-anchor negative-trace bound

Use s=0 and r=1/2. For a nonreal pair z, conjugate z,
w_z=alpha+i beta with alpha>0, CCI (7)–(10) gives on finite
vectors x the decomposition H_0=P-M into positive forms,
where for that pair

    M_pair = 2 alpha (1+(beta/alpha)^2)
                       Im V(z) Im V(z)^T.

The forms extend to trace-class positive operators: all vector
norms bounded, sum of weights finite, beta/alpha bounded.
The positive part P includes real nodes. The variational formula
therefore gives M_0<=Tr M. Distinguish the operator M from
the scalar M_0. For |z|<1,

    ||Im V(z)||² <= r² (Im z)² (1+r²|z|²)/(1-r²|z|²)^3,

since |Im z^j|<=j|z|^(j-1)|Im z| by difference of powers,
and sum_(j>=1) j² x^(j-1)=(1+x)/(1-x)^3.
Every off-line atom has gamma>T. Since |a+mu|>=gamma²,
|u|<=a/gamma², |Im u|=2a gamma |delta|/|a+mu|²<=a/gamma³
and |beta/alpha|<=1/gamma. Hence
|w|/alpha<=1+1/(2T²) for each off-line pair.
Combining each pair and summing both conjugates exactly yields

    M_0(a,1/2) <=
     (1+1/(2T²)) (1/4) (1+x)/(1-x)^3
                 (a²/q_a) sum_(gamma>T) nu_mu/gamma^8,
       x=a²/(4T^4)<1                                    (4)

for the two anchors here. Partial summation with the inherited
zero-count bound (discard the nonpositive boundary at T) gives

    sum_(gamma>T) nu_mu/gamma^8
      <= 8/T^7 [log T/7+1/49].

Use log T<30, the exact lower q_a interval and rational arithmetic.
For a=3249/4, the bound on the right of (4) is strictly
less than 1.82*10^(-79). For a=3721/4 (s_source=31), it is
less than 2.46*10^(-79). These are upper bounds on the *damped
arithmetic negative trace*, NOT on q, ell, delta, or RH's
unweighted maximum. The smaller number than SCME's radial budget
is due to the extra height suppression in this particular
coordinate and norm, not a 31-order improvement in RH itself.

The actual native radial budget in SCME (14) can be tightened
without changing its definition: let B= sum |w| tanh²(h)/sum |w|.
Here tanh² h=4a delta²/(a+gamma²+delta²)²<=a/gamma^4,
and sum |w|>=1. Thus

    B <= (a/q_a) sum_(gamma>T) nu_mu/gamma^6
      <= (6a/(q_a T^5)) [log T/5+1/25].                  (5)

This is the SCME *same* probability-normalized radial budget;
related first-return bounds already occur in LTN and ACT.
Using actual q_a lower and log T<30 yields B<8.46*10^(-57)
at a=3249/4 (and B<9.99*10^(-57) at s_source=31).
This is a quantitative tightening of SCME's own 12e-48 bound,
not a new verification of any higher zero. Neither (4) nor (5)
is exact zero; even a tiny off-line delta can be present.

## SIMP-4. Exact two-parity Lambda tower compression

For integers n>=1 and J>=0 set m=n(J+1)-1,
s=m mod 2, l=(m-s)/2. Define C_(n,l) e_i=e_(l+ni),
an isometry of the coefficient carriers. Then exactly

    (C* H_s C)[i,j]
      = r^(2l) (r^n)^(i+j) c_(m+n(i+j)).                 (6)

Consequently the sparse Hankel observer formed from SUCI's
actual shifted power readout, with damping r^n, is precisely the
positive rescaling r^(-2l) of this compression. No moment is
manufactured. For an alias-free narrow layer (SUCI/SASP, e.g. n=1),
real observed atoms are positive and the nonreal marks are
detectable. Their total weights after a fixed shift J are
nonzero by the residue formula. The interpolation argument of
SIMP-1 then implies positivity of that entire sparse bank iff RH.
The same statement applies to every finite shift under these
conditions, without a positivity-preserving assumption.

The unscaled compression negative trace is <=M_s, and tends to
zero when l->infinity, whether or not RH is true, because the
operator is trace class (explicitly <=2 r^(2l)/(1-r²)).
Thus tower-layer restriction can make the measured negativity
arbitrarily small; returning to the full fixed-anchor observer
requires the factor r^(-2l) and no loss of observability.
Even the rescaled sparse bank alone cannot prove zero by taking
the layer index to infinity. This is an exact compressed
minimum-preservation identity, not the assertion that the
actual minimum is attained at zero.

Actual arithmetic checks below use s_source=29 pinned 32 moments
and a fresh outward 32-moment deck at s_source=31. All available
ordinary and sparse shifted finite banks are tested by exact
rational midpoint-shift LDL positivity. Only certified finite
leading banks are counted. These are finite matrix facts, not
all-order positivity. The exact rational negative control includes three positive
real nodes and an arbitrarily weak nonreal conjugate pair: the finite
3-by-3 bank remains positive while a higher polynomial has a negative
square. Finite positivity is therefore not a general closure rule.

## SIMP-5. Actual weak-coupling phase: no infrared energy loss

Use YM80's actual bounded physical phase at fixed nonzero
amplitude as in (21), fixed nonzero spatial test f, with
theta_a>=25, c=sqrt(c_E c_B)>0, a->0, aL->infinity.
Let w_a=(exp(i lambda G_a)-mu_a exp(i lambda G_a))h_a.
Write nu_a for its physical spectral measure, eta_a=E nu_a
for the energy measure, e_a=lambda² c||P_af||² -> e_*>0.
YM80 (7),(16),(18) give, with beta=1500/4489 and R_a=12000c/a,

    nu_a(X)<=1,     beta e_a<=eta_a(X)=m_1<=e_a,
    m_2=int E d eta_a <= e_a²+e_a R_a.                   (7)

This is an actual bounded observable and actual ground state,
not a trial covariance. From (7)

    eta_a([0,d])<=d for all d>0.

Thus every compactified weak energy limit has zero atom at
E=0. This follows by a continuous cutoff equal to one near
zero with support in [0,d], then d downarrow 0.
By SCME the positive energy floor beta e_* cannot disappear
into the low-energy endpoint; any missing energy in the
interior is *exactly* ultraviolet escape to infinity.

More quantitatively, the exact SCME dyadic coarse tail at t_K is

    sum_(k>=K) D_k(a) = int G_(t_K)(E) d eta_a <= 1/t_K.

The fine tail up to but excluding k=K obeys

    sum_(k<K) D_k(a) <= (t_K/2) m_2,

using 1-G_t(E)<=tE/2 (integrate e^-x>=1-x).
These are actual uniform-in-volume inequalities. The coarse
limit is uniformly zero as t_K->infinity. The fine bound is
not uniform as a->0.

There is an actual positive energy fraction on a band with a
strict infrared edge at every sufficiently fine cutoff:

    eta_a([beta e_a/4, 4(e_a+R_a)/beta]) >= beta e_a/2.    (8)

Proof: below the lower endpoint the mass is <=beta e_a/4;
above the upper one the mass is <=m_2/M<=beta e_a/4.
Subtract these from the total floor. The lower endpoint
stays strictly positive, but the upper endpoint diverges.
This is NOT survival in a fixed finite physical energy band.

## SIMP-6. Exact remaining ultraviolet gate and finite-time test

For the actual bounded phase define the ordinary heat loss rate

    L_a(t)=<w_a,(I-exp(-t H_phys)) w_a>/t
          =int G_t(E) d eta_a(E).

The Cauchy–Schwarz inequality with nu_a(X)<=1 and
0<=1-e^-tE<=1 gives for the SCME slot at t=t_k

    (t/2) L_a(t)^2 <= D_k(a) <= L_a(t)/2.                (9)

This is a quantitative conversion of the ordinary heat increment
to a positive reflected filter for this bounded-energy bounded
phase, not for the unbounded linear smear. Along any compactified
energy subsequence, L_a(t) converges to int G_t d eta.
Because eta({0})=0 and G_t(infinity)=0, its limit is positive
iff eta has positive mass on (0,infinity). The equivalence
also holds as uniform liminf statements on a trajectory by
(9) and SCME-4. Explicitly positive liminf of any single L_a(t)
is equivalent to positive liminf mass in some fixed band
[delta,M] (bounded e_a and (9) give the fixed-band lower
bound in SCME-4; the reverse is continuity and strict
positivity on the band).

It remains to prove that L_a(t) has a fixed positive lower
bound or, equivalently, that some of the nonzero energy floor
does not escape to infinity. A sufficient condition would be
uniform smallness of the fine dyadic tail, but that stronger
condition is not necessary for partial survival. YM80's
m_2 upper bound grows as 1/a, so (7) does not imply this
fixed-time lower bound. E.g. the spectral control nu_n
of mass 1/n at E=n has eta_n mass 1, no soft loss, yet
L_n(t)<=1/(tn)->0. This is a logical model, not a weak-coupling
Yang–Mills vacuum. YM80 already supplies positive finite-cutoff
bounds; they do not close this gate. A complete physical
field core and positive lower spectral edge remain distinct
later requirements.

## SIMP-7. Actual positive minimum does not force continuum retention

Use a different actual family, the YM78 unregularized selected
edge-disjoint angle smear v_a(f), not the phase in SIMP-5.
Its exact energy identity YM78 (5)-(6) holds at every positive
coupling:

    eta_a(X)=c||P_af||² -> c||f||²>0.

Take the certified strong-coupling window 0<theta_a<=1/100
with a->0, aL->infinity. The actual centered source is in the
physical sector; YM93 and SCME give support in
[32c/(25a),infinity). For any continuous F on compactified
energy space X=[0,infinity], uniform convergence of F(E) to
F(infinity) on this support proves

    eta_a -> c||f||² delta_infinity,

without needing any subsequence. Every fixed dyadic slot tends
to zero although the total source energy has a strict positive
limit. The normalized vacuum persists as a zero-energy vector.
This is an actual calibrated Hamiltonian trajectory, not a
claim about the desired weak-coupling continuum trajectory.
It disproves a universal inference from conserved nonzero
energy and a minimum alone to finite positive energy retention.

**Conclusion.** Exact radial residue zero still requires
M_s=0, or an equivalent all-order arithmetic estimate; SUCI,
SASP and SCME preserve the mark but do not prove this equality.
The bounded-phase infrared gate is closed for energy measures,
but actual weak-coupling ultraviolet survival and the continuum
physical mass gap are open. No new premises have been installed
to make either vanishing or survival automatic.
