# QG-H27 — Two-channel reconstruction of the local spatial metric

8 December 2026. H26's leading angular Gaussian field probes reconstruct only conformal shape; their blindness to local scale is exact at the critical exponent. H16's positive Wick source has an expectation equal to metric volume. Combining these independent selected channels gives an explicit local inverse for all six components of a smooth three-dimensional metric, plus the common Gaussian field scale. The construction lives in H24's selected spatial rod frame and uses ideal limits and ensemble means. It is an information-theoretic metric reconstruction in a model, not a working gravity imager or a dynamical metric equation.

## 1. H27-T1: shape and volume give the full metric

Work in the rod frame of H24 with smooth unit-total-volume metric q and 0<h<1/2. At a point y_0, H26's iterated localized high-frequency limit provides six absolute variance data V_q(y_0,omega) in the unit directions e_i and e_ij=(e_i+e_j)/sqrt(2). It reconstructs the positive determinant-one matrix

\[
Q_q(y_0)=(\det q(y_0))^{1/3}q(y_0)^{-1}
\quad\text{and}\quad h
                                                        \tag{H27.1}
\]

from the polarization and determinant formulas of H26. Independently select a nonnegative smooth compactly supported rod bump chi with integral one, and put
\(w_\epsilon(y)=\epsilon^{-3}\chi((y-y_0)/\epsilon)\).
For each positive epsilon this is a bounded continuous H16 source window. Its ensemble mean obeys

\[
D_q(y_0):=\lim_{\epsilon\downarrow0}
 \mathbb E_{\mu_{q,h}}M_{q,h}(w_\epsilon)
 =\lim_{\epsilon\downarrow0}\int w_\epsilon(y)dV_q(y)
 =m_q(y_0)=\sqrt{\det q(y_0)}.                   \tag{H27.2}
\]

Therefore the seven calibrated data (six angular variance limits and one localized source-mean limit) reconstruct

\[
\boxed{h=(\det\widetilde Q)^{-1/2},\quad
Q_q=(\det\widetilde Q)^{-1/3}\widetilde Q,\quad
q(y_0)=D_q(y_0)^{2/3}Q_q(y_0)^{-1}.}            \tag{H27.3}
\]

Here \(\widetilde Q\) is the six-direction polarization matrix assembled from V^{-2/3} as in H26. The source mean supplies the missing scalar conformal degree of freedom, while the angular field data supply five shape degrees and the common h. The map is injective pointwise in the selected model; smooth values across a rod chart reconstruct q there. Overall total volume one does not replace the localized source data, since it leaves local conformal variations possible.

*Proof.* H26 gives \(V=h(\omega^TQ_q\omega)^{-3/2}\) and the first two formulas in (H27.3). H16 gives the first-moment identity in (H27.2) for each epsilon. Smoothness of m_q makes the positive bumps an approximate identity. Since \(\det Q_q=1\), q=D^{2/3}Q_q^{-1}; taking determinants returns \(\sqrt{\det q}=D\), verifying the inverse. \(\square\)

The limit in (H27.2) concerns **ensemble expectation**, not a pointwise value of one random Wick measure. Its variance can grow as the window shrinks; no single-shot pointwise source density is asserted.

## 2. H27-T2: six differential readings reconstruct a metric tangent

Suppose q_t is a smooth path through q, with H=dot q_0 and
\(A=q^{-1/2}Hq^{-1/2}\). H26's five frozen angular log-variance scores determine \(A_0=A-\frac13(\operatorname{tr}A)I\). The localized source-mean score is

\[
\rho_H(y_0)
 :=\left.\frac d{dt}\log D_{q_t}(y_0)\right|_{0}
 =\frac12\operatorname{tr}A.                     \tag{H27.4}
\]

The five angular scores plus this one scalar recover every component:

\[
\boxed{A=A_0+\frac23\rho_H I,\qquad
H=q^{1/2}Aq^{1/2}.}                              \tag{H27.5}
\]

If all six differential readings vanish, H=0 at the point. In contrast, angular readings alone vanish for a pure conformal H=2u q. This is an algebraic local observability statement for the selected covariance and source expectation, not a physical precision or uncertainty bound.

## 3. H27-T3: curved conformal control and spatial gauge covariance

H18's nonflat conformal seed is
\[
q_\kappa(y)=V_\kappa^{-2/3}
 e^{2\kappa\cos(2\pi y_1)}I,\quad
V_\kappa=\int_0^1 e^{3\kappa\cos(2\pi y_1)}dy_1.
                                                        \tag{H27.6}
\]
At every point it has
\[
Q_{q_\kappa}=I,\qquad
D_{q_\kappa}(y)=V_\kappa^{-1}e^{3\kappa\cos(2\pi y_1)}.
                                                        \tag{H27.7}
\]
Consequently the six leading angular variances equal those of flat I for the same h, even though H15 shows q_kappa has nonzero intrinsic curvature. At y_1=0 the source mean density exceeds one; at y_1=1/2 it is below one. Equation (H27.3) reconstructs the curved q_kappa exactly. This is an explicit negative control for any claim that the angular channel alone sees all curvature.

Under H24's simultaneous transformation of (q,s,X) by a spatial diffeomorphism, the relational metric bar q is unchanged. Both channels are defined in that same rod frame and so reconstruct the same bar q; a shear-related description cannot produce a different result merely by changing its chart. The inverse is relative to the selected classical rods and their coordinate-volume calibration.

## 4. Scope and dependencies

This is a synthesis of two already selected mathematical channels, not a new universal inverse theorem for arbitrary detectors. Angular data require high-frequency and shrinking-support limits; source data require an ensemble mean at shrinking windows. H17's coherent detector calibrates the source first moment but does not make the limits finite-cost or fixed-apparatus. Unknown detector gains, field normalization, rod fluctuations, source sampling variance, metric backreaction and gauge constraints are open.

- [H16](../native-3d-smooth-wick-source/THEOREM.md): positive Wick source and its metric-volume mean.
- [H17](../native-3d-smooth-metric-parent/THEOREM.md): selected coherent source first-moment calibration.
- [H18](../native-two-geometry-source-sectors/THEOREM.md): curved conformal seed and source correlation.
- [H24](../native-relational-rod-observables/THEOREM.md): spatial rod-frame covariance.
- [H26](../native-local-shape-tomography/THEOREM.md): localized variance symbol and six-direction shape inverse.

Review the determinant powers in (H27.3), expectation-versus-sample distinction, curved seed Q=I control and the absence of canonical time/3+1 constraints. Written analytic synthesis with finite regression.
