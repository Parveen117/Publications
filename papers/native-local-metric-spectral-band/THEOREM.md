# QG-H55 — A finite-band spectral witness for a local quantum metric coordinate

8 December 2026. H53 gives a uniform joint gap in its selected bare metric–SU(2) model, and H54 proves that a bounded local metric coordinate retains a nonzero variance and a controlled source response. These two facts plus an **exact first spectral moment** force a volume-independent amount of metric fluctuation weight into one finite frequency interval. The resulting ideal spectral band and two-sided Euclidean-time covariance bounds are model observables. They do not identify a physical clock or detector.

## 1. H55-T1: the positive local metric spectral measure

Keep H54's explicit joint window

\[
 \theta M<\frac1{1200(\tau+1)},\qquad
 \theta M\le\frac\kappa{1728},
 \quad v_*:=\frac{35}{144},\quad\gamma>0,
                                                        \tag{H55.1}
\]

where \(\gamma\) is H53's volume-independent **joint** gap, \(\kappa\) is its free vertex-block gap, and \(M=e^{3r}\). At any vertex and symmetric-matrix coordinate set \(f=x_{v,ij}/r\), \(\widehat f=f-\mu_N(f)\), and \(H_N=\mathsf H_{\rm bare,N}-E_N\). The normalized interacting positive ground is \(h_N\). Define the finite positive spectral measure

\[
 \nu_N(B)=\|\mathbf1_B(H_N)\widehat f h_N\|^2,
 \qquad B\subset[0,\infty)\text{ Borel}.
                                                        \tag{H55.2}
\]

The centered vector is orthogonal to the ground. H53–H54 give **uniformly in finite volume**

\[
 \operatorname{supp}\nu_N\subset[\gamma,\infty),\quad
 \mu_0:=\int d\nu_N=\operatorname{Var}_{\mu_N}(f)
       \in[v_*,1],\quad
 \mu_1:=\int\omega\,d\nu_N=\frac\alpha{r^2}.
                                                        \tag{H55.3}
\]

The last equality is the exact ground-source/Dirichlet identity: multiplication by \(f\) differentiates one Neumann geometry coordinate, and the fiber electric terms contribute no derivative of \(f\). It is a quadratic-form identity and does not require \(f\) to satisfy an operator-domain Neumann derivative condition. H54's source susceptibility is the inverse moment,

\[
 \mu_{-1}:=\int\omega^{-1}d\nu_N=\frac{\chi_v}{2},
 \qquad\frac{v_*^2 r^2}{\alpha}
       \le\mu_{-1}\le\frac1\gamma.
                                                        \tag{H55.4}
\]

Thus gap, total weight, mean energy and static response are four readings of **one** positive local metric spectral measure. They are not interchangeable: H52 showed why an energy/overlap certificate alone does not bound a coupled gap.

## 2. H55-T2: a volume-independent finite observation band

Let

\[
 \Omega_*:=\frac{2\alpha}{v_*r^2}
             =\frac{288\alpha}{35r^2}.
                                                        \tag{H55.5}
\]

The first-moment Markov bound gives

\[
 \nu_N((\Omega_*,\infty))
    \le\frac{\mu_1}{\Omega_*}=\frac{v_*}{2},
 \qquad
 \boxed{\nu_N([\gamma,\Omega_*])\ge\frac{v_*}{2}
                                     =\frac{35}{288}.}
                                                        \tag{H55.6}
\]

The interval is nonempty: \(\mu_1\ge\gamma\mu_0\ge\gamma v_*\) implies \(\Omega_*\ge2\gamma\). This bound requires no knowledge of individual excitation eigenvectors or a representation cutoff. It certifies a finite band with at least \(35/288\) spectral weight for **each** chosen normalized local metric coordinate, simultaneously at all finite lattice sizes in the stated window. It is not a narrow spectral line or a mass prediction.

## 3. H55-T3: real-time and Euclidean-time readings

For the chosen Hamiltonian parameter \(t\), the exact connected ground correlators are the Fourier and Laplace transforms of the same measure:

\[
 C_N^{\rm R}(t)=\langle\widehat f h_N,e^{-itH_N}\widehat f h_N\rangle
       =\int e^{-i\omega t}d\nu_N(\omega),
 \qquad
 C_N^{\rm E}(t)=\int e^{-\omega t}d\nu_N(\omega),\quad t\ge0.
                                                        \tag{H55.7}
\]

In particular \(-\partial_tC_N^{\rm E}(0+)=\alpha/r^2\) and \(\int_0^\infty C_N^{\rm E}(t)dt=\chi_v/2\). The finite-band weight gives a **lower** temporal signal, while the joint gap gives an upper one:

\[
 \boxed{\frac{35}{288}e^{-\Omega_*t}
      \le C_N^{\rm E}(t)\le e^{-\gamma t}}
 \qquad(t\ge0,\text{ every finite }N).
                                                        \tag{H55.8}
\]

H54's stationary infinite-volume subsequence inherits these inequalities for each fixed local metric coordinate and time. Its positive limiting covariance therefore neither collapses to zero at finite \(t\) nor retains an arbitrarily slow component below the certified gap. The proof does not interchange an infinite-volume limit with a physical detector response or claim a continuum spacetime spectrum.

At \(\theta=0\), a free local Neumann metric coordinate already has nonzero spectral weight. Thus (H55.6) is a **robust existence and calibration** witness for the coupled model, not a unique signature that distinguishes Yang–Mills coupling from every decoupled or classical alternative. A discriminating experiment would need a calibrated source, clock and comparison model.

- [H53](../native-local-metric-ym-joint-uniform-gap/THEOREM.md): selected bare joint gap uniform in finite lattice volume.
- [H54](../native-local-metric-histories-response/THEOREM.md): uniform local metric variance, source response and stationary histories.
- [YM62-T3/T5](../yang-mills-certified-benchmark/YM62_GAUGE_LATTICE_GAP.md): spectral ground-source and history template.

Review the centered spectral measure, quadratic-form first moment, factor two between susceptibility and inverse moment, \(35/288\) band weight, nonempty band inequality and the limited physical interpretation of the selected time parameter.
