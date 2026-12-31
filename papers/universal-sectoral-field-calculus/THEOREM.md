# USFC-1 — Universal sectoral field calculus: literal compass substitution and typed field closure

30 December 2026. Draft mathematical development. Base: Publications
fe7fd904a964be308641d2752cb1bcdb9eb5469c.

## Result and scope

Use the TVSP compass literally as a signed four-slot constitutive interface,
not as a universal four-scalar spacetime coordinate system. This packet gives
the exact electromagnetic substitution, all four response reciprocity laws,
an energy-conserving paired field calculus and an exchange law for multiple
sectors, a massive-field obstruction, and a full-curvature Maxwell-type
gravity identity with an explicit Einstein-completion condition. The
identities are derived below. Established mathematical mechanisms are not
claimed as literature-wide novelties. All physical actions, constitutive
energies, spacetime structures, and calibrations used in the adapters remain
declared inputs. This is not a derivation of the Standard Model, GR or RH
from native axioms.

### 1. Literal compass and its four charts

Let u(x,y) be C4 on a stable normalized affine chart, let e=u_x, h=u_y,
and write a=u_xx, b=u_xy, c=u_yy, Delta=ac-b^2, a>0, Delta>0.
The clockwise four slots (T,V,S,P) are (e,y,x,-h).
This preserves the one-form T dS - P dV = e dx + h dy = du exactly.
The four potentials and their differentials are

    u(x,y):              du = e dx + h dy
    v(x,h)=u-hy:         dv = e dx - y dh
    w(e,y)=u-ex:         dw = -x de + h dy
    z(e,h)=u-ex-hy:      dz = -x de - y dh.

The inverse and implicit-function theorems give all four charts locally
because a,c,Delta are nonzero. Mixed differentiation yields

    (e_y)_x = (h_x)_y = b,
    (e_h)_x = -(y_x)_h = b/c,
    (x_y)_e = -(h_e)_y = -b/a,
    (x_h)_e = (y_e)_h = -b/Delta.

Equivalently the contact relation pulls back de wedge dx + dh wedge dy
to zero. These are four representations of the same integrability
condition, not four independent dynamical field equations.

Proof: de=a dx+b dy, dh=b dx+c dy; hold one independent
variable constant or invert the two-by-two Hessian. Differentiating the
four displayed potentials gives each sign and the reciprocity laws.

**Electromagnetic specialization (literal).** In NSR1's closed transverse
sector with positive constant scales, set x=D_y/D_*, y=B_z/B_*,
e=E_y/E_*, h=H_z/H_*, with E_*=U_*/D_*, H_*=U_*/B_*.
Thus the compass (T,V,S,P) maps to (e,bias B,d,-h); before
nondimensionalization its slots are E, B, D, -H. The four laws above are
precisely the electromagnetic constitutive Maxwell-type reciprocity laws.
They are not Gauss/Faraday/Ampere's field equations. In full vector form the
two slots are vectors and the mixed Jacobians are transposes, not scalars.

In this chart, constrained-response gain is

    ((x_e)_h)/((x_e)_y) = ((y_h)_e)/((y_h)_x) = ac/Delta.

This is TC-1/NSR1-T1 in the common compass. It is not a new gain theorem
independent of those results.

### 2. Native geometry and layered matrices

Use the existing EMK normal words 1,K,R,L=RK, K^2=1, R^2=-1, KR=-RK.
The native response element and selected connection are

    H_native = (a+c)/2 + (a-c)K/2 + b L,
    X_i = H_native^(-1) ∂_i H_native,
    A_i = X_i/2,
    F_ij = -[X_i,X_j]/4.

NT-1/3/4 prove the inverse, compatibility, frame covariance and Hessian
intertwiner. In a compatible regular chart, TLM-1's finite jet construction
then carries the response source and its derivatives in every displayed
matrix entry. The formal multiplication/regular matrix representation is
unchanged. For any new adapter the response carrier, admissible derivatives,
constitutive source and normalization must first be supplied. Changing
the printed labels alone cannot supply these data.

The response curvature is defined on bias/state space. In Maxwell this is
NOT the physical U(1) spacetime field strength. In gravity a spacetime
connection may have a formally similar commutator only after its actual
coframe/metric/connection are supplied; it is not the same curvature by
notation.

### 3. Paired transport and exchange theorem (USFC-T1)

Let Q be a real n-component field in a one-space-coordinate sector, U(Q)
a C2 state energy with no explicit time or position dependence,
P=grad U, and J a constant real symmetric n-by-n matrix. Impose

    ∂_t Q + J ∂_ξ P = S.

Then every smooth solution has the exact local energy balance

    ∂_t U + ∂_ξ (P^T J P/2) = P^T S.

Proof: contract the equation with P and use the chain rule and symmetry of
J. No positivity is required for this identity. If H=D^2 U is positive
definite, JH is similar to the real symmetric H^(1/2) J H^(1/2).
Thus the frozen principal symbol is diagonalizable with real characteristic
speeds; H symmetrizes the quasilinear system. This alone does not establish
global smoothness or a physical speed.

For a two-channel compass Q=(x,y), P=(e,h), choose
J=[[0,1],[1,0]]. Then

    x_t + h_ξ = S_x,    y_t + e_ξ = S_y,
    u_t + (eh)_ξ = e S_x + h S_y.

Linearizing at a stable bias gives signed normalized speeds b ± sqrt(ac).
This is NSR1-T3's closed electromagnetic wave operator (with the physical
scale U_*/(D_*B_*) restored for dimensional electromagnetism).
For a source-free open domain the integrated energy changes by boundary
flux; on a periodic domain it is conserved.

**Multiple interacting sectors.** Take Q=(Q_s), U=sum_s u_s(Q_s),
J=direct_sum J_s and S_s=sum_r M_sr P_r, where M_sr=-M_rs^T pointwise.
No assumption of small coupling is needed for the algebraic identity.
The transfer from r into s is P_s^T M_sr P_r and its opposite equals
P_r^T M_rs P_s. Summing gives P^T S=0, hence total local energy conservation.
An individual sector may gain or lose energy. If U is nonseparable, the
total identity survives with its actual full gradient and Hessian, but
the claim about individual sector energies requires a separately chosen
decomposition. This is an admissible exchange template, not a selection
of actual physical couplings from the native algebra. Adding arbitrary
dissipation or stress without an accounting channel invalidates the
conservation inference.

### 4. Gravity: two levels, and a faithful-source obstruction

**Radiative compass (linearized).** On a supplied Minkowski background
in units c=1, the vacuum transverse-traceless metric perturbation travelling
along ξ has two independent amplitudes ψ_+, ψ_×, each satisfying
ψ_tt-ψ_ξξ=0. For either polarization let x=ψ_t, y=-ψ_ξ.
After constant positive normalization the quadratic wave energy is
u=(x²+y²)/2, hence e=x, h=y, and the field equations are exactly the
source-free paired system of T1. The gravitational radiation compass
(e,y,x,-h) is a literal adapter of the same response/transport template.
It represents a first-order wave state, not the full metric: reconstructing
ψ requires initial/boundary integration constants. Two independent copies
are needed for the two polarizations. The quadratic energy normalization
is not a nonlinear local gravitational energy density.

**Nonlinear geometry.** For a supplied Lorentzian metric with its
torsion-free Levi-Civita connection, regard R_{μνρσ} as a
connection-valued two-form in its first antisymmetric index pair.
The differential and contracted Bianchi identities give the exact
Maxwell-type curvature equations

    ∇_[λ R_{μν]ρσ} = 0,
    ∇^μ R_{μνρσ} = ∇_ρ Ric_{νσ} - ∇_σ Ric_{νρ}.

Here the Riemann/Ricci sign convention is that of these identities;
both follow by cyclic covariant differentiation and contraction.
If the Einstein equation with constant Λ and κ is admitted,

    Ric_{νσ} = κ (T_{νσ} - (1/2) T g_{νσ}) + Λ g_{νσ},

metric compatibility gives

    ∇^μ R_{μνρσ} = κ(∇_ρ S_{νσ} - ∇_σ S_{νρ}),
    S_{νσ}=T_{νσ}-(1/2)T g_{νσ}.

This uses the full curvature and full stress-energy, rather than replacing
electric charge by rest mass. It includes massive and massless sources.
It remains nonlinear: the same metric defines the curvature, Ricci
contraction, Hodge operation and covariant derivative. In an observer
split the spatial and temporal index groups yield the four constraint/
propagation families, analogous to Maxwell; the moving observer and
connection terms must be retained in a general chart.

**Nonselection proof.** The differential system is necessary but not
sufficient for Einstein gravity. For example, with T=0, Λ=0 the constant
nonzero sectional-curvature Lorentzian metric has ∇R=0 and satisfies
both displayed differential equations, but Ric=3k g !=0. Therefore
the algebraic Einstein-Ricci equation is an indispensable completion
condition. Torsion-free metric compatibility and curvature realization
also remain indispensable.

The electric and magnetic pieces of the Weyl tensor relative to an observer
are symmetric trace-free spatial tensors (five components each), not the
two scalar slots of TVSP. The Weyl tensor accounts only for the trace-free
curvature; Ricci must be retained. There is a direct in-repository negative
control: H88.1–4 is an exact null Einstein–Maxwell wave with C=0,
R_scalar=0, F^2=F*F=0, yet R_uu=κ T_uu=2ω²>0. A compass using only
the Weyl pair or scalar electromagnetic invariants misclassifies that
sourced curvature if it calls those vanishing readouts vacuum.

H170.4 likewise contains an indefinite unreduced ADM momentum quadratic
form: write M=q π and take M=λ I_3. Then tr(M²)-(tr M)^2/2
=3λ²-9λ²/2=-3λ²/2. Thus positive response geometry cannot be silently
imposed on all ADM momenta; one must reduce constraints, specify a different
response structure, or retain the indefinite form. H170's exact opposite-spin
pair also excludes a scalar-only curvature readout.

### 5. Massive-field compass needs a retained coordinate (USFC-T2)

For a real scalar on the supplied flat 1+1 spacetime, choose units c=hbar=1,
mass μ>=0, and the admitted Klein-Gordon equation

    ψ_tt - ψ_ξξ + μ²ψ = 0.

Set x=ψ_t, y=-ψ_ξ, e=x, h=y and
u=(x²+y²+μ²ψ²)/2. The exact first-order realization is

    x_t + h_ξ = -μ²ψ,
    y_t + e_ξ = 0,
    ψ_t = x,  ψ_ξ = -y.

The compatibility constraint ψ_ξ+y=0 is propagated by the first-order
system. Contracting gives

    u_t + (eh)_ξ = -μ²ψ x + μ²ψ ψ_t = 0.

A Fourier mode exp(i(kξ-ωt)) satisfies ω²=k²+μ².
This recovers the specified massive field's dispersion, not a derivation
of the physical value of its mass from curvature or arithmetic.

**No compass-only closure for μ>0:** initial states ψ≡0 and ψ≡1 with
x=y=0 have the same entire four-slot compass on the initial slice. The
first has x_t=0; the second x_t=-μ². The retained ψ channel is therefore
essential for deterministic evolution. This is a concrete source-faithfulness
obstruction. In a massless sector this particular obstruction disappears,
although zero-mode reconstruction of the original field may still require
initial data. The three-variable state is not asserted to be a universal
mass mechanism.

The massive-vector analogue has F=dA but the Proca equation
∇_μ F^{μν}-μ² A^ν=j^ν (signature -+++), so F alone does not generally
supply the massive restoring term. The electroweak theory requires its
gauge/Higgs state and symmetry breaking; a Proca chart is not its complete
gauge-invariant formulation.

### 6. Gauge sectors and proposed next steps

For a specified gauge connection A and invariant pairing, the generalized
Maxwell architecture has

    F=dA+A wedge A,
    D_A F=0,
    D_A *F=*j

with the last sign defined by the chosen source convention/action.
In a 3+1 observer chart the four families are magnetic constraint,
magnetic evolution, electric constraint and electric evolution.
For U(1) the commutators vanish; for a non-Abelian gauge sector they do not.
Yang–Mills conservation follows from gauge covariance and its admitted
action; the Higgs/matter and gravitational couplings have their own
representations. No numerical charge, mass, relative coupling strength,
or gauge group has been selected here.

The universal object is a **typed interface**, with separate slots for
(i) state/constitutive response, (ii) source/connection, (iii) conserved
transport, (iv) hidden/complementary memory and constraints. This prevents
a false identification of distinct field types. The existing prime-sector
observer theorem POS-1 gives a different algebraic realization and proves
that prime information content alone does not select energy/mass.
A cross-domain identification needs a faithful intertwiner, not matching
dimensions or a shared picture. Arithmetic transport, gauge holonomy and
response curvature must be compared at the level of actual operators and
retained source data.

Next work: derive the allowed section/sector labels and exchange operators
from RKF rather than choosing them; construct a nonperturbative gravity
adapter preserving Einstein constraints and H170's spin-shape readout;
test which further observable distinguishes sectors at equal projected
energy. Empirical predictions require calibrated models and a controlled
comparison with conventional theory.

### Source anchors (Publications base pinned)

- [TC-1–6](../thermo-compass-foundations/THEOREM.md): compass, Hessian and quarter-turn.
- [NT-1–8](../native-thermodynamic-curvature/THEOREM.md): native response algebra, transport and curvature.
- [NSR1](../native-symmetry-response/THEOREMS.md): electromagnetic constitutive response and exact two-channel wave reduction.
- [TLM-1](../native-tvsp-lambda-matrices/THEOREM.md): source-generated matrix layers.
- [PF-1–7](../thermo-phase-field/THEOREM.md): thermo phase fields and conditional mass bridge.
- [H170](../native-full-transverse-adm-spin-bridge/THEOREM.md): full transverse ADM sector and spin-shape obstruction.
- [H88](../native-maxwell-thermo-wave/THEOREM.md): exact sourced null wave and Weyl-blindness control.
- [POS-1](../native-prime-observer-sectors/THEOREM.md): modular observer sectors, carries and mass nonselection.
- Established GR context: [Covariant Evolution of Gravitoelectromagnetism](https://doi.org/10.3390/universe8060318), especially Weyl electric/magnetic decomposition and Bianchi constraints.

### Review ledger

Closed within declared hypotheses: literal four-slot response substitution;
four Legendre relations; paired field balance and skew exchange;
linear spin-2 wave compass; full-curvature differential gravity identity;
massive scalar retained-coordinate necessity; Weyl-only and positive-ADM
nonselection controls.

Open: native dynamical and physical-coupling selection, full nonlinear
gravitational constitutive compass, gauge/matter representation selection,
calibration, comparison experiment, arithmetic/physical intertwiner, and
physical unification. No RH or mass-gap claim. No new empirical or numerical
certificate has been replayed for this draft. Written algebraic proofs above
are the scope of this development.
