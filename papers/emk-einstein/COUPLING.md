# EFE-14 · What fixes the strength of the coupling?

[Paired phases](STRANDS.md) · [Scalar propagation](INVERSE.md) · [Signed cuts](SELECTION.md) · [Unknown zeros](COMPASS.md) · [Exact replay](coupling.py)

**Result.** For the winding sector below, three spatial triads with unrelated additive zeros and a calibrated two-channel impulse determine the local candidate for $\kappa$. The unknown nonlinear interaction cancels. Autonomous observations alone have an exact scale ambiguity even with complete geometry and wave propagation. The new information is a material standard for momentum, independent of gravity.

## 1. What can survive every autonomous test?

In signature $(-+++)$ use dimensionless phases, $c=1$, $X=|d\phi|_g^2$, $Y=|d\psi|_g^2$, $\delta=X-Y$ and the action density per proper volume

$$
\mathcal L=\frac{R-2\Lambda}{2\kappa}-D(\psi)(X+Y)+F(\psi,\delta),
\qquad F(\psi,0)=F_\delta(\psi,0)=0,\quad D>0.
$$

[The EFE-10 example](INVERSE.md) takes $F=\lambda\delta^2/2$. No other matter source enters this calculation. The transformation

$$
(\kappa,D,F)\mapsto(\kappa/q,qD,qF),\qquad q>0
$$

multiplies the entire classical action by $q$. With identical field and geometric initial or boundary data every stationary point remains stationary, and conversely. This covers nonlinear trajectories as well as linearized speeds. Prescribed dimensional momenta, calibrated external forces and quantum amplitudes are outside this equivalence. In [EFE-8](TARGET.md), fixing the shape of the information metric still leaves its conversion factor free.

## 2. Three triads measure one coupling product

At the event use an orthonormal tetrad $(n,x,y,z)$ with future time $n$. Assume the two spatial gradients are $p x^\flat,p y^\flat$ with zero time components, $p\ne0$, and put $d=D(\psi)$ there. Their common magnitude in [EFE-7](STRANDS.md) is the absolute winding density divided by $A$. Measure it in the same marked phase and proper length units throughout.

Varying the metric before setting $\delta=0$ gives $T=2d(d\phi\otimes d\phi+d\psi\otimes d\psi)-2dp^2g$. Thus $T(n,x)=0$ and $T(n,n)+T(x,x)=2dp^2$. A necessary implication of $G+\Lambda g=\kappa T$ is

$$
C\equiv\mathrm{Ric}(n,n)+\mathrm{Ric}(x,x)=2\kappa dp^2,\qquad \mathrm{Ric}(n,x)=0.
$$

Both metric terms cancel in the sum. No product geometry, prescribed $\Lambda$ or assumption on the sign of $\kappa$ is needed for this test.

Let $x_\pm=\gamma x\pm s n$ with $\gamma^2-s^2=1$, $\gamma,s>0$. Use the boosted observers $\gamma n\pm s x$ and the rest observer. In each triad $(v,y,z)$ measure the three ambient spatial sections of [EFE-11](SELECTION.md), allowing a common unknown additive zero within that triad. Form

$$
B(v)=K(v,y)+K(v,z)-2K(y,z),\qquad B_0=B(x),\quad B_\pm=B(x_\pm).
$$

The offsets cancel separately. Expanding by multilinearity gives $B_\pm=B_0+s^2 C\pm 2\gamma s\,\mathrm{Ric}(n,x)$. Indeed in $C$ the two contributions from the time-space plane cancel, leaving the four sectional terms involving $y,z$. Hence

$$
\boxed{C=\frac{B_++B_--2B_0}{2s^2}},\qquad
\mathrm{Ric}(n,x)=\frac{B_+-B_-}{4\gamma s}.
$$

A single boost plus the rest frame would suffice if zero flux were imposed. Reversing the boost tests that premise. This compression works because we seek two contractions, far fewer than the 19 combinations of [EFE-12](COMPASS.md).

**Product shortcut.** In the direct product of EFE-7 take $x,y$ transverse and $n,z$ longitudinal. The boosted triple in the displayed order equals $(\gamma^2 K_S,-s^2K_L,0)$ before the offset. Subtracting its last entry from each of the first two and dividing respectively by $\gamma^2,s^2$ gives terms summing to $C=K_S-K_L$. The known mixed zero supplies a reference only under this stronger geometric assumption.

## 3. A material calibration independent of the curvature fit

In a **separate local calibration** prepare the same field values and spatial gradients at rest. Supply independently normalized conjugate impulses $J_\phi,J_\psi$ per proper spatial volume and read the immediate proper time derivatives $a,b$, both nonzero. This is an idealized fixed-metric drive. One realization in the mathematical model adds a surface action with density
$J_\phi\sin(\phi-\phi_*)+J_\psi\sin(\psi-\psi_*)$
at the impulse, anchored at the initial phases. With continuous fields and tangential derivatives, variation on the two sides gives $\Pi^+-\Pi^-=J$ since the two boundary terms are $\Pi^- -\Pi^+$. The initial time momenta vanish. Assume finite one-sided rates on the measured branch. No gravitational junction solution for the driver is assumed.

Immediately after the drive the matter density is $-d(2p^2-a^2-b^2)+F(\psi,b^2-a^2)$. Its velocity derivatives are the final momenta. Put $h=a^2-b^2$ and define the complementary readings

$$
U=J_\phi/a=2[d-F_\delta(\psi,-h)],\qquad
V=J_\psi/b=2[d+F_\delta(\psi,-h)] .
$$

**Inverse.** Addition determines the common kinetic normalization. Subtraction isolates the hidden interaction. Together with the gravity contrast they give

$$
\boxed{d=(U+V)/4,\qquad F_\delta(\psi,-h)=(V-U)/4,\qquad
\kappa=\frac{2 C}{p^2(U+V)}.}
$$

Substitution recovers both impulses and the even boost contrast. Reject $U+V\le0$, nonzero flux or disagreement between independently inferred couplings across preparations. At $h=0$ one needs $U=V$ and one absolute reading suffices. If the drive scale floats with the action, $J\mapsto qJ$ preserves every rate, restoring the ambiguity. The inference requires physical transfer of the calibrated matter law to the gravitational event. It cannot establish that transfer or the remaining field equations.

## 4. How much can one finite impulse reveal?

Take $h>0$. The scalar speed of EFE-10 uses $\lambda_0=F_{\delta\delta}(\psi,0)$ because the second variation around $\delta=0$ depends only on this coefficient. It predicts $c_\perp^2=1-2p^2\lambda_0/d$ in the local fixed-metric principal symbol. A quadratic interaction gives $\lambda_0=(U-V)/(4h)$. For unrestricted smooth interactions, adding a multiple of $\delta^2/2+\delta^3/(3h)$ leaves both the background and the two reported momenta intact while changing $\lambda_0$.

Suppose $|F_{\delta\delta\delta}|\le M$ between $-h$ and zero, and each reported ratio has absolute error at most $\eta$ with $h$ exact. Then

$$
\left|\frac{\widehat U-\widehat V}{4h}-\lambda_0\right|
\le r(h)=\frac{\eta}{2h}+\frac{Mh}{2}.
$$

The noise term follows by subtraction and the bias term by integrating the derivative bound. The radius is sharp for these scalar observations. At the same $d$, take $F_\pm=(l\pm r(h))\delta^2/2\pm M\delta^3/6$. Opposite ratio errors of magnitude $\eta$ yield identical reports corresponding to quadratic coefficient $l$. The true coefficients differ by $2r(h)$. For $M,\eta>0$ the best admissible choice is $h=\sqrt{\eta/M}$ if accessible, giving radius $\sqrt{\eta M}$. This argument places no further stability or preparation restrictions on the interaction family.

## 5. Noise and a rational example

Let each raw sectional reading have error at most $\epsilon$ after allowing its triad offset. Each reported $B$ has radius $4\epsilon$. For zero flux require $|\widehat B_+-\widehat B_-|\le8\epsilon$. The exact interval from these aggregate boxes is

$$
[C_-,C_+]=\frac1{s^2}
\left[\max(\widehat B_+,\widehat B_-)-\widehat B_0-8\epsilon,\quad
\min(\widehat B_+,\widehat B_-)-\widehat B_0+8\epsilon\right].
$$

Intersect the two boosted intervals first and subtract the rest interval. Put $W=\widehat U+\widehat V$. When $C_->0$ and $W>2\eta$, a conservative coupling interval is
$[2C_-/(p^2(W+2\eta)),\,2C_+/(p^2(W-2\eta))]$.
For other signs take the extreme endpoint quotients when the denominator stays positive. Phase registration, $p$, boosts and $h$ are taken exact. Pulse duration, transfer errors and rate uncertainties require additional bounds in an experiment.

Use $K_L=-3/8$, $K_S=-1/8$, $s=4/3$, $p=d=1/2$, $\lambda_0=7/16$ with a quadratic interaction. The three contrasts are $(-1/8,23/72,23/72)$. Rates $(1/2,1/4)$ require impulses $(149/256,107/512)$. They give $C=1/4$, $\kappa=1$, $c_\perp^2=9/16$. With $\epsilon=1/900$, $\eta=1/128$ the interval is $[3136/3225,3264/3175]$. Even allowing cubic deviations bounded by $M=2/9$ gives radius $1/24$ for $\lambda_0$ at the optimal $h=3/16$.

The conjugate momentum step uses [standard Lagrangian mechanics](https://uuuuuu.lassp.cornell.edu/sites/default/files/lec10.pdf). The [certificate](coupling.py) checks the boost identities on every algebraic curvature tensor, all 512 raw error corners and the synthetic calibration. No numerical value of Newton's constant is predicted. In conventional units the identification $G_N=\kappa c^4/(8\pi)$ requires the physical Einstein normalization and consistent units.
