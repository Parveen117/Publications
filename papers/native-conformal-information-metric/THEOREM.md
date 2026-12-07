# QG-H21 — Finite conformal information metric and anisotropic barrier

8 December 2026. Differentiate H20's Gaussian metric affinity along a smooth conformal family. The result is a finite Fisher information quadratic form on conformal metric directions, with an explicit strictly positive flat-torus example. Every nonconformal tangent direction instead jumps to mutually singular fixed-coordinate field laws at any nonzero deformation, so it has no finite Hellinger/Fisher tangent in this selected model. This is a mathematical information geometry of the chosen Gaussian covariance, not spacetime curvature or a gravitational kinetic action.

## 1. H21-T1: a finite conformal Fisher form

Let \(q_t=e^{2u_t}q_0\) be a smooth one-parameter family of smooth unit-volume three-torus metrics near \(t=0\), with \(u_0=0\). Fix \(h>0\) and compare scalar distributions in the same fixed coordinates as H19. Let \(B_t\) be H19's half-density covariance **without** the common factor \(h\), and define
\[
T_t=B_0^{-1/2}B_tB_0^{-1/2}=I+K_t,
\quad D=\left.\frac d{dt}K_t\right|_{t=0}.
                                                        \tag{H21.1}
\]
H19's principal and subprincipal cancellation gives \(B_t-B_0\in\Psi^{-5}\). Smooth dependence of elliptic complex powers on the smooth coefficients yields \(K_t\in\Psi^{-2}\subset\mathcal S_2\) smoothly near zero. Thus \(D=D^*\in\mathcal S_2\). Define the selected Gaussian Fisher form along the path by
\[
\boxed{g_{\mathrm{info}}(\dot q_0,\dot q_0)
       :=\frac12\operatorname{Tr}(D^2)<\infty.} \tag{H21.2}
\]
It is nonnegative and may be polarized for two conformal tangent directions. The definition is independent of the common field scale \(h\) and of the Sobolev space \(H^{-\delta}\) used to realize the distribution law.

For H20's Hellinger affinity \(\mathcal A(q_0,q_t)\),
\[
\boxed{-\log\mathcal A(q_0,q_t)
 =\frac{t^2}{16}\operatorname{Tr}(D^2)+o(t^2)
 =\frac{t^2}{8}g_{\mathrm{info}}+o(t^2).}       \tag{H21.3}
\]
This is the standard Gaussian Fisher/Hellinger relation applied to the selected metric covariance; no independent spacetime curvature identity is asserted.

*Proof.* The two leading Weyl terms of \(B_t\) agree throughout the conformal family by H19. Taking a parameter derivative preserves the order \(-5\) remainder. The two inverse square roots have order \(3/2\), giving order \(-2\) for \(K_t,D\); on a compact three-manifold these are Hilbert–Schmidt. Let \(F(1+x)=\frac12\log(2\sqrt{1+x}/(2+x))\), the per-eigenvalue logarithm in H20. Its Taylor expansion is \(F(1+x)=-x^2/16+O(x^3)\). Since \(K_t=tD+o_{\mathcal S_2}(t)\) and \(\|K_t\|_{op}=O(t)\), trace functional calculus gives \(\log\mathcal A=\operatorname{Tr}F(T_t)=-t^2\operatorname{Tr}(D^2)/16+o(t^2)\). The common \(h\) cancels from relative covariance. Realize the laws in any common negative Sobolev space; its covariance relative operator is unitarily conjugate through the polar embedding described in H20, so the trace is unchanged. \(\square\)

## 2. H21-T2: an explicit nonzero conformal direction

Use H15's curved family \(q_\kappa=V_\kappa^{-2/3}e^{2\kappa\cos(2\pi x_1)}I\) at \(\kappa=0\). Its first logarithmic conformal variation is \(u'_0(x)=\cos(2\pi x_1)\), since \(V'_0=0\). In the complex Fourier basis \(e^{2\pi i k\cdot x}\), put \(\rho=2\pi\), \(a_k=1+\rho^2|k|^2\), \(f(a)=a^{-3/2}\), \(l=e_1\), and \(b_k=a_{k+l}\). The only nonzero first-order covariance bands are \(k\leftrightarrow k\pm l\). With \(\widehat u'_0(\pm l)=1/2\), the positive band is
\[
\dot B_{k+l,k}=\frac12\left[
 -\frac32(f(a_k)+f(b_k))
 -\rho^2\left(|k|^2+|k+l|^2+\tfrac12\right)
  \frac{f(b_k)-f(a_k)}{b_k-a_k}\right],
\quad D_{k+l,k}=\frac{\dot B_{k+l,k}}{\sqrt{f(a_k)f(b_k)}}.
                                                        \tag{H21.4}
\]
The negative band is its adjoint, and
\[
\boxed{g_{\mathrm{info}}(0)
 =\sum_{k\in\mathbb Z^3}|D_{k+e_1,k}|^2
 \in(0,\infty).}                                  \tag{H21.5}
\]
The order \(-4\) covariance terms cancel in (H21.4); hence \(D_{k+e_1,k}=O(|k|^{-2})\) and the sum is finite in three dimensions. At \(k=0\) its value is nonzero, so the Fisher form is strictly positive on this direction. Finite cubic cutoffs of the sum are reproducible lower bounds, not a certified closed-form value.

*Proof.* Differentiate the half-density-conjugated Laplacian at the flat metric. For a Fourier conformal mode \(u_l\), its off-diagonal perturbation is \(-\rho^2u_l(|k|^2+|k+l|^2+|l|^2/2)\). The divided difference of \(f(A)=A^{-3/2}\), plus two differentiated factors \(e^{-3u/2}\), gives (H21.4). The order and finiteness follow from H21-T1; the explicit matrix shows nonzero response, for example at \(k=0\) and \(l=e_1\). Both bands contribute equally to \(\operatorname{Tr}(D^2)\), producing (H21.5). \(\square\)

## 3. H21-T3: anisotropic directions have no finite fixed-field tangent

Consider H15's smooth nonlinear shear \(q_t=f_t^*I\). For every \(t\ne0\), \(q_t\) is not pointwise conformal to \(I\) on an open set. By H19,
\[
\mu_{q_t,h}\perp\mu_{I,h},\quad
\mathcal A(I,q_t)=0\ (t\ne0),\qquad \mathcal A(I,I)=1.
                                                        \tag{H21.6}
\]
Thus the fixed-coordinate Hellinger comparison is discontinuous along this smooth metric path and admits no finite Fisher tangent there. More generally any smooth metric path whose trace-free tangent relative to \(q_0\) is nonzero somewhere becomes nonconformal for all sufficiently small nonzero \(t\), so the same barrier applies. H15's **metric-and-field pullback** unitary still exists and composes as inter-fiber arrows; (H21.6) uses the *identity* scalar-field comparison. The barrier is not a prohibition on geometric coordinate changes.

*Proof.* The shear matrix in H15 has a nonzero off-diagonal component for \(t\ne0\) where \(\cos(2\pi x_2)\ne0\), and determinant one, so it cannot be a scalar multiple of \(I\). H19 gives orthogonality and hence zero Hellinger affinity. A nonzero trace-free first variation remains nonzero on an open neighborhood for small nonzero \(t\). \(\square\)

## 4. Boundary and credit

The finite conformal Fisher form and anisotropic fixed-field barrier are properties of the **chosen critical Gaussian state family**. They are separate from the repository's corrected CID-1 finite recognition ledger and QTH-1 qubit SLD tensor; no equality with their curvature residue, QFI or antisymmetric pairing follows. They do not define physical spacetime distance, collapse anisotropic directions, derive a metric kinetic term, select H18's transition Hamiltonian, or solve 3+1 gravitational constraints. They give a precise information-theoretic gate for any proposed inter-metric coupling: specify whether it compares the same scalar field or transports field coordinates with the metric.

- [QG-H19](../native-3d-conformal-gaussian-sectors/THEOREM.md) and [H20](../native-conformal-metric-affinity/THEOREM.md): Gaussian equivalence boundary and exact affinity product.
- [QG-H15](../native-3d-smooth-metric-fibers/THEOREM.md): curved conformal path and smooth nonlinear shear.
- [Corrected CID-1/QTH-1](../curvature-information-duality-corrected/README.md): distinct finite recognition and selected qubit information precedents.
- [*Relative Entropy and Mutual Information in Gaussian Statistical Field Theory*](https://doi.org/10.1007/s00023-024-01522-2): primary field-theoretic comparison of infinite-dimensional Gaussian measures; standard information-theoretic context is credited.

Review the order \(-5\) parameter derivative, the factor \(1/16\), Fourier divided difference and the distinction between singular fixed-field comparison and exact inter-fiber pullback. This is a written analytic result with finite regression, not a physical gravity measurement.
