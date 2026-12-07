# QG-H16 — Positive scalar source on smooth curved 3D metric fibers

8 December 2026. Extend H13's flat source to the smooth metric-labelled Gaussian family of H15, including genuinely curved three-torus metrics. The essential changes are the variable volume form and position-dependent diagonal Wick subtraction. The source remains a selected scalar measure: a dynamical metric, stress-energy tensor and gravitational constraints are not obtained.

## 1. Covariant heat regularization

For any smooth unit-volume Riemannian metric \(q\) on \(M=\mathbb T^3\), retain H15's law \(s\sim\mu_{q,h}\), with covariance \(hC_q=h(1-\Delta_q)^{-3/2}\), and select \(0<h<1/2\). Let \(H_q(t,x,y)\) be the heat kernel **relative to \(dV_q\)**. Set
\[
s_\epsilon=e^{\epsilon\Delta_q/2}s,
\quad K_{q,r}(x,y)=[e^{r\Delta_q}C_q](x,y),
\quad M_{q,h,\epsilon}(dx;s)
 =e^{s_\epsilon(x)-\frac h2K_{q,\epsilon}(x,x)}dV_q(x).
                                                        \tag{H16.1}
\]
The diagonal \(K_{q,\epsilon}(x,x)\) is generally not constant. It is the variance of \(s_\epsilon(x)\) divided by \(h\); the normalization is pointwise, not a chosen reference value. Each \(M_{q,h,\epsilon}\) is a finite positive random measure.

## 2. H16-T1: logarithmic kernel and finite positive limit

For each fixed smooth \(q\), there is a finite constant \(A_q\), independent of \(0<r\le1\), such that, for \(x\ne y\),
\[
K_{q,r}(x,y)\le A_q+\frac1{2\pi^2}
                  \log_+\frac1{d_q(x,y)}.           \tag{H16.2}
\]
The off-diagonal kernel \(K_q(x,y)\) of \(C_q\) has the same bound and \(K_{q,r}\to K_q\) there. For every bounded continuous real \(w\), \(M_{q,h,\epsilon}(w)\) has an \(L^2(\mu_{q,h})\) limit \(M_{q,h}(w)\). These limits define a finite positive random Borel measure \(M_{q,h}\), with
\[
\mathbb E M_{q,h}(w)=\int_Mw\,dV_q,
\quad \mathbb E[M_{q,h}(w)M_{q,h}(v)]
 =\iint_{M^2}w(x)v(y)e^{hK_q(x,y)}dV_q(x)dV_q(y).
                                                        \tag{H16.3}
\]
In particular the total mass has mean one and finite second moment.

*Proof of (H16.2).* The Gamma formula gives
\[
K_{q,r}(x,y)=\frac1{\Gamma(3/2)}
  \int_0^\infty t^{1/2}e^{-t}H_q(t+r,x,y)\,dt.
                                                        \tag{H16.4}
\]
Within a fixed injectivity-radius ball, the standard smooth-metric short-time heat parametrix has leading term
\[
H_q(u,x,y)=(4\pi u)^{-3/2}e^{-d_q(x,y)^2/(4u)}
  [a_0(x,y)+O_q(u)],\qquad a_0(x,y)=1+O_q(d_q(x,y)^2).
                                                        \tag{H16.5}
\]
The remainder in this local formula has a uniform integrable bound after (H16.4); the complementary compact region and \(t\ge t_0\) contribute a bounded amount. In the leading integral, \(t^{1/2}/(t+r)^{3/2}\le1/(t+r)\). With \(d=d_q(x,y)\), substitution \(u=t+r\) and the split at \(u=d^2\) bound it by \(2\log_+(1/d)+O_q(1)\), uniformly in \(r\). The term \((a_0-1)\log_+(1/d)\) is bounded. Multiplication by \([(4\pi)^{3/2}\Gamma(3/2)]^{-1}=1/(4\pi^2)\) gives (H16.2) with its stated coefficient. The same parametrix proves off-diagonal convergence. This is the manifold analogue of H13's lattice-image estimate.

*Proof of the measure claim.* Gaussian exponential moments give, for two cutoffs \(\epsilon,\eta\),
\[
\mathbb E[M_\epsilon(w)M_\eta(v)]
 =\iint w(x)v(y)
   e^{hK_{q,(\epsilon+\eta)/2}(x,y)}dV_q(x)dV_q(y).
                                                        \tag{H16.6}
\]
The bound (H16.2) dominates this integrand by a constant times \(1+d_q(x,y)^{-h/(2\pi^2)}\). It is integrable in dimension three for \(h<6\pi^2\), in particular in the selected interval. Dominated convergence makes the three terms of every \(L^2\) Cauchy difference converge to the same finite limit. Positivity on a countable dense set of nonnegative continuous tests, together with the \(L^2\)-bounded total mass, produces a finite positive random Borel measure by Riesz representation. The limit is weak in probability and has the stated test integrals. Equation (H16.3) follows; mean one excludes the zero measure. \(\square\)

## 3. H16-T2: smooth-diffeomorphism source covariance

For a smooth orientation-preserving diffeomorphism \(f\), let \(q'=f^*q\), \(s'=P_fs\), and couple the field laws through H15. Heat smoothing and the kernels intertwine pointwise:
\[
s'_\epsilon=s_\epsilon\circ f,
\quad K_{q',\epsilon}(x,x)=K_{q,\epsilon}(f(x),f(x)),
\quad dV_{q'}=f^*dV_q.                             \tag{H16.7}
\]
Hence the finite-cutoff measures, and then their \(L^2\) limits, satisfy
\[
\boxed{M_{q',h}(w;s')=M_{q,h}(w\circ f^{-1};s),}
\qquad M_{q',h}(s')=f^*M_{q,h}(s).                 \tag{H16.8}
\]
For bounded nonnegative \(w\), let \(J_{q,h}(w)\) be maximal positive multiplication by \(M_{q,h}(w)\) on \(L^2(\mu_{q,h})\). With H15's inter-fiber unitary,
\[
\boxed{\mathcal U_f^qJ_{q,h}(w)(\mathcal U_f^q)^*
       =J_{f^*q,h}(w\circ f)}                     \tag{H16.9}
\]
as equality of positive self-adjoint multiplication operators and transported domains. This includes H15's continuously transported curved conformal seed. The statement is an exact passive chart/fiber law, not a gravitational equation of motion.

*Proof.* H15's Laplacian intertwiner carries every heat operator and the full covariance kernel. The diagonal and volume identities give (H16.8) at finite cutoff. The \(L^2\) limit preserves smeared identities, and a countable dense set identifies the random measures. Conjugating maximal multiplication by the unitary gives (H16.9), including its operator domain. \(\square\)

## 4. Boundary and next obligation

H16 closes the positive scalar-source window and its coordinate covariance on a smooth metric-labelled 3D family. Its Wick subtraction is geometric because it uses the metric's heat kernel at each point. This is not an energy density, stress-energy tensor or gravitational backreaction law. A random metric is not present; H14's flat coherent parent has not yet been transported to arbitrary smooth metrics. Extending that calibration is the next testable mathematical gate, followed by an independent metric dynamics and constraint construction.

## Dependencies and credit

- [QG-H15](../native-3d-smooth-metric-fibers/THEOREM.md): smooth metric Gaussian laws and inter-fiber unitary.
- [QG-H13](../native-3d-metric-wick-source/THEOREM.md): flat positive source and coefficient benchmark.
- Jean-Pierre Kahane, [*Sur le chaos multiplicatif*](https://www.labmath.uqam.ca/~annales/volumes/09-2/PDF/105-150.pdf), Ann. Sci. Math. Québec 9 (1985), 105–150: original Gaussian multiplicative-chaos construction. The heat-kernel bound and the specific smooth metric transport are checked here.

Review the factor \(1/(2\pi^2)\), the mixed cutoff, the nonconstant diagonal renormalization, the volume Jacobian and the source-window orientation. The infinite-dimensional proof is analytic; finite numerical checks can only witness selected formulas.
