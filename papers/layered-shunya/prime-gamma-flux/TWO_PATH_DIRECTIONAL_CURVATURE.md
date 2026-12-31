# TDC-T1–7 — Directional two-path coupling and the native curvature endpoint test

29 December 2026 IST. Mathematical integration of RCS-T2/T3a and RCD-T2/T6
at [PR #387, pinned head 8646d35333355e97799fbd9bf920b2ae146a4faa](https://github.com/Parveen117/Publications/blob/8646d35333355e97799fbd9bf920b2ae146a4faa/papers/relational-cut-dynamics/SOURCE_STIFFNESS.md)
with [TPR-T3/T4/T5a, PR #388, pinned head 784b42de999ead88e5b6a60c2f001ad4890a25f7](https://github.com/Parveen117/Publications/blob/784b42de999ead88e5b6a60c2f001ad4890a25f7/papers/layered-shunya/prime-gamma-flux/TWO_PATH_ANALYTIC_RECOGNITION.md).
The RCS parent is a mathematical reference, not a git dependency. Its
native turn function is used exactly; its strictly positive finite-bank
increment operators are NOT identified with the projections here.
No assumption of all-depth positivity of the signed Weil source, isotropic
averaging, square-root cancellation, or physical interaction law.

## T1. Two directional quadratic responses on the actual arithmetic carrier

In TPR's carrier C=L²([1,infinity),dx/x²), let V_q be the closed span of
the one-sided exponential dilations of actual b_q, q=2,3. Set P_q=P_(V_q)
and Q_q=I-P_q. These are unconditional orthogonal projections (minimum
recognition residuals), not the signed source's moment forms.
Let W=ran Q_2 intersect ran Q_3=(V_2+V_3)^perp. TPR proves

    ||P_W 1||²=d²=1-exp(-2B),     d=0 iff RH.

For any x,y in C, retain an arbitrary hidden memory m and use the
two directional costs

    V(x,y,m)=||Q_2(x-m)||²+||Q_3(y-m)||².

Exactly, without assuming the infimum is attained,

    inf_m V(x,y,m) = (1/2)||P_W(x-y)||².               (1)

Proof: on ran Q_2 direct-sum ran Q_3, the closure of the image of
m -> (Q_2 m,Q_3 m) has orthogonal complement precisely
{(h,-h):h in W}. The projection of (Q_2 x,Q_3 y) onto that complement
is (P_W(x-y)/2,-P_W(x-y)/2). The squared norm gives (1).
This is the semidefinite, infinite-dimensional parallel sum extension of
RCS-T2's positive-definite identity. The full residual is represented;
the infimum is not an unconditional zero. There is no instantaneous
memory assumption and the hidden variable is not claimed unique.

## T2. Exact resolvent after source-selected directional coupling

For ε>0 regularize A=Q_2 and B'=Q_3 by εI. Denote the positive definite
parallel sum from RCS-T2 by K_ε. Put H=A+B', D=A-B', L=H/2 and
S=P_2+P_3=2I-H. By projection identities,

    D²=H(2I-H),      D H=(2I-H)D.

Substitution m=(x+y)/2+w in the regularized cost and quadratic elimination
gives

    K_ε=(H+2εI-D(H+2εI)^(-1)D)/4
       = ε(1+ε) (S+2εI)^(-1).                         (2)

For the second equality move D through the resolvent using the displayed
intertwining identity. Multiplying by (2+2ε)I-H leaves the scalar
numerator 4ε(1+ε). Thus this is exact for noncommuting projections,
with no trace replacement. It obeys

    2K_ε/(1+ε)=ε[(1+ε)I-L]^(-1).

By the spectral theorem this positive contraction decreases strongly to
P_W as ε decreases to zero. For the actual retained constant path define

    r(ε)=<1, ε[(1+ε)I-L]^(-1)1>
        = integral_[0,1] ε/(1+ε-t) dν(t),             (3)

where ν is the probability spectral measure of L in state 1. The atom
ν({1})=d². Hence r(ε) decreases to d², and half d² is the unregularized
parallel-sum cost on the actual constant path. For every ε>0,
r(ε)>=ε/(1+ε)>0, even if RH holds: demanding zero at finite ε is wrong.

## T3. Native EMK turn-square cusp reads precisely the common residue

Use the exact native turn-square function from RCS-T1:

    F(t)=4 arcsin²(sqrt(t)) = sum_(k>=1) f_k t^k,
    f_1=4; f_(k+1)/f_k=2 k²/[(k+1)(2k+1)], F(1)=π².

Apply it to the unconditional contraction L from T2, not to a hypothetically
positive actual signed source bank. For 0<δ<1 define the centered
directional curvature readout

    C_δ = [F(L)-F((1-δ)L)]/[F(1)-F(1-δ)],
    c(δ) = <1,C_δ 1>.                                 (4)

For t in [0,1] the scalar multiplier is
sum f_k[1-(1-δ)^k] t^k divided by the same sum at t=1, a positive
weighted average of powers. Thus 0<=C_δ<=I. It reads exactly 1 at t=1.
For every t<1, the numerator is O_t(δ) and the denominator is

    4a(π-a),  a=arcsin(sqrt(δ)) >= sqrt(δ),

which is >=2π sqrt(δ). Therefore the multiplier tends to zero at every
t<1. Bounded spectral convergence proves the strong operator identity

    s-lim_(δ down to 0) C_δ = P_W,
    lim c(δ) = d² = 1-exp(-2B).                        (5)

This is a native curvature endpoint test, not a trace-dilution law.
In particular, a nonzero common atom survives the curvature cusp exactly.
The RH equivalence follows from the previously proved TPR identity;
the existence of the limit is unconditional, but its value zero is not.
For the earlier TPR center-jet period R0, both lim c(δ)=0 and R0=0 are
equivalent, not asserted proportional as real numbers.

## T4. Quantitative linkage without any per-η cancellation assumption

For t<1, F'(t)=4 arcsin(sqrt(t))/(sqrt(t)sqrt(1-t)) <=2π/sqrt(1-t),
using convexity of arcsin on [0,1]. Hence the scalar multiplier of (4)
is <=min(1,sqrt(δ/(1-t))). For all t including t=1 this is <=
sqrt(2δ/(δ+1-t)). Cauchy–Schwarz on the probability measure ν gives

    d² <= c(δ) <= sqrt(2 r(δ)).                         (6)

A more precise two-scale bound, for 0<γ<1, is

    c(δ) <= (1+γ/ε) r(ε) + sqrt(δ/γ).                 (7)

Indeed split the integral into t>=1-γ and its complement; on the first
interval the resolvent multiplier is >=ε/(ε+γ), on the second the
curvature bound is <=sqrt(δ/γ). No numerical cancellation is inferred.
If a NEW actual-source estimate proves r(ε)->0, or c(δ)->0, no
separate family indexed by the old η is necessary. Neither estimate
follows merely from the functional identities.

## T5. Actual arithmetic trial bound, full critical norm and negative controls

Use TPR's stored two-seed coefficients (not a zero oracle). Write
g=g_2+g_3, g_q in V_q, E=||1-g||² and D0=||g_2-g_3||². For
x=1,y=0 choose the explicit comparison memory
m=g_3+(1-g)/2. Then the two projected errors each have norm at most
||1-g||/2, and the regularization cost is ε(1+D0)/2. Therefore

    r(ε) <= min(1, [E+ε(1+D0)]/(1+ε)).                 (8)

The verifier independently evaluates full-norm intervals for both E and
D0 on the rational quarter-cell lattice, using outward rational weights,
all pair periods and Abel tails (TPR-T7). This proves actual finite
trial bounds, not source asymptotic cancellation. Since g is one fixed
finite path, (8) does not make its E vanish.

Operator-norm flatness is the WRONG target: TPR-T5a supplies a sequence
of normalized states in J H² with Q_2 v=v and ||P_3 v||->0, arising
from nearly coincident base-2/base-3 cutoff zeros. Thus <v,L v>->1 and
1 belongs to the spectrum of L, whether or not it is an eigenvalue.
For every δ and ε, ||C_δ||=||2K_ε/(1+ε)||=1, since their continuous
nonnegative multipliers reach 1 at t=1. Under RH these operators still
cannot converge to zero in operator norm. The correct target is the
fixed source state (or strong convergence), not uniform flatness.

Likewise normalized trace may erase an actual nonzero residue:
pad the pair Q_2=Q_3=diag(1,0,...,0) to dimension N. The expected
common atom in the first unit vector is 1 at every N, whereas the
normalized trace of its common projection is 1/N. Thus the normalized
attenuation theorem RCS-T3a cannot be substituted for (5), and the
conditional all-depth positivity of RCS's original signed-source tower
has not been used. A separate rational noncommuting near-overlap
fixture checks the lack of any uniform contraction rate.

## T6. Bridge to the newly posted DIF actual directional strain

Pin [DIF-T3–5 (PR #389, a081b678d2ced9534e31c829b3fa6a0611def342)](https://github.com/Parveen117/Publications/blob/a081b678d2ced9534e31c829b3fa6a0611def342/papers/directional-information-flatness/THEOREM.md)
and [PGS-T2 (PR #381, c645ecfc34825bc8398b46a167d77f004d94477f)](https://github.com/Parveen117/Publications/blob/c645ecfc34825bc8398b46a167d77f004d94477f/papers/layered-shunya/prime-gamma-flux/PRIME_GAMMA_DIRECTED_STRAIN.md).
DIF has a distinct actual source-faithful weighted mode carrier with two
eigenvalues ±d_b per positive-height mode (gamma, delta), with both
reflected displacements included; retain each distinct mode's zero
multiplicity m. PGS counts right zeros at BOTH heights. In this paragraph
d_b denotes DIF strain, not TPR's distance d.

For b>0, write U_b=b²+gamma²+delta² and u_b=2b|delta|/U_b.
Then 0<=u_b<1, and the actual DIF formula at b0=57/2 gives

    |d_b0|=4u_b0/(1-u_b0²),
    u_b0=|d_b0|/(2+sqrt(4+d_b0²)),
    h_b(delta_abs,gamma)=atanh(u_b).

The last equality is the exact PGS logarithmic gap for one right zero,
and asinh(|d_b0|/2)=2 atanh(u_b0). Let tau_m be the explicitly
multiplicity-counted trace on the mode carrier: sum m tr_2 over
distinct positive-height modes. It is NOT DIF's unweighted trace norm;
equivalently repeat each mode m times for this readout, without changing
the underlying original source. Each off-line quartet contributes
4m atanh(u_b) to this trace of the scalar applied to |D| and contributes
2m atanh(u_b) to PGS B(b). On-line modes contribute zero.
The imported zero count and high-height bound make these sums absolutely
convergent with multiplicity (atanh(u_b)=O_b(gamma^-2)).
Therefore

    B(b0) = (1/4) tau_m(asinh(|D_b0|/2)).              (9)

There is even an exact bridge at TPR's original anchor b1=1/2, using
the SAME retained DIF mode labels and D_b0, without a new source:

    w_mu = (b1/b0) U_b0/U_b1,
    u_b1=w_mu u_b0,
    Lambda = tau_m(atanh(w_mu |D_b0|/(2+sqrt(4+D_b0²)))).
    Lambda = 2B(b1) = -log(1-d²),
    lim c(δ) = 1-exp(-Lambda).                        (10)

Here w_mu acts diagonally and commutes with the DIF strain. In particular
the actual two-path curvature atom, the exact common residue, and the
global retained DIF information strain are the same zero gate. This
identity does NOT identify their full operator spectra or imply that
positive curvature alone makes the strain vanish.

Quantitatively, no cancellation or zero location beyond the inherited
verified height T=3e12 is used. For every off-line mode gamma>T,

    1/57 <= w_mu <= (1+812/T²)/57 <1,
    0<u_b0<=b0/T².

Convexity of atanh and x<=atanh(x)<=x/(1-x²) for 0<=x<1 show
w(1-u²) atanh(u)<=atanh(wu)<=w atanh(u). Consequently

    [1-(b0/T²)²] B(b0)/57 <= B(b1)
                        <= (1+812/T²) B(b0)/57.        (11)

This is a multiplicity-faithful scale-to-scale **strain** bound,
not a signed prime correlation cancellation theorem. DIF's tail
compactness and norm convergence of the retained compressions do
not force the trace in (10) to vanish; a retained nonzero mode gives
a positive contribution regardless of how flat all subsequent tails
become. Conversely any proof that the actual fixed-state resolvent
or cusp limit vanishes forces every such retained DIF strain to vanish.
This binds the independent newer drafts at the precise remaining
arithmetic gate. Rational fixtures replay u, d, w, atanh bounds and
quartet multiplicity; they are not asserted to be actual off-line zeros.

## T7. Ledger

Closed: semidefinite two-path parallel sum, exact regularized
directional resolvent, native turn-square cusp extraction, scalar
comparison, full arithmetic trial bound, and the exact multiplicity-faithful DIF–PGS–TPR bridge. Open: vanishing of the
actual common spectral atom, exact complementary inner residue zero,
asymptotic signed prime cancellation and RH. The construction uses the
arithmetic b_2,b_3 paths, not a claim that their correlations equal all
prime correlations. The exact rational finite fixtures test the algebra
and candidate bound; the infinite-dimensional conclusions are the
written proofs, not inferences from numerical replays.

Actual fixed-bank rational certificate (74 active paths, 262144
quarter-cells plus the rigorously bounded entire tail):
E in [0.022437727,0.022441469], D0 in [0.322978368,0.322982128].
At ε=10^-6, (8) certifies r(ε)<=0.022442770. These are explicit
trial bounds, not improvements over existing theoretical zero-height
bounds on the limiting d².

Replay from this directory:
    python -B verify_two_path_directional_curvature.py --check
