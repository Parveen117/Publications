# Residue-Driven Recognition and Curvature Learning (RRCL-1–8)

**Author: Monty · 2 January 2027 · mathematical research candidate.**

**Scope:** training-free, sequential exact identification of a declared finite
affine law family, including native cut-loop EMK Seam Curvature. Learning here
means shrinking the compatible law family using supplied observations and
choosing informative future observations. No training corpus, labels,
loss minimization, gradient descent, neural weights or statistical distribution
is required. No new foundational axiom, software implementation, independent
proof review, empirical physical validation or universal learning claim.

## 1. Source lineage and missing mathematical step

Read these sources at the public Recognition Kernel Framework revision
[c73b825](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/tree/c73b8250b6248bd507136eca6628be479bbf21fb):

- [RRC](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c73b8250b6248bd507136eca6628be479bbf21fb/RECOGNITION_RESIDUE_CALCULUS.md)
  and [RSC T24](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c73b8250b6248bd507136eca6628be479bbf21fb/theorum/24_clock_free_recognition_seam_cut_calculus.md):
  typed cuts, residue, complementary memory and path composition. RRC names the
  parent logic; this note gives an explicit finite affine observation adapter.
  The prediction discrepancy below is not identified with every RSC residue.
- [AEG-1–3](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c73b8250b6248bd507136eca6628be479bbf21fb/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md):
  least adaptive cut extension by omitted response, and recovery of the
  compressed curvature defect with frame correction. AEG has a positive
  pairing and known operators. Here the unknown is a persistent finite law;
  no pairing is required.
- [T48](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c73b8250b6248bd507136eca6628be479bbf21fb/theorum/48_emk_algebra_cut_graded_curvature_theorem.md):
  actual even/odd cut-loop coefficient [G_e,G_o] in the native EMK algebra.
  Distinguish this from connection or metric curvature; see
  [seam-curvature terminology](../../SEAM_CURVATURE.md).
- [NCRL v0.4](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c73b8250b6248bd507136eca6628be479bbf21fb/applications/recognition_unified/NATIVE_CURVATURE_LEARNING.md)
  identifies the signed T48 coefficient with a supervised split gain;
  [NECL v0.5](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/c73b8250b6248bd507136eca6628be479bbf21fb/applications/recognition_unified/NATIVE_EXPONENTIAL_LEARNING.md)
  derives a declared anchored exponential update and chronological blocks.
  Neither is assumed to discover unknown law coefficients without targets.
  The new task is to learn law and curvature **from the observation itself**,
  protect unresolved distinctions even at zero prediction discrepancy, eliminate
  episode-specific nuisance channels, and select measurements by provable
  target-ambiguity reduction. The older supervised paths remain valid on
  their separate contracts.

Standard mathematical relatives include quotient spaces, Gaussian elimination,
linear identifiability, observability, nuisance-parameter elimination and
set-membership estimation. No priority over these classical results is claimed.
This is their source-typed integration with native signed curvature and
recognition memory, not replacement of the framework's other geometries.

## 2. Contract: chronological cut, persistent law and observer-local memory

Work over a field F (Q for exact rational examples, R for calibrated real
readings). Let the finite parameter space V have dimension d. A law
theta in V is fixed over the stated validity window; initially the admitted
family A_0 = a_0 + K_0 is a nonempty affine set. A law includes only declared
coordinates, not an arbitrary mathematical theorem or all physical reality.
Constant terms may be subtracted in advance. Observation index t is event
order, not an assumed physical clock.

Each completed observation episode supplies

    y_t = L_t theta + N_t xi_t,

where L_t:V -> Y_t and N_t:W_t -> Y_t are known linear maps, y_t is
an actual typed reading, and xi_t is an arbitrary local nuisance (offset,
unresolved initial condition, etc.). It may change at every episode.
Components in one episode share exactly the nuisance variables specified
by N_t. Declared calibration, source map, units, path order and valid scope
must precede the measurement. No equality between nuisance values at
different episodes is presumed. If a nuisance is persistent, it belongs
in theta or in a declared cross-episode constraint, not an independent W_t.

Choose Q_t:Y_t -> Y_t/im N_t to be the quotient (or any full-row-rank
coordinate realization with ker Q_t = im N_t). Define

    E_t = Q_t L_t,       b_t = Q_t y_t.

The letter Q_t denotes this quotient, not necessarily the complementary
orthogonal projector in RSC/AEG. Let C:V -> Z be a declared target map,
possibly the direct sum of ordinary recognition targets and signed
curvature targets. The target and the observation need not be equal.
The mathematical state is the affine consistency set A_t, with a
noncanonical representative a_t and an exact complementary memory K_t.
A representative is not a certified point prediction unless the target
is constant over the whole set.

## RRCL-1. Exact nuisance-quotient recognition and chronological memory

For each completed episode, define

    A_t = { theta in A_(t-1) : E_t theta = b_t }.

For every theta, E_t theta=b_t iff there exists xi_t with
y_t=L_t theta+N_t xi_t.

**Proof.** The first equality holds iff Q_t(y_t-L_t theta)=0,
equivalently y_t-L_t theta is in im N_t, exactly the existence
condition. Because the nuisances are independent between episodes,
induction shows A_t contains exactly the laws compatible with all
admitted episodes, not just the latest. If nonempty it is a translate
of K_t=K_0 intersect ker E_1 intersect ... intersect ker E_t.
Repeated or redundant observations add no rank; inconsistent observations
produce the empty set. A_t is independent of the order used to process
a fixed, already supplied collection of episodes with the same validity
window and typing. Adaptive choices of new episodes may depend on order.
QED.

All future law queries can be computed from A_t and the declared
maps; retain a row basis and compatible right-hand sides, or a_t and
a basis of K_t. This is exact affine compression for those queries.
It does not preserve all original packet bytes, individual nuisances,
provenance or contradictory raw evidence: retain a separate ledger
for those purposes. A_0 and each nonempty A_t are nested.

## RRCL-2. Residue-driven correction without destroying old recognition

Before a new episode choose a_t-1 in A_t-1 and let K=K_t-1.
The quotient observation discrepancy and restricted sensitivity are

    r_t = b_t - E_t a_(t-1),
    H_t = E_t restricted to K.

There is an exact compatible correction iff r_t belongs to im H_t.
If it does, choose any linear section S:im H_t -> K with H_t S=I
(exists by basis extension), and set

    a_t = a_(t-1) + S r_t,
    K_t = ker H_t inside K,
    A_t = a_t + K_t.

**Proof.** Every previously compatible point is a_(t-1)+k for k in K.
The new equation reads H_t k=r_t. Its complete solution set is
S r_t+ker H_t if consistent, empty otherwise. Hence all old constraints
remain exact and the update is independent of the section as an affine
set. The representative depends on section; no preferred norm/metric
or universally optimal representative is asserted. QED.

The **uncompensable discrepancy** is the class [r_t] in
Y'_t/im H_t, where Y'_t=Y_t/im N_t. It is independent of the chosen
previous representative. It is zero iff the model still fits. A nonzero
class is not a learned curvature value: it rejects the present
contract (law family, stationarity, calibration, noise or declared
nuisance model may be at fault). Preserve the rejected episode.

Important distinctions:

- H_t=0, r_t=0: redundant observation.
- H_t!=0, r_t=0: still new recognition, because K strictly shrinks.
  Zero point discrepancy does NOT imply no learning.
- r_t in im H_t: compatible correction, possibly zero.
- r_t outside im H_t: contradiction; never erase a past constraint
  or invent a new curvature value to force agreement.

For a compatible episode the exact innovation count is rank H_t:
dim K_t=dim K-rank H_t. Therefore over any compatible sequence
sum_t rank H_t <= dim K_0. This counts acquired independent law
constraints, not elapsed time, sample count, compute cost or a
guarantee that informative measurements exist.

## RRCL-3. Learn signed curvature without identifying the whole law

For a nonempty A=a+K, the admissible target values are

    C(A) = C a + C K,     delta_C = dim(C K).

The target is recognized exactly iff C K=0 (equivalently K subset ker C).
A scalar target c is identified iff its restriction on K vanishes.
There may still be unrecognized law directions after target closure.

Let H=E_t|K be the next compatible episode and G=C|K.
Then

    delta_C(old)-delta_C(new)
      = rank H - rank(H restricted to ker G)
      = dim(row H intersect row G)                 (1)

where rows live in the algebraic dual K*. This count depends only on
the proposed read maps and existing memory, not the eventual compatible
measurement values.

**Proof.** The new target ambiguity is G(ker H).
The dimension is dim ker H - dim(ker H intersect ker G).
Write these dimensions as dim K-rank H and
dim ker G-rank(H|ker G); subtract from rank G=dim K-dim ker G.
For the second equality, restriction of row H to ker G has kernel
row H intersect annihilator(ker G)=row H intersect row G.
Use rank-nullity of that restriction. QED.

Thus for a scalar admissible measurement h, one new target degree is
recognized exactly when h is nonzero on K and factors through G;
otherwise h can still learn a nuisance law direction without reducing
the present target dimension. For a batch the intersection formula
is exact, including synergistic batches where no individual raw reading
identifies a target. No magnitude or orientation is discarded: delta_C
is only the unresolved dimension, while C(A) keeps signed values.

An equivalent certificate is a row representation of the newly
recognized target functional on the accumulated restricted observations,
which yields its exact prediction by the corresponding combination of
right-hand sides. If not recognized, a vector k in K with Ck != 0 is
an indistinguishability witness: a and a+k share all recorded readings
up to admissible nuisances, but disagree on the target. This is a
constructive impossibility condition, not a confidence score.

## RRCL-4. Demand-driven self-selection and finite target closure

Fix a menu of typed feasible future episode maps (including joint
measurements with declared shared nuisances). Recompute their prospective
target gains from (1) on the current K. Select a positive-gain episode
when one exists, with a declared cost/tie rule. When no single episode
has positive target gain, consider permitted batches: individually
unhelpful constraints may jointly have nonzero gain. Do not subtract
measurements between unrelated episodes as if they shared nuisance.

Let M be the set of all admitted individual/batch observation rows
after nuisance elimination. The target is eventually recognizable
using a finite selection from this menu iff

    K intersect (intersection over E in M of ker E) subset ker C. (2)

**Proof.** All menu observations preserve the subspace on the left,
so inclusion is necessary. Conversely restrictions E|K span a subspace
of K* of dimension <= dim K. A finite basis can be selected from the
rows of finitely many episodes (taking complete episodes if needed).
Their common kernel equals the intersection in (2). Under compatible
observations they yield target closure. QED.

If a positive gain remains available, each such completed compatible
episode strictly reduces integer delta_C, so there can be at most
delta_C(initial) positive-gain episodes. Intermediate zero-target-gain
episodes may be necessary; total rank-increasing episodes <= dim K_0.
Any menu-dependent waiting time, costs, accessibility, calibration
and noise are separate. Greedy gain maximizes a *single* equal-cost
episode's rank gain, not global optimality over arbitrary actions.
With a finite menu one can inspect joint rank for the remaining bank;
if (2) fails, report the explicit unresolved target witness, not
artificial closure. No unconstrained infinite search guarantee.

## RRCL-5. Native signed cut-loop curvature is an actual learnable target

Use T48's admitted EMK matrices

    K = [[0,1],[1,0]],    R = [[0,-1],[1,0]],
    RK = [[-1,0],[0,1]],  K^2=I, R^2=-I, RK=-KR.

In this section K is the cut involution, distinct from the ambiguity
subspaces K_t. Fix the even generator G_e=K and let the unknown persistent
odd generator be

    G_o(theta) = a R + b RK,       theta=(a,b).

The T48 signed cut-loop coefficient is exactly

    F(theta) = [K,G_o(theta)] = -2a RK -2b R.       (3)

**Proof.** [K,R]=-2RK and [K,RK]=-2R. Linearity gives (3).
For a declared input v and read B, the paired route output is
B K G_o(theta)v minus B G_o(theta)K v, exactly B F(theta)v.
Both maps are linear in theta since one generator is fixed.
A matched additive nuisance common to both routes is annihilated
by Q=(1,-1). The target is therefore learned by RRCL-1–4, not
postulated to be the discrepancy of arbitrary measurements. QED.

Generalization: for exact known endomorphisms A,B on a state carrier
and an unknown input theta, the same argument uses C=J(AB-BA).
For a frame-corrected connection, the actual signed derivative and
frame-subtraction terms must be included in the target/read maps.
For unknown A and B, the bracket is bilinear; use only a declared
finite exact linear feature lift with its feasibility relations, or
a compatible nonlinear set solver. Relaxing lift feasibility gives
an outer set and may not identify all genuinely feasible targets.
No general metric/spacetime curvature, Yang–Mills, Maxwell or Einstein
law is identified simply by (3).

**Coordinate covariance.** Under an invertible change theta'=D theta
and a matched output change y'=U y, transform L'=U L D^-1,
N'=U N (same nuisance coordinates) and C'=C D^-1.
Then A'_t=D A_t and C'(A'_t)=C(A_t); quotient maps are
intertwined by U. Equations (1)–(2) and innovation counts are invariant.
For transported cut operators the usual matched conjugation/intertwining
gives [S K S^-1,S G_o S^-1]=S F S^-1. This establishes a
coordinate-independent learning result, not equivalence across
unrelated domains without their calibrated maps.

### Exact sequential example (derived values, not lab data)

Take v=e_1, theta unknown, and read the first coordinate of both ordered
paths with a common observer offset eta_1. Predeclare their difference
as 2a. The maps are

    y_AB = eta_1 + a,    y_BA = eta_1 - a.

Each reading *alone* can be explained by an arbitrary offset and gives
no law constraint. Together, y_AB=9 and y_BA=5 yield 2a=4, hence a=2.
The law set is (2,b) with b arbitrary: delta_F reduces from 2 to 1.
The engine now predicts a reversal of the contrast, -4, before any
further reading; it must abstain on the second component.

In a subsequent episode use the second coordinate, with independent
common offset eta_2, giving

    y_AB = eta_2 - b,    y_BA = eta_2 + b.

The observed example values -4 and 2 give -2b=-6, hence b=3.
Now delta_F=0 and

    G_o = 2R+3RK = [[-3,-2],[2,3]],
    F   = -4RK-6R = [[4,6],[-6,-4]].

The engine can predict G_o e_2=(-2,3) and F e_2=(6,-4) for a
separately supplied matched protocol. These are analytically derived
test predictions, not verified observations. No dataset or training
algorithm was used. A future reversal of the first paired path with
both components calibrated must reproduce -4 in the first component
at the stated exact model and fixed law; a contrast of -5 is a
contradiction, not permission to alter a while declaring history fit.

Negative control: with independent offsets for AB and BA in the
*same* pair, N=I and the quotient is zero. Any contrast is compatible
with arbitrary a,b. Comparing AB at one time to BA at another time
with unconstrained offsets is equally invalid. A zero observed
contrast alone never establishes zero full curvature unless target
closure has been shown.

## RRCL-6. Learning under declared law evolution and bounded errors

**Known evolution.** Let theta_t=D_t theta_0+d_t with known linear D_t
and known translations d_t (including products of prescribed updates);
no invertibility is necessary. Subtract L_t d_t and use
Q_t L_t D_t as the episode map on the initial parameter.
RRCL-1–4 apply exactly to theta_0; the future target at s is
C_s D_s theta_0+C_s d_s. This learns persistent initial distinctions
from changing readings, without treating changed states as
contradictions. Arbitrary unknown time dependence is not identifiable
without an additional law family or measurements: a new independent
parameter at each time can fit a new value without predicting the next.
The finite rank budget is over the declared persistent coordinates only.

**Bounded error.** Over R let noise epsilon_t lie in a supplied
bounded set B_t (e.g. calibrated error box), such that

    y_t = L_t theta + N_t xi_t + epsilon_t.

The exact updated feasible set is

    A_t = A_(t-1) intersect {theta : b_t-E_t theta in Q_t B_t}.

This follows from RRCL-1 after subtracting epsilon_t; the projected
error set Q_t B_t retains correlations. If the actual law satisfies
all assumptions, it remains in every A_t by induction. The target
sets C(A_t) are nested; for a scalar c their infimum/supremum produce
a guaranteed enclosure (possibly unbounded or unattained). With compact
A_0 and closed error sets, a nested nonempty sequence has nonempty
intersection, and continuous scalar target extrema converge to those
on the limiting set: take maximizing/minimizing subsequences using
compactness and each past closed constraint. Equality of limits
requires target constancy on that intersection, not merely infinitely
many observations. Repeating the same bounded-error observation may
leave nonzero width indefinitely.

For a derived scalar row c=lambda^T E from a stacked episode map,
c theta=lambda^T b-lambda^T Q epsilon. With calibrated coordinate
bounds |epsilon_i|<=s_i, a valid error bound is
sum_i |(lambda^T Q)_i| s_i. Retain the actual joint Q when combining
errors; independent interval replacement may widen the enclosure.
This is a certificate of bounded-error recognition, not exact
denoising or a probability statement. In noisy mode the affine rank
count is only a structural diagnostic, not a precision guarantee.

## RRCL-7. Model-growth gate: when residue asks for a new law direction

Learning within a fixed family cannot explain an uncompensable residue
by adjusting its representative. To explore a larger **declared**
family, let V=V_old+W in a supplied common larger coordinate carrier,
where the old prior is theta_ref+V_old and W is a candidate extension
space. Stack all original nuisance-eliminated maps E and values b,
including a rejected episode; the newly proposed coordinates must have
source-defined actions on these past maps, not fabricated readings.
Let r=b-E theta_ref and pi be quotient by E(V_old).

A compatible extension exists iff

    pi r is in im(pi E|W).

**Proof.** E(v+w)=r is solvable with v in V_old,w in W iff there
is w with r-Ew in E(V_old), exactly the quotient equation. Once w
is found, solve for v and retain all compatible solutions. QED.

If pi r != 0, no zero-dimensional extension suffices; an unrestricted
single new direction span(w) within W suffices if the equation has a
solution. If the allowed additions are *predeclared modes* w_j rather
than arbitrary linear combinations, the least lawful mode count is
the smallest admitted subset whose projected images span pi r.
That is a finite selection problem, not a guaranteed efficient search.
Coefficients can be nonunique; a fit after extension is not proof
that the new mode is real. Require a fresh prospective discriminating
measurement where the old and new predicted target sets differ,
including measurement error and nuisance. If candidate maps cannot
be applied to old protocols, retain a separate revised model and
mark cross-history replay missing. Never silently overwrite the old
law or call a fitted residual a physical curvature.

This closes an exact conditional model-repair gate: discrepancy can
request an enlarged representation, acceptance still requires
compatible observations and future testable consequences. No claim
to automatically invent arbitrary new laws from arbitrary events.

## RRCL-8. Learning loop, prediction record and independent test boundary

The mathematical architecture is one common loop, not a new detached
engine:

1. Declare source family, target (recognition and/or signed EMK Seam
   Curvature), observation maps, nuisance/uncertainty, and validity window.
2. Before a reading, record the predicted set, current ambiguity,
   chosen feasible measurement and projected target gain.
3. Receive actual typed readings. Form the signed quotient discrepancy;
   separate compatible innovation, redundant observations, and rejection.
4. Update the exact complementary memory and affine family or bounded
   feasible set; retain original evidence separately.
5. Predict only identified quantities or certified enclosures; otherwise
   request a discriminating observation using RRCL-3/4. On contradiction,
   use RRCL-7 only under a separately proposed lawful extension.
6. Repeat in event order, taking known law evolution into account.

Prospective validation: freeze the two T48 routes, common-offset model,
targets and protocols before taking observations. Verify the derived
contrasts and sign reversal, compare directly with quotient linear
elimination on the same inputs, include independent-offset and
inconsistent-repeat controls, and preserve all failures as well as
agreements. The arithmetic fixture is a written exact example only.
A physical implementation requires its own calibrated realization of
the maps and a matched independent experiment; synthetic playback is
not laboratory validation. In IoT, AI, Pāṇini rule systems or physics,
the same abstract learning update is available only when a source-
faithful typed law family and compatible observations are established.
No SDK changes, training run, benchmark, numerical certificate replay,
or empirical test is made in this candidate.

**Open next gate:** develop source-specific nonlinear/dynamic law
families, feasibility-preserving lifts and a cost/uncertainty-aware
measurement selector; prove their identifiability and stability before
adding a native operational RNKE/SDK learning interface.

**Evidence boundary:** written derivations and algebraic examples in
this candidate; independent proof review, executable verification and
independent experimental evidence are missing. Prior source
certificates are not transferred as evidence of these new statements.
The claim of a completed universal autonomous learner is not made.
