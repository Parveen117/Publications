# QG-H115 — The flat off-constraint H–H defect is a Hamiltonian constraint

8 December 2026. H114's four-term projective trial cancels the first-order Hamiltonian cross bracket on smooth **reduced** flat ADM–Maxwell constraint data with a fixed nonzero mean normal rate. Here the classical constraints are deliberately *not imposed*. At flat positive metric \(A=B=1\), arbitrary smooth momenta and transverse Maxwell data generate one additional normal-rate response: it is exactly proportional to the uncorrected Hamiltonian density. Consequently the first-order H–H bracket closes **weakly into the Hamiltonian constraint** on a fixed reference-rate leaf. This is a calculated algebraic gate at flat metric, not a full off-shell or quantum constraint algebra.

## 1. H115-T1: a normal-response identity without the constraints

Keep H86/H87's reduced x-circle canonical system. At \(A=B=1\), let \(P(x)=\Pi(x)\), \(R(x)=\mathcal R(x)\), \(u=\alpha'(x)\), and \(\pi=\pi^y(x)\) be arbitrary smooth periodic data. Set
\[
Q=\frac{e^2\pi^2+e^{-2}u^2}{2},\quad
\mathcal H_0=\kappa_g(P^2-4PR)+Q,\quad
\gamma=\kappa_g(2P-4R),\quad
q_0=2\kappa_g^2P^2.                              \tag{H115.1}
\]
Choose a fixed external number \(\gamma_0\ne0\) and evaluate on the flat reference-rate leaf \(\langle\gamma\rangle=\gamma_0\). **Hold \(\gamma_0\) fixed in Poisson variations**; dynamically setting it equal to the evolving mean would produce additional terms and is not assumed.

The uncorrected normal Hamiltonian flow at this flat datum is
\[
\delta_N A=N\gamma,\quad
\delta_N B=-2\kappa_gNP,\quad
\delta_N P=-\kappa_gN\left(\frac32P^2-2PR\right)+\frac{NQ}{2},\quad
\delta_N R=\frac{\kappa_gNP^2}{2}-\frac{N''}{2\kappa_g}.       \tag{H115.2}
\]
The \(N''\) term comes from the ADM spatial curvature. Direct differentiation of H112's \(\Gamma=\kappa_g(2A^{3/2}\Pi/B-4\sqrt A\,\mathcal R)\) yields the **off-constraint identity**
\[
\boxed{\delta_N\Gamma
=2N''+N\left(\frac{\gamma^2}{2}+q_0
+\kappa_g\mathcal H_0\right).}                    \tag{H115.3}
\]
H114.2 is its \(\mathcal H_0=0\) specialization. Momentum and Gauss constraints were not used in (H115.2)–(H115.3).

**Proof.** At flat metric the gravitational kinetic Hamiltonian is \(\kappa_g(P^2-4PR)\), and H87's Maxwell term is \(Q\). Taking the canonical \(A,P\) and \(B,2R\) variations gives (H115.2); the metric curvature variation supplies \(N''/\kappa_g\) before the \(1/2\) in \(\{B,R\}=1/2\). Substitute (H115.2) into the variation of \(\Gamma\), eliminate \(R\) using \(\gamma=\kappa_g(2P-4R)\), and collect \(Q\): the remaining term is exactly \(\kappa_g[-\kappa_gP^2+P\gamma+Q]=\kappa_g\mathcal H_0\). \(\square\)

## 2. H115-T2: exact first-order defect belongs to the constraint ideal

Use H113/H114's \(\mathcal E_S,\mathcal E_1,\mathcal E_3,\mathcal E_{\rm tr}\), \(L[z]=(z''+z-\langle z\rangle)/2\), and trial \(H_a\) in H114.9. The only new contribution to the arbitrary-smear identity is \(L[N\kappa_g\mathcal H_0]\) in \(\delta_NW_1\). Hence, with \(b=-2/(3\gamma_0)\) and \(c_{\rm tr}=2/(3\gamma_0)\),
\[
\boxed{\mathcal E_S-b\mathcal E_1-\mathcal E_3
-c_{\rm tr}\mathcal E_{\rm tr}
=\frac{2}{3\gamma_0}\mathcal E_{\kappa_g\mathcal H_0},}\quad
\mathcal E_q(N,M)=\int[M L[Nq]-N L[Mq]]dx.       \tag{H115.4}
\]
On the circle, periodic integration by parts, including the global mean term of \(L\), gives an **explicit constraint smearing with global lapse means**
\[
\boxed{\mathcal E_q(N,M)=\frac12\int q\,
\left[NM''-MN''-\langle M\rangle N+\langle N\rangle M\right]dx.}  \tag{H115.5}
\]
Writing \(K_{N,M}=NM''-MN''-\langle M\rangle N+\langle N\rangle M\), the admitted classical bracket H87.13 implies
\[
\boxed{\{H_a[N],H_a[M]\}\big|_{A=B=1,\,\langle\gamma\rangle=\gamma_0}
=D_0[NM'-MN']
+\frac{a\kappa_g}{3\gamma_0}H_a[K_{N,M}]
+O(a^2).}                                        \tag{H115.6}
\]
Replacing \(H_0\) by \(H_a\) in the correction changes only \(O(a^2)\). The extra term is therefore **weakly zero** wherever the corrected Hamiltonian constraint vanishes to this order. The formula does not assume \(D_0=0\), \(\mathcal H_0=0\), or a particular Maxwell chirality; it is an off-constraint calculation **at flat metric on the fixed-mean leaf**.

**Proof.** H113's bilinear projective identity and cubic cancellation are independent of \(Q\) except through \(\delta_N\Gamma\). H114's transverse frame removes \(q_0\); inserting (H115.3) leaves \(\mathcal E_{\kappa_g\mathcal H_0}\). Self-adjointness of the second derivative gives \(\int M(Nq)''=\int q N M''\), while \(\int M\langle Nq\rangle=\langle M\rangle\int Nq\), proving (H115.5). The Poisson cross sign is the same as H114.10. \(\square\)

## 3. Independent adversarial reading

A 2048-point spectral check with \(\kappa_g=0.13,e^2=1.4\), nonconstant \(P,R,\pi,u\) and multi-mode \(N,M\) leaves both \(\mathcal H_0\) and \(D_0\) unconstrained. It gives \(\gamma_0=0.104\), first-order cross defect \(-0.10911622666494875\), and the right side of (H115.4) \(-0.10911622666479673\), difference \(1.6\times10^{-13}\). Independent evaluation via the constraint smearing (H115.5) agrees to \(1.4\times10^{-17}\). The analytic identity, not the spectral sample, establishes the result. [Source and check map](SOURCE_MAP.md).

## 4. Scope and next gate

The fixed-mean flat metric leaf is a **test surface**, not a Hamiltonian-invariant sector. Letting \(\gamma_0\) vary as \(\langle\gamma\rangle\) adds Poisson responses to \(b,c_{\rm tr},T_3\). The bracket here is only \(H\)–\(H\) at first order in a formal \(a\): the classical \(D\)–\(H\) bracket of the isolated projective term retains the H104 inhomogeneous response and requires the separately declared quantum matter matching of H109; it has **not** been canceled by this calculation. The nonnull reduced data need not preserve the full four-dimensional transverse-symmetric sector. Extending (H115.6) to positive nonflat metrics, the actual ordered coupled quantum constraints, \(O(a^2)\), arbitrary branch labels, Gauss, a common physical-state domain and nonperiodic boundary conditions remains open.
