# ES-5–7 · When does an optimal screen carry curvature?

[ES-1–4](THEOREM.md) fixed the source cut and obtained a minimum cost. Several receivers attain it. We now make one tie-breaking rule explicit and transport a retained marker through the resulting family of receive planes.

## ES-5 · Response to the last reading

Let the fixed cut supply $W=\mathbb R^3$, with $P$ reading the first two components and $z=e_3$ the unit target direction. Write $p=y_0$ for the measured first vector in the plane. For a two-channel screen $Q$ one has $J=z^\top Qz$. Thus at the minimum for $0<b=b_*<1$, the unit row $q=Qz/b$ has the form $q=a g+b z$, where $a=\sqrt{1-b^2}$ and $g$ is a visible unit direction. The other row is visible and perpendicular to $g$.

**Selection rule.** Among minimum-cost screens preserve the actual first record as a vector, $Qp=p$. This is possible because there are two visible rows. For $p\ne0$ it requires $p\cdot g=0$ since $\|(I-Q)p\|^2=b^2(g\cdot p)^2$. Choose the positive EMK quarter-turn $R$ on the original plane to fix the remaining sign. With $h=p/\|p\|$ the receiver and estimate are

$$
\boxed{g=Rh,\quad q=a g+b z,\quad Q(p)=hh^\top+qq^\top,\qquad
\widehat{z^\top w}=\frac{q^\top y_1}{b}.}
$$

The zero subtraction is exact since $g^\top p=0$ even when the first record is noisy. The term $a\delta_0$ still enters the worst-case bound. For $p=0$ the direction is unspecified. The implementation uses $h=e_1$ there. With a nonzero fixed tilt there is no direction-independent continuous extension to $p=0$.

This is a feedback law. On each trial retain the first vector, use it to choose the next setting and then append the decoded target. For a later target on the same retained signal use the ES-2 row update for the exact record. Propagate error sets separately for noisy records. ES-4 is a two-exposure guarantee. Iteration does not replenish the error budget. The same law can be applied in a local calibrated frame, provided the next residual and a visible partner are specified. No calibration, target, noise budget or preferred sign follows from an unlabelled cut alone.

**Direct test of hidden curvature.** In [R11](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/27bd4a3ea14b915f7ca283bdc90647232c9b226b/02-relational-response/SPECTRAL_CURVATURE_OBSERVER_R11.md), take one hidden mode and a loop $I+N$ with only the last row of $N$ nonzero, $(2,-3,0)$. The first two rows of the loop equal those of the identity. On the two labelled probes $e_1,e_2$, keep all three loop outputs available after the fixed cut. A paired screen with fixed $g=e_1$ and calibrated subtraction recovers $2,-3$ at zero error. If the upstream cut drops the third component on both probes, even this screen has no access to the hidden row. If the signal changes between exposures, the same second reading can come from $(0,0,4)$ or $(3,0,0)$ for $q=(4,0,3)/5$. A repeatability control is essential.

## ES-6 · The order defect of the screen

We now compare neighbouring **settings**. This is a different experiment from recovering the third component within a trial. To define transport, supply a continuous two-parameter family of constant-rank receivers and a marker constrained to their images. At each step choose the vector in the next image with least squared displacement from the preceding marker. Orthogonal projection is the unique minimizer by the Pythagorean identity. To first order the rule reads $Q\,dm=0$ for $Qm=m$, with ordinary differentiation in the calibrated ambient frame. Finite jumps can contract the marker. The following calculation uses the smooth infinitesimal rule.

For the connection $\nabla_i m=Q\partial_i m$, differentiation of $Q^2=Q$ gives $Q(\partial_iQ)Q=0$. Expanding the commutator on a screen section yields

$$
F_{uv}=Q[\partial_u Q,\partial_v Q]Q .
$$

This is an ordered two-direction response of the receiving plane. The upstream signal space can be flat throughout. This calculation assigns no spacetime metric or gravitational field equation to the defect.

Let $g=(\cos\psi,\sin\psi,0)$, $j=Rg$, $a=\cos\theta$, $b=\sin\theta$, $0<\theta<\pi/2$. The oriented plane frame is $B=[q,j]$ and the unit normal is $n=a z-b g$. Direct differentiation gives

$$
B^\top dB=R\,a\,d\psi,\qquad
B^\top F B=R\, da\wedge d\psi=-R\,\Omega .
$$

Here $R$ in two-by-two matrices denotes the positive quarter-turn. We report $\Omega$ with the parallel-return sign since the component equation is $d\xi=-B^\top dB\,\xi$. With $J_*=b^2$ for one hidden mode,

$$
\boxed{\Omega=-da\wedge d\psi=
\frac{dJ_*\wedge d\psi}{2\sqrt{1-J_*}}.}
$$

On the open tilt patch the defect vanishes exactly where the two differentials are dependent. A positive displacement need not generate an order defect. The formula describes the selected connection on a field of optimal planes. It cannot be evaluated from a single pair of endpoint screens.

### Matched controls

Take equal error radii $\delta$ and let $t=\delta/\tau\in(0,1)$. ES-4 gives $a=(1-t^2)/(1+t^2)$ and $b=2t/(1+t^2)$. Let $\phi$ denote the measured first direction. All three protocols below use the same $C,P,z$, error model and cost profile. The unconstrained controls use the full ES-4 subtraction.

| Partner choice | Preserves every first vector | Signed coefficient of $dt\wedge d\phi$ | Marker return at $t=1/3$ |
|---|---|---|---|
| Fixed $g=e_1$ | No | $0$ | $0$ |
| Follow $\psi=\phi+\pi/2$ | Yes | $4t/(1+t^2)^2$ | $+72^\circ$ |
| Reflect $\psi=\pi/2-\phi$ | No | $-4t/(1+t^2)^2$ | $-72^\circ$ |

For the return, vary $\phi$ through a positive full turn at fixed $t$, transporting the same oriented marker. Its angle changes by $-\oint a\,d\psi$ modulo $2\pi$. At $t=1/3$, $a=4/5$. The signed densities in the table at this setting are $0,+27/25,-27/25$. Both signs cost $9/25$, as does the flat control. Switching $R$ to $-R$ in the preserving rule shifts $\psi$ by a constant and keeps the winding sign. The reflected control reverses the winding itself.

A single fixed-$t$ loop only samples one tangent direction. The local two-form needs the second control, here the gain budget. A loop angle is an integrated comparison, not the value of that local coefficient. With $(u,v)=t(\cos\psi,\sin\psi)$ the normal is $(-2u,-2v,1-u^2-v^2)/(1+u^2+v^2)$ and the form is $4\,du\wedge dv/(1+u^2+v^2)^2$. This extends as a plane field at $t=0$, where the missing component ceases to be readable.

## ES-7 · When curvature is compulsory

Let the measured direction traverse a full circle and allow two distinct optimal tilts on the bounding circles of a control annulus. Assume throughout $0<J_*<1$, a smooth single-valued $g$ of winding $w$, and constant boundary costs $J_1,J_2$. Since $d\psi=g_1 dg_2-g_2 dg_1$ is globally defined and closed on the annulus, Stokes applied to $(1-a)d\psi$ gives

$$
\int\Omega=2\pi w\big(\sqrt{1-J_1}-\sqrt{1-J_2}\big),\qquad
\int|\Omega|\ \ge\ \left|\int\Omega\right|.
$$

The second integral uses absolute density in the control chart. Angle preservation of the measured bright row enforces $w=1$ for one positive revolution of the first reading. Indeed $g$ equals either $Rh$ or $-Rh$ with constant sign on a connected nondegenerate patch. Thus a change in boundary cost **forces some curvature** once this retention condition and the transport rule are imposed. A monotone radial tilt with $\psi=\phi+\pi/2$ attains the absolute bound. For $t=1/3$ to $1/2$ the signed flux is $2\pi/5$. Allow a fixed partner instead, and the same cost profiles admit a flat receiver.

### What would test this?

1. Calibrate a repeatable three-component source, a fixed upstream transfer and a two-output receiver. Withhold the third component as a reference. Establish separate Euclidean error bounds, including any drift or gain miscalibration.
2. Compare all three settings with the same input traces and budgets. Verify the reconstruction and the retained bright vector separately. The worst-case pairs in ES-4 test underpowered settings. A successful easy input cannot certify minimax performance.
3. Supply an independent oriented marker with a measured transport mechanism. Sweep the two controls and reverse the order. Test whether the signed return converges under step refinement. A software calculation of the prescribed projection alone tests implementation consistency. A material implementation might obey a different law.
4. Deliberately erase the residual upstream and test two sources equal on that cut. Any separation indicates leakage or an undeclared channel. Randomize a repeat with a changed source to test the same-signal premise.

These are proposed controls. There are no laboratory data in this packet.
