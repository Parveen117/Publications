# Śūnya Circular Strip and Relative Winding (SCSRW-1–7)

31 December 2026 IST. Written, concept-first extension of
[SCAR-1–7, PR #441](https://github.com/Monty-Dabas/Publications/pull/441),
pinned head `1dd90a6ce3a23d3dc0697b3017e7d16260abf0fe`.
The [frozen dynamic-cut definition](../shunya-complementary-act-recognition/DYNAMIC_CUT_DEFINITION.md)
is unchanged. No new foundational assumption. RH remains OPEN.

**Result.** The actual prime–Gamma observation plane has a canonical
polar circular-strip chart, with a logarithmic phase lift whose deck
advance is the integer zero count. On each annulus without a
radius threshold the lift is helical when that integer is nonzero;
the full source is a punctured strip, not a uniformly pitched
helix. Full circular closure modulo phase does not imply full
sheet closure, even under RH. Subtracting the seam contribution
gives an exact, nonnegative relative integer holonomy which counts
off-critical-line pairs. Its Lambda-power behavior, refinement
thresholds and relation to the existing SCAR obstruction are
proved. No computation of the unknown off-line count is claimed.

## 0. What the existing geometry actually says

Keep [UGD-1](../emk-ugd-algebra/certificates/ugd1_numerals.py),
[UGD-A0](../emk-ugd-algebra/UGD_ALGEBRA_CONTRACT.md),
[EMK-G2/G3 and UGD-G1](../emk-recognition-geometry/README.md),
the [actual G3 deck correction](../emk-recognition-geometry/ACTUAL_DECK.md),
[SUCI](../shunya-universal-cut-identity/THEOREM.md),
[SDRE](../shunya-dynamic-relational-exactness/THEOREM.md),
[SRAE](../shunya-recognition-act-exactness/THEOREM.md)
and [SCAR](../shunya-complementary-act-recognition/THEOREM.md) frozen.

UGD-1 has a CYCLIC phase alphabet Phi_K, an independent
integer scale index, a balanced seam digit and retained
ledger. Its full strict state is not just a circle. The
phase, support and sheet sectors of UGD-G1 have distinct
closure rules. EMK-G3 supplies a periodic base with
nontrivial phase/support/sheet monodromy; in its actual
pin the phase returns after two positive circuits while
sheet memory remains. The corrected deck sign is used;
the numerical G3 pitches are NOT transferred to arithmetic.

The proposed circular lift is therefore a legitimate
geometric direction. It is not a proof that every UGD
number is a point on S^1, nor that the conventional
ordered real line can be replaced by a circle without
losing the order or the scale record. We now derive the
specific circular-strip representation admitted by the
actual Riemann source. No Möbius identification, specified
constant pitch, rotation metric, or physical trajectory
is added.

## SCSRW-1. Actual polar strip and its logarithmic lift

Use the frozen entire folded function

    X((s-1/2)^2)=xi(s),    q(t)=X'(t)/X(t),
    P_a(z)=X(a(1-z))/X(a),   a>3249/4.

The normalization X(a) is nonzero. For s>1 the actual
arithmetic germ is

    2(s-1/2) q((s-1/2)^2)
       =1/s+1/(s-1)-log(pi)/2+digamma(s/2)/2
          -sum_prime p sum_(j>=1) log(p) p^(-js).

Its analytic continuation determines the logarithmic
one-form, and the entire P_a is fixed by normalization.
No prime series is evaluated outside its convergence
domain.

The distinct original folded divisor marks are
mu=(gamma-i delta)^2=c+id with gamma>0, |delta|<1/2,
c>0 and integer multiplicity nu>=1. Their conjugates
have equal multiplicity. The P_a zero locations are

    z_mu=1+mu/a=1/u_mu,

where u_mu=a/(a+mu). They lie in Re z>1, occur in
conjugate pairs and are discrete. Original RH iff
they are all on the positive real ray. Their locations
are used to prove the recognition identities, not as
input to an algorithm that assumes their values.

Write z=R exp(i b), R>0, b mod 2pi. This is the
canonical polar chart of the punctured observation
plane, with unwrapped base (log R,b) in R² and deck
b->b+2pi. The radius/anchor coordinates R,a and
integer Lambda power m remain separate. The circle
variable b is NOT the actual source phase alpha=arg z_mu
or the output phase arg P_a(z).

Delete P_a's zeros from this base. On the remaining
domain, the output log lift is locally

    log P_a(z)=log |P_a(z)| + i Phi(z),

with real lifted phase Phi; locally its differential is

    omega_a=(P_a'/P_a) dz=-a q(a(1-z)) dz.

SCAR's path comparison of the dynamic cut derives this
one-form and reversible integration. The real part is
the change of log-modulus; the visible phase is Phi
modulo 2pi; the integer logarithmic sheet records
branch changes by multiples of 2pi. These three readings
are analogous to UGD/EMK's distinct sectors, with
continuous angle in place of the finite phase alphabet.
The latter does not itself prove an analytic extension
of the whole UGD algebra. This is a specified arithmetic
realization, not an identification of those different
models by fiat.

## SCSRW-2. The helix and its monodromy are consequences

For each radius R whose circle contains no P_a zero,
define the actual winding

    W_a(R)=(1/(2pi i)) int_(|z|=R) omega_a
          =sum_(|z_mu|<R) nu.                            (1)

The second equality is the argument principle. No
unknown sign or infinite sum rearrangement is involved:
the finite disk contains finitely many zeros.
For a continuous logarithm along the closed circle,

    log|P_a(R exp(i(b+2pi)))|-log|P_a(R exp(i b))|=0,
    Phi(b+2pi)-Phi(b)=2pi W_a(R).                        (2)

It follows by integration of omega_a along the circle;
the modulus returns because the value of P_a returns.
Thus visible output phase also returns modulo 2pi, but
the integer sheet advances by W_a(R).

Between consecutive distinct zero radii the same
integer W is constant. Explicitly the log lift over
such an open radial annulus can be represented by
unwrapped b and logarithmic sheet k in Z; after a
positive base circuit k->k+W (relative to the initial
local logarithm). Reverse winding gives k->k-W,
and n circuits k->k+nW. If W=0, each connected log
sheet over that annulus is a cylinder. If W>0,
the sheets join into W components indexed by k mod W,
each with a nonclosing lifted winding (a covering
strip). This is immediate from the orbits k+W Z,
or by gluing the log lift continuously along b.

The pitch is an INTEGER determined by the actual
source in each annulus, not a fixed metric pitch for
the whole geometry. It jumps at the radius thresholds
of zeros with their full multiplicities. Hence there
is a derived circular strip with annular helical
regions and cut punctures, not a single global full
return or a globally straight lift.

A demand that the full log sheet return after every
nonzero circuit would be wrong even under RH:
any circle containing an already verified real zero
has W>=1. Full closure of an unsubtracted arithmetic
sheet is not the Riemann predicate.

## SCSRW-3. Relative winding: the seam must be subtracted

Let

    L_a(R)=sum_(z_mu real, |z_mu|<R) nu,
    H_a(R)=(W_a(R)-L_a(R))/2.                            (3)

All real P_a zeros are positive at the original layer.
The factor 2 comes from reflection; H counts just the
upper-half-plane displaced zeros, with multiplicity.
In particular H is a nonnegative integer, not a
continuous small radial or angular residual. Here is
its direct representation as a complementary act.

Start at z=R and follow the upper outer arc to -R
(counterclockwise). Return along the diameter -R to R
with small upper semicircle detours around each real
zero, excluding that zero from the enclosed region.
Choose mutually disjoint detours, possible by local
discreteness, and take their radii to zero. This closed
path avoids the divisor and is positively oriented
around the remaining upper-half-disk region.

By conjugation of P_a, the imaginary phase advance
along the upper outer arc is pi W_a(R). To see this,
the logarithmic derivative integrals on the upper and
lower outer arcs of the counterclockwise circle are
opposites of complex conjugates; hence their sum is
twice i times the imaginary part of the upper integral.
Equation (1) gives the stated half period.

On real diameter segments away from real zeros,
P_a'/P_a is real, and each upper detour has clockwise
local angle -pi. A zero of multiplicity nu thus
contributes -pi nu to the limiting imaginary advance
of the diameter, by its local log differential
nu dz/(z-z_mu) plus a regular term. The straight
segments contribute zero imaginary advance. Consequently

    (1/(2pi i)) int_(upper arc + indented diameter) omega_a
             =H_a(R).                                   (4)

The real parts cancel on the closed path. For
sufficiently small detours the count is already
constant, since finitely many interior nonreal zeros
have positive distance from the real diameter.
This is an exact integer relative holonomy, not a
numerically small difference of two rounded phases.

The observed sign parity at the endpoints cannot
detect H. For real coefficients the visible argument
difference is pi L_a(R) modulo 2pi, since W-L=2H.
Even off-line pairs therefore leave visible closure
intact while contributing a whole integer sheet to (4).
This is the precise analogue of phase closure with
retained sheet in the UGD/EMK recognition geometry.
The base circle's winding and the induced output
logarithmic sheet are not the same quantity by definition.

## SCSRW-4. The same remaining obstruction, not a redefinition

For every fixed a, H_a(R) is nondecreasing in R
away from the radii and has a canonical right limit
at each threshold. Every off-real conjugate pair
is eventually counted once per positive multiplicity
in the upper half-plane. Hence

    lim_(R->infty) H_a(R) = N_off/2    (possibly infinity),
    H_a(R)=0 for all R  iff  RH.                         (5)

Here N_off is the same original positive-height
off-line multiplicity of SNRA/SCAR, not a new zero
concept. In SCAR the original disk is centered at a
in the t-plane with radius R_t: the change of variables
t=a(1-z) maps the R-circle disk to that disk with R_t=aR.
Thus W_a(R)=N(a,aR), and at each threshold R0 the
jump of H is exactly half the SCAR complementary
recognition count C_a(a R0). This follows directly
by counting the same nonreal marks with multiplicities.

Consequently the new circular relative sheet
formulation preserves the actual prior defect rather
than declaring some previously nonzero residual to
be zero. If gamma>T=3*10^12 for hypothetical off-line
marks, then |z_mu|>=1+c/a>1+(T²-1/4)/a, giving

    H_a(R)=0 for R<=1+(T²-1/4)/a

unconditionally by the frozen verified height.
No eventual bound on the remaining unbounded tail
is inferred. A uniform H_a(R)<1 for all radii at one
admitted anchor would settle RH. It is not derived here.

## SCSRW-5. Lambda powers preserve winding, with explicit alias boundary

The frozen SUCI power product is

    P_(a,m)(z)=prod_mu (1-u_mu^m z)^nu,    m>=1.

Normal convergence follows from the frozen sum nu|u|<infinity.
Its zeros are z_mu^m. Coincident locations add multiplicity;
there is no cancellation of orders. The root-of-unity
identity is P_(a,m)(z^m)=prod_(omega^m=1) P_a(omega z).
At every original admissible radius R,

    W_(a,m)(R^m)=W_a(R).                                 (6)

Indeed |z_mu^m|=|z_mu|^m. This identifies the full
arithmetic circular winding at all integer Lambda
layers, even at collisions. The base angle multiplication
by m need not be injective on the full strip.

Let H_(a,m) at R^m be the relative integer count from
(3)-(4) for this power product, subtracting ALL its
real zeros (positive or negative). Real original marks
stay real. A nonreal original mark with arg z_mu=alpha
becomes real exactly when m alpha is an integer multiple
of pi. If m<=T then |m alpha|<1 for every hypothetical
nonreal mark by the inherited bound |alpha|<1/T,
and no off-real mark can alias into the real seam.
Therefore H_(a,m)(R^m)=H_a(R) on every such narrow layer.

For arbitrary m,n>=1 put g=gcd(m,n). The mark real
in both powered layers iff g alpha is an integer
multiple of pi, by Bezout's identity. The sets of
nonreal surviving marks in the m and n layers have
union equal to the corresponding g-layer set, with
all inherited multiplicities. Hence

    max(H_m,H_n) <= H_g <= H_m+H_n,                      (7)

with each radius tied to R as above; signs of the
arguments of members are immaterial because the count
is half the full nonreal multiplicity. In particular
two coprime layers jointly cannot hide any original
off-real pair: both relative sheets are zero iff
H_a(R)=0. This is a topology/alias statement, not a
new all-order prime positivity bound.

## SCSRW-6. Why generic circular closure cannot finish RH

A fully analytic negative control is sufficient;
no numerical computation is required.

At a fixed anchor a, take a synthetic admissible
marked conjugate pair mu=(gamma-i delta)^2 and
conj(mu), with gamma>T, 0<|delta|<1/2, multiplicity 1.
Write z0=1+mu/a and r0=|z0|>1. Compare

    B_mix(z)=(1-z/z0)(1-z/conj(z0)),
    B_line(z)=(1-z/r0)^2.

The latter represents a synthetic real folded mark
a(r0-1)>0 of multiplicity 2. Both polynomials are real
with constant term 1; all their zeros have modulus r0
and positive real part. On every radius avoiding r0
their full winding functions coincide: 0 inside r0,
2 outside. Their visible phase closure, return of
log-modulus and full circular sheet advance also coincide.
The generalized UGD-style full-turn record at this
anchor cannot distinguish them. But outside r0 the
relative holonomy is 1 for B_mix and 0 for B_line.
Thus the relative seam record is essential; the
unsubtracted winding alone is insufficient.

These are not alternative actual prime–Gamma sources.
Their exact holomorphic germs differ. The real source
chooses a unique divisor, and SCAR's two-anchor full
records can distinguish the synthetic histories.
This control disproves only a generic inference from
circular return/monodromy to RH, not the possibility
of a genuine arithmetic proof.

An equivalent global analytic formulation: remove the
positive real ray [0,infinity) from the z-plane (which
removes all possible on-seam zeros). If no nonreal
zeros exist, the remaining slit plane is simply
connected and P_a is nonvanishing there, so the local
logarithm extends to a single-valued holomorphic log
on that slit plane. Conversely any nonreal zero is
inside it and prevents a holomorphic logarithm; if
one punctures out those zeros, a small circle around
one has nonzero integer period. Hence a global
single-valued log on the slit, extending the actual
prime–Gamma germ, is itself equivalent to RH.
The germ from s>1 does not prove such an extension.
The missing theorem is exactly global OFF-SEAM
period vanishing, not local closedness of omega_a,
which holds automatically away from the divisor.

## SCSRW-7. Closure attempt and development boundary

The specific arithmetic circular strip and its log lift
are now derived from frozen cut comparison operations.
The induced deck shift is integer winding, generated
by the actual prime–Gamma divisor. The seam-subtracted
relative sheet counts off-critical-line pairs without
replacing Śūnya or nullifying all circular movement.
The old cut obstruction is retained in an exact integer
topological form at every radius; Lambda folds preserve
it on narrow layers and have explicit alias laws.

What is NOT established: universal equality of outer
and seam winding, or a strict actual prime-arithmetic
upper bound less than one for the relative count.
The generic geometry permits a positive integer
relative sheet; the actual source must be constrained
by additional arithmetic reasoning, not by identifying
the integer sheet with visible phase. A proof of RH,
logical independence, GRH, global UGD analytic extension,
or necessity of a physical helical universe is not made.

This is a written concept-first derivation with analytic
negative controls. No new numerical experiment, Python
replay, or purported new computational certificate was
run, following the requested conceptual-first pass.
Frozen certificates and definitions remain untouched.
A subsequent independent review and CI are needed
before integration.
