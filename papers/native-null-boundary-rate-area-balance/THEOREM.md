# QG-H118 — A conserved two-end rate–area balance anchors the exact null wave

8 December 2026. H117's first-order H–H calculation used the left asymptotic normal metric rate \(g_-=\kappa_gP_0\), safely fixed under compact-support lapse tests. Along H93's actual four-dimensional time development, the **instantaneous** left rate \(\Gamma/A\) changes. This packet identifies the missing transverse scale: the combination \((\Gamma/A)B^{3/4}\) is conserved on the homogeneous vacuum ends, and the contrast between the two ends equals a positive integrated reading of the null Maxwell wave. This is an exact classical boundary balance and a more useful reference for the restricted projective test, not a quantum Dirac observable under all boundary conditions or a full quantum-gravity law.

## 1. H118-T1: the asymptotic homogeneous ADM first integral

Consider one vacuum end of the H86/H87 diagonal ADM line chart. Let \(A,B>0\), \(P=\Pi>0\), and \(R=\mathcal R\) approach spatially homogeneous values; assume the Maxwell field and spatial derivatives vanish there. The Hamiltonian density, normal metric rate and scalar rate are
\[
\mathcal H_{\partial}
=\kappa_g\left(\frac{A^{3/2}P^2}{B}-4\sqrt A\,PR\right),\qquad
\Gamma=\kappa_g\left(\frac{2A^{3/2}P}{B}-4\sqrt A\,R\right),
\qquad q=\frac{\Gamma}{A}.                           \tag{H118.1}
\]
Define the **rate–area balance**
\[
\boxed{I_\partial:=q\,B^{3/4}
=\kappa_g\left(2\sqrt A\,P\,B^{-1/4}
-4A^{-1/2}R\,B^{3/4}\right).}                       \tag{H118.2}
\]
Both \(q=\Gamma/A\) and \(B\) are scalars under H86's x-diffeomorphism action, so \(I_\partial\) is a spatial scalar. On the vacuum constraint \(\mathcal H_\partial=0\), \(P>0\) implies \(R=AP/(4B)\), and
\[
\boxed{I_\partial\big|_{\mathcal H_\partial=0}
=\kappa_g\sqrt A\,P\,B^{-1/4}.}                     \tag{H118.3}
\]
For the homogeneous per-unit-coordinate-length canonical system \(\{A,P\}=1\), \(\{B,R\}=1/2\), direct differentiation gives the **off-constraint identity**
\[
\boxed{\{I_\partial,\mathcal H_\partial\}
=-\frac{2\kappa_g(AP-BR)}
        {A^{3/2}B^{1/4}P}\,\mathcal H_\partial.}     \tag{H118.4}
\]
Therefore \(I_\partial\) is conserved **weakly** under any smooth spatially homogeneous normal lapse at an admitted vacuum end. Compact-support lapses preserve it trivially by locality. This per-unit-length calculation is not an evaluation of a divergent integral of \(\mathcal H_\partial\) over an infinite end.

**Proof.** The homogeneous Hamiltonian equations are
\[
\dot A=N\Gamma,\quad
\dot B=-2N\kappa_g\sqrt A\,P,\quad
\dot P=-N\kappa_g\left(\frac{3\sqrt A P^2}{2B}
-\frac{2PR}{\sqrt A}\right),\quad
\dot R=\frac{N\kappa_g A^{3/2}P^2}{2B^2}.
\]
Substitute these in the derivative of (H118.2), or take the two canonical brackets. Factor the result as (H118.4); it vanishes on \(\mathcal H_\partial=0\). No fixed-time or flat-metric approximation is made. \(\square\)

## 2. H118-T2: H93's exact time-dependent boundary reading

In H93's \(\sigma=-1\) wave, let \(P_-:=P_0\) and
\(P_+:=P_0-(2e^2)^{-1}\int_{\mathbb R}u_0^2dx>0\).
At either spatial end \(\varepsilon\in\{-,+\}\), H93.2–H93.9 simplify on its uniform positive short-time slab to
\[
\boxed{B_\varepsilon(t)=Q_\varepsilon(t)
=1-2\kappa_gP_\varepsilon t,\quad
A_\varepsilon(t)=Q_\varepsilon^{-1/2},\quad
N_\varepsilon(t)=Q_\varepsilon^{-1/4}.}             \tag{H118.5}
\]
The normal rate per unit \(A\) is **not constant**:
\[
q_\varepsilon(t)=\frac{\dot A_\varepsilon}{N_\varepsilon A_\varepsilon}
=\kappa_gP_\varepsilon Q_\varepsilon^{-3/4},
\quad
\dot q_\varepsilon(0)=\frac32\kappa_g^2P_\varepsilon^2.
                                                            \tag{H118.6}
\]
But the rate–area balance is constant **for the entire positive slab**:
\[
\boxed{I_\varepsilon(t)
=q_\varepsilon(t)B_\varepsilon(t)^{3/4}
=\kappa_gP_\varepsilon.}                            \tag{H118.7}
\]
Thus \(I_-\) equals H117's chosen \(g_-\) at \(t=0\) but remains fixed during H93's ordinary nonzero-end-lapse evolution, whereas the bare \(q_-(t)\) does not.

**Proof.** Outside the compact support of \(u_0\), \(W'\) in H93.2 is the constant \(-\sqrt2\kappa_gP_\varepsilon\) on the corresponding end. Hence \(1+W(U)-W(-V)=1-2\kappa_gP_\varepsilon t\), and the ratio of the two end values of \(W'\) in H93.4 is one. Equations (H93.4) and (H93.9) give (H118.5). Differentiate \(A=Q^{-1/2}\), divide by \(NA\), then multiply by \(B^{3/4}\). \(\square\)

## 3. H118-T3: positive two-end contrast sourced by the wave

For H93's nonzero null wave the two conserved end readings obey
\[
\boxed{I_- - I_+
=\frac{\kappa_g}{2e^2}\int_{\mathbb R}u_0(x)^2dx
>0.}                                                \tag{H118.8}
\]
If \(u_0=0\), this contrast vanishes. It records a **boundary difference of geometrical normal responses** tied exactly to the compact wave's integrated squared profile on the selected initial slice. Its sign reverses when the orientation and definitions of the ends are reversed; the positive statement above is for H93's \(\sigma=-1\) convention.

This is a precise relational balance: each end can have changing \(q_\varepsilon\) and \(B_\varepsilon\) while their product \(I_\varepsilon\) is fixed, and the nonzero wave separates the two fixed readings. Equation (H118.8) uses the admitted Einstein–Maxwell constraints and exact H93 solution. It does not identify the integral with a gauge-independent total ADM energy; these ends have nondecaying momentum and require a separate boundary charge analysis.

## 4. Interface to the formal H–H gate and open work

For the H117 line trial, set its **branch reference** to the left-end scalar \(I_-\) instead of a freely prescribed number. At H93's flat initial slice \(I_-=g_-=\kappa_gP_0\), so H117.7–H117.9 and their first-order H–H test are unchanged. Under compact-support canonical tests \(I_-\) has zero variation; under H93's homogeneous vacuum end evolution it is weakly conserved by (H118.4) and exactly constant by (H118.7). This eliminates H116's **specific** moving-mean derivative term for the admitted test and supplies a dynamical classical source for the reference number.

The exact classical H93 spacetime solves the uncorrected Einstein–Maxwell theory. No corrected nonflat evolution, joint matter–gravity quantum representation, mixed \(D\)–\(H\) anomaly cancellation, finite boundary charge for noncompact smears, positive metric operator, \(O(a^2)\) closure or physical Dirac state follows from the boundary invariant. Those gates remain open. [Source and verification map](SOURCE_MAP.md).
