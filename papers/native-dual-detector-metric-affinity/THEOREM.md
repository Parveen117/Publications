# QG-H22 — Dual-channel metric affinity in the selected coherent parent

8 December 2026. Compute the metric-sector affinity of H17's entire **vacuum reference outcome** \((u,v)\), not just its noisy configuration marginal studied in H20. The conjugate generalized labels have the inverse covariance in the correct scalar/density pairing. For conformal metrics the two independent channels have the same Hellinger affinity, so their joint affinity is its square and their classical Fisher forms add. This is an exact statement about a selected metric-dependent ideal POVM family, not a quantum Fisher information theorem for one fixed apparatus.

## 1. Coordinate covariance of the two outcome channels

Retain H19's smooth unit-volume metric \(q\), coordinate density \(dx\), \(m_q=\sqrt{\det q}\), and positive fixed-scalar covariance
\[
B_q=m_q^{-1/2}L_q^{-3/2}m_q^{-1/2},
\quad L_q=m_q^{1/2}(1-\Delta_q)m_q^{-1/2}.
                                                        \tag{H22.1}
\]
Under H17's vacuum reference law \(\kappa_{q,h}\), the noisy scalar configuration \(u\) and conjugate \(v\) are independent. Pair \(u\) with coordinate test densities \(a\,dx\), and pair \(v\) with smooth scalar test functions \(k\), as H17's Stone-direction label. Their covariance forms are
\[
\operatorname{Cov}(u(a),u(b))
 =2h\langle a,B_qb\rangle_{dx},
\qquad
\operatorname{Cov}(v(k),v(l))
 =\frac h2\langle k,B_q^{-1}l\rangle_{dx}.
                                                        \tag{H22.2}
\]
The second identity follows from H17's \(\frac h2\langle k,C_q^{-1}l\rangle_{L^2_q}\): the metric-volume half densities turn it into \(B_q^{-1}=m_q^{1/2}L_q^{3/2}m_q^{1/2}\). Thus \(u\) is a scalar distribution, while \(v\) is naturally a dual density functional. The latter has order-three covariance and defines a Gaussian random distribution on any common \(H^{-s}(dx)\) with \(s>3\). No pointwise \(v(x)\) is asserted.

## 2. H22-T1: squared affinity and doubled classical Fisher form

Let \(q'=e^{2w}q\) be smooth conformal with the same total volume, and keep \(h\) fixed. By H19, the positive relative operator
\[
T=B_q^{-1/2}B_{q'}B_q^{-1/2}=I+K,
\quad K\in\mathcal S_2,
                                                        \tag{H22.3}
\]
has eigenvalues \(\lambda_j>0\) tending to one. The relative covariance of the **u** channel is \(T\); that of the **v** channel is \(T^{-1}\), up to the canonical polar identification of their separate negative-Sobolev realizations. In the whitened cylinder frame the two independent outcome pairs have respective variances \((\lambda_j,\lambda_j^{-1})\). Since the one-mode affinity factor obeys
\[
a(\lambda)=\left(\frac{2\sqrt\lambda}{1+\lambda}\right)^{1/2}
 =a(\lambda^{-1}),                              \tag{H22.4}
\]
H20's product and independence give
\[
\boxed{\mathcal A(\kappa_{q,h},\kappa_{q',h})
 =\mathcal A(\mu_{q,h},\mu_{q',h})^2>0.}       \tag{H22.5}
\]
For H21's smooth conformal path \(q_t\), with \(D=T'_0\in\mathcal S_2\),
\[
-\log\mathcal A(\kappa_{q_0,h},\kappa_{q_t,h})
 =\frac{t^2}{8}\operatorname{Tr}(D^2)+o(t^2),
\quad g_{\mathrm{joint}}=\operatorname{Tr}(D^2)
 =2g_{\mathrm{info}}.                           \tag{H22.6}
\]
Here \(g_{\mathrm{joint}}\) is the **classical Fisher form of the vacuum outcome laws**. It is neither the QTH-1 SLD quantum Fisher metric nor a universal claim that a physical conjugate detector doubles accessible information.

*Proof.* The spectral coordinates of H17 give independent \(u_j\sim N(0,2h\lambda_j(q))\) and \(v_j\sim N(0,h/[2\lambda_j(q)])\). The fixed-coordinate forms in (H22.2) show that the two relative operators are inverse under the matching scalar/density test duality; in a conformal class both perturbations are Hilbert–Schmidt. Their Hellinger integrals factor because \(u\) and \(v\) are independent under each vacuum law. H20's per-mode product and \(a(\lambda^{-1})=a(\lambda)\) prove (H22.5). Differentiate \(T_t^{-1}=I-tD+o_{\mathcal S_2}(t)\); each channel contributes H21's \(t^2\operatorname{Tr}(D^2)/16\), giving (H22.6). \(\square\)

## 3. H22-T2: anisotropic singularity persists

For any nonconformal smooth \(q,q'\), H19 makes the \(u\)-channel laws singular. Their independent joint reference laws \(\kappa_{q,h},\kappa_{q',h}\) are therefore singular as well; a set separating \(u\) alone separates the pair. Finite nondegenerate cylinders of \((u,v)\) still have overlapping Gaussian densities. The exact full-record equality (H22.5) is restricted to conformal metrics and the selected vacuum reference law.

## 4. Boundary and next obligation

H22 adds a precise dual-channel statistical calculation to H17's source-calibrated parent. Its reference detector depends on \(q\), so the two likelihoods compare **different selected apparatus laws** along with different metric-conditioned vacuum states. A fixed physical apparatus, its backreaction, finite resource costs, a quantum metric preparation and 3+1 gravitational constraints remain open. Before connecting this Fisher form to the corrected CID-1/QTH-1 ledger, one needs a common state/measurement channel and an explicit adapter; no such identification is asserted.

## Dependencies and credit

- [QG-H17](../native-3d-smooth-metric-parent/THEOREM.md): countable coherent parent and independent vacuum \(u,v\) reference law.
- [QG-H19](../native-3d-conformal-gaussian-sectors/THEOREM.md), [H20](../native-conformal-metric-affinity/THEOREM.md), [H21](../native-conformal-information-metric/THEOREM.md): conformal equivalence, Hellinger product and Fisher form.
- [Corrected CID-1/QTH-1](../curvature-information-duality-corrected/README.md): separate finite recognition ledger and selected qubit SLD information precedent.

Review the covector-density pairing, inverse relative covariance, common metric scale, independent Gaussian product and apparatus dependence. Written analytic consequence with finite regression, not a device or quantum-gravity experiment.
