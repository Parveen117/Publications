# USFC-2 — Sector-space completion: the same cut algebra in spin-1 and spin-2 fields

30 December 2026. Source-bound continuation of USFC-1, PR #402,
e73fb77d30a81b08fd2bd070ad95573a691338c3.

## 0. Objective and scope

Do not invent a separate operator foundation for each force. Find the
admissible representations of the existing complementary cut, determine
their minimal dynamically closed carriers, and state the data still needed
to identify a physical system. The following is a finite-dimensional,
source-bound classification for two actual linear vacuum field operators
and a general constitutive chart. It is not a classification of all
possible forces, quantum representations, or nonlinear spacetime dynamics.

Native mathematical inputs: NT-1's R,K,L=RK algebra; NT-6's distinction
between invariant descent and compression; TLM-1's source-generated
matrix layers; CRC-1's exact row-closure engine; SGC's cut versus generator
distinction. USFC-1 supplies the signed compass, energy/transport pair and
the negative controls for mass and nonlinear gravity. Standard real
representation theory and classical field equations are explicitly reused.
There is no independent postulate that the physical gauge group, mass or
interaction coefficients are selected by a geometric slot.

## 1. Fill the constitutive space, not merely the printed compass (USFC-3)

Let q=(q_1,...,q_n) be normalized affine coordinates on a regular open
domain, u(q) a smooth supplied potential, and p=grad u. The signed
constitutive record is the graph of (q,p), with one-form du=p^T dq.
For a subset I of independent coordinate blocks, define

    q'_I=p_I, p'_I=-q_I;  q'_Ic=q_Ic, p'_Ic=p_Ic
    u_I=u-sum_(i in I) p_i q_i.

Then du_I=(p')^T dq' and the canonical two-form is unchanged.
Assuming the principal Hessian block H_II is invertible, this gives
a local chart by the inverse-function theorem (empty I is automatic).
For positive definite H=D²u every principal block is invertible.
Hence n individually selected coordinates give 2^n designated partial
Legendre chart choices; for two they are the four USFC-1 potentials.
These are local chart choices, not 2^n independent physical sectors.
The transformation is symplectic; its square reverses signs on the
selected coordinates and its fourth power is identity. The new raw
Hessian need not be positive definite; do not recompute a transported
positive metric by arbitrary Legendre substitution.

**Proof.** On a selected pair,
p_i dq_i-d(p_i q_i)=-q_i dp_i=p'_i dq'_i.
The corresponding two-form dp'_i wedge dq'_i =
-dq_i wedge dp_i = dp_i wedge dq_i. The Jacobian of q↦q'
has determinant det H_II after arranging selected coordinates first.
The same proof works on vector blocks in their specified dual pairing.
Symmetric mixed derivatives give all conjugate response reciprocity
relations in every smooth chart. No field equation is inferred solely
from this existence of chart choices.

The two-dimensional oriented quarter-turn in NT-1 is the same real
matrix R below (when an oriented normalized pair is declared), but its
action on the constitutive chart is not automatically its physical duality
action. Keep the space on which each representation acts explicit.

**Sector inventory.** Keep at least (i) paired state and dual response
spaces, (ii) potential and its derivative tower, (iii) the allowed
transport generators with their domains, (iv) constraint/readout and
source law, (v) calibration. The first two can use TLM-1's existing
matrix-layer construction; the others are retained, not inferred simply
from a displayed scalar or a matrix size.

## 2. Actual common field operator: spin-1 and spin-2 (USFC-4)

Work in a supplied flat Lorentzian vacuum chart, a constant orthonormal
spatial frame, units with propagation speed one, and the usual sign
choice for the magnetic part. Let B_s=Sym^s_0(R^3), the real symmetric
trace-free spatial tensor space of rank s, here only s=1 and s=2.
B_1=R^3 and B_2 is the space of symmetric trace-free 3x3 matrices.
Their dimensions are 3 and 5.

Write C_i v=e_i cross v using the chosen orientation. C_i^T=-C_i and
[C_i,C_j]=epsilon_ijk C_k. Define the rotation representation

    L_i^(1) v = C_i v,
    L_i^(2) W = C_i W-W C_i.

The second map preserves symmetry and trace; it is skew for the
Frobenius pairing. These two representations satisfy
[L_i^(s),L_j^(s)]=epsilon_ijk L_k^(s).

On the shared dual-sector carrier V_s=R² tensor B_s, use the
**unchanged** native matrices (this is a definite representation, not
a claim that an abstract native operator is a primitive spacetime field)

    R = [[0,-1],[1,0]], K = diag(1,-1), N=RK,
    R²=-I, K²=N²=I, KR=-RK,
    J_i^(s) = R tensor (L_i^(s)/s).

Choose Q_s=(E_s,B_s), with the second B_s here denoting the magnetic
field (as distinguished from the carrier space by context). With
identity quadratic response U_s=||Q_s||²/2, the field operator is

    ∂_t Q_s + sum_i J_i^(s) ∂_i Q_s = 0.                  (1)

J_i is symmetric because both factors are skew. Expanding its two
rows gives

    ∂_t E_s - curl_s B_s = 0,
    ∂_t B_s + curl_s E_s = 0,
    curl_s = sum_i (L_i^(s)/s) ∂_i.

### 2a. Electromagnetic special case

s=1, curl_1 is ordinary spatial curl. In normalized source-free
vacuum E_1 and B_1 are electric and magnetic vectors. Add their actual
constraints div E_1=div B_1=0. Thus (1) and these constraints are the
four source-free Maxwell equations. For general reversible local
electromagnetism the state is (D,B), the dual response is (E,H), and
replace Q_s in the differentiated term by grad U. Add electric
current -j to the D equation and Gauss law div D=rho; the magnetic
source is zero. Divergence of Ampere's equation propagates the electric
constraint precisely with charge continuity ∂_t rho+div j=0.

The general three-dimensional energy law in USFC-1 follows by
contracting the equations with the gradient. For constant symmetric
J_i and u(q), no explicit position dependence,

    ∂_t u + sum_i ∂_i ((grad u)^T J_i (grad u)/2)
         = (grad u)^T S.

For s=1 the flux component equals (E cross H)_i with the above
orientation. Positive stable Hessians symmetrize the state-dependent
principal matrices, but vacuum irreducibility below is stated for
the normalized identity Hessian, not for every material.

### 2b. Linearized gravitational special case

s=2, E_2 and B_2 are the electric/magnetic parts of the linearized
Weyl curvature relative to the fixed inertial observer, real symmetric
trace-free tensors. Here

    (curl_2 W)_ab =
      (epsilon_aic ∂_i W_cb + epsilon_bic ∂_i W_ca)/2.

This is exactly the symmetrized curl: (C_i W)^T=-W C_i.
The linearized vacuum differential Bianchi equations on Minkowski
space give (1) with this curl and the two constraints
∂^a E_ab=∂^a B_ab=0. This use of the linearized vacuum Bianchi source
is an admitted conventional field adapter, not a nonlinear
Einstein-equation derivation. The energy U_2 is the positive quadratic
curvature-system norm, not an identification with a local nonlinear
gravitational energy density.

For either s, restrict to a nonzero spatial Fourier covector along z.
For s=1 the divergence constraints remove the longitudinal component.
For s=2 they set W_zj=0, leaving W_xx=-W_yy and W_xy, the two
transverse trace-free components. On the resulting two-dimensional real
spatial carrier, L_z^(s)/s has square -I: for s=1 this is C_z on x,y;
for s=2 use the diagonal tensor diag(1,-1,0) and the off-diagonal
tensor with W_xy=W_yx=1; the commutator sends the first into twice
the second and the second into minus twice the first. As a result
(J_z^(s))²=I on the constrained four-real-component paired carrier.
Its +1 and -1 eigenspaces each have dimension two (trace zero).
This is the common characteristic speed; each travels with two
physical polarizations. Off the constrained carrier other
characteristic modes exist and are not physical vacuum waves.

The two electromagnetic transverse polarizations and the two
gravitational transverse-traceless polarizations have a matching
abstract propagation equation, but not the same spatial rotation
representation. Under a physical rotation around the propagation
axis the angular factors are s=1 versus s=2. These distinguish the
representations even when wave speed or the spectrum of a single
principal matrix cannot.

## 3. The quarter-turn and cut really fill these field spaces (USFC-5)

Let R_s=R tensor I, K_s=K tensor I. Direct calculation gives

    [R_s,J_i^(s)]=0,       K_s J_i^(s) K_s=-J_i^(s).

Thus the complementary quarter-turn interchanges E and B (with
the chosen sign) while commuting with all the vacuum transport
matrices. Spectral blindness of one generator cannot identify the
spatial spin. The cut K_s alone distinguishes field type, but either
individual E/B subspace is not invariant under all transport.

**Claim.** For s=1 or s=2, the three normalized vacuum matrices
J_1,J_2,J_3 have no proper nonzero common invariant real linear
subspace on the full 6- or 10-dimensional paired carrier. Their real
commutant is exactly {a I+b R_s : a,b real}. Hence no nontrivial
orthogonal projector commuting with every J_i exists.

**Proof (operator algebra).** Commuting pairs yields

    [J_i,J_j] = -I tensor epsilon_ijk L_k^(s)/s²,

so the algebra generated by the J_i contains I tensor L_k for every k.
The rotational Casimir for the s=1,2 representations is
sum_i (L_i^(s))²=-s(s+1)I. Consequently

    sum_i J_i (I tensor L_i^(s)) = -(s+1) R_s.

This puts the old native R_s itself in the algebra generated by the
actual field transport matrices (not an extra free generator).

For completeness the Casimir and irreducibility can be proved without
an assumed quantum Hilbert space. Identify a tensor W with the
harmonic homogeneous polynomial p_W(x)=W(x,...,x) of degree s.
The infinitesimal action is L_i p=-(e_i cross x)·grad p.
Expanding gives sum_i L_i²=|x|² Laplacian-(x·grad)²-x·grad.
On a homogeneous harmonic polynomial this is -s(s+1).
The complex polynomial bases, with u=x+iy and v=x-iy, are

    s=1: u, z, v;
    s=2: u², uz, 2z²-uv, vz, v².

All are harmonic and independent and the dimension is 3 or 5 by
the direct vector/STF identification. L_z is diagonal in each
with distinct eigenvalues. The operator L_x+iL_y is a derivation
sending u↦0, z↦i u, v↦-2i z; in the degree-two basis it sends
v²↦-4i vz, vz↦-i(2z²-uv), (2z²-uv)↦6i uz,
uz↦i u². L_x-iL_y connects the reverse chain by conjugation.
For any nonzero complex invariant subspace one may apply
polynomials in L_z to isolate one of these weights, and then
apply both ladder operators to obtain all weights. It is the
entire polynomial space. A complex-linear endomorphism commuting
with all L_i is diagonal in the weights; the ladder links force
every diagonal entry equal.

Return to any common real invariant subspace of the J_i. By the
algebra identities it is invariant under R_s and I tensor L_i.
Identify R_s with multiplication by i on E+iB; the subspace is
then complex-linear and invariant under the L_i, hence either zero
or the entire space. Likewise a real endomorphism in the commutant
commutes with R_s and is complex-linear; the previous weight
argument makes it a complex scalar, i.e. a I+b R_s as a real map.
It is symmetric only when b=0, so a commuting orthogonal projector
is zero or I. This proves the claim.

**What this actually establishes.** Fixed-direction waves allow
smaller independent polarizations. But no fixed real linear
subcarrier of the full unconstrained field record is a common
invariant sector for all three principal matrices. Propagation
direction, constraints and representation multiplicity must not
be suppressed. The proof is about invariant coefficient-space
operators over all directions, not a lower bound on the independent
Cauchy-data functions of the constrained PDE. Fourier-dependent
or nonlocal reductions, gauge-potential representations, and nonlinear
encodings are not prohibited. Nor does this claim to classify
massive or interacting degrees of freedom.

## 4. Existing recognition completion becomes a sector-readout test (USFC-6)

Freeze a stable affine response chart and write H=D²U at the bias.
Let A_i=J_i H be the declared principal matrices, with any linear
lower-order source operator included in the admitted generator family
if the target requires it. CRC-1 defines for any seed linear readout O

    W_0=row(O),   W_(k+1)=W_k+sum_i W_k A_i.

CRC-1 proves finite stabilization in at most n-rank(O) strict rank
increases and minimality of the corresponding closed record.
NT-6 identifies an invariant kernel as the exact descent condition.
If H>0 and every J_i symmetric, A_i is self-adjoint for H, since
H A_i=H J_i H. Thus any common invariant subspace has an
H-orthogonal invariant complement. Equivalently an independent
field sector has a commuting H-orthogonal projector.

**Application to USFC-5.** In normalized vacuum H=I, for s=1,2,
every nonzero real linear seed O generates the full coefficient
row space under all three admitted operators. Indeed the final
W is invariant; its annihilator is invariant under the J_i;
USFC-5 forces the annihilator to be zero because O is nonzero.
The native completion needs no new row-closure engine. It fills
all 6 or 10 slots respectively. This is the minimal autonomous
linear record for arbitrary operator-word probes in the stated
coefficient module, not an assertion that a single laboratory
sensor can perform arbitrary words or determine all field values
from one measurement of the actual constrained PDE. The physical
measurement protocol remains separate.

For other sectors, apply exactly the same test with their actual
A_i, lower-order generators, constraint domain and readout. A
closed row space is a legitimate representation relative to the
selected operations. A nonclosed candidate needs an independent
return channel, not another invented fundamental force.

CRC-1 already proves general row-closure minimality; this packet's
additional work is the concrete spin-1/2 matrices, extraction of
the native quarter-turn, exact field-carrier irreducibility, and
their application to the prior closure criterion. SGC's intrinsic
stationary generator is NOT equated to J_i: J_i here is symmetric,
whereas SGC's relative cut generator is anti-dagger on its
declared positive fibre. A covariant identification must match
types and source laws.

## 5. A source-typed periodic table, with unfilled obligations

| Adapter | Paired state/representation | Extra retained condition |
|---|---|---|
| Equilibrium thermo | scalar conjugate response blocks; partial Legendre chart | equation of state, positivity and chosen processes; not a propagating spin field |
| EM, normalized vacuum | spin-1, 6-real field carrier; native R,K | two divergence constraints, calibration, Maxwell constitutive law |
| Gravitational radiation, linear vacuum | spin-2, 10-real Weyl carrier; same R,K | two tensor divergence constraints, metric realization and linearization |
| Full gravity | coframe, connection, full Riemann and stress-energy | Einstein-Ricci completion, torsion/metric and constraint dynamics; cannot be inferred from linear Weyl slots |
| Non-Abelian gauge fields | in an orthonormal compact gauge-algebra basis, the frozen vacuum curvature principal part repeats the spin-1 carrier for adjoint components | Lie bracket, connection, gauge constraint, matter/current law and coupling; principal symbol does not choose a group |
| Massive matter/vector fields | paired radiation/gradient variables plus retained field state, e.g. USFC-1's ψ in Klein-Gordon | mass/source law, lower-order coupling, gauge/Higgs structure as appropriate |
| Prime observer arithmetic | POS-1's integral lattice and prime congruence modules, transport-stable cuts | arithmetic carrier and actual operation algebra; physical spin, energy or mass do not follow from module simplicity |

The classification parameters are not force names painted onto diagram
quadrants; they are the source's actual representation, field/dual
type, transport algebra, constrained domain, and completion cost.
The full nonlinear gravitational model and gauge/matter group
selection require their independent data. H88's Ricci-active
Weyl-flat witness, H170's shape/spin witness, and USFC-1's massive
retained-coordinate witness are negative controls against deleting
such data. POS-1 explicitly prevents a shortcut from arithmetic
prime-sector irreducibility to physical mass.

An unfilled cell in this typed space is a mathematical candidate.
To qualify as a physical sector it must have a compatible source
law, constraints, conserved currents or energy accounting,
consistent dynamics and calibrated falsifiable observables. A gap in
a representation table is not evidence of an additional force.

## Sources and review ledger

- [USFC-1](THEOREM.md): literal compass, paired energy law, massive-state and full-curvature negative controls.
- [NT](../native-thermodynamic-curvature/THEOREM.md): inherited R,K and descent/response transport.
- [TLM-1](../native-tvsp-lambda-matrices/THEOREM.md): source-generated multilayer matrix representation.
- [CRC-1](../native-cut-record-completeness/THEOREM.md): existing operator-word row closure, descent and minimality.
- [SGC](../layered-shunya/GENERATOR_CLOSURE.md): conserved relative cut generator under its stated action; distinct type from symmetric field principal matrices.
- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md), [H88](../native-maxwell-thermo-wave/THEOREM.md), [POS-1](../native-prime-observer-sectors/THEOREM.md): full gravity and mass boundaries.
- Established physical adapter: [Electric-Magnetic Duality in Gravity and Higher-Spin Fields](https://inspirehep.net/files/c73f593706ba948c7c2e3f60045dd915), discussion of the linearized Weyl electric/magnetic decomposition and divergenceless equations. Standard rotation representation and Casimir identities are derived above for these finite carriers; no priority claim.

Closed mathematical gates under declared input: partial Legendre
chart existence and count; three-dimensional paired energy identity;
spin-1 and spin-2 vacuum adapter; native R extracted from actual
principal matrices; exact real commutant and direction-independent
linear carrier irreducibility; prior recognition-completion rule
specialized to those operators.

Remaining: nonlinear full gravity source-faithful constitutive
representation without assuming Einstein dynamics, physical selection of
gauge/interaction/mass data, recovery from feasible measurements of the
constrained PDE, arithmetic-to-physical intertwiner, empirical
calibration. No RH, Yang-Mills mass-gap or unification claim. No numerical
computation or certificate replay in this written draft.
