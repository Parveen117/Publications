# QG-H43 — Observable-preserving shape transport is rigid

8 December 2026. H42 exposes a connection choice in the continuous shape/SU(2) kinetic term. H43 asks which choices preserve the fixed **kinematic link-holonomy and electric translation representation** while the shape changes. On the full finite-link Hilbert space, preserving this complete algebra forces the connection to be a scalar phase. Such a phase leaves H40–H41's spectrum and shape/link entanglement unchanged. This is a conditional selection principle for the already chosen graph representation, not a derivation from gravitational constraints or physical gauge-invariant observables alone.

## 1. H43-T1: rigidity of the full link representation

Fix a finite graph with \(E\) oriented SU(2) links and \(\mathcal K=L^2(SU(2)^E,d\mathrm{Haar})\). Let \(M_f\) be multiplication by any bounded measurable \(f\) on the link product, and \(L_{\ell,g}\) left translation by \(g\in SU(2)\) on link \(\ell\); these are the exponentiated electric-generator actions used in the H38/YM82 kinematic representation. Let \(A_t\) be a bounded anti-self-adjoint connection as in H42 and require, in this **fixed-link frame**, for every \(t,f,\ell,g\),

\[
 [A_t,M_f]=0,
 \qquad[A_t,L_{\ell,g}]=0.
                                                        \tag{H43.1}
\]

Equivalently, \(\partial_t O+[A_t,O]=0\) for each fixed member \(O\) of the selected holonomy/electric representation. This condition transforms covariantly with H42.2 if the **operators themselves** are carried to the new frame. It is stronger than internal SU(2) gauge invariance.

**Claim.** Every bounded anti-self-adjoint solution is

\[
 \boxed{A_t=i\beta(t)I,\qquad \beta(t)\in\mathbb R.}
                                                        \tag{H43.2}
\]

*Proof.* Put \(a_t=A_t1\). Since \(A_t\) commutes with every multiplier, \(A_tf=f a_t\) for bounded \(f\). Bounded functions are dense in \(L^2\), and boundedness of \(A_t\) forces \(a_t\in L^\infty\); thus \(A_t=M_{a_t}\). Anti-self-adjointness makes \(a_t=i b_t\) for a real essentially bounded \(b_t\). Commutation with every \(L_{\ell,g}\) makes \(b_t\) invariant almost everywhere under left translation in each link. The product group \(SU(2)^E\) acts transitively on itself by these linkwise translations, so an invariant measurable function is Haar-almost-everywhere constant. Write that constant as \(\beta(t)\). QED.

There is no unbounded-generator domain assumption in this proof: it uses bounded multiplication and unitary electric translations. H43 does **not** prove scalarity from only Wilson loops or only the physical gauge-invariant algebra; those smaller commutants require separate analysis.

## 2. H43-T2: robustness of H40–H41 in this class

For \(A_t=i\beta(t)I\), choose \(U_t=\exp(i\int_0^t\beta(s)ds)I\) in H42.2. Then \(A'_t=0\) and \(K'_t=K_t\). The chosen covariant-Neumann joint form is unitarily equivalent to H40's ordinary derivative form. In particular:

\[
 E_A=E_{H40},\qquad \lambda_T^A=\lambda_T^{H41},
 \qquad S_{\rm shape|link}(\Psi_A)=S_{\rm shape|link}(\Psi_{H40}).
                                                        \tag{H43.3}
\]

The last equality holds for any pure-state Schmidt entropy because the unitary \(U_t\) is multiplication by a phase on the **shape factor only**. Thus H40's positive ground energy/nonproduct ground in its fixed finite-volume coupling window, and H41's overlap lower bound, survive every connection satisfying (H43.1). H42's deliberately vacuum-parallel connection cannot satisfy (H43.1) when \(\dot h_t\ne0\): it maps \(h_t\) to \(-\dot h_t\), which is orthogonal to and not a scalar multiple of \(h_t\).

This is a conditional rigidity statement. A physical reason to preserve the complete kinematic holonomy/electric representation under *spatial shape motion* is still an extra postulate; H24's rods and H25's Fisher metric alone do not supply it. The physical gauge-invariant algebra may admit a different connection class.

## 3. H43-T3: holonomy-only negative control

Commutation with all \(M_f\) alone allows \(A_t=iM_{b_t(U)}\) for arbitrary real bounded nonconstant functions. These connections can produce a positive joint ground energy even when the matter vacua do **not** vary with shape. To see it, set \(\theta=0\), for which all H38 matter fibers have the same unique Haar vacuum \(h=1\). Choose \(A_t=iM_b\) with one nonconstant real bounded smooth \(b(U)\), independent of \(t\). A zero-form state would have to be \(\Psi_t=f(t)1\), while \((\partial_t+iM_b)\Psi=0\) would require \(f'(t)+ib(U)f(t)=0\) almost everywhere in \(U\). No nonzero \(f\) can satisfy this for nonconstant \(b\). Compact resolvent makes the joint ground energy strictly positive despite a common matter vacuum.

The electric-translation half of (H43.1) removes this spurious transport effect by forcing \(b\) constant. This negative control clarifies why a claim about intrinsic matter/geometry entanglement needs an observable-preservation contract, not only the variation of matter coefficients. It does not select the physical contract by itself.

## 4. Boundary and sources

The full link multiplication algebra contains gauge-variant kinematic operators; demanding preservation of all of it is stronger than preserving observable Wilson loops on a gauge-invariant Hilbert space. H43's result is exact at each finite graph, but its assumption must be justified or replaced before a 3+1 physical theory. It supplies no gravitational constraint algebra, continuum Yang–Mills mass gap, absolute vacuum energy, or detector witness.

- [H42](../native-covariant-shape-transport/THEOREM.md): connection transformation, transported overlap and vacuum-parallel control.
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md) / [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): selected finite-volume energy and overlap bound.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): underlying SU(2) link/electric representation and unique vacuum.
- [Berry (1984)](https://doi.org/10.1098/rspa.1984.0023): standard parameter-transport context; the commutant argument is given here in full.

Review the full versus gauge-invariant algebra distinction, density/essential-boundedness in the multiplier argument, transitivity of independent left translations, scalar-phase sign in H42.2, and holonomy-only common-vacuum negative control. Finite-matrix regressions are structural analogues, not a proof of the full-link theorem.
