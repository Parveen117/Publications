# QG-H84 — A formal order-five Weyl contact cancellation, with its covariance gate

8 December 2026. H83 isolates an exact nonzero \(\hbar_{\rm eff}^2\) contact symbol in the selected sharp-Fourier/Weyl normal–normal bracket. Here a concrete **formal counterterm** cancels that contact for *every* admitted lapse pair on the entire finite chart, without changing coefficients through order four. The construction solves a narrow algebraic equation. Its derivative-free representative is tied to the marked x-chart and fails the scalar-density test; it is **not** a source-derived quantum Einstein Hamiltonian or a full constraint-algebra solution.

## 1. The selected coefficient problem

Retain H68/H82/H83's unit-torus diagonal chart, \(\mathcal E_L\) canonical fields, lapses \(N,M\in\mathcal E_j\) with \(1\le j\le L\), \(\Lambda=0\), \(\kappa_g>0\), and selected coefficient CCR
\[
\{u(x),P(y)\}_L=\Pi_L(x,y),\qquad
\{t(x),R(y)\}_L=\tfrac12\Pi_L(x,y).
\]
The physical one-form carries \(\epsilon^2\), and the calculation uses H68's **tangent-action** \(\hbar_{\rm eff}\). In H83's notation, the extra order-five Weyl symbol is, exactly for admitted lapses,
\[
\mathfrak M^{(5)}(N,M)
=\frac{\kappa_g^2\hbar_{\rm eff}^2}{64\pi^2}
 \left\langle(19P+6R)(NM'-MN')'\right\rangle .
                                                            \tag{H84.1}
\]
Let \(H_r[N]\) be the **unmodified** Taylor coefficients of the selected exact classical ADM density. Introduce a new, explicit quantum correction to the *sixth formal coefficient*:
\[
\boxed{\Delta H_6[N]
=\frac{\kappa_g^3\hbar_{\rm eff}^2}{32\pi^2}
 \left\langle N(19PR+3R^2)\right\rangle .}            \tag{H84.2}
\]
Both \(P\) and \(R\) commute, so its Weyl operator has no internal ordering ambiguity. \(\Delta H_6\) is **not** a homogeneous degree-six tangent-field Taylor coefficient of Einstein gravity; it is a chosen \(\epsilon^6\hbar_{\rm eff}^2\) formal deformation. Substituting H68's \(\hbar_{\rm eff}=\hbar_{\rm phys}/\epsilon^2\) at fixed physical action would make that contribution scale as \(\epsilon^2\hbar_{\rm phys}^2\), so the formal order-six label cannot be carried into a fixed-action expansion without a new scaling contract.

## 2. H84-T1: exact cancellation on the finite common domain

H68 gives \(H_1[N]=\langle tN''\rangle/\kappa_g\). Since \(N''\in\mathcal E_j\subseteq\mathcal E_L\), the Fourier projector acts as the identity on this derivative. The only bracket needed is
\[
\{H_1[N],\Delta H_6[M]\}_L
=\frac{\kappa_g^2\hbar_{\rm eff}^2}{64\pi^2}
 \left\langle N''M(19P+6R)\right\rangle.              \tag{H84.3}
\]
Putting \(V=NM'-MN'\), so \(V'=NM''-MN''\), gives
\[
\boxed{\{H_1[N],\Delta H_6[M]\}_L+
       \{\Delta H_6[N],H_1[M]\}_L
      =-\mathfrak M^{(5)}(N,M),\qquad N,M\in\mathcal E_j.}
                                                            \tag{H84.4}
\]
Because \(H_1\) is linear, the corresponding Weyl commutators equal \(i\hbar_{\rm eff}\) times these Poisson brackets **exactly** on the common finite Schwartz domain. H83.6 therefore implies, with \(\widetilde H_6=H_6+\Delta H_6\) and all earlier coefficients unchanged,
\[
\boxed{\widetilde{\mathfrak C}_L^{(5)}(N,M)
=\operatorname{Op}_{\rm W}\big(\mathcal B_L^{(5)}(N,M)\big).}
                                                            \tag{H84.5}
\]
This is an identity for the formal **normal–normal coefficient sum in the selected finite tangent-action model**. The new sixth coefficient first pairs with \(H_1\) at order \(1+6-2=5\); coefficients \(n\le4\) are unchanged. No zero-padding or choice of the base datum was needed for (H84.4)–(H84.5). At a zero-padded \(\mathcal E_K\) base, H82 additionally identifies the classical symbol \(\mathcal B_L^{(5)}\) with the ADM right-hand coefficient if \(L\ge j+2K\), but that *symbol evaluation* is not an operator constraint identity on the enlarged chart.

The displayed representative is a minimal **derivative-free quadratic momentum** primitive for this one equation. It is not unique: additions invisible to the \(H_1\) commutator, and compensating higher-order changes, remain available.

## 3. A direct covariance obstruction for this representative

The quantity in (H84.2) does not transform as an ADM Hamiltonian density under a general x-dependent shift. Already at flat \(q\), with \(\xi=\xi(x)\partial_x\), the full momentum-density Lie derivative gives
\[
\delta_\xi P=\xi P'-P\xi',\qquad
\delta_\xi R=\xi R'+R\xi'.                            \tag{H84.6}
\]
Consequently \(PR\) carries x-density weight zero and \(R^2\) weight two under this shift:
\[
\delta_\xi(19PR+3R^2)
=\xi(19PR+3R^2)' +6\xi'R^2,
\]
whereas a weight-one Hamiltonian density with the same local value would require
\(\xi(19PR+3R^2)'+\xi'(19PR+3R^2)\). Their difference is \(\xi'(3R^2-19PR)\), generically nonzero. The correction also refers to the marked unit-circle scale through \(1/(32\pi^2)\). Thus **this representative alone** cannot be promoted to a generally covariant local Hamiltonian. No \(D\)-\(H\) or \(D\)-\(D\) quantum bracket, other polarization, arbitrary spatial chart, or all-order consistency follows from (H84.5). A covariant source-derived completion, if possible, would have to supply further fields/terms and pass those brackets.

## 4. Verification and status

The all-lapse proof is (H84.3)–(H84.4), using \(\Pi_LN''=N''\). A separate 4096-point trigonometric check with mixed mode-1/mode-2 lapses and mode-1/mode-3 momenta gave a contact coefficient \(-0.11119275\) and an \(H_1,\Delta H_6\) cross coefficient \(+0.11119275\) for \(\kappa_g=1.7,\hbar_{\rm eff}=0.2\), summing to zero at displayed precision. It checks the signs, not the proof.

At H83's classical constraint-surface datum \(P=0,R=\cos(2\pi x)\), (H84.2) cancels the selected order-five Weyl contact, but it does not construct a physical quantum state or prove anomaly freedom. The next serious gate is to find a *native and spatially covariant* modification that also closes the shift brackets and survives the fixed-action/continuum/state requirements, or to change the regulator and representation with equally explicit controls. No prime cycle or universal vacuum law is inferred. [Source and limits](SOURCE_MAP.md).
