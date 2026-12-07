# QG-H47 — An ideal entanglement-resolvent scan of shape stress

8 December 2026. H46 identified three scalar-counterterm-robust moments of one finite SU(2) shape-stress spectral measure. H38's selected two-label geometry Hamiltonian already contains a tunable positive transition rate \(\Omega\). Its small-shape **ground linear entropy** as a function of \(\Omega\) is precisely a squared resolvent transform of that measure. H47 derives the transform, its endpoint and integral sum rules, and an ideal uniqueness statement. A finite number of scan points does not reconstruct a general spectrum, and no physical metric-qubit device or ground-state tomography is asserted.

## 1. H47-T1: entropy curvature as a positive resolvent

Use H38.9 at a fixed finite SU(2) lattice and pure-quadratic coupling \(\theta>0\) small enough for its nonzero isotropic shape response. Denote the isotropic normalized matter vacuum by \(h\), \(K=K_I\ge0\), \(Q=I-|h\rangle\langle h|\), and centered stress vector \(v=Q A'_0h=Q K'_0h\ne0\). Let \(\mu\) be H46's positive spectral measure of \(K|_{Q\mathcal K}\) in \(v\), supported above the fixed-volume fiber gap \(\delta>0\). For every fixed \(\Omega>0\), H38.10 gives

\[
 S_L^{\rm gs}(t;\Omega)
 =\frac{t^2}{2}\|(K+2\Omega)^{-1}v\|^2
 +o_{\Lambda,\theta,\Omega}(t^2).
                                                        \tag{H47.1}
\]

Define the ordered ideal scan

\[
 \boxed{R(\Omega)
 :=\lim_{t\to0}\frac{2S_L^{\rm gs}(t;\Omega)}{t^2}
 =\int_\delta^\infty\frac{d\mu(\lambda)}{(\lambda+2\Omega)^2}>0.}
                                                        \tag{H47.2}
\]

The limit \(t\to0\) is taken first at each \(\Omega>0\). Since \(\mu\) is positive and finite, \(R\) is strictly decreasing and completely monotone:

\[
 (-1)^n R^{(n)}(\Omega)
 =2^n(n+1)!\int_\delta^\infty
   \frac{d\mu(\lambda)}{(\lambda+2\Omega)^{n+2}}>0
 \quad(n=0,1,2,\ldots).
                                                        \tag{H47.3}
\]

This sequence of sign/convexity conditions is a direct mathematical consistency check for the **selected** ground-entropy response; it is not a claim that a finite noisy experiment measures all derivatives.

## 2. H47-T2: one curve, three stress responses

H46's variance \(V\), relaxation \(\chi\) and vacuum quantum metric \(g\) are obtained from ordered limits and an integral of the same curve:

\[
 \boxed{g=\lim_{\Omega\downarrow0}R(\Omega),\qquad
 \chi=4\int_0^\infty R(\Omega)\,d\Omega,\qquad
 V=\lim_{\Omega\to\infty}(2\Omega)^2R(\Omega).}
                                                        \tag{H47.4}
\]

The gap \(\delta>0\) controls the first limit; Tonelli and \(\int_0^\infty(\lambda+2\Omega)^{-2}d\Omega=(2\lambda)^{-1}\) give the second; dominated convergence gives the third. Thus H46's \(\chi^2\le4Vg\) becomes an integral constraint on the scan. At fixed \(L\) with \(\theta\downarrow0\), H38's mode at free electric energy eight yields

\[
 R(\Omega)=\frac{9\theta^2L^3}{8(8+2\Omega)^2}
            +O_{L,\Omega}(\theta^3),
                                                        \tag{H47.5}
\]

recovering H38.11 after multiplying by \(t^2/2\). The small-coupling expansion is pointwise for fixed \(\Omega\); exchanging the \(\theta\) expansion with either endpoint/integral in (H47.4) requires separate uniform estimates, so (H47.4) itself uses the exact fixed-\(\theta\) curve.

Adding any smooth scalar shape counterterm \(w(t)I\) to the unshifted matter family leaves normalized \(K\), \(v\), \(\mu\) and \(R\) exactly unchanged, as H46 proves. The scan therefore accesses counterterm-robust fluctuations, while it does not determine H45's scheme-dependent mean shape force.

## 3. H47-T3: ideal uniqueness and finite-scan nonuniqueness

For \(\Omega>0\), define the ordinary Stieltjes transform \(F(\Omega)=\int(\lambda+2\Omega)^{-1}d\mu(\lambda)\). Since \(F'(\Omega)=-2R(\Omega)\) and \(F(\infty)=0\),

\[
 F(\Omega)=2\int_\Omega^\infty R(u)du.
                                                        \tag{H47.6}
\]

Knowing the exact continuum function \(R(\Omega)\) for all positive \(\Omega\) therefore determines \(F\) and uniquely determines the finite positive spectral measure \(\mu\). One direct proof writes \(R(\Omega)=\int_0^\infty s e^{-2\Omega s}[\int e^{-s\lambda}d\mu(\lambda)]ds\) and applies uniqueness of the Laplace transform twice. This is **ideal mathematical identifiability**, not stable numerical inversion or a finite-data certificate.

Indeed, for any prescribed \(N\) positive scan rates \(\Omega_1,\ldots,\Omega_N\), choose \(N+2\) distinct excitation values above \(\delta\). The \((N+1)\times(N+2)\) matrix with rows \((\lambda_j+2\Omega_i)^{-2}\) and one row of ones has a nonzero null vector. Perturb a strictly positive set of \(N+2\) spectral weights by small opposite multiples of that vector. The two distinct positive measures have the **same** values at all \(N\) rates and the same total variance \(V\). Thus finitely many exact rates alone do not determine a general stress spectrum; noise makes unrestricted inversion still less stable.

## 4. Boundary and sources

The geometry two-level transition rate, shape comparison and stationary entanglement are selected in H38. A practical scan would need controlled \(\Omega\), ground preparation, a shape comparison and a calibrated linear-entropy readout; none is supplied here. No spacetime geometry operator, gravitational constraint, continuum YM mass gap or laboratory validation follows. The transform is a useful exact interface between the selected geometry register and gauge-invariant matter stress **fluctuations**, not a universal new spectroscopy principle.

- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): two-label ground entropy curvature and free-energy-eight mode.
- [H46](../native-ym-shape-stress-sum-rules/THEOREM.md): positive spectral stress measure, sum rules and scalar-counterterm invariance.
- [H40](../native-continuous-shape-ym-coupling/THEOREM.md): independent continuous-shape geometry model, not required for the two-label scan.
- [Ground entanglement and cross-susceptibility context](https://arxiv.org/abs/1306.6024): prior work relating selected coupled systems' ground entanglement and response; H47's transform follows directly from H38's specific resolvent.

Review the factor \(2\Omega\), entropy prefactor one-half, ordered \(t\to0\) limit, factor four in \(\chi\), monotonicity factorial, small-\(\theta\) coefficient and the finite-scan nullspace argument. Finite spectral fixtures check algebra only; H38's original finite-link theorem supplies the SU(2) statement.
