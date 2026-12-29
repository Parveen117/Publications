# DIF-T1–7 — Directional infinite-depth information flatness and the actual-source obstruction

29 December 2026 IST. Uses [ILC](../native-infinite-layer-cut/THEOREM.md),
[LDC](../native-layer-depth-compatibility/THEOREM.md),
[Layered Shunya T3/T5](../layered-shunya/THEOREM.md),
[SIF](../layered-shunya/prime-gamma-flux/SHUNYA_INFORMATION_FLATNESS.md),
[ACT](../layered-shunya/prime-gamma-flux/AGGREGATE_CURVATURE_TOWER.md)
and [source faithfulness](../layered-shunya/prime-gamma-flux/SHUNYA_SOURCE_FAITHFULNESS.md).
Follow-on to [RCS](https://github.com/Parveen117/Publications/blob/8646d35333355e97799fbd9bf920b2ae146a4faa/papers/relational-cut-dynamics/SOURCE_STIFFNESS.md)
without requiring its scalarization or changing its pending PR.
All statements use the inherited source and comparison metrics. No
isotropic average, random direction, physical curvature or new RH proof
is asserted. Norms below are operator norms unless otherwise labelled.

Two different notions of infinite-depth flatness must not be identified:
incremental curvature of nested positive derivative banks, and equality of
the two information-order pullback metrics on the complete signed source.
We prove unconditional *tail* metric flatness on the faithful comparison
completion; we prove conditional full directional innovation-norm decay
on the actual positive derivative tower. Global exact metric flatness is
still the RH-equivalent SIF gate.

## T1. Directional curvature increments and a two-sided boundary estimate

On any admitted positive derivative bank write X_N=I-Y_N, T=X_(N+1),
E:V_N -> V_(N+1) the acquired isometric inclusion, and

    F(x)=4 arcsin²(sqrt(x)),
    Delta_N=E* F(T) E-F(X_N),
    beta_N=||B||²=h_N/h_(N-1),

where T=[[X_N,B],[B*,d]], and h_N is the monic Schur norm.
Layered T5 proves Delta_N>0 at every strictly admitted transition
with cyclic boundary. Here the following bound needs no trace averaging:

    (4/3) beta_N <= ||Delta_N|| <= 14 beta_N^(1/4).       (1)

For beta=0 the compressed block reduces T, so Delta=0. For beta>0
put v=B/||B|| and take the Rayleigh reading of the Layered T5 resolvent
defect t² M_t^-1 B s_t^-1 B* M_t^-1. Since M_t^-1>=I and 0<s_t<=1,
this reading is >=t² beta. Integrating the positive representation
of F gives f_2 beta=4 beta/3. If d>0 the inequality is strict.
This lower bound is a directional, not a trace, measurement.

For the upper bound put T0=diag(X_N,d) and H=T-T0, ||H||=sqrt(beta).
Both T,T0 are positive contractions. The top block difference of their
kth powers has norm <=k(k-1) beta/2: telescope powers,
T^k-T0^k=sum_(j=0)^(k-1) T^(k-1-j) H T0^j,
and in the top block H T0^j E lies in the new channel.
The cross block ||E* T^m (I-EE*)||<=m sqrt(beta), by another
telescoping with T0^m. Summing yields the inequality. Also the power
defect has norm <=1 because each of the two positive matrices lies
between 0 and I. This does not assert positivity of each power defect.

Write F(x)=sum_(k>=1) f_k x^k, f_k=2*4^k/(k² binom(2k,k)).
For k>=1, binom(2k,k)>=4^k/(2 sqrt(k)): induction uses
(2k+1)/(2k+2)>=sqrt(k/(k+1)), proved by squaring. Thus f_k<=4 k^-3/2,
sum_(k>L) f_k<=8/sqrt(L) by integral comparison, and for L>=1

    ||Delta_N|| <= 2 beta_N L^(3/2)+8/sqrt(L).

Take L=ceil(beta_N^-1/2) (L<=2 beta_N^-1/2 since beta_N<=1/4).
Then 2*2^(3/2)+8<14, proving (1). In particular, for an infinite
admitted tower,

    ||Delta_N|| -> 0  iff  beta_N -> 0.                  (2)

No direction is averaged out. The quantitative upper bound is coarse;
the finite certificate independently encloses the operator norm.

## T2. Actual positive source: square-summable directional innovation, conditional on RH

Under the all-depth ILC premise, equivalent to RH for this source,
the probability measure is supported on the distinct y_gamma =
a/(a+gamma²), with weights m_gamma/[(a+gamma²)q(a)].
The acquired polynomial completion is the full weighted L² of this
compactly supported measure by polynomial density. Multiplication by y
is a positive compact trace-class operator, because the distinct y tend
to zero and

    Tr Y=sum_(distinct gamma) y_gamma <= a q(a) < a/2.      (3)

The inequality uses multiplicities m_gamma>=1 and the canonical-product
identity q(a)=sum m_gamma/(a+gamma²); q(a)<1/2 is ILC's actual bound.
The orthonormal polynomial directions u_j are complete. Their diagonal
readings d_j=<u_j,Y u_j> sum to Tr Y. LDC's boundary identity gives
sqrt(beta_N)=|<u_N,Yu_(N-1)>| <= sqrt(d_N d_(N-1))
<= (d_N+d_(N-1))/2 by positivity. Consequently

    sum_(N>=1) sqrt(beta_N) <= Tr Y <= a q(a),
    sum_(N>=1) ||Delta_N||² <=196 a q(a) <98 a.            (4)

In particular full operator-norm innovation tends to zero; the infinite
sequence of directional errors is square-summable. No assumed
isotropic response, dimension-normalized trace, or eigenvector averaging
enters the proof. The trace here is solely a total source summability
bound, not a definition of stiffness. For every epsilon>0, the number
of depths with ||Delta_N||>=epsilon is <=196 a q(a)/epsilon².
These are conditional statements about the actual positive tower,
not estimates of its unestablished existence. They do not prove a
uniform pointwise rate in N, or that the nonzero total curvature
F(X_N) tends to zero.

No general positive-completion theorem can replace the compactness step:
the infinite Jacobi operator with constant diagonal 1/2 and consecutive
off-diagonal 1/8 is a strict positive contraction between I/4 and 3I/4
by the shift norm bound. Its finite principal banks form a cyclic positive
tower with beta_N=1/64 forever, and (1) gives ||Delta_N||>=1/48.
The same exact lower-mode obstruction persists despite normalized
trace dilution. It is a synthetic negative control, not actual zeros.

## T3. Unconditional source mode comparison, preserving all information

Use SIF-T6's full source-faithful positive comparison completion, distinct
from the positive ILC Hankel pairing. Its modes (with conjugate real
structure) have parameters

    b=57/2, a=b², mu=(gamma-i delta)², delta=Re rho-1/2,
    y=a/(a+mu), w=nu_mu/[q(a)(a+mu)], v=y(1-y).
    W=[[c,-s],[s,c]], c=2y-1, s=2b sqrt(mu)/(a+mu),
    omega=(b+delta+i gamma)/(b-delta-i gamma).

In weighted coordinates (p,s q), W is normal with eigenvalues
omega, omega^-1. The original source readouts and signed bilinear form
are continuous by SIF-T4, including hypothetical off-line modes.
Let C=W-W^-1 be native order curvature (SIF's F, not T1's F).
Define the information strain D=W*W-(W^-1)*W^-1. Modewise,

    ||C_mu||=4 sqrt(|v_mu|),
    eigenvalues(D_mu)= +/- d_mu,
    d_mu=8 b H delta/(H²-4a delta²), H=a+gamma²+delta².

This is an unconditional comparison; W need not be an isometry.
Both C and D are compact because their mode norms tend to zero as
gamma->infinity, with only finitely many distinct modes below a
fixed height. In fact modewise the following exact relation holds:

    |d_mu| = (|delta|/(2b)) (1+a/(gamma²+delta²)) ||C_mu||². (5)

Indeed ||C_mu||²=16a (gamma²+delta²)/|a+mu|² and
|a+mu|²=H²-4a delta². In particular nonzero native curvature is not
itself a metric obstruction; the transverse displacement delta is
essential. No arithmetic cancellation is assumed.

## T4. Uniform directional tail flatness, unconditionally on the actual source

Let P_R project onto all source modes at height gamma<=R, and Q_R=I-P_R.
These comparison projections commute with W,W^-1,Z, and retain all
source coordinates in the orthogonal direct sum of both channels.
No removed tail is declared zero. For R>=T=3*10^12, the inherited
ACT bounds give |delta|<=1/2, |v|<=a/gamma² and hence

    ||Q_R C Q_R|| <= 4 b/R,
    ||Q_R D Q_R|| <= 4 b/[R²(1-a/R^4)].                   (6)

The latter follows from H>=gamma² and
1-4a delta²/H²>=1-a/gamma^4. Thus every unit tail direction, even
one selected adversarially after seeing the source, becomes flat in
quadratic information order as height tends to infinity. The statement
is not about averaging or about ignoring any off-line mode.
The curvature upper bound decreases as R^-1, whereas information
strain upper bound decreases as R^-2.

Moreover ACT's inherited N(t)<=t log t for t>=T gives
sum_(gamma>R) gamma^-2 <= 2(log R+1)/R by partial summation with
multiplicities (drop a nonpositive boundary term).
Therefore, on the comparison space, with two eigenvalues per mode,

    ||Q_R C Q_R||_HS² <= 64a(log R+1)/R,
    ||Q_R D Q_R||_1 <=16b(log R+1)/[R(1-a/R^4)].          (7)

The unweighted trace-class/Hilbert-Schmidt multiplicities count distinct
atoms, bounded by the zero count with multiplicity; the weighted
coordinate norms do not reduce eigenvalues. Hence C is Hilbert-Schmidt,
D trace class, and retaining a finite head plus tail has controlled
norm cost. No actual zero locations beyond inherited estimates are
used, and no new zero-height verification is claimed.

At R=T the imported Platt--Trudgian zero-height result gives P_T D P_T=0.
Thus (6) also bounds the full D by <1.27e-23, as in SIF, while the
archived actual moment c1-c2 implies ||C e||_*²/||e||_*²>0.92.
For R>T the finite head could contain a hypothetical off-line mode;
one must not assume P_R D P_R=0. The exact decomposition
D=P_R D P_R+Q_R D Q_R is a source-faithful separation, not a new
metric on which a finite head is automatically invisible.

## T5. Recognition completion: norm flattening on the unresolved polynomial complement

The high-mode decomposition does not require an explicit zero
catalogue or selecting a special source direction to define a limit.
Let V_n be the paired polynomial word-radius space E_n of SIF in the
positive comparison norm, P_n its orthogonal projection, Q_n=I-P_n.
These are not the signed Hankel-compression projections in T1.
By SIF-T6's density proof P_n increases strongly to I in this same
actual source completion (no RH needed). Completeness means both
P_n and Q_n readings remain available; no new condition on D is imposed.

For any compact operator K, ||Q_n K|| and ||K Q_n|| tend to zero:
finite-rank approximants reduce this to uniform convergence on a
finite-dimensional range, then use ||Q_n||<=1. Consequently

    ||Q_n D Q_n|| -> 0,   ||Q_n C Q_n|| -> 0,
    ||D-P_n D P_n|| -> 0, ||C-P_n C P_n|| -> 0.          (8)

For D the convergence of the full reconstruction also holds in
trace norm: approximate D by a finite-mode truncation in trace norm
using (7), compressions are trace-norm contractions, and on the
fixed finite-rank truncation strong convergence of the projections
implies trace-norm convergence by the finite rank bound.
Analogously C is reconstructed in Hilbert-Schmidt norm using (7).
This verifies unconditional infinite-depth tail flatness even for
worst directions in the unresolved comparison fibre. It neither
identifies polynomial degree with zero height nor claims a uniform
polynomial-depth rate from (6).

The opposite, retained information, has the exact monotone limit

    ||P_n D P_n|| increases to ||D||.                     (9)

Indeed D is self-adjoint, so the norm of its compressed quadratic
form is the supremum of absolute Rayleigh readings on the nested
unit spheres. Density or (8) proves convergence. Thus recognition
completion can *detect* a nonzero strain with some finite polynomial
witness; it cannot erase that strain in the limit. SIF's all-input
flatness condition ||D||=0 is equivalent to RH. Tail-flatness (8)
is unconditional and not equivalent to the global gate. A finite
rank nonzero D can have exactly zero sufficiently deep spectral
tails while the full strain stays strictly positive. The replay
uses a rational off-line synthetic mode precisely to separate these.

## T6. Actual finite directional certificates

At anchor 3249/4, pin the 16-moment archive from Layered T4 and
replay outward 110-place LDL for H,A,B,A-H/10000,81H/100-A.
Construct the symmetric Jacobi matrices of X_N using diagonal
1-alpha_j, positive sign-conjugated adjacent sqrt(beta_j) and no
other entries. Each squared-root interval is obtained by integer
square roots of grid endpoints. They are entrywise nonnegative,
so differences of embedded power entries are nonnegative by the
walk expansion; this is not a claim of positive-semidefinite
individual power defects. In particular all entries of Delta_N
are nonnegative in this basis.

For L=2048, compute entrywise interval enclosure of
S_N=sum_(k=1)^L f_k (E* X_(N+1)^k E-X_N^k).
For positive v, the lower bound on ||Delta_N|| is v^T S_N^- v/||v||²
because the omitted entries are nonnegative; use the exact
last-direction reading as another lower bound. The upper bound is
max_i (S_N^+ v)_i/v_i + tau_L max row sum of the leading N block
of the larger Lth power, where tau_L=(22/7)²-sum_(k=1)^L f_k.
The scaled row sum is an operator spectral-radius upper bound by
diagonal similarity (S_N is symmetric), and for k>=L both
compressed positive powers are <= their Lth powers. Each power
defect's norm is <= the larger of their norms; nonnegative walk
entries ensure the bigger compressed Lth power dominates the
old one entrywise. Thus the tail estimate is valid. All interval
endpoints are rational, including the positive scaling vector;
its choice merely sharpens the bound, not a preferred source
direction or isotropic hypothesis. Record all seven norm
enclosures and boundary beta enclosures. They are finite, not
assertions about not-yet-certified actual source layers.

**Actual finite rebound, versus mean dilution.** The operator-norm
intervals for transitions 6->7 and 7->8 are respectively
[0.377336026,0.377336249] and [0.393605092,0.393612132].
They are disjoint in the increasing direction. The diagnostic
normalized trace intervals for the same transitions decrease
(about 0.070077 and 0.062689); the verifier certifies this contrast
independently. This trace diagnostic is not used to select any direction
or in any proof of flatness. Thus the actual directional response is
already *nonmonotone* across the certified finite bank, despite the
decreasing RCS scalarized responses. No monotonic directional bound
may be inferred from trace dilution.

The verifier also checks actual c1-c2, high-height norm and
ideal-norm bounds with rational upward log(R) <= bit_length(R)
for integer R, exact mode identity (5) using squared magnitudes,
and the constant-boundary and off-line negative controls.
These are finite controls of analytic formulas, not a substitute
for written proofs, empirical validation or a fresh prime/Gamma
source evaluation.

## T7. Remaining arithmetic gate

No unobserved actual Hankel pivot is inferred from compactness of the
different positive comparison realization. Establishing that all
actual signed source moments admit the positive ILC realization still
requires the all-depth sign theorem equivalent to RH. Equivalently,
the remaining SIF arithmetic gate is the exact vanishing of every
retained information-order strain, not tail flatness. The new results
close the direction-dependent infinite tail question, prove
conditional square-summable curvature innovation on the actual
positive tower, and identify the finite-head obstruction to claiming
global flatness. Standard polynomial density, compact operator,
trace ideal and elementary Jacobi/power bounds are reused explicitly.

Replay: python -B papers/directional-information-flatness/verify.py --check.
