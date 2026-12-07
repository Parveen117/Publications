# QG-H19 — Conformal equivalence and anisotropic singularity in 3D Gaussian fibers

8 December 2026. H12/H15 keep distinct metric fibers separate under diffeomorphisms. Here we ask a different fixed-coordinate question: when are their **scalar-field probability measures on the same distribution space** mutually absolutely continuous? For the selected critical covariance \(h(1-\Delta_q)^{-3/2}\) in three dimensions, smooth conformal changes are equivalent, while any pointwise nonconformal change is singular. This is an application of elliptic pseudodifferential calculus and Feldman–Hájek, both credited below. It offers a canonical same-field comparison only within a conformal metric class, not a metric dynamics.

## 1. Common scalar-distribution identification

Let \(M=\mathbb T^3\) with fixed global coordinate density \(dx\), \(q,q'\) smooth positive Riemannian metrics of total volume one, and \(h>0\) fixed. H15's fields \(s_q,s_{q'}\) are scalar distributions in the same \(H^{-\delta}(M;dx)\) for every \(\delta>0\), since smooth metrics give equivalent Sobolev norms. This section compares their laws \(\mu_{q,h}\) and \(\mu_{q',h}\) by the identity of that scalar distribution space. It does **not** pull back either field by a diffeomorphism.

Write \(m_q=\sqrt{\det q}\), so \(dV_q=m_qdx\). Relative to the fixed \(dx\) pairing, the covariance is the positive self-adjoint operator
\[
B_q=m_q^{-1/2}L_q^{-3/2}m_q^{-1/2},
\quad L_q=m_q^{1/2}(1-\Delta_q)m_q^{-1/2}
\quad\hbox{on }L^2(dx).                            \tag{H19.1}
\]
Indeed, for smooth coordinate test densities \(a,b\), the scalar field pairing \(\langle s,a\rangle_{dx}\) has covariance \(h\langle a,B_qb\rangle_{dx}\). The volume half-densities in (H19.1) are essential; omitting them would change the equivalence answer.

## 2. H19-T1: exact equivalence/singularity classification

For the centered Gaussian laws just defined,
\[
\boxed{\mu_{q,h}\sim\mu_{q',h}
       \quad\Longleftrightarrow\quad q'=e^{2u}q
       \text{ for a smooth real }u.}              \tag{H19.2}
\]
If the metrics are not pointwise conformal, \(\mu_{q,h}\perp\mu_{q',h}\). The comparison uses the same \(h\) and the same scalar-field coordinates. In particular H15's genuinely curved conformal \(q_\kappa\) and \(I\) have equivalent Gaussian laws, whereas its nonlinear shear \(f_\tau^*I\) is singular against \(I\) in fixed scalar coordinates for \(\tau\ne0\), even though the **inter-fiber pullback** \((P_{f_\tau})_*\mu_I=\mu_{f_\tau^*I}\) holds exactly. No contradiction arises: the two comparisons use different maps.

*Proof.* The conjugated Laplacian \(L_q\) is a positive elliptic operator of order two. A direct half-density calculation writes it locally as \(-\partial_i(q^{ij}\partial_j)+1+V_q\), where \(V_q=-m_q^{-1/2}\partial_i(m_qq^{ij}\partial_jm_q^{-1/2})\) is a real smooth zeroth-order potential. In Weyl quantization its order-two symbol is \(p_q(x,\xi)=q^{ij}(x)\xi_i\xi_j\) and its order-one subprincipal symbol vanishes. Standard elliptic complex-power calculus gives \(L_q^{-3/2}\in\Psi^{-3}\); its leading Weyl term is \(p_q^{-3/2}\), with **no order \(-4\)** term. The latter follows because the input has no order-one term and the first Moyal bracket \(\{p_q,p_q^{-3/2}\}\) is zero. Symmetric multiplication by \(m_q^{-1/2}\) on both sides cancels its order \(-4\) cross terms as well. Thus
\[
B_q\in\Psi^{-3},\qquad
b_{q,-3}(x,\xi)
 =m_q(x)^{-1}[q^{ij}(x)\xi_i\xi_j]^{-3/2},
\qquad b_{q,-4}=0.                             \tag{H19.3}
\]
If \(q'=e^{2u}q\) in three dimensions, then \(m_{q'}=e^{3u}m_q\) and \(p_{q'}=e^{-2u}p_q\). Equation (H19.3) therefore has identical order \(-3\) and \(-4\) symbols for \(q\) and \(q'\), giving
\[
B_{q'}-B_q\in\Psi^{-5},\quad
B_q^{-1/2}(B_{q'}-B_q)B_q^{-1/2}\in\Psi^{-2}.
                                                        \tag{H19.4}
\]
An order \(-2\) operator is Hilbert–Schmidt on a compact three-manifold because \(-2<-3/2\). Both covariances have the same Cameron–Martin space \(H^{3/2}(M)\) with equivalent norms; they are centered. Apply the Feldman–Hájek criterion after embedding the distribution laws into any common \(H^{-\delta}\), where their covariances are trace class. This proves equivalence.

Conversely, if the principal symbols in (H19.3) agree at a point for *all* nonzero \(\xi\), raising that identity to the power \(-2/3\) gives \(q'^{ij}(x)=c(x)q^{ij}(x)\), hence the metrics are pointwise conformal. If they are not, the relative operator \(B_q^{-1/2}B_{q'}B_q^{-1/2}-I\) is order zero with principal symbol \(b_{q',-3}/b_{q,-3}-1\), nonzero on an open conic set. Such an operator is not compact, hence cannot be Hilbert–Schmidt. Feldman–Hájek and its equivalence/singularity dichotomy prove orthogonality. \(\square\)

## 3. H19-T2: a canonical comparison and its strict domain

Within a conformal class, (H19.2) supplies the Radon–Nikodym density \(r_{q|q'}=d\mu_{q,h}/d\mu_{q',h}\) on the common scalar-distribution space. Its positive square root defines
\[
(V_{q\to q'}\psi)(s)=\sqrt{r_{q|q'}(s)}\,\psi(s),
\quad V_{q\to q'}:L^2(\mu_{q,h})\to L^2(\mu_{q',h}).
                                                        \tag{H19.5}
\]
It is unitary and intertwines multiplication by the **same measurable functional of \(s\)**. The Radon–Nikodym chain rule makes these positive comparison maps compose exactly within the conformal class. This is a fixed-field probability comparison, distinct from H15's pullback unitary \(\mathcal U_f^q\). It does not map the vacuum \(1_q\) to \(1_{q'}\) unless the laws coincide, and it does not automatically intertwine \(J_q(w)\) with \(J_{q'}(w)\), because their metric-dependent Wick subtractions and volume forms differ.

For any nonconformal metric change, the identity-field Radon–Nikodym map does not exist. H18's vacuum-preserving cross-sector unitary and transition rate remain additional selected choices even for its conformal flat/curved pair: (H19.5) is canonical as a measure comparison but does not preserve the two vacua or select a Hamiltonian coupling.

## 4. Why the selected exponent matters

For a general covariance \(h(1-\Delta_q)^{-\alpha}\), the fixed-coordinate principal symbol is \(h m_q^{-1}p_q^{-\alpha}\). Under \(q'=e^{2u}q\), its ratio is \(e^{(2\alpha-3)u}\). The leading symbol is conformally unchanged precisely at \(\alpha=3/2\) in three dimensions. For \(\alpha\ne3/2\), a nonzero smooth conformal deformation already makes the fixed-coordinate Gaussian laws singular (on a suitable negative Sobolev space for their regularity), by the same necessary principal-symbol and Feldman–Hájek argument. This paragraph asserts a necessary obstruction outside the selected exponent; it does not supply a new source measure for those other models.

## 5. Boundary and credit

H19 identifies a mathematical comparison seam: conformal metric variation can share a scalar-field probability class, while anisotropic variation cannot under fixed-coordinate identification. This does not identify conformal changes with gauge redundancies or provide an action, metric momentum, stress-energy, local apparatus, 3+1 constraints or empirical gravity. It refines H12/H15's distinction between fixed-field comparison and metric/field transport.

- R. T. Seeley, [*Complex powers of an elliptic operator*](https://www.ams.org/books/pspum/010/), Proc. Sympos. Pure Math. 10 (1967), 288–307: complex powers of elliptic operators.
- [*Equivalence of measures and asymptotically optimal linear prediction for Gaussian random fields with fractional-order covariance operators*](https://repository.kaust.edu.sa/server/api/core/bitstreams/f4058dc8-042a-42f7-9dd0-574049b1f445/content), Appendix B: the Feldman–Hájek criterion in the fractional-covariance setting.
- [QG-H12](../native-3d-metric-gaussian-fibers/THEOREM.md), [H15](../native-3d-smooth-metric-fibers/THEOREM.md), [H18](../native-two-geometry-source-sectors/THEOREM.md): fixed-fiber shear singularity, smooth family and two-sector dynamics control.

Review the half-density factors, vanishing Weyl subprincipal term, order \(-5\) covariance difference and order \(-2\) Hilbert–Schmidt threshold independently. The claim is a written analytic application, not a proof-assistant certificate.
