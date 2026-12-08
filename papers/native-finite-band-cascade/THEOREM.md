# QG-H75 — Uniform finite-band cascade at the next ADM bracket coefficient

8 December 2026. H70 located a next-order Fourier projector defect and H71 repaired it uniformly at low-band base data by doubling the canonical tangent band. H74 found a \(2j\) datum requiring \(3j\) once the added fields vary. The following family shows failure at **every finite cutoff \(K>j\)** while the lapse pair stays at one fixed nonzero frequency \(j\). H71's top-frequency witness covers the edge \(K=j\). Thus no admissible contiguous finite band gives this coefficient identity for every datum in its full phase space under plain Fourier projection.

## 1. H75-T1: one family for every cutoff

Use H68/H70's x-dependent diagonal 3+1 ADM tangent chart on the unit circle. Let \(j,K\) be positive integers with \(K>j\), set \(a=2\pi j\), \(b=2\pi K\), and choose real nonzero \(T,S\). The lapse pair and phase-space datum are
\[
N=\cos(ax),\quad M=\sin(ax),\qquad
u=R=0,\quad t=T\cos(bx),\quad P=S\sin(bx).
                                                               \tag{H75.1}
\]
All fields and lapses lie in \(\mathcal E_K\); the lapse pair stays in the **fixed** \(\mathcal E_j\) as \(K\) grows. In H70.3 write \(A_N=N't'\), \(B_N=2NP\), \(C_N=(Nt')'\), \(D_N=NP\), and similarly for \(M\). Let \(d=b-a\), \(h=b+a\); \(d>0\). The exact Fourier gradients are
\[
\begin{array}{c|rrrr}
 & A & B & C & D\\
N &\frac{abT}{2}(c_d-c_h)&S(s_h+s_d)&-\frac{bT}{2}(d c_d+h c_h)&
   \frac S2(s_h+s_d)\\
M &-\frac{abT}{2}(s_h+s_d)&S(c_d-c_h)&\frac{bT}{2}(d s_d-h s_h)&
   \frac S2(c_d-c_h),
\end{array}                                                     \tag{H75.2}
\]
where \(c_\omega=\cos(\omega x)\), \(s_\omega=\sin(\omega x)\). Since \(d<b<h\), \(\Pi_K\) retains exactly the difference frequency \(d\) in these gradients and drops \(h\). In H70.4 the two \(A/B\) contractions sum to \(abTS/4\), and the two \(C/D\) contractions sum to \(bdTS/4\). Therefore
\[
\boxed{\{H_2[N],H_2[M]\}_{K}
       =\frac{b(a+d)}4\,TS
       =\frac{b^2}{4}\,TS\ne0.}
                                                               \tag{H75.3}
\]
The sum-frequency \(h\) contributions, restored by \(\Pi_{K+j}\), total \(-b^2TS/4\); no other frequencies enter this fixture. Hence
\[
\boxed{\{H_2[N],H_2[M]\}_{K+j}=0.}
                                                               \tag{H75.4}
\]
The phase-space values (H75.1) are applied **after** differentiating the full \(H_2\) with respect to all canonical coordinates in each band. This avoids treating discarded canonical pairs as zero through an invalid algebra homomorphism.

Here \(V=NM'-MN'=a\) is constant. H70.5 vanishes because \(V'=0\), and H70.6's continuum next coefficient \(\langle V(-Pu'+2Rt')\rangle\) vanishes because \(u=R=0\). Thus (H75.3) is an exact projector defect for the formal next normal–normal coefficient, not an effect of omitted \(H_1\)–\(H_3\) terms. For every finite \(K>j\), (H75.1) is a datum inside that very band where the projected identity fails. At \(K=j\), H71's sharpness control uses \(N=u=\cos(ax)\), \(M=P=\sin(ax)\), \(t=R=0\), for which the \(\mathcal E_j\) bracket is zero while the continuum next coefficient is \(a^2/2\). These two families cover all admissible finite \(K\ge j\) within this declared chart and coefficient.

## 2. H75-T2: operator meaning and source limits

H70-T4 proves that Weyl quantization of two quadratic \(H_2\) coefficients has commutator exactly \(i\hbar_{\rm eff}\) times the finite-mode Poisson polynomial on the common Schwartz domain; there is no higher Moyal term. Since the polynomial in (H75.3) is nonzero at a phase-space datum, the operator difference from the required next coefficient is nonzero on that domain. This establishes the same fixed-band failure for **these coefficient operators**, without claiming an anomaly of full quantum constraints.

The source-pinned operator framework's no-erasure theorem (H72) agrees with retaining the new canonical channel, while the Pāṇinian compiler can replay a supplied CCR presentation. It does not supply the gravitational dynamics. A mode-preserving local regulator, an inductive-limit operator domain, a source-derived native coframe/clock/action map, other gravitational polarizations, complete higher-order constraint brackets, a Dirac physical quotient and a calibrated readout remain open. The theorem rules out **plain finite Fourier projection** as a universal solution at this perturbative coefficient; it does not rule out an all-mode representation, a different regulator, or EMK/measurement-based reconstruction. [Sources and scope](SOURCE_MAP.md).
