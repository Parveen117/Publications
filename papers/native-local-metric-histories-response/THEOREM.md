# QG-H54 — Nontrivial local metric histories and a bounded source response

8 December 2026. H53 supplies a volume-uniform spectral gap for a selected bare local metric–SU(2) Hamiltonian. A gap by itself need not ensure that the metric coordinates fluctuate in the interacting vacuum. Here the positive local block energy and a constant trial state give a volume-independent lower bound on a metric-coordinate variance. The same joint gap then controls its temporal covariance, while the exact ground-source form gives a **two-sided, volume-uniform local metric susceptibility**. Compactness yields nontrivial infinite-volume stationary metric histories in this fixed-spacing model. No physical spacetime or gravitational constraint is inferred.

## 1. H54-T1: a local metric fluctuation survives the interaction

Use H53's translation-invariant periodic cubic graph with \(N=L^3\), \(L\ge4\), local block \(B_v=-\alpha\Delta^{\rm Neu}_{X_v}+L_{e^{X_v}}^{(v)}\), magnetic terms \(F_v\ge0\), and normalized strictly positive joint ground \(h_N\) with energy \(E_N\). Let \(m=e^{-3r}\), \(M=e^{3r}\), \(\kappa=\min(\alpha\pi^2/(4r^2),3m/4)\), and let \(P_v^0\) project the **entire metric-plus-three-link block** at \(v\) onto its normalized free constant, leaving all other blocks untouched. H53.4 gives

\[
 B_v\succeq\kappa(I-P_v^0).
                                                        \tag{H54.1}
\]

The product constant trial vector has zero free-block energy. H38's magnetic bound \(F_v\le3\theta M\) gives \(E_N\le3\theta MN\). Since \(F_v\ge0\), \(\sum_v\langle h_N,B_vh_N\rangle\le E_N\). Spatial translations and uniqueness of the positive ground make the block energies equal, so

\[
 \varepsilon_v:=\|(I-P_v^0)h_N\|^2
 \le\frac{3\theta M}{\kappa}
 \quad\text{for every }v\text{ and }N.
                                                        \tag{H54.2}
\]

For any one of the six metric coordinates put \(f_v(X)=x_{v,ij}/r\in[-1,1]\). Under the free constant block its mean is zero and variance is exactly \(1/3\). The normalized projected vector \(P_v^0h_N/\|P_v^0h_N\|\) factors into that free block and a state on the remaining blocks. Its pure-state trace distance from \(h_N\) is \(2\sqrt{\varepsilon_v}\). Therefore in the actual interacting ground measure \(d\mu_N=h_N^2dX\,d\mathrm{Haar}\),

\[
 |\mu_N(f_v)|\le2\sqrt{\varepsilon_v},\quad
 \mu_N(f_v^2)\ge\frac13-2\sqrt{\varepsilon_v},\quad
 \operatorname{Var}_{\mu_N}(f_v)
   \ge\frac13-2\sqrt{\varepsilon_v}-4\varepsilon_v.
                                                        \tag{H54.3}
\]

In particular, the additional explicit condition

\[
 0\le\theta M\le\frac\kappa{1728}
 \quad\Longrightarrow\quad
 \varepsilon_v\le\frac1{576},\qquad
 \boxed{\operatorname{Var}_{\mu_N}(f_v)\ge\frac{35}{144}>\frac15.}
                                                        \tag{H54.4}
\]

This bound holds simultaneously for all vertices, all six normalized coordinates and every finite periodic lattice. It is not a claim that the metric distribution is Gaussian, or that its stress tensor has been measured.

## 2. H54-T2: gap-controlled time histories and infinite-volume limit

Also impose H53's small-coupling gate \(\theta M<1/[1200(\tau+1)]\), with its volume-independent joint gap \(\gamma>0\). The ground transform of \(e^{-t(\mathsf H_N-E_N)}\) is a stationary, reversible Markov semigroup with invariant \(\mu_N\). For the centered metric coordinate \(\widehat f_v=f_v-\mu_N(f_v)\), the spectral theorem gives

\[
 0\le\operatorname{Cov}_{\mu_N}(f_v(t),f_v(0))
 =\langle\widehat f_vh_N,e^{-t(\mathsf H_N-E_N)}
                  \widehat f_vh_N\rangle
 \le e^{-\gamma t}\operatorname{Var}_{\mu_N}(f_v).
                                                        \tag{H54.5}
\]

The exact ground-source identity has \(\langle f_vh_N,(\mathsf H_N-E_N)f_vh_N\rangle=\mu_N(\Gamma f_v)=\alpha/r^2\), because \(f_v\) depends on one geometry coordinate and not on links. Thus

\[
 \mathbb E_{\mu_N}\bigl[(f_v(t)-f_v(0))^2\bigr]
 \le\frac{2\alpha}{r^2}t.
                                                        \tag{H54.6}
\]

Embed each torus configuration periodically in the countable lattice of metric coordinates and oriented SU(2) links. The product space of configurations at rational times is compact and metrizable. A weakly convergent subsequence of the stationary laws exists. Translation invariance, time reversal, reflection positivity, internal Gauss invariance on finite observation windows and finite-dimensional consistency pass to the limit. Equation (H54.6) extends local metric-coordinate histories from rational times to real times in mean square. The variance floor (H54.4) and covariance decay (H54.5) also pass for each fixed local coordinate. Hence this selected fixed-spacing model has **nonconstant infinite-volume stationary metric histories with a uniform temporal relaxation rate for these local observables**. This construction does not identify an infinite-volume physical Hamiltonian or a continuum geometry field.

## 3. H54-T3: a nonzero and bounded local metric-source response

At finite volume perturb the bare joint Hamiltonian by the bounded local multiplication source \(-s f_v\). Its strictly positive simple ground remains analytic near \(s=0\). Put \(Q_N=I-|h_N\rangle\langle h_N|\), \(H_N=\mathsf H_N-E_N\), and let \(H_N^{-1,\perp}\) be the reduced inverse. The stationary response is

\[
 \chi_v:=\left.\frac{d}{ds}\langle f_v\rangle_s\right|_{s=0}
 =2\langle Q_N f_vh_N,H_N^{-1,\perp}Q_N f_vh_N\rangle.
                                                        \tag{H54.7}
\]

The gap bounds the inverse above, while Cauchy–Schwarz in the spectral measure bounds it below by the square of the variance divided by the Dirichlet energy. Using (H54.4) and the exact \(\alpha/r^2\) identity gives the **volume-uniform two-sided interval**

\[
 \boxed{\frac{2r^2}{\alpha}\left(\frac{35}{144}\right)^2
 \le\chi_v\le\frac{2}{\gamma}.}
                                                        \tag{H54.8}
\]

The lower bound is strictly positive: a weak local metric source changes the corresponding metric-coordinate expectation in every finite graph in the stated window. The upper bound prevents unbounded linear sensitivity as volume grows in that same selected model. Moreover the bounded perturbation has norm at most \(|s|\), so the min–max principle keeps the **joint** first gap at least \(\gamma-2|s|>0\) for \(|s|<\gamma/2\), uniformly in volume. This source is an ideal control parameter, not a finite detector protocol. No interchange of the source derivative with an infinite-volume limit is asserted.

## 4. Boundary and sources

H54 uses the unshifted, vertex-local, Neumann-coordinate Hamiltonian and its exact ground transform. The variance and response estimates are consequences of that chosen model's block positivity, translation symmetry and H53 gap. They do not apply automatically to H51's fiber-subtracted geometry potential, to arbitrary metric kinetic choices, or to physical diffeomorphism/Hamiltonian constraints. The time in (H54.5) is the selected semigroup parameter; it is not derived Einstein time. No continuum or experimental observation is claimed.

**Later spectral witness.** [H55](../native-local-metric-spectral-band/THEOREM.md) combines the variance floor, exact metric-coordinate Dirichlet first moment and H53 gap to put a volume-independent amount of local metric spectral weight in a finite positive frequency band. This is an ideal model reading, not a calibrated gravity detector.

- [H53](../native-local-metric-ym-joint-uniform-gap/THEOREM.md): volume-uniform bare joint gap and local free-block constant \(\kappa\).
- [H51](../native-local-spd-quantum-metric-field/THEOREM.md): local SPD metric coordinates and unshifted versus normalized joint forms.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): positive bounded magnetic term and internal gauge invariance.
- [YM62-T3/T5](../yang-mills-certified-benchmark/YM62_GAUGE_LATTICE_GAP.md): ground-source identity and fixed-spacing stationary-history compactness template.

Review the product-constant trial energy, translation symmetry of the unique ground, trace-distance factor two, \(35/144\) variance margin, ground-source \(\alpha/r^2\), reciprocal spectral Cauchy bound and the limited meaning of the infinite-volume history.
