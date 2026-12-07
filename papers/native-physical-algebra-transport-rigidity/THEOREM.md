# QG-H44 — Gauge-invariant configuration and electric transport rigidity

8 December 2026. H43 showed that preserving every full-link multiplier and electric translation leaves only a scalar phase connection, while warning that its algebra includes gauge-variant kinematic operators. H44 obtains the same conditional rigidity **inside the finite-graph gauge-invariant Hilbert space** from two gauge-invariant ingredients: all bounded invariant configuration multipliers and one positive-time free-electric heat operator. The proof uses its unique constant fixed vector. This is a cleaner observable contract for H40–H42, though preserving that contract under shape motion remains a selected physical premise.

## 1. H44-T1: invariant-algebra commutant

On a finite connected periodic SU(2) graph let \(\mathcal K=L^2(SU(2)^E,d\mathrm{Haar})\), \(\mathcal K_{\rm inv}\) its closed subspace invariant under every vertex gauge transformation, and \(\mathcal B_{\rm inv}=L^\infty(SU(2)^E)^{SU(2)^V}\). Each \(f\in\mathcal B_{\rm inv}\) defines multiplication \(M_f\) on \(\mathcal K_{\rm inv}\). Let \(L_E=\sum_{e\in E}(-\Delta_e)\), with H38/YM82's SU(2) normalization, and \(T_s=e^{-sL_E}|_{\mathcal K_{\rm inv}}\) for one chosen \(s>0\). Bi-invariance of the link Casimir makes \(T_s\) gauge invariant.

Take a bounded anti-self-adjoint shape connection \(A_t\) on \(\mathcal K_{\rm inv}\) and require, in the fixed graph representation,

\[
 [A_t,M_f]=0\quad\text{for every }f\in\mathcal B_{\rm inv},
 \qquad [A_t,T_s]=0.                                  \tag{H44.1}
\]

The first family is the **complete bounded invariant configuration algebra**, not a proved identification with a short list of Wilson loops. \(T_s\) is a bounded function of the gauge-invariant free electric operator; the condition uses no unbounded commutator.

**Claim.** Every connection satisfying (H44.1) is \(A_t=i\beta(t)I\) for real \(\beta(t)\).

*Proof.* The invariant measure space can be viewed as the gauge-orbit quotient; bounded invariant functions are dense in its \(L^2\). Let \(a_t=A_t1\). Commutation with all invariant multipliers gives \(A_tf=f a_t\) for every bounded invariant \(f\), and boundedness extends this to \(A_t=M_{a_t}\) with invariant \(a_t\in L^\infty\). Anti-self-adjointness makes \(a_t\) purely imaginary. Since \(T_s1=1\), the second commutation gives

\[
 T_sa_t=T_sA_t1=A_tT_s1=A_t1=a_t.                 \tag{H44.2}
\]

On the connected compact product \(SU(2)^E\), \(L_E\geq0\) has kernel exactly the constants; the same is true after restricting to the invariant subspace. The spectral theorem gives \(\ker(I-e^{-sL_E})=\ker L_E=\mathbb C1\) for \(s>0\). Thus \(a_t=i\beta(t)\) is constant. QED.

If a shape-dependent unitary changes frame, the preservation rule is written covariantly as \(\partial_t O+[A_t,O]=0\) for the simultaneously transported observable families; raw commutators in (H44.1) refer to the fixed-link frame. Unlike H43, no gauge-variant link multiplication or individual left translation is required.

## 2. H44-T2: finite-volume quantum-gravity interface

Restrict H40's positive SU(2) fiber operators \(K_{C_t}\) to \(\mathcal K_{\rm inv}\). Their unique positive full-space vacua are gauge invariant, so the vacuum sections and H41's overlap defect lie in this sector. A scalar connection \(i\beta(t)I\) is removed by the shape-only phase \(\exp(i\int_0^t\beta(u)du)\) in H42.2. Hence H40's selected ground energy and entanglement result, H41's lower bound, and H42's covariant formula have the **same values** for every connection satisfying (H44.1). The pure-state shape\(\otimes\)gauge-invariant-link Schmidt entropy is unchanged by that local phase.

H42's vacuum-parallel \(A_t^{\rm vac}\) cannot obey (H44.1) in the nonzero vacuum-response window: it is not scalar because \(A_t^{\rm vac}h_t=-\dot h_t\ne0\) orthogonally to \(h_t\). Thus the zero-energy control is excluded by this **selected invariant-algebra preservation premise**, not by gauge invariance alone.

## 3. H44-T3: explicit one-sided control

The multiplier half of (H44.1) alone is insufficient. Let \(\theta=0\), so H38's matter vacuum is the same Haar constant at every shape, and choose one plaquette's nonconstant gauge-invariant trace \(W_p\). The connection \(A_t=iM_{W_p}\) commutes with every invariant configuration multiplier. But YM82 gives \(L_EW_p=3W_p\), hence \(T_sW_p=e^{-3s}W_p\ne W_p\); this connection fails the electric-heat half. As in H43's common-vacuum control, a zero-energy joint state would be \(f(t)1\) and would require \(f'(t)+iW_p(U)f(t)=0\) for almost all link configurations. This is impossible for nonconstant \(W_p\), so the finite-volume covariant-Neumann joint ground energy is positive even at \(\theta=0\).

Requiring one invariant electric heat operator removes this artifact. The example also shows that being internally gauge invariant does **not** by itself justify H40's ordinary derivative or any other transport.

## 4. Boundary and sources

The complete invariant multiplication algebra and a free-electric heat operator are mathematically well-defined in the selected finite-graph SU(2) representation. H44 does not prove that a finite experimental set of Wilson loops generates this entire algebra, that a physical gravity constraint preserves its electric heat operator, or that continuum refinement keeps the required rigidity. Rod dynamics, local metric momentum, 3+1 constraints, and an operational shape/link split remain open.

- [H43](../native-holonomy-electric-transport-rigidity/THEOREM.md): full-link commutant result and holonomy-only control.
- [H42](../native-covariant-shape-transport/THEOREM.md): connection covariance and vacuum-parallel control.
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md) / [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): selected energy/entanglement and quantitative overlap bound.
- [YM82](../yang-mills-certified-benchmark/YM82_NONLINEAR_LATTICE_SPECTRAL_GAPS.md): link Casimir normalization and exact \(L_EW_p=3W_p\).

Review density of bounded invariant functions on the quotient, unique constant kernel of \(L_E\), one-step heat fixed-point argument, sign of the scalar phase removal, gauge-invariance of \(W_p\), and the distinction between conditional observable preservation and derived gravitational transport. Finite-matrix checks are structural witnesses only.
