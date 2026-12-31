# ORDC-1–8 — Observer and response dynamics: recognition, apparent repetition, and the next distinction

30 December 2026. Recognition Kernel Framework, Publications.

## Central result

The observed response and the observer's recognition update are linked
exactly by a typed complementary residue. On the existing IRH actual
absolute-response hierarchy the residue is rank one at every finite cut.
Its amplitude is fixed by the source's consecutive Schur norms; its
normalized commutator is an oriented quarter-turn between the previous and
the next recognition directions. RCG's lossless graph change recovers
the support of this same residue, not its amplitude.

Two readings can coincide on every presently recognized coordinate yet
differ at the very next one. More strongly, in the SAME actual source,
for EVERY finite recognition depth and EVERY positive integer delay,
a non-repeating response orbit can have exactly the finite repetition
transcript of a genuinely fixed state. Apparent repetition and its failure
are therefore derived distinctions, not axioms or a separately supplied
memory register.

## Frozen antecedents, scope and notation

- [RCG-1–7, PR #405 exact head](https://github.com/Monty-Dabas/Publications/blob/c31690bfd6c0146d32cff7bf632650b46e8c865e/papers/cut-recognition-generated-change/THEOREM.md):
  least adequate retained refinement, orthogonal innovation, graph lift
  and signed Cayley coordinate. Its unit-slope graph is a convention,
  not a physical angle selection.
- [IRH-1–8, PR #406 exact head](https://github.com/Monty-Dabas/Publications/blob/c1a8d74b2dda2d0abc29b5c9c14f9ba5c3889f02/papers/intrinsic-recognition-horizon/THEOREM.md):
  SII actual positive absolute-energy source, native cut M, squared
  absolute response X=M* M, infinitely many distinct x_mu in (0,1),
  cyclic seed e, increasing polynomial recognition L_N, projections
  P_N, and h_N=||(I-P_N) X^N e||²>0 at every finite N.
- [LDC-T1](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/native-layer-depth-compatibility/THEOREM.md):
  multiplication compression and boundary Schur norm law.
- [SII-T1–4](https://github.com/Monty-Dabas/Publications/blob/fe7fd904a964be308641d2752cb1bcdb9eb5469c/papers/layered-shunya/prime-gamma-flux/INTRINSIC_REFINEMENT.md):
  source's positive absolute norm, actual high-mode estimates and
  native cut invariance. These do not establish the signed RH gate.

Use the IRH normalized absolute-energy pairing (inner product linear
in the second argument). Thus X is bounded self-adjoint, 0<=X<=I,
and is multiplication by x_mu=|C_eta(mu)|²<1 on every actual node.
In particular I-X^ell is injective for each integer ell>=1,
even though it need not have a bounded inverse. Let x,y denote source
states (vectors), not the scalar node coordinate; use z for a polynomial
variable. No physical clock, motion, independent memory register,
prior experience of an unequal pair, or metaphysical observer axiom
is postulated. The comparison protocol uses the already inherited
retained recognition coordinates. Its retention is essential and is
not claimed to have emerged from a wholly memoryless physical system.
Ordered iteration counts index applications of X, not physical time.
The original holomorphic/ signed source positivity remains open.

## ORDC-1. A distinction is relative to a recognition map

For an orthogonal recognition projection P and a pair of source states
u,v, let d=u-v. The recognized outputs coincide iff

    Pu=Pv iff P d=0 iff d belongs to Ker P.

So equality of readings is induced by the projection, and is not
asserted to be equality of the underlying source states. For P<=Q,
let D=Q-P. Orthogonal decomposition gives the exact identity

    ||Q d||² = ||P d||² + ||D d||².

In particular if the old recognition cannot distinguish the pair, the
new recognition distinguishes it iff D d!=0. The refinement cannot
erase an old distinction. This is true even if both source states are
held fixed while the recognition map changes. Conversely if u=v,
no change of a *common* recognition map makes them unequal.
One must not compare outputs from different uncalibrated maps and
call the difference a source-state change.

The two alternatives (same recognized reading or different recognized
reading) arise from the kernel and its complement, not from a prior
example of repetition or non-repetition. The existence of an actual
prior unequal observation is not logically necessary: an injective
known recognition map may certify an equal pair immediately.
The relevant mathematical requirement is distinguishing capacity.

## ORDC-2. Necessary and sufficient source–observer coupling

Consider a finite-rank recognition P in a positive Hilbert carrier
and a bounded self-adjoint source response X. Put

    E=(I-P) X P,   C=[X,P]=XP-PX=E-E*.

Then E²=0=(E*)², Ran E lies in Ker P, and Ran E* lies in Ran P.
The least linear adequate extension Q is the orthogonal projection
onto Ran P + Ran E. Indeed retaining Ran P and absorbing X Ran P
is exactly retaining Ran P and absorbing Ran E. Because Ran E is
finite-dimensional and orthogonal to Ran P,

    D=Q-P=Proj_Ran(E)=support(EE*),
    DE=E,   E*D=E*,
    C*C=EE*+E*E,
    ||C||_HS²=2||E||_HS².

Here support is projection onto the positive spectral subspace of
the finite-rank positive operator EE*. The formula follows from
Ran E=(Ker E*)^perp inside the finite-dimensional range closure.
Hence the exact equivalence is

    C!=0 iff E!=0 iff D!=0 iff Q!=P.

For a non-self-adjoint response, E still selects the least retained
linear extension, but a commutator can also detect the independent
incoming corner P X(I-P);
the displayed commutator equivalence uses self-adjointness.
For the SRC partition-algebra version of RCG, D may strictly exceed
Proj_Ran(E) because of nonlinear cell algebra closure. This theorem
uses IRH's linear recognition and does not conflate these cases.

With the inherited ordered doubled carrier, let
Dbar=diag(D,D), R=[[0,-I],[I,0]], J(P)=[[I-P,P],[P,-(I-P)]].
RCG and IRH give

    A=R Dbar, A*A=Dbar, A²=-Dbar,
    J(Q)=(I+A)(I-A)^(-1) J(P).

Thus observer graph-change support is exactly the outgoing response
leakage support on both legs. The necessary-and-sufficient coupling
concerns failure of response invariance, not every possible motion
of an observed state. A gives the support, not the values of E:
positive rescaling of X preserves D and A while scaling E and C
(and need not preserve the IRH normalization). This is why signed
recognition change alone cannot be a universal force magnitude.

## ORDC-3. Intrinsic source amplitude and native oriented turn at every depth

Use IRH's actual L_N, and P_0=0. Set

    v_j=(I-P_j)X^j e,     h_j=||v_j||²,   h_0=1,
    f_j=v_j/sqrt(h_j),   Delta_j=P_(j+1)-P_j.

The h_j are strictly positive for every j by IRH. Delta_j is the
rank-one projection onto f_j. For u in L_N write it as a polynomial
of degree<N applied to e. Multiplying by X and projecting out L_N
leaves only the leading degree-(N-1) coefficient times v_N.
This coefficient equals <v_(N-1),u>/h_(N-1), since v_(N-1)
is the monic orthogonal polynomial vector. Therefore, with
beta_N=h_N/h_(N-1),

    E_N=v_N <v_(N-1), . >/h_(N-1)
       =sqrt(beta_N) f_N <f_(N-1), . >,
    E_N E_N* = beta_N Delta_N,
    E_N* E_N = beta_N Delta_(N-1),
    C_N=[X,P_N]=E_N-E_N*,
    C_N²=-beta_N (Delta_(N-1)+Delta_N).

In particular

    ||C_N||_HS²=2 beta_N,
    A_N=R diag(E_N E_N*, E_N E_N*)/beta_N.

This quantitatively links source coupling and observer innovation,
without replacing amplitude by the graph normalization. As in LDC,
beta_N<1/4: on L_N, with Y_N the compression of X,
Y_N-Y_N² = P_N(X-X²)P_N + E_N*E_N.
The first form is strictly positive on L_N by the infinite positive
interior support, while Y_N-Y_N²<=I/4. Test at f_(N-1) to obtain
0<beta_N<1/4.

The normalized native skew operator C_N/sqrt(beta_N) acts by
f_(N-1)->f_N, f_N->-f_(N-1), and vanishes on the orthogonal
complement. Its square is minus the projection onto precisely those
two directions. Hence the source itself selects the oriented
quarter-turn between consecutive recognition directions. The basis
vectors f_j are fixed by the monic source convention (positive
normalization); no external orientation of these two vectors is
selected. This is a different native two-dimensional operator from
RCG's auxiliary doubled graph rotation. It supplies an actual
relative coupling scale sqrt(beta_N) in the inherited dimensionless
absolute-response observable, not a universal physical frequency.

## ORDC-4. Exact next-distinction law

Define the source-sensitive readings r_k(u)=<X^k e,u>.
Self-adjointness gives r_k(u)=<e,X^k u>, so these can be read
either as recognition coordinates or as successive scalar responses
of the same source to the given preparation.

The complete retained coordinate list r_0,...,r_(N-1) coincides
for u and v iff P_N(u-v)=0, since X^k e span L_N.
Suppose they coincide and let d=u-v. Decompose X^N e as an old
component plus v_N. Then

    r_N(u)-r_N(v)=<v_N,d>,
    |r_N(u)-r_N(v)|²=h_N ||Delta_N d||²
                     =h_N ||A_N (d,0)||².

The last equality follows from A_N*A_N=diag(Delta_N,Delta_N).
Thus the first new distinguishability is measured EXACTLY by
the observer's new recognition direction and the actual Schur norm.
This is a more specific necessary relation than merely saying that
observer or source dynamics is present.

In particular if there is no new recognition direction there is
no fresh distinction in the specified least-adequate step; if the
direction exists, a pair whose difference lies in that direction
is distinguishable by the new reading. It is not asserted that
EVERY pair is distinguished by that new reading. A finite prefix
cannot settle equality of arbitrary states in the infinite cyclic
space. All cyclic readings together can settle equality there,
because their span is dense; outside it, source-dark components
would remain indistinguishable in this protocol.

## ORDC-5. Same actual source, apparent repetition versus true repetition

This strengthens IRH-7's two-completion cave obstruction: here the
source X is fixed and known, so no two hypothetical source models
are needed. A repeat of a state after ell>=1 applications means
X^ell u=u. In this particular actual absolute channel all x_mu<1,
so I-X^ell is injective and only u=0 repeats exactly. The zero
preparation is fixed and is an allowed vector in the same carrier.

For ANY N>=1 and ell>=1 take

    u=v_(N+ell)=(I-P_(N+ell)) X^(N+ell)e != 0,
    v=X^ell u.

They are genuinely different by injectivity. By orthogonality,
for every 0<=k<N,

    r_k(u)=0,
    r_k(v)=<X^(k+ell)e,u>=0.

The complete finite transcript for the pair is identical to that
of the fixed pair (0,0) in the SAME source. But at the first new
recognition coordinate,

    r_N(u)=0,
    r_N(v)=<X^(N+ell)e,v_(N+ell)>=h_(N+ell)>0.

This is an exact first distinguishing response for an actual
non-repeating orbit versus a genuinely repeating orbit, before
which even perfect measurements in that protocol cannot distinguish
them. It holds at every finite horizon and every positive delay.
It uses only the original source's independent polynomial readings.

For normalized u=f_(N+ell), the next difference is sqrt(h_(N+ell));
both normalized and unnormalized controls have explicit positive
bounds from IRH-6 at eta=1 in the chosen dimensionless channel.
A comparison using the externally supplied fact that the state is
nonzero, combined with the full known injectivity of I-X^ell, CAN
rule out literal repetition without waiting for a later reading.
The impossibility is for inference from the finite transcript
alone, not for all conceivable independently informed inference.

## ORDC-6. Apparent repetition need not be a zero reading

For fixed ell>=1 write B=I-X^ell. Its action is injective and
commutes with X. Let T_N be the orthogonal projection onto
B L_N. The vectors B X^j e, j=0,...,N, are independent by IRH
and injectivity. Define

    w=(I-T_N)B X^N e !=0,     a=(I-T_N)e.

For u=w and v=X^ell w, all r_k(u)-r_k(v)=<B X^k e,w>=0 for
k<N, while

    r_N(u)-r_N(v)=||w||²>0.

Furthermore a!=0. If a were zero, e=B p(X)e for some polynomial
degree<N; the polynomial 1-(1-z^ell)p(z) would vanish at infinitely
many distinct support values, hence identically, which is impossible
at z=1. Thus <e,a>=||a||²>0. Take u=a+t w with t selected from
{0,1,2}. The initial shared reading <e,u> and the next distinguishing
difference <B X^N e,u> are affine functions of t. The first is
not identically zero because its constant is ||a||²; the second
is not identically zero because its slope is ||w||². Each has
at most one zero in that three-element set. Some t makes BOTH
nonzero, while u remains orthogonal to B L_N and so all preceding
comparison differences are exactly zero.

This constructs finite apparent repetition of a nonzero observed
value that is subsequently distinguished, in one and the same
response source. No separate repetition, memory, or source change
has been assumed. Unlike ORDC-5 this nonzero shared transcript
is not claimed to be consistent with a genuinely fixed NONZERO
state of this actual source (none exists).

There is also a source-based positive lower bound on ||w||²
uniform in ell for fixed N. The projection definition says

    ||w||²=min_(p monic of degree N)
                 ||(I-X^ell)p(X)e||².

Use IRH-6's eta=1 actual selected N+1 height bands, separated x_j
with minimum gap g_N and weights at least w_min. On these bands,
1-x_j^ell>=1-x_j>=3/(4 L_N²). The same leading-coefficient
Lagrange bound gives

    E_a(1) ||w||² >= (3/(4 L_N²))² w_min g_N^(2N)/(N+1)² >0.

This is an unconditional exact all-depth rational lower bound on
the unnormalized distinguishing-response numerator of the witness w,
based on the pinned analytic tail estimates, not a fresh xi
evaluation. It does not bound every preparation's difference away
from zero. The nonzero shared-reading witness a+t w is an existence
statement; no uniform lower bound for both its outputs is claimed.

## ORDC-7. Recognition dynamics is not identical to observed dynamics

There are three different statements:

(1) The source state changes: X^ell u!=u.
(2) Its readout in a fixed observer changes: P X^ell u!=P u.
(3) The observer's recognition capacity changes: Q!=P.

(2) implies (1) for a fixed P. The converse fails by ORDC-5/6.
Statement (3), in the least-adequate linear recognition protocol,
is equivalent to nonzero E, not to (1) for a particular preparation.
For example, a finite X=diag(1/2,1/3) and P=diag(1,0) have E=0,
yet u=(1,0) produces a changing readout under iteration. Conversely
for the IRH source, every P_N has a nonzero next recognition
innovation even on a preparation held stationary while the map is
updated. In particular if a fixed u lies in Ran Delta_N,
P_N u=0 and P_(N+1)u=u, though u itself did not change.

So an observer need not change its recognition CAPACITY whenever
it detects ordinary source motion. But distinguishing previously
indistinguishable pairs by this nested protocol requires a fresh
recognition direction, or other sufficient source information.
A single constant output cannot distinguish two alternatives with
that same output. A lasting record, comparison of two presented
states or independently known source formula can serve that
information requirement. The retained coordinates here are the
mathematical comparison state already in IRH/RCG, not an additional
memory hypothesis. No derivation of a biological memory process or
conscious perception is claimed.

## ORDC-8. Boundaries, exact replay and interpretation

- Finite periodic dynamics exist (e.g. a nonidentity quarter-turn
  with fourth power I), and an injective fixed readout identifies
  them without increasing recognition rank. The result is not a
  universal requirement that dynamics must be infinite or recognition
  must always change.
- Knowing an equality does not logically require having witnessed a
  previous inequality. Capacity to distinguish alternatives is what
  matters. Apparent equality on an incomplete readout is weaker than
  actual equality; the previous sections quantify the missing distinction.
- The source's relative amplitude beta_N is determined by its
  retained absolute-energy hierarchy and not by an arbitrary
  unit-slope graph normalization. It is not a physical constant.
- The proof depends on the actual existing infinite source,
  its positive absolute norm, and the declared inherited linear
  recognition protocol. It neither proves signed RH positivity nor
  selects physical dynamics, memory, duration or perception.

The written proofs give the universal statements on their specified
domains. The companion exact standard-library Python certificate
replays rational synthetic finite analogues of the source/observer
coupling, rank-one boundary law, pair-comparison and same-orbit
witnesses, nonzero shared-readout construction, finite counterexamples,
and rational actual high-mode bound arithmetic from IRH. It does not
generate new actual xi zero data or constitute an empirical experiment.

    python3.12 -B papers/observer-response-distinction/verify.py --check

[Exact verifier](verify.py) · [Frozen certificate](CERTIFICATE.json).
