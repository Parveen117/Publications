# QG-H131 — Longitudinal recognition is blind to a transverse gravitational area on exact constraint data

9 December 2026. H129's two directional Maxwell readings recover only a selected longitudinal normal/shift combination. Here a nonempty **coupled Einstein–Maxwell constraint family** makes that limitation exact: a continuous transverse area parameter changes the physical initial geometry and electromagnetic normal stress while leaving the longitudinal metric and both initial characteristic velocities unchanged. The argument uses H86/H87's admitted action and a fixed transverse torus; it is an initial-data observer obstruction, not two identical finite-time spacetimes or a native dimension-selection theorem.

## 1. H131-T1: a positive transverse-area family

Fix a transverse coordinate torus with unit periods in \(y,z\), unwrapped \(x\in\mathbb R\), and H86's positive smooth chart with \(A=1\). Let \(b>0\) vary in a sufficiently small interval around \(1\), so \(B=b=a(v_\perp)\) for a constant source coordinate \(v_\perp\) in the regular patch. Set the initial metric and chosen lapse/shift to

\[
q_b=dx^2+b(dy^2+dz^2),\qquad N=1,\quad\xi=0.
\tag{H131.1}
\]

Choose any nonconstant \(\alpha\in C_c^\infty(\mathbb R)\), \(u=\alpha'\), couplings \(e^2,\kappa_g>0\), chirality \(\sigma=\pm1\), and a common \(P_0>\int_\mathbb R u^2/(2e^2)\). Define for **every** such \(b\)

\[
\begin{split}
\pi&=\sigma u/e^2,\qquad
P(x)=P_0+\frac{\sigma}{2e^2}\int_{-\infty}^x u(s)^2\,ds>0,\\
R_b(x)&=\frac{P(x)}{4b}+\frac{u(x)^2}{4\kappa_g e^2P(x)},\qquad
\pi^{ij}_b=\operatorname{diag}(P,R_b,R_b).
\end{split}
\tag{H131.2}
\]

H86's cotangent chart gives \(p_x=a_v(0)P\) and \(p_\perp=2a_v(v_\perp)R_b\). The full x-reduced classical Hamiltonian and momentum densities on these constant spatial metric components are

\[
\begin{aligned}
h_{{\rm grav},b}
&=\kappa_g\left(\frac{P^2}{b}-4PR_b\right)
=-\frac{u^2}{e^2},
&h_{\rm EM}&=\frac{u^2}{e^2},\\
d_{{\rm grav},b}&=-2P'=-\frac{\sigma u^2}{e^2},
&d_{\rm EM}&=\frac{\sigma u^2}{e^2}.
\end{aligned}
\tag{H131.3}
\]

Thus \(h_{\rm tot}=d_{\rm tot}=0\) pointwise, while \(u\ne0\) and both stress and gravitational momenta can be nonzero. The y/z momentum and Maxwell Gauss constraints vanish for the same x-dependent diagonal/polarized reason as H87.15–16. The branch is null, so H87.14's transverse anisotropic-stress variation vanishes; its initial-data check is compatible with the chosen equal y/z components. This is a family of **full classical initial constraint data in the admitted sector**, not a claim that a generic off-null truncation evolves within it.

**Proof.** Since \(A,B\) are spatial constants, H86.5's intrinsic-curvature terms vanish. Insert \(A=1,B=b,\Pi=P,\mathcal R=R_b\) in its kinetic density to obtain the first expression in H131.3. H87.3 and \(e^2\pi=\sigma u\) give the matter expressions. The x momentum density is \(-2P'\), canceled by \(\pi u\); all remaining constraints follow from the displayed symmetry and Gauss polarization. \(\square\)

## 2. H131-T2: equal directional readings, distinct retained geometry

H87.8 and H129.1 read only \(N/\sqrt A\) and \(\xi\) in their longitudinal characteristic velocities. Consequently, on **every initial datum** (H131.1–2),

\[
w_+=1,\qquad w_-=-1,
\quad s_\sigma=0,
\quad h_{\rm EM}=u^2/e^2.
\tag{H131.4}
\]

The other signed relation \(s_{-\sigma}=2\sigma u\) is generally nonzero; its initial characteristic velocity is also independent of \(b\). A tagged probe can in principle read these local coefficients, subject to the separate preparation and backreaction limits in H129. No equality of the **later coupled endpoint maps** for different \(b\) is asserted: their gravitational evolutions may differ immediately.

With the fixed transverse unit torus, the area of the \(y,z\) fibre is \(\int_{T^2}\sqrt{q_{yy}q_{zz}}\,dy,dz=b\). Distinct \(b\)'s thus have distinct global transverse areas while their initial longitudinal characteristic readouts agree. The physical Maxwell normal stress on the balanced branch is also \(T_{\mu\nu}n^\mu n^\nu=u^2/(e^2 b)\) by H87.6, and differs when \(b\) differs. This supplies two explicit physical readings that the H129 longitudinal observer does not reconstruct. The area distinction uses the declared torus periodicity; on an unmarked local plane a constant transverse rescaling would be a coordinate issue.

## 3. Implication for a clock-free gravity adapter

The selected two-direction Maxwell observer can distinguish lapse/shift combinations within its longitudinal chart, yet even exact classical constraints and a nonzero active wave leave a transverse area channel unread. A native theory seeking 3+1 Einstein–Maxwell recovery must therefore retain additional geometric source/cut information and show how a physical observer accesses it. H80's complementary-return and H85's typed response-tower cautions apply: naming another lambda layer does not itself select \(b\), the metric or the ADM action. H131 proves a **specific observer insufficiency on a fixed torus**, not a universal minimum number of dimensions, a new gravity law or quantum closure. [Source and review map](SOURCE_MAP.md).
