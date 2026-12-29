# ES-22–24 · From two orders to a two-source force test

[ES-18](SELF_RESPONSE.md) gave an oriented two-form on the space of inputs. Here we compare two orders at a finite displacement, then ask what more is needed to identify that two-form with a gravitational field. All examples are exact synthetic calculations.

## ES-22 · A finite screen can mimic a change in the force law

Let $w=r e_3$ with $r>0$ in a calibrated orthonormal frame. The screen is $Q(w)=I-nn^\top$ with $n=Tw/r$ and the fixed proper rotation $T$ of ES-17. Use a common initial projector $Q_0$ and the two screen settings $Q_1=Q(w+ih e_1)$, $Q_2=Q(w+jh e_2)$ for $h>0$, $i,j=\pm1$. This uses the plane itself, well defined on the axis even though the two-scalar decoder of ES-17 is singular there. An independent orientation calibration and access to the projected components are required.

With $t_k=Te_k$, measure twice the $(t_1,t_2)$ element of $Q_0 Q_1 Q_2 Q_0$ for order $o=+1$ and interchange $Q_1,Q_2$ for $o=-1$. The factor two fixes the normalization for [ES-19's contrast](RESIDUE.md). Write $n_k$ for the respective displaced normals. Then

$$
Q_0[Q_1,Q_2]Q_0=(n_1^\top n_2)\big[(Q_0n_1)(Q_0n_2)^\top-(Q_0n_2)(Q_0n_1)^\top\big].
$$

The normal overlap is $r^2/(r^2+h^2)$ and the projected normals are $ih t_1/\sqrt{r^2+h^2}$ and $jh t_2/\sqrt{r^2+h^2}$. Thus the normalized signed contrast and its naive differential reading are

$$
\boxed{\chi(h,r)=\frac{h^2r^2}{(r^2+h^2)^2},\qquad
B_h=\frac{\chi}{h^2}=\frac{1}{r^2}(1+h^2/r^2)^{-2}.}
$$

The two-form coefficient is $B_0=1/r^2$. At $r=4,h=2$, $B_h=1/25$ instead of $1/16$, a 36 percent deficit in the finite reading. It arises in this receiver even when the underlying coefficient is exactly inverse-square. Distinguish a change of step at fixed separation from a change of separation at fixed step.

**Minimum raw error for finite resolution.** Suppose the contrast has calibrated unit gain and unknown additive error bounded by $\nu$ independently of $h$. Put $x=h^2/r^2$. The sharp worst-case relative error of the raw estimator for $B_0$ is

$$
E(x)=1-(1+x)^{-2}+\nu/x .
$$

The negative error endpoint adds to the downward bias. For $0<\nu<1/4$ the unique global minimum is at the root $0<x_*<1$ of $\nu=2x_*^2/(1+x_*)^3$. Indeed the right side increases up to $x=2$ then decreases. The second root gives a local maximum. At the first root $E=1+(x_*-1)/(1+x_*)^3<1$, while at infinity $E$ tends to one. For $\nu=0$ the infimum is zero as $h$ shrinks. For $\nu\ge1/4$ no finite step guarantees less than unit relative error since $x/(1+x)^2\le1/4$.

Example: $\nu=32/4913$ gives $x_*=1/16$, $h_*=r/4$, and $E_{\min}=1073/4913$. The optimum belongs to this raw estimator and this error budget. The next calculation removes its finite bias under the stated model.

## ES-23 · Separate geometry from an instrument effect

A single noiseless contrast obeys $\chi(h,r)=\chi(h,h^2/r)$ and cannot identify the radius in general. Instead vary the step, keeping the same object and a common unknown positive gain $g$. For $D_h=g\chi(h,r)>0$ the following graph must be a straight line,

$$
\boxed{\frac{h}{\sqrt{D_h}}=A+B h^2,\qquad
A=\frac{r}{\sqrt g},\quad B=\frac1{r\sqrt g},\quad
r^2=A/B,\quad g=1/(AB).}
$$

Two different steps determine the positive intercept and slope. Freeze both and predict a third before observing it. At radius four and unit gain the exact predictions are

| Step | Contrast | Transformed ordinate | Role |
|---|---|---|---|
| 1 | $16/289$ | $17/4$ | Fit |
| 2 | $4/25$ | $5$ | Fit |
| 3 | $144/625$ | $25/4$ | Held out in the synthetic example |

The first two give $A=4,B=1/4$. Each step length is independently calibrated in input units. This estimates an input radius within the assumed chart. Arbitrary physical length units cannot be determined in this way.

**Finite intervals.** If an observed contrast interval is $[l,h']$ with $l>0$, transform it to $[h/\sqrt{h'},h/\sqrt l]$. Keep any common gain inside $A,B$ and avoid charging it again in the contrast bounds. If zero is possible, do not use the finite-band function below. Fit all transformed bands as linear inequalities on $A,B>0$. On a bounded polygon separated from the axes, $A/B$ attains its extrema at vertices because a ratio on a segment is a denominator-weighted mean of its endpoint ratios. Degenerate segments and points obey the same rule.

For the three displayed ordinates with illustrative transformed half-width $1/8$, the exact feasible range is $41/3\le r^2\le19$. The two extreme fits are $(123/32,9/32)$ and $(133/32,7/32)$. Replacing the third centre by $7$ at the same width makes the constraints inconsistent. That would reject the joint screen, calibration and bound model. Other causes, such as misalignment and gain drift, remain possible. [residue.py](residue.py) reports inconsistent or axis-touching fits explicitly.

## ES-24 · Two reciprocal sources

### What the geometry supplies

Introduce an oriented Euclidean relative vector $d=x_A-x_B$, $r=\|d\|>0$ as an **additional** spatial model. Write $w=f(r)d/r$ with differentiable $f>0$. Substitution in the ES-18 determinant cancels every radial factor, since the normal is $Td/r$. The pulled-back form is

$$
\Omega_d(\xi,\eta)=\frac{d\cdot(\xi\times\eta)}{r^3},\qquad
\mathcal B(d)=(*\Omega)^\sharp=\frac{d}{r^3}.
$$

The vector uses the selected metric and orientation. Pulling back to $(x_A,x_B)$ replaces each probe by the difference of its two endpoint probes. The diagonal blocks agree and the crossed blocks have opposite signs relative to them. No force has been specified. The same formula works for every positive radial recalibration $f$. Independent rods and a clock are required to interpret $r$ and time physically. The discrete first-arrival distance of [IF-15](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/ATTRACTION.md) is a separate construction. No equality between these distances has been assumed.

### One conventional interpretation

Supply inertial masses $m_A,m_B>0$, source strengths $q_A,q_B$ and a signed coupling $\kappa$. Choose a radial interaction proportional to the dual vector. With $\mu=\kappa q_A q_B$,

$$
V(r)=-\mu/r,\qquad
m_A\ddot x_A=-\nabla_{x_A} V=-\mu d/r^3,\qquad
m_B\ddot x_B=+\mu d/r^3.
$$

Differentiation gives $\ddot d=-\mu(1/m_A+1/m_B)d/r^3$. The force sum vanishes, the total torque is $d\times F_A=0$, and the kinetic power $F_A\cdot\dot d$ cancels $\dot V$. Thus linear momentum, angular momentum and total mechanical energy are conserved. The sign is attractive for $\mu>0$ and repulsive for $\mu<0$. Against one fixed source, test-body acceleration is composition independent precisely when $q/m$ is common for the test bodies, assuming nonzero coupling and field. With $q_i=m_i$ and $\kappa=G>0$ this reproduces [Newtonian point-source gravity](https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation), with $[G]=L^3M^{-1}T^{-2}$. The signs, masses, units, coupling and clock are inputs. The screen algebra has supplied no numerical value of $G$.

At $d=(3,4,0)$, $m_A=q_A=2$, $m_B=q_B=3$, $\kappa=1$ in test units, $V=-6/5$, $F_A=(-18,-24,0)/125$ and $\ddot d=(-3,-4,0)/25$.

### Two decisive countermodels

1. A coupling through the velocity, $F_A=\mu'\dot d\times\mathcal B$, $F_B=-F_A$, does zero total work and vanishes at rest. The same curvature allows a different law. Its coupling has different units.
2. Give the signal chart a linear anisotropy $w=Jd$, $J=\operatorname{diag}(2,1,1)$. The determinant formula gives $\mathcal B_J=2d/\|Jd\|^3$. Its degree of homogeneity is still $-2$ and its oriented sphere flux is $4\pi$ because the normalized map is a degree-one diffeomorphism. On the first two positive axes the coefficients of $1/r^2$ are $1/4$ and $2$. Travel from radius one to two on the first axis, turn at constant radius, return on the second axis and close at constant radius. Radial vectors do no work on the arcs. The circulation of $\mathcal B_J$ is $1/8-1=-7/8$. An isotropic inverse-square potential cannot explain it.

More generally for a radial field $c(\hat d)\hat d/r^2$ these two-ray sectors have circulation $(c_1-c_2)(1/r_1-1/r_2)$. Vanishing on all such sectors forces $c$ constant. If the flux is also $4\pi$, then $c=1$. This is a test for a conservative isotropic bridge, independent of a fitted coupling.

### What an experiment would have to separate

First perform the signed order test with fixed preparation and gain controls. Then vary the step and make a held-out prediction. Independently measure separation, clock, test-body response, angular dependence and work around sectors. A discrepancy that moves with the chosen step is a candidate measurement effect. A reproducible, step-independent residual surviving the controls would require further investigation. No observed departure from gravity, smallest physical length or universal residual floor is claimed.
