# QG-H37 — From observed metric channels to selected Yang–Mills weights

8 December 2026. H26–H27 reconstruct a smooth spatial metric in an ideal selected rod-frame Gaussian/source model. H36 chooses metric-dependent electric and plaquette coefficients on a fixed SU(2) link graph. The algebraic interface between them can be made exact, including a deterministic error budget. The information channels do not derive a matter action or make a finite-resource detector; the lattice coefficient rule remains selected.

## 1. H37-T1: exact local coefficient inverse

In one H24 rod chart take a smooth **diagonal** positive metric q(y), with total spatial volume one as in H27. At a rod point y let

\[
 D=\sqrt{\det q}>0,\qquad
 Q=(\det q)^{1/3}q^{-1},\quad\det Q=1,
 \qquad q=D^{2/3}Q^{-1}.                         \tag{H37.1}
\]

H26's six ideal high-frequency angular variances reconstruct Q and the calibrated Gaussian scale h; H27's independent localized positive-source **ensemble mean** reconstructs D. For a link direction i and plaquette plane ij, H36's selected canonical-density-inspired coefficients are

\[
 \boxed{a_i=\frac{q_{ii}}D
       =D^{-1/3}(Q^{-1})_{ii},\qquad
 b_{ij}=Dq^{ii}q^{jj}=D^{-1/3}Q_{ii}Q_{jj}=a_k,
 \quad\{i,j,k\}=\{1,2,3\}.}
                                                        \tag{H37.2}
\]

The last magnetic equality uses the diagonal metric and det Q=1: a plaquette in plane ij has the same metric factor as the electric link in its complementary direction k. For a non-diagonal metric, cross components are required; T3 below gives the full classical tensor. These are local coefficient values; evaluating them at chosen rod-edge and rod-plaquette sample points is an **additional quadrature rule** for a variable-metric lattice Hamiltonian. The algebra at each point is exact under the selected model.

For H36's constant unit-volume flat shape q_t=diag(e^{2t},e^{-2t},1), H27 gives D=1, Q=diag(e^{-2t},e^{2t},1); (H37.2) returns H36's a_i and b_ij exactly. H27's curved conformal control q_kappa has Q=I and spatially varying D_kappa(y), so its six leading angular data agree with flat I but all its local coefficients are D_kappa(y)^(-1/3), generally different from one. This is a concrete downstream consequence of the angular channel's conformal blindness. The source-mean channel resolves it in the ideal model.

*Proof.* Substitute q=D^(2/3)Q^-1 and q^-1=D^(-2/3)Q into q_ii/D and D q^ii q^jj. H26–H27 supply Q,D; the two controls follow by direct substitution. QED.

## 2. H37-T2: deterministic coefficient and form error budget

Suppose a diagonal positive determinant-one fit Qhat and positive Dhat are available at every sampled point, with 0<=eta<1 and 0<=rho<1 such that

\[
 (1-\eta)Q\preceq\widehat Q\preceq(1+\eta)Q,
 \quad (1-\rho)D\le\widehat D\le(1+\rho)D.
                                                        \tag{H37.3}
\]

Use (H37.2) to construct ahat,bhat. Inversion reverses positive-matrix order. Since the fitted diagonal Qhat also has determinant one, bhat_ij=ahat_k exactly. Every coefficient therefore obeys the same tight interval, with lower bound m and upper bound M:

\[
 m:=\frac{(1+\rho)^{-1/3}}{1+\eta}
 \le\frac{\widehat a_i}{a_i}
 =\frac{\widehat b_{jk}}{b_{jk}}
 \le M:=\frac{(1-\rho)^{-1/3}}{1-\eta},
 \quad\{i,j,k\}=\{1,2,3\}.                   \tag{H37.4}
\]

Equivalently, the full positive electric coefficient tensor C=q/D=D^(-1/3)Q^(-1) satisfies the Loewner interval

\[
 m C\preceq\widehat C\preceq M C.          \tag{H37.5}
\]

On a fixed finite graph with nonnegative plaquette strength theta, define the unshifted positive operator

\[
 A^+(q)=\sum_e a_e L_e+\theta\sum_p b_p(1-W_p).
                                                        \tag{H37.6}
\]

The fitted coefficients obey the quadratic-form comparison on the common electric form domain

\[
 \boxed{m A^+(q)\preceq A^+(\widehat q)\preceq M A^+(q).}
                                                        \tag{H37.7}
\]

Indeed L_e and 1-W_p are nonnegative, so termwise coefficient intervals can be summed. Subtracting the respective ground energies gives the corresponding vacuum-normalized K operators, but (H37.7) **alone does not bound their spectral gaps** by m and M times the original gap: the two ground energies also change. In H36's constant metric case, A^+(q) differs from its A_{t,theta} by the scalar theta sum_p b_p and yields exactly the same shifted K.

No probability claim follows from the deterministic premise (H37.3). H28 supplies separate finite-window bias and sampling estimates for the source channel, while a calibrated finite angular estimator needs its own error and resource analysis. Unknown detector gain also affects H26's absolute h calibration. Those tasks must precede any finite-cost coefficient guarantee.

## 3. H37-T3: full tensor duality and the off-diagonal lattice gate

The diagonal rule has a tensor-density origin in three spatial dimensions. Suppress the internal color index and define the magnetic density B^m=(1/2)epsilon^{mij}F_ij from an antisymmetric field strength. The standard cofactor identity for a positive 3-by-3 metric is

\[
 \frac12\epsilon_{ijm}\epsilon_{k\ell n}q^{ik}q^{j\ell}
 =\frac{q_{mn}}{\det q}.
                                                        \tag{H37.8}
\]

Consequently, at fixed lapse and unit gauge normalization, the classical Yang–Mills electric and magnetic energy density can be written

\[
 \frac1{2D}q_{mn}E^mE^n
 +\frac D4 q^{ik}q^{j\ell}F_{ij}F_{k\ell}
 =\frac12 C_{mn}(E^mE^n+B^mB^n),
 \quad C=\frac qD=D^{-1/3}Q^{-1}.              \tag{H37.9}
\]

Thus the same full six-component positive tensor C controls electric vectors and Hodge-dual magnetic vectors in this canonical convention. H27's ideal Q,D channels determine C without the diagonal restriction, and (H37.5) bounds the inferred tensor. H36's diagonal b_ij=a_k is the special case of (H37.9).

This classical tensor identity **does not** extend H36's simple plaquette-trace lattice operator to a generic off-diagonal metric. Terms C_mn B^mB^n with m≠n mix distinct magnetic orientations, so a gauge-covariant lattice flux construction, parallel transport and a common operator domain must be specified. Weighting independent Wilson traces cannot supply those cross terms. No quantum stress-energy operator or coupled gap follows from (H37.9).

## 4. Boundary and next gate

The map uses selected Gaussian field laws, positive-source means and classical rods to infer a **spatial** metric; it then applies a selected lattice quadrature and Hamiltonian coefficient rule. It does not derive the metric from Yang–Mills stress energy, close a feedback law, select lapse or time, quantize rods, implement gravitational constraints or establish a 3+1 continuum limit. The unit-total-volume setting of H27 is retained: a uniform global rescaling of the entire torus, used algebraically as a control in H35, lies outside this normalized tomography model unless the source and field normalization are extended.

- [H26](../native-local-shape-tomography/THEOREM.md): ideal angular shape channel.
- [H27](../native-two-channel-metric-reconstruction/THEOREM.md): volume mean and complete spatial metric inverse.
- [H28](../native-metric-inverse-sampling/THEOREM.md): finite-source bias/variance limits.
- [H36](../native-ym-anisotropic-metric-response/THEOREM.md): selected metric-weighted SU(2) link Hamiltonian.
- [H24](../native-relational-rod-observables/THEOREM.md): selected spatial rod-frame covariance.
- [Husain, canonical Yang–Mills density](https://arxiv.org/abs/gr-qc/9805100): standard electric/magnetic spatial metric contraction behind (H37.9).

Review determinant powers, diagonal lattice restriction versus full classical tensor, Hodge-dual signs, Loewner inversion, nonnegative plaquette forms and the gap non-inference. This is a mathematical information-to-coefficient adapter, not a measured or derived gravitational law.
