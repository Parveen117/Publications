# Śūnya complementary capacity (SCC-1–7): pre-cut/post-cut TVSP exchange

31 December 2026 IST. Stacked additive continuation of
[PR #429](https://github.com/Monty-Dabas/Publications/pull/429),
pinned remote head `d78cc358b60f1190f51f6b0977636ac849e08df4`.
No new foundational assumptions. RH and signed radial source closure remain open.

**Result.** The owner's pre-/post-cut T,V exchange has an exact
double-Legendre realization on the existing regular TVSP source.
It reverses the oriented Hessian sign and exchanges signed caloric
with mechanical responses. The normalized coupling and its stability
margin survive the exchange; no cross-response is thereby deleted.
For the actual SIDA source, construct complementary capacity forms
from the selected line weights and the projected negative source
Gram. Even a positive, exchange-symmetric form at every finite depth
can have vanishing normalized stability margin. Each distinct
hypothetical nonreal pair causes a separate capacity mode to diverge;
this multiplicity statement is stronger than the scalar SIDA-3 dichotomy.
We establish the exact obstruction, not RH.

## 0. Frozen sources and types

Use [SIDA](../shunya-infinite-depth-absorption/THEOREM.md) unchanged,
including its fixed prime–Gamma anchor, real kernel span Q_N,
complement R_N, actual line weights W, and hypothetical negative
source M with conjugate pair vectors g_z and coefficients kappa_z.
Use [NT-1](../native-thermodynamic-curvature/THEOREM.md),
[TC-1](../thermo-compass-foundations/THEOREM.md),
[SPT-T6/T7](../../RH_SHUNYA_POTENTIAL.md),
[H77-T3](../native-relational-zero-coherence/THEOREM.md)
and the RKF pinned
[SE44](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5e4648b10747f53fd3994bc53991c102156c04a3/research/lambda_counting/SE44_TVSP_LINES_ANGLE_AND_NATIVE_JYA.md)
and
[RNKE status](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5e4648b10747f53fd3994bc53991c102156c04a3/theorum/singularity_calculus/RNKE_STATUS.md).
SE44 uses e_S=-e_T and e_P=-e_V; the RNKE core explicitly excludes
a rank-drop claim for axis swap. Here the owner identifies the
original diagram as pre-cut and proposes post-cut T,V exchange.
We investigate the unique linear extension preserving the two
opposite pairs. A reflection, idempotent observation and loss of
source information are separate operations. No assertion that
every physical cut is this reflection is needed.

## SCC-1. The post-cut exchange and the diagonal

In calibrated dimensionless directions (T,V), define

    X=[[0,1],[1,0]], J=[[0,-1],[1,0]],
    e_T'=e_V, e_V'=e_T, e_S'=e_P, e_P'=e_S.

The last two exchanges are forced if opposite-pair identities
survive the first two. X²=I, det X=-1, X J X=-J.
The eigenspaces of X are the diagonal and anti-diagonal, with
projectors Pi_+=(I+X)/2 and Pi_-=(I-X)/2. Thus

    (u,v) -> (v,u),   u+v unchanged, u-v -> -(u-v).

The difference is reversed, not erased. X has rank two; Pi_+
has rank one and is a different, noninvertible observation.
For any vector r, ||r||²=||Pi_+ r||²+||Pi_- r||².
For an operator L the previously admitted exchange-balanced
observer (L+XLX)/2 removes its exchange-odd part, not its
exchange-even quadratic memory. Indeed an odd L obeys
X L² X=L². This restates the relevant H77 distinction.
Conservation of the common cut under re-labeling does not imply
all source vectors lie in its fixed eigenspace.

## SCC-2. Actual thermodynamic exchange is double Legendre duality

Use dimensionless conjugate variables obtained by positive,
constant units with common energy scale: S_* T_*=V_* P_*=U_*.
Here all variables refer to one regular, fixed-amount chart
of NT-1 and SPT-T6. Let U=U(S,V), T=U_S, P=-U_V, and
the Hessian H_0=[[a,b],[b,c]], a>0, Delta=ac-b²>0.
The letters H_ent,F,G below denote thermodynamic potentials,
not the Hessian. Before the cut

    dU=T dS-P dV,
    H_ent=U+PV, F=U-TS, G=U+PV-TS.

After the exchange put

    T'=V, V'=T, S'=P, P'=S, U'=G.

This is an exact regular chart change, not an exchange of
dimensional temperature with dimensional volume. Since
dG=V dP-S dT, we have dU'=T' dS'-P' dV'. Furthermore

    U' = G, G' = U, H_ent' = H_ent, F' = F.

Proof: insert the new labels in the definitions. The common
process form and the Maxwell equation transform consistently:
dT' wedge dS'=dV wedge dP=-dP wedge dV,
dP' wedge dV'=dS wedge dT=-dT wedge dS.
Both sides reverse sign. Thus the Maxwell equality survives,
not as a new vanishing condition.

The Jacobian of (S,V)->(S',V')=(P,T) is
[[-b,-c],[a,b]], with determinant Delta>0.
The post-cut Hessian is therefore

    H_0'=(-1/Delta) H_0,    Delta'=1/Delta.             (1)

Indeed the gradient (T',-P')=(V,-S) has derivative -J;
multiply by the inverse of the displayed Jacobian.
Equivalently H_0'=-J H_0^(-1) J^T. Applying the same map twice
restores H_0. The sign is intrinsic to the total Legendre
transformation; discarding it would fake positive heat
capacities on the post-cut coordinate labels.

## SCC-3. Signed complementary capacity identities

At positive T,V before the cut, NT-1 gives

    C_V=T/a, C_P=T c/Delta, K_S=V c, K_T=V Delta/a.

Use the same response derivative formulas in the exchanged regular
chart, without insisting that it is a physical stable internal-energy
chart (its Hessian is negative definite). Substitution of (1) yields

    C'_V=-K_T, C'_P=-K_S,
    K'_S=-C_P, K'_T=-C_V.                              (2)

Thus the signed responses exchange exactly; their orientation-corrected
magnitudes exchange positively. In particular

    C'_P/C'_V=K_S/K_T=C_P/C_V,
    K'_S/K'_T=C_P/C_V,
    1-C'_V/C'_P=b²/(ac)=1-C_V/C_P.                     (3)

The cross-response stability gap Delta/(ac) is preserved by the cut.
It is not forced to be bounded away from zero by duality, nor is it
forced to equal 1. Example: H_0=[[1,b],[b,1]] with 0<b<1, supplied
by a quadratic energy plus linear terms making T,V positive locally.
All Maxwell identities hold, the metric curvature is zero (H_0 constant),
and the cut is exact; nevertheless C_P/C_V=1/(1-b²) is arbitrarily
large as b approaches 1. This is a negative control for any claim
of uniform stability from orientation, reciprocity or curvature
flatness alone.

## SCC-4. Actual arithmetic two-leg response, without assumed positivity

At depth N the actual SIDA matrices (not supplied thermodynamic
constitutive data) are

    W=diag(w_j)>0, D=sum_pairs kappa_z d_z d_z^T>=0,
    d_z=(Im L_j(z))_j, G_N=W^(-1/2) D W^(-1/2),
    A_N=lambda_max G_N.

The unregularized exchange form on two copies of the real evaluation
carrier is H_raw=[[W,D],[D,W]]. Diagonal/anti-diagonal decomposition
gives W+D and W-D, using the isometry (u,v)->((u+v)/sqrt2,(u-v)/sqrt2).
Consequently H_raw>0 iff A_N<1, and H_raw>=0 iff A_N<=1.
This is an algebraic adapter for the relative absorption inequality,
not an identification of H_raw with the actual Hankel H=P-M.
Post-cut exchange invariance of H_raw holds for every D, including
indefinite H_raw; hence does not enforce the inequality.

To examine the conserved positive ledger without assuming that
inequality, construct the always-positive form

    H_bal=[[W+D,D],[D,W+D]].                           (4)

This is a derived response adapter: every entry is uniquely specified
by the actual W,D in (4), with no new source, fitted coefficient or
prime normalization. It explicitly retains D on the two diagonal
ledgers as well as the coupling. It does NOT replace W in SIDA's
underlying arithmetic absorption test. Proof of positivity:
the two complementary blocks are W+2D and W, both positive.
The form is exchange-invariant. If one discards the odd branch,
the retained branch alone does not separate W and D without further
readings; both are recorded here.

Whiten each leg by (W+D)^(-1/2). Write

    B=(W+D)^(-1/2) D (W+D)^(-1/2),   H=[[I,B],[B,I]].

The eigenvalues of B are eta_i=A_i/(1+A_i) where A_i are the
eigenvalues of G_N, including zeros. Proof: D x=A_i W x implies
D x=(A_i/(1+A_i))(W+D)x, and the generalized eigenvectors
are a full basis. In particular 0<=B<I, and

    eta_max=A_N/(1+A_N),  1-eta_max=1/(1+A_N).           (5)

No amplitude rescaling of the actual prime moments is used.

## SCC-5. The exact post-cut arithmetic capacity and saturation law

For the dimensionless quadratic response H, regard the two
coordinates as normalized response legs; do not identify them
with dimensional thermodynamic T,V. At unit scalar calibration,
the fixed-leg stiffness is I, and minimizing the other leg in
the quadratic form gives the Schur complement I-B².
The resulting complementary susceptibilities and stiffnesses are

    C_fixed=I, C_free=(I-B²)^(-1),
    K_fixed=I, K_free=I-B².                             (6)

They have the exact TVSP reciprocal balance C_free K_free=I.
This is an operator response (all blocks commute after whitening),
not a claim about physical heat exchange by primes. For the
double-Legendre exchange on two N-dimensional legs, the
gradient-dual coordinates are y=J_N grad u, with
J_N=[[0,-I],[I,0]]. The new potential u'=u-x dot grad u
has gradient -J_N x, so

    H'=-J_N H^(-1) J_N^T
      = -[[Z,B Z],[B Z,Z]],  Z=(I-B²)^(-1).             (7)

Proof: differentiation and the block inverse, using commutativity
of B and Z. This extends SCC-2 exactly, including the orientation
sign. In particular the post-cut fixed-leg susceptibility is -Z^(-1)
and free-leg susceptibility is -I; the corresponding stiffnesses
are -Z and -I. After sign correction, caloric/mechanical roles
exchange, as in (2); the normalized coupling B is unchanged after
whitening. The same involution restores H.

The extremal free-leg capacity is exactly

    C_N=||Z||=(1+A_N)^2/(1+2 A_N)
        =1+A_N²/(1+2 A_N).                             (8)

By SIDA-3, if RH then A_N=0, eta_max=0, C_N=1 identically.
If not RH, eta_max->1, the normalized complement gap (5)->0,
and C_N->infinity for every nested infinite line selection.
In particular this positive H exists at every finite depth,
respects the exact post-cut exchange and reciprocal identity,
and still cannot supply a uniform stability gap. A bound on C_N
along one unbounded subsequence, or a uniform positive lower
bound on 1-eta_max along such a subsequence, is equivalent to RH.
This derives the candidate stability condition, not its truth.

The actual 164-window s=29 and s=31 bound A_164<1/10 from
SIDA-2 implies, with exact fractions,

    eta_max<1/11, 1-eta_max>10/11, C_164<121/120.

The function in (8) is increasing on A>=0 (derivative
2A(1+A)/(1+2A)^2); no numerical eigenvalue evaluation is implied.
For not-RH, (8) is asymptotic to A_N/2. SIDA-5 thus gives
the lower adjacent-depth log-cost exponent 4 in the sense of
liminf log max(C_N,C_(N+1))/(N log N)>=4 at ordered nodes.
The reciprocal gap has the corresponding subsequential decay.
At fixed admitted Lambda power n use SIDA-7 throughout:
the exponent is at least 4n and all exact exchange identities apply.
These statements do not take a moving-anchor or moving-power limit.

## SCC-6. Independent mode saturation counts actual nonreal pairs

Let m be the number of distinct nonreal conjugate pairs of source
atoms (possibly zero or infinite). For nested actual line selections
of size N the following stronger modal statement is unconditional:

    for each fixed integer k<=m,
        the kth largest eigenvalue A_(k,N) of G_N tends to infinity;
        the kth largest eigenvalue of B tends to 1;
        the kth largest eigenvalue of Z tends to infinity.
    if m<infinity, rank G_N<=m for every N.

In particular if m is finite then for sufficiently large N exactly
m eigenvalues diverge and all remaining eigenvalues of G_N are
identically zero. The assertion for m=0 means G_N=0. Multiplicities
of the zeros at a common atom enter kappa_z, not the number of pairs.

Proof. Select k distinct representative nonreal atoms z_l and
let h_l=sqrt(kappa_l) Im v(z_l). Choose one representative from each
conjugate pair. Define the k-by-N real matrix F_N with rows
sqrt(kappa_l) d_(z_l)^T W^(-1/2).
Thus G_N>=F_N^T F_N. We show lambda_min(F_N F_N^T)->infinity.

Otherwise there are unbounded depths N and real unit a_N in R^k
such that ||F_N^T a_N||²<=C. By finite-dimensional compactness,
pass to a further subsequence with a_N->a, ||a||=1.
For any real polynomial f with power series f(t), SIDA's cardinal
projection and weighted Cauchy–Schwarz give

    |<Q_N sum_l a_(N,l) h_l, f>|² <= C sum_(j<=N) w_j |f(x_j)|².

Take the limit using Q_N->I strongly and a_N->a. We obtain

    |sum_l a_l sqrt(kappa_l) Im f(z_l)|²
                   <= C sum_line w_j |f(x_j)|².          (9)

As in SIDA-3, Hilbert representation on the real weighted
line evaluation image implies a summable sequence c_j such that
the left-hand linear functional equals sum_j c_j f(x_j).
Evaluate every monomial and sum the generating functions near 0:

    sum_l a_l sqrt(kappa_l)
        [1/(1-z_l t)-1/(1-conj(z_l)t)]/(2i)
                        = sum_j c_j/(1-x_j t).

The right side extends meromorphically with only real poles;
the left side has a nonzero pole at 1/z_l for any a_l!=0.
Distinct pairs have disjoint nonreal pole sets, so no other term
can cancel this pole. Analytic uniqueness contradicts (9).
Hence lambda_min(F_N F_N^T)->infinity. The nonzero eigenvalues
of F_N F_N^T and F_N^T F_N coincide; min-max for G_N>=F_N^T F_N
proves the kth eigenvalue claim. The rank upper bound for finite m
follows from its sum of m rank-one terms. Formulas (5),(8) apply
to every eigenvalue, proving the remaining assertions.

Thus the number of capacity directions that saturate at the
post-cut boundary counts the distinct hypothetical nonreal pairs.
An abstract two-direction compass is a label factor; its mode
multiplicity is not limited to two. A finite scalar zero or a
two-channel symmetry cannot collapse the distinct nonreal poles
into the same analytic mode. This result also applies to each
fixed narrow injective Lambda layer in SIDA-7; no collisions in
that source layer, hence the same pair count.

## SCC-7. Closure ledger and proof boundary

The following exact results do not assume RH: the orientation
swap, double-Legendre exchange (2), response ratio conservation,
the constructed positive two-leg arithmetic form, its finite
capacity identities, and the conditional alternatives proved
by analytic uniqueness for the actual source. The actual
arithmetic input remains the frozen prime–Gamma moments,
verified line windows and summable actual atom representation,
not new computed zeros. The supremum over force responses is
not experimentally measured thermodynamic heat capacity.

To close RH by this route one must derive a uniform unscaled
source-capacity bound, equivalently non-degeneration of (5),
without assuming a positive raw form at all depths or silently
dropping an exchange-odd record. The user's post-cut exchange
itself reverses the signed difference and preserves the normalized
cross-response gap, so gives no such bound. SCC-6 additionally
shows that even a uniform finite bound on the *number* of
divergent modes would only bound the number of off-line pairs,
not prove their absence. The all-order conserved signed radial
source is still unresolved.

The exact rational certificate checks orientation, double Legendre
and response identities, frozen 164-window bound interpolation,
and single/multiple-pair synthetic controls. Infinite statements
follow from the proofs above; synthetic examples do not establish
the existence of any actual off-line zero. No new foundational
assumption, physical equation of state, EMK universal curvature
identification, or RH claim is added.
