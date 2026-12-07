# QG-H24 — Relational spatial observables in the metric–field fibers

8 December 2026. H23 found a positive Fourier discrimination rate even for shear-related metric labels when both were read through one fixed coordinate cube. A reference-coordinate field resolves the comparison at the level of spatial diffeomorphism orbits. This is a precise kinematic dressing of H15's Gaussian field and H16's positive source, using the established relational-reference-field idea. The reference field is classical and selected; it is not a solved gravitational clock or a derived matter action.

## 1. H24-T1: a complete spatial orbit chart

Let M and R both be copies of the three-torus. A triple (q,s,X) consists of a smooth unit-volume metric q on M, a generalized scalar field s in H_q^{-delta} for delta>0, and an orientation-preserving smooth diffeomorphism X:M to R. Regard X as three material-coordinate labels in the restricted invertible sector. A spatial diffeomorphism f:M to M acts by

\[
(q,s,X)\longmapsto(f^*q,P_fs,X\circ f).
                                                        \tag{H24.1}
\]

Define the relational metric and field on the rod torus R by

\[
\bar q=(X^{-1})^*q,\qquad \bar s=P_{X^{-1}}s.
                                                        \tag{H24.2}
\]

These are exactly invariant under (H24.1). Moreover the map from triples modulo this spatial-diffeomorphism action to pairs (\bar q,\bar s) is bijective. If two triples have the same pair, they differ by the unique f=X^{-1}\circ X' on M. The inverse orbit representative is simply (\bar q,\bar s,id_R).

*Proof.* For X'=X\circ f, its inverse is f^{-1}\circ X^{-1}. Pulling f^*q and P_fs back through X'^{-1} cancels f and gives (H24.2). Conversely q=X^*\bar q and s=P_X\bar s; equality of the two relational pairs with f=X^{-1}\circ X' gives q'=f^*q, s'=P_fs and X'=X\circ f. All pullbacks act continuously on the corresponding spectral Sobolev distribution spaces by H15. \(\square\)

This is a complete chart for the **spatial** orbit of a triple including X. A different choice of rod field X on the same q,s is in general a different triple and can change the rod-frame description.

## 2. H24-T2: invariant finite field laws and positive source

Condition on a selected q,X and draw s from H15's Gaussian law \(\mu_{q,h}\), with h>0. H15's diffeomorphism covariance implies

\[
(P_{X^{-1}})_*\mu_{q,h}=\mu_{\bar q,h}.
                                                        \tag{H24.3}
\]

Choose finitely many linearly independent smooth real rod functions \(\phi_1,\ldots,\phi_m\), for example a zero mode and selected real Fourier sine/cosine functions. Define the relational data

\[
\mathcal O_j(q,s,X)=\langle\bar s,\phi_j\rangle_{dV_{\bar q}},
\quad
\operatorname{Cov}(\mathcal O_i,\mathcal O_j)
=h\langle\phi_i,(1-\Delta_{\bar q})^{-3/2}\phi_j
 \rangle_{L^2(dV_{\bar q})}.
                                                        \tag{H24.4}
\]

The finite covariance matrix is strictly positive definite because the \(\phi_j\) are independent and the covariance operator is strictly positive. The joint Gaussian law is therefore a nondegenerate finite law determined by the relational metric. It is unchanged by simultaneous (H24.1). For smooth curved \(\bar q\), ordinary rod Fourier functions need not diagonalize this matrix. At constant flat \(\bar q\) with unit coordinate volume, H23's diagonal Fourier formula applies.

For H16's selected 0<h<1/2 and a nonnegative bounded continuous rod window a, set

\[
\mathcal W_a(q,s,X)=M_{q,h}(a\circ X;s)
                   =M_{\bar q,h}(a;\bar s)\geq0.
                                                        \tag{H24.5}
\]

The equality holds as an L^2 random variable under the canonical H15 coupling, by H16's source covariance. It is invariant under (H24.1). Its first two moments are

\[
\mathbb E\mathcal W_a=\int_R a\,dV_{\bar q},\qquad
\mathbb E\mathcal W_a\mathcal W_b
=\iint_{R^2}a(y)b(z)e^{hK_{\bar q}(y,z)}
                   dV_{\bar q}(y)dV_{\bar q}(z).
                                                        \tag{H24.6}
\]

The spatial-diffeomorphism-invariant window is thus a positive, finite-second-moment selected scalar source. It is not a stress-energy density.

## 3. H24-T3: shear erasure and a curved-sector correlation

Take q_0=I and X_0=id. For H12's nonorthogonal integral shear B, set f_B(x)=Bx, q_B=f_B^*I=B^TB and X_B=f_B. Then

\[
\bar q_B=(f_B^{-1})^*q_B=I,\qquad
\bar s_B=P_{f_B^{-1}}P_{f_B}s=s.                 \tag{H24.7}
\]

Every finite relational field-data law and relational source law agrees exactly between these two descriptions. This is the gauge-aware version of H23's transported-frame affinity one. Its fixed-coordinate rate compares different choices of observation frame and cannot by itself serve as an invariant geometry signal.

For a non-isometric control, use H18's intrinsically curved
\(q_\kappa=V_\kappa^{-2/3}e^{2\kappa\cos(2\pi y_1)}I\) and choose X=id in both flat and curved sectors. With a(y)=1+cos(2 pi y_1), H18 gives a positive d_kappa:

\[
\mathbb E_0\mathcal W_a=1,\qquad
\mathbb E_\kappa\mathcal W_a=1+d_\kappa,\qquad
\boxed{\operatorname{Cov}_{\Pi_p}(Q,\mathcal W_a)
=p(1-p)d_\kappa>0.}                              \tag{H24.8}
\]

Q is the invariant flat-versus-curved sector label, since the second sector has nonzero intrinsic curvature. Under any simultaneous f, each sector's q and X transform by (H24.1), so (H24.8) is the same rod-frame kinematic correlation in every chart. It does not select a transition Hamiltonian between sectors.

## 4. H24-T4: a distinct flat-torus control retains a rod-frame rate

Take q_D=diag(2,1,1/2), det q_D=1, with X_D=id. It is flat but not isometric to the unit flat torus: the squared length of its shortest noncontractible closed geodesic is 1/2 (the third lattice direction), whereas the minimum for I is 1. A diffeomorphic isometry would induce an invertible integer action on closed-loop homotopy classes and preserve this minimum.

For the two selected triples (I,s_0,id) and (q_D,s_D,id), the relational metrics are I and q_D. H23-T1 therefore gives a strictly positive rod-frame Fourier coefficient c-square(q_D) and a finite-data affinity exp[-c-square(q_D) N^3+O(N^2)]. Under any simultaneous change of coordinates f applied to both triples, their rod-frame metrics and the coefficient remain identical to their original values by T1. This is a gauge-invariant statistic **relative to the selected rods**. Changing the material rod field independently changes the relational experiment; no universal geometry-only discrimination exponent is claimed.

## 5. Scope and prior art

Reference fields and relational observables have established antecedents, including Brown and Kuchař's [dust reference coordinates](https://doi.org/10.1103/PhysRevD.51.5600). H24's contribution is the explicit spatial-orbit and positive-source adapter for the selected H15–H18 Gaussian metric fibers, with H23's cutoff comparison as a negative control. It is confined to invertible global rod maps on a torus; coordinate caustics, quantum rod fluctuations and physical dust dynamics are not covered.

The triples have no momentum conjugate to q or X, gravitational action, first-class spatial/temporal constraint representation, Hamiltonian gauge flow, physical inner product, or 3+1 spacetime dynamics. Invariance under the passive spatial action (H24.1) is a kinematic property, not proof of a Dirac observable in canonical gravity.

- [H15](../native-3d-smooth-metric-fibers/THEOREM.md): Gaussian field and diffeomorphism covariance.
- [H16](../native-3d-smooth-wick-source/THEOREM.md): positive source, moments and exact pullback.
- [H18](../native-two-geometry-source-sectors/THEOREM.md): genuinely curved sector and its source correlation.
- [H23](../native-metric-resolution-rate/THEOREM.md): fixed-cube rate versus transported Fourier frame.

Review the inverse-map order, distribution pairing, curved covariance matrix, Wick window orientation and distinction between a spatial orbit quotient and a gravitational constraint solution. Written analytic adapter with finite regressions.
