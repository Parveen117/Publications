# ES-11–12 · Screen curvature without a stored trajectory

[ES-8–10](PRESENT.md) showed how a previous scalar can be available in the current field. Here every setting is a function of the **present** controls. No vector is carried from trial to trial in the derivation of the local order response.

## ES-11 · Finite error alone can force winding

At fixed $a,b$ let the terminal error bound be $\delta\ge0$ and the guaranteed target accuracy be $\tau\ge\delta/b$. Consider the circle $p=r(\cos\phi,\sin\phi)$, assuming the zero input and every angle on this circle are admissible. Compare each input with $p=0$. If $g$ is ever parallel or antiparallel to $p$, both have $u=0$ and the offset difference has magnitude $ar$. By ES-9 this requires $\tau\ge(ar+2\delta)/(2b)$. Consequently

$$
\boxed{r>\frac{2(b\tau-\delta)}{a}\quad\Longrightarrow\quad
\operatorname{wind}(g)=1}
$$

for a continuous partner around the circle. Indeed the angle of $g$ relative to the incident ray avoids both $0$ and $\pi$. It stays in one open semicircle and has zero relative winding. Thus the absolute winding is one. This proof uses neither a covariance axiom nor exact vector preservation.

For $b=3/5$, $\delta=1/100$, $\tau=1/30$ the radius threshold is $1/40$. Equality merely permits the particular aligned pair. It gives no sufficient condition for a receiver on the whole circle. For a policy on the entire punctured plane with finite worst-case error, winding is one on every positive radius by deformation from large circles. At zero noise exact recovery already enforces this winding.

**A singularity in the setting rule.** At interior gain the partner is recovered from the orthoprojector itself by $g=P_{\rm vis} Q e_3/(ab)$, with $P_{\rm vis}=\operatorname{diag}(1,1,0)$. A continuous extension as a mixed screen across the disk would extend a degree-one circle map to the disk, impossible by contraction. At the centre a fallback, loss of mixed gain or failure of the accuracy hypothesis is necessary. The map of ideal settings is singular here. The argument imposes no divergence of a physical density.

## ES-12 · The two-control comparison

Vary gain $b$ over $[b_1,b_2]\subset(0,1)$ with $b_1<b_2$ and incident angle $\phi$ over a positive circuit at fixed $r$. Assume a smooth family of the receivers in ES-9. The screen need not compare its current choice with its previous choice. Require the ES-11 separation condition on one circle of the control annulus. The winding then stays one throughout by continuity.

**Geometry.** Retain the [ES-6](CURVATURE.md) convention. For static calibrations form the ordered response $F_{b\phi}=Q[\partial_b Q,\partial_\phi Q]Q$. If a transport is desired this is the curvature of the projected derivative $Q\,d$. Writing $g=(\cos\psi,\sin\psi,0)$, use the oriented orthonormal frame $B=[q,Rg]$ with normal $n=a e_3-b g$. Then

$$
B^\top F B=-R\Omega,\qquad
\Omega=-da\wedge d\psi=\frac{b}{\sqrt{1-b^2}}\, db\wedge d\psi.
$$

One direct calculation uses $Q=I-nn^\top$. Differentiating and compressing gives $Q[Q_b,Q_\phi]Q=n_b n_\phi^\top-n_\phi n_b^\top$. In this frame $n_b=-q/a-b\psi_b Rg$ and $n_\phi=-b\psi_\phi Rg$. The upper-right frame entry is $b\psi_\phi/a$. This static calculation can use independently prepared settings. It needs no dynamical marker or accumulated phase. The connection and the calibration are geometric choices.

Since the integral of $\partial_\phi\psi$ on a circuit is $2\pi$,

$$
\boxed{\int\Omega=2\pi\left(\sqrt{1-b_1^2}-\sqrt{1-b_2^2}\right).}
$$

For optimal rejection of nonzero terminal noise, ES-10 gives $\psi=\phi\pm\pi/2$ and the positive local coefficient $b/a$. For finite error alone the integral is fixed while local contributions may change sign. A single control curve carries no two-form. At fixed partner there is zero curvature, but that choice fails the unrestricted memory-free recovery task. From $b_1=3/5$ to $b_2=4/5$ the integrated response is **$2\pi/5$**. This is a flux in the space of receiver settings. Reading an actual $72^\circ$ marker rotation on the boundary would additionally require the specified parallel transport and a reference.

### A finite check from three independently set planes

At the base take $g=e_1$, $a=4/5$, $b=3/5$, $q=a e_1+b e_3$, and call its projector $Q_0$. For $Q_1$ replace the gain by $4/5$ at the same direction. For $Q_2$ return the gain to $3/5$ and use $g=e_2$. Direct multiplication gives

$$
Q_0[Q_1,Q_2]Q_0=\frac{252}{3125}(q e_2^\top-e_2 q^\top).
$$

Reverse the order and the sign changes. Moving both settings along the same meridian gives zero after this compression. This is a finite operator comparison. The differentiated identity above establishes the local coefficient independently.

### How far do the EMK primitives go?

A narrower symmetry argument is useful if only an active quarter-turn covariance is supplied. Let the planar quarter-turn act on the incident **vector** and leave the third component fixed. If $Q(Rp)=\widehat R Q(p)\widehat R^\top$, $\widehat R=\operatorname{diag}(R,1)$, the recovered partner obeys $g(Rp)=Rg(p)$. An angular lift satisfies $\psi(\phi+\pi/2)-\psi(\phi)=\pi/2+2\pi k$ for a constant integer $k$ by continuity. Thus $w=1+4k$. The same flux formula holds with an extra multiplier $w$.

- The choices $\psi=\phi,-3\phi,5\phi$ satisfy this covariance. At $\psi=\phi$, $g$ is parallel to the input and recovery fails. Symmetry or winding alone does not guarantee the target.
- At $w=5$ the integrated flux between the two stated gains is $2\pi$. Both boundary marker angles reduce to zero modulo a full turn. Such a receiver violates ES-11's global accuracy condition.
- Active covariance is an additional physical or mathematical constraint. It does not follow from renaming coordinates or from $R^2=-I$ alone. The identity operation, a fixed screen and a receiver supplied an old baseline are controls against a universal necessity claim.

### Experimental distinction

Use current fields with equal visible pairs and opposite independently calibrated third coordinates. Hold $C$ fixed. Vary presentation order and reset the receiver before each trial. Reveal only the two terminal scalars to a decoder. Withhold the true third coordinate for scoring. Independently calibrate orientation at several settings to estimate $Q$ and test order reversal. Check finite aperture response time, leakage from the steering path and anisotropic noise before applying the bound. A dependence on trial order after controlling the current field challenges the memory-free model.

The mechanism permits an instantaneous family with nonzero screen curvature. It establishes no thermodynamic irreversibility, spacetime curvature, gravitational equation or experimental discovery.
