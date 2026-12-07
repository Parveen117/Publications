# QG-H56 — Spatial clustering in the selected local metric–SU(2) phase

8 December 2026. H53 proves an explicit volume-uniform **joint** gap for a bare local metric–SU(2) model; H54–H55 give nonzero local metric fluctuations and temporal spectral bounds. An independent published stability theorem for weak finite-range perturbations of product ground states also applies to H53's vertex blocks. In a possibly **smaller, nonnumerical coupling window**, it yields a unique thermodynamic ground state with exponential **spatial** clustering and analytic local expectations. The general stability and clustering theorem belongs to Yarotsky; this packet verifies its assumptions for the selected quantum metric/Yang–Mills lattice and combines it with the explicit local variance result.

## 1. H56-T1: exact match to the product-ground hypotheses

Use H53's site Hilbert space \(\mathcal B_v=L^2([-r,r]^6)\otimes L^2(SU(2)^3)\), free on-site operator \(B_v=-\alpha\Delta_{X_v}^{\rm Neu}+L_{e^{X_v}}^{(v)}\), and \(\kappa=\min(\alpha\pi^2/(4r^2),3e^{-3r}/4)>0\). Every \(B_v\) is self-adjoint with compact resolvent and unique normalized constant ground \(1_v\). Yarotsky uses one common interaction footprint \(\Lambda_0=\{0,e_1,e_2,e_3\}\) for its local unperturbed and perturbed terms. To match that hypothesis exactly, normalize the **whole** Hamiltonian by \(4/\kappa\) and set

\[
 h_v:=\frac1\kappa\sum_{y\in\Lambda_0+v}B_y,
 \quad h_v\big|_{\{\bigotimes_{y\in\Lambda_0+v}1_y\}^{\perp}}
       \succeq I,
 \qquad\sum_vh_v=\frac4\kappa\sum_v B_v.
                                                        \tag{H56.1}
\]

Each \(h_v\) has the **unique** product constant ground on its full four-site support, and the tensor product of the one-block spectral bases diagonalizes all \(h_v\). This is a **classical product Hamiltonian in the spectral-basis sense** of [Yarotsky, Theorem 1](https://arxiv.org/abs/math-ph/0412040), even though each \(B_v\) mixes metric coordinates and outgoing electric links. Its sites are infinite-dimensional, which that theorem explicitly permits. In the same overall scaling, the perturbation consists of translates of one rooted magnetic term supported on

\[
 \Lambda_0=\{0,e_1,e_2,e_3\},\qquad
 \phi_v:=\frac4\kappa F_v,
 \quad\|\phi_v\|\le\frac{12\theta M}{\kappa},
 \quad M=e^{3r}.
                                                        \tag{H56.2}
\]

The range and number of terms incident to a site are finite, and the couplings are translation invariant. The perturbation has zero relative-form part and a bounded part linear in \(\theta\). Let \(\beta_Y>0\) denote **some** smallness threshold furnished by Yarotsky's theorem for dimension three and this finite interaction support (after the normalization (H56.1)); no numerical value for \(\beta_Y\) is supplied by that theorem.

## 2. H56-T2: a clustered, fluctuating infinite-volume metric state

Suppose \(\theta\ge0\) satisfies all three gates

\[
 \frac{12\theta M}{\kappa}<\beta_Y,
 \qquad\theta M<\frac1{1200(\tau+1)},
 \qquad\theta M\le\frac\kappa{1728}.
                                                        \tag{H56.3}
\]

The first is the independent qualitative stability window; the second is H53's **explicit** joint-gap window; the third is H54's local variance window. Their intersection contains a nonzero interval because \(\beta_Y,\kappa,\tau,M\) are fixed local positive constants. Yarotsky's Theorem 1 then gives a thermodynamic weak-* ground-state limit \(\omega\) of the periodic finite-volume states, weak-* analyticity in \(\theta\) for local bounded observables, and constants \(c>0\), \(0<\epsilon<1\) such that for bounded observables with finite vertex-block supports \(S_A,S_B\),

\[
 |\omega(AB)-\omega(A)\omega(B)|
 \le c^{|S_A|+|S_B|}
       \epsilon^{\operatorname{dist}(S_A,S_B)}
       \|A\|\,\|B\|.
                                                        \tag{H56.4}
\]

In particular, for normalized local metric coordinates \(f_v=x_{v,ij}/r\) and \(f_w=x_{w,kl}/r\),

\[
 \boxed{|\omega(f_vf_w)-\omega(f_v)\omega(f_w)|
      \le c^2\epsilon^{\operatorname{dist}(v,w)},\qquad
      \operatorname{Var}_\omega(f_v)\ge\frac{35}{144}.}
                                                        \tag{H56.5}
\]

The variance floor follows by passing H54's bounded local expectation inequality to the limit. Thus the local metric coordinates retain nonzero quantum-ground fluctuations but lose connected static correlation exponentially with distance in this selected small-coupling phase. Bounded rooted-plaquette observables also satisfy (H56.4), with their four-block supports. The finite-volume positive ground is internally gauge invariant, so the limiting local state retains that internal symmetry.

H54's stationary-history subsequence can be chosen with this \(\omega\) as its equal-time marginal, since the thermodynamic static limit is unique. Its volume-uniform temporal covariance bounds pass as before. This gives a **spatially clustered and temporally relaxing** nontrivial fixed-spacing metric history along a subsequence; uniqueness of a full infinite-volume dynamics is not asserted.

## 3. Scope, prior art and next gate

The qualitative spatial estimate and weak-* analyticity are an **application of Yarotsky's existing theorem**, not a new general clustering theorem. H53's explicit spectral-gap constant was obtained by a separate weighted heat-block proof; Yarotsky's unspecified \(\beta_Y\) cannot be equated to that explicit window. The local coordinates, bare magnetic normalization, reflecting walls and finite graph spacing remain selected. No diffeomorphism or Hamiltonian constraint, physical clock, measured metric fluctuation or continuum spacetime follows. A next useful mathematical question is whether H53's explicit bridge constants also yield an explicit spatial decay rate without narrowing to \(\beta_Y\).

- [Yarotsky, *Ground states in relatively bounded quantum perturbations of classical lattice systems*](https://arxiv.org/abs/math-ph/0412040): Theorem 1, including infinite-dimensional site spaces, uniform gap, thermodynamic state, exponential clustering and analyticity.
- [H53](../native-local-metric-ym-joint-uniform-gap/THEOREM.md): metric-plus-link product blocks and explicit joint gap window.
- [H54](../native-local-metric-histories-response/THEOREM.md): local metric variance and stationary time-history construction.
- [H55](../native-local-metric-spectral-band/THEOREM.md): finite-band local metric spectral measure in the H54 window.

Review the site spectral normalization, interaction support \(\Lambda_0\), infinite-dimensional allowance and the three **distinct** coupling thresholds. No finite numerical fixture can establish Yarotsky's general theorem; the new claim is the written assumption map and its application to this selected model.
