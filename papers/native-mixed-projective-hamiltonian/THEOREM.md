# QG-H109 — A matched projective Hamiltonian response repairs the mixed transformation at the marked frame

8 December 2026. H108 located the two-chirality Maxwell central return in the **mixed** matter spatial–Hamiltonian bracket, while the pure matter \(D\)-\(D\) and \(H\)-\(H\) central parts cancel. H107's one-chirality toy shift of the *spatial generator* could not close. The appropriate algebraic target is different: keep the two-current spatial generator and put a matched projective term in the **Hamiltonian stress**. At H104's flat marked metric frame, the connection has zero value but a nonzero transformation; that transformation exactly compensates the H108 mixed return in a specified common convention. This packet proves that kinematic lemma and states precisely what remains before it could be a sourced ADM quantum constraint.

## 1. H109-T1: identify the correct algebraic placement

Work on H104's joint circle kinematic proposal. Let \(D[f]=D_X[f]+D_m[f]\) combine an anomaly-free canonical metric spatial generator with H108's **two-chirality** Maxwell spatial generator in a factorized representation. On the selected flat positive-energy matter regulator, H108.7 gives no central term in \([D_m,D_m]\). Let \(T_m\) denote the **sum** of the two properly oriented chiral Hamiltonian stresses, with matching normalization. Define its mixed anomaly coefficient \(a_{\rm mix}\ne0\) by the transformation law
\[
\delta_fT_m
:=\frac{[T_m,D[f]]}{i\hbar_*}
=fT_m'+2f'T_m+a_{\rm mix}K(f),\qquad
K(f)=f'''+f'.                                      \tag{H109.1}
\]
At the flat marked frame, the nonzero inhomogeneous coefficient is H108's \((m^3-m)/6\) in mode units (\(m=2\): \(1\)). Matching mode and local-density normalization fixes \(a_{\rm mix}\); it is **not** a new arbitrary physical coupling. Eq. (H109.1) away from the marked frame is an additional representation assumption, since a moving quantum metric and its normal ordering have not been constructed.

H104 gives a metric-sourced projective connection \(\mathfrak S[A]\) with the exact classical spatial response
\[
\delta_f\mathfrak S[A]
=f\mathfrak S'[A]+2f'\mathfrak S[A]+K(f).            \tag{H109.2}
\]
Define the matched Hamiltonian-stress candidate
\[
\boxed{\widetilde T_m=T_m-a_{\rm mix}\mathfrak S[A].} \tag{H109.3}
\]
Then at the marked flat frame \(A=1\), where \(\mathfrak S[A]=0\) but \(\delta_f\mathfrak S[A]=K(f)\),
\[
\boxed{\delta_f\widetilde T_m
=f\widetilde T_m'+2f'\widetilde T_m.}                \tag{H109.4}
\]
The same identity holds at arbitrary positive \(A\) **if** the moving-frame matter stress has the same law (H109.1) on a common domain. The correction is put in \(H\), not \(D\); thus H107's \(bS[h]\) obstruction from shifting a single-chirality spatial generator is not invoked.

For periodic smears set \(H[f]=\int fT_m\,dx\), \(S[f]=\int f\mathfrak S[A]dx\), and \(C(g,f)=\int gK(f)dx\), \(h=gf'-fg'\). In the declared convention,
\[
\frac{[D[g],H[f]]}{i\hbar_*}=H[h]+a_{\rm mix}C(g,f),
\quad
\frac{[D[g],S[f]]}{i\hbar_*}=S[h]+C(g,f).
\]
Subtracting shows the **mixed kinematic bracket** is exactly
\[
\boxed{\frac{[D[g],\widetilde H_m[f]]}{i\hbar_*}
=\widetilde H_m[h],\qquad
\widetilde H_m=H-a_{\rm mix}S.}                      \tag{H109.5}
\]
At \(m=2\) the inhomogeneous connection response is calibrated to subtract H108's unit central return. The proof is linear cancellation of the two identical projective cocycles; it does not assert a physical operator \(\mathfrak S[\widehat A]\) has been built.

## 2. Why the full constraint is still open

H108's \(\mathsf H,\mathsf D\) are rescaled **matter** modes on a flat periodic regulator. The actual H86/H87 ADM Hamiltonian density contains the field-dependent \(A^{-1/2}\) matter coefficient and gravitational momentum/curvature. If one proposes a physical mixed correction, its density would need the proper lapse weight, e.g. \(A^{-1/2}a_{\rm mix}\mathfrak S[A]\), with ordering, dimensions and boundary terms derived from the selected action. At \(A=1\), the projective value is zero and the classical H93 marked constraint datum is unchanged, yet its spatial generator variation is nonzero. This is the user's active-zero pattern in a **specific algebraic test**, not a proof that the quantum constraint annihilates a state.

Keeping \(D\) unchanged preserves its matter central cancellation under the H108 flat assumptions, but (H109.5) alone says nothing about \([\widetilde H_{\rm tot},\widetilde H_{\rm tot}]\), the ADM structure function \(q^{xx}\), mixed gravitational momentum brackets, Gauss, or a common positive metric operator. Even the off-flat version of (H109.1) must be derived for a covariant regulator, and H93's nonperiodic two-end evolution has not been put on the same quantum domain. The correct next gate is therefore a joint \(D\)-\(H\) and \(H\)-\(H\) calculation with both Maxwell currents and the H86 cotangent geometry, not merely subtracting a projective function from one chiral stress. [Sources and verification](SOURCE_MAP.md).
