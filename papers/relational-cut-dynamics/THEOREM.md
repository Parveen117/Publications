# RCD-T1–7 — Complementary-memory-selected relational cut dynamics

29 December 2026 IST. Follow-on to the native stationary generator closure
[SGC](https://github.com/Parveen117/Publications/blob/175640a51a5d20e56f7a59cc3df1abd0bcc677dc/papers/layered-shunya/GENERATOR_CLOSURE.md).
This develops the interacting-cut candidate discussed after SGC. All results
below are finite-dimensional mathematical theorems on the declared positive
response fibres. No physical interaction strength, physical time, or universal
law is inferred from zero alone. Standard quadratic elimination (Schur
complement/Kron reduction), variational calculus and graph Laplacians are
reused. The new synthesis is their exact coupling to SGC's relative generator
and retained complementary memory.

## T1. Cut geometry and normalization

In a metric-compatible parallel frame let each observed cut be Hermitian
J_i with J_i²=I and each G_i=(D_s J_i)J_i. Use the real
Hilbert–Schmidt pairing <X,Y>=Re tr(X*Y). Then

    D_s J_i=G_i J_i,    G_i*=-G_i,    {G_i,J_i}=0,
    D_s G_i=(D_s² J_i)J_i-G_i².

D_s is derivative in a declared affine dimensionless seam, not physical time.
For any two cuts C_ij=[J_i,J_j] is skew-Hermitian and anticommutes with both
J_i and J_j, by J_i²=J_j²=I. This ensures tangent admissibility of the
commutator response, not uniqueness of that response.

## T2. Two cuts: complementary memory selects the coupling

Assume two positive scalar source response stiffnesses a,b. Retain a common
hidden Hermitian response M in the same comparison fibre. M need not be
an involution: it is a complementary response, not another admitted cut.
Declare the quadratic response cost

    V(J_1,J_2,M)=a||J_1-M||²+b||J_2-M||².

Completing the square gives the exact unique minimum and ledger

    M_*=(a J_1+b J_2)/(a+b),
    kappa=ab/(a+b),
    V=kappa||J_1-J_2||²+(a+b)||M-M_*||².          (1)

This is the derived pair coupling for the declared response cost and its
units. The full hidden value is recovered by retaining the complementary
residual M-M_*; replacing M by M_* is a stationary hidden-response
assumption, not an information-preserving elimination of arbitrary M.
The response weights can be obtained from source quadratic response costs
if supplied, e.g. a=cost(||D||=1); no formula for their universal numerical
values follows from a cut alone. If both weights are scaled by c>0,
kappa scales by c despite unchanged cut geometry. The normalization
a=b=1 gives kappa=1/2, not 1. This is a strict non-identifiability control.

## T3. Network completion: all pair couplings derived by one inverse

Let a finite undirected graph have observed vertices B and hidden response
vertices H, positive edge conductances a_ij, each connected component
meeting B. At observed nodes impose X_i=J_i; hidden X_h are unconstrained
Hermitian matrices. Define graph Laplacian L with L_ij=-a_ij for i!=j
(no edge means zero), L_ii=sum a_ij. The cost is

    V(X)=sum_(edges i,j) a_ij ||X_i-X_j||²
        =sum_(i,j) L_ij <X_i,X_j>.

The block L_HH is positive definite: extend a hidden vector by zero on
B; vanishing edge cost makes it constant on each component, then zero.
Stationarity gives the unique response

    M_*=-L_HH^-1 L_HB J_B = R J_B,
    K=L_BB-L_BH L_HH^-1 L_HB.                    (2)

All matrix-coordinate operations are linear and preserve Hermiticity.
A discrete maximum principle gives R entries >=0: with a boundary basis
vector in [0,1], each internal value is the weighted average of
neighbors, so a negative minimum or a maximum >1 propagates to a boundary,
a contradiction. Constant boundary data give R 1=1. Equivalently L_HH^-1
is entrywise nonnegative: for L_HH x=f>=0 with zero boundary, a negative
minimum violates f>=0 unless all neighbors equal it (again impossible).
Thus K symmetric, K1=0 and for i!=j K_ij<=0. Its effective edge weights
kappa_ij=-K_ij>=0 and the exact identity are

    V(J,M)=sum_(i<j) kappa_ij ||J_i-J_j||²
           +sum_(h,k) L_HH,hk <M_h-M_*h,M_k-M_*k>.   (3)

Proof: expand around stationary M_*, cancel cross term by (2);
the first term equals the Schur quadratic, since K1=0.
For no hidden nodes K=L_BB. Isolated observed vertices have zero coupling.
The effective cost is positive semidefinite; zero iff observed cuts agree
on each graph component. Equation (3) preserves the full hidden residual
with its positive energy. No hidden configuration is inferred solely from
the reduced energy.

For a single common hidden vertex joined to observed vertices with a_i>0,
(2) simplifies to

    M_*=sum_i a_i J_i / A,  A=sum_i a_i,
    kappa_ij=a_i a_j/A.                           (4)

Hence not every symmetric coupling is representable by a single such
memory: four distinct indices obey kappa_ij kappa_kl=kappa_ik kappa_jl.
A general network can contain direct observed edges and multiple hidden
responses; no universal rank-one coupling is imposed.

## T4. Variational interaction law and energy

Assume fixed positive inertial weights m_i and instantaneous minimizing
hidden response (or equivalently use the reduced cost V_eff). Choose
action in the SGC parallel frame

    A[J]=integral (1/2 sum_i m_i ||G_i||² - V_eff(J)) ds.

For isolated cuts this is a positive constant multiple of SGC's
stationary quadratic action. Our factor of 1/2 is deliberate and keeps
the previous two-cut normalization with m_i=1. Variations are
delta J_i=[X_i,J_i], X_i skew-Hermitian and endpoint zero.
Differentiate G_i=J_i'J_i:

    delta G_i=[X_i,G_i]+X_i'-J_i X_i' J_i.

The first term is orthogonal to G_i under the trace pairing.
Since J_i G_i J_i=-G_i, kinetic variation is
2 m_i <G_i,X_i'>. For V_eff=sum kappa||J_i-J_j||²,
potential variation is 2 sum_i <X_i,sum_j kappa_ij[J_i,J_j]>,
by cyclicity and skew-Hermiticity. Integrating by parts yields

    m_i D_s G_i = -sum_j kappa_ij [J_i,J_j],
    D_s J_i = G_i J_i.                           (5)

Here unrestricted skew X_i can be tested; D_sG_i and right side are
skew and odd relative to J_i (differentiate {G_i,J_i}=0).
Conversely (5) makes the first variation vanish. This is an equation
selected by the declared response action, not the only possible invariant
action.

Tangency: J_i'=G_i J_i is Hermitian, derivative of J_i² is zero;
G_i' skew, anticommutes with J_i by T1, and differentiating {G_i,J_i}
gives zero when it is zero. A smooth finite-dimensional ODE on the
constraint manifold thus preserves the cut and fixed rank split.
Pair antisymmetry gives conserved total weighted generator

    D_s sum_i m_i G_i =0.

Energy conservation is exact:

    E=1/2 sum_i m_i ||G_i||²+sum_(i<j) kappa_ij||J_i-J_j||².
    D_s E=0.                                    (6)

Indeed Re tr(G_i J_i J_j)=1/2 Re tr(G_i [J_i,J_j]),
since G_i is skew and the anticommutator is Hermitian.
The derivative of each pair potential is
kappa_ij <G_i-G_j,[J_i,J_j]>, precisely opposite to
that pair's kinetic derivative from (5). Compactness of the finite
fixed-rank cut manifold and kinetic bound from E imply global solutions
for all real s, by the standard smooth ODE continuation theorem.
No continuum spatial locality or relativistic causal cone has been derived.

## T5. Collective modes and physical calibration gate

In a real two-dimensional reflection family
J(theta)=[[cos theta,sin theta],[sin theta,-cos theta]],
R=[[0,-1],[1,0]], G_i=theta_i' R, the commutator is
2 sin(theta_i-theta_j) R. Hence (5) becomes

    m_i theta_i''=-2 sum_j kappa_ij sin(theta_i-theta_j).
    M theta''=-2 K theta + O(||theta-theta_aligned||³) near alignment.

M=diag(m_i). The linearized squared frequencies are the eigenvalues
of 2 M^-1/2 K M^-1/2, all nonnegative; the common shift mode has zero
frequency, and there is one zero mode per connected observed component.
For a pair the nonzero squared frequency is
2 kappa(1/m_1+1/m_2). This is dimensionless seam frequency, not
a physical frequency without calibration. Commuting misaligned cuts
may also be stationary, but need not be stable; positive effective
energy minima on admissible equal-rank aligned cuts are distinct from
all stationary points. An affine rescaling of the seam parameter changes the
rate; no clock is recovered here.

## T6. Complementary memory is not automatically instantaneous

The derivation (5) used M=M_* pointwise. For an independent hidden
inertial weight h>0 in the two-cut cost (1), add kinetic
(h/2)||M'||² and vary the unconstrained hidden Hermitian M.
The exact hidden equation is

    h M''= -2(a+b)(M-M_*).

Consequently imposing M=M_* for all s at finite h requires M_*''=0;
it does not follow from the cut identities. The two observed force laws
for full unreduced action are
m_1 G_1'=-a[J_1,M], m_2 G_2'=-b[J_2,M].
At M=M_* they reduce algebraically to (5), but hidden acceleration
can depart from the instantaneous optimum. The exact joint energy and generator are

    E_full=1/2 sum_i m_i ||G_i||²+(h/2)||M'||²+V(J,M),
    Q_full=sum_i m_i G_i-(h/2)[M,M'],
    D_s E_full=D_s Q_full=0.

For energy, the observed part of V' cancels the observed kinetic
derivative by the trace commutator calculation of T4, and the hidden
part 2(a+b)<M-M_*,M'> cancels h<M'',M'>. For the generator,
(h/2)[M,M''] = sum_i a_i[M,J_i] = sum_i m_i G_i', proving the
second conservation law. Thus observed weighted generator alone need
not be conserved. Exact (3) still accounts for the whole response.
Thus a real physical interaction law requires determining whether
the admitted regime is minimizing, dynamic, dissipative or otherwise.
No such regime is automatically imposed by recognition completion.

## T7. Exact replay and scope

The dependency-free Python verifier checks exact rational graph
elimination, maximum principle on finite controls, residual energy
identity, pair normalization, tangent interaction, energy derivative,
planar signs/linear-mode identities, and negative controls for arbitrary
source-weight scaling and dynamic hidden response. Algebraic tests use
synthetic rational cuts and declared response graphs; no experimental
physical data are claimed. The general results are the written proofs.
Replay: python -B verify_relational_cut_dynamics.py --check.
