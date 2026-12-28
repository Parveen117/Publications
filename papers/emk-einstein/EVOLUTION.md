# EFE-15 · Can consistency of two null cuts force evolution?

[Pointwise observer law](SELECTION.md) · [Curvature recovery](COMPASS.md) · [Wave conventions](SOLUTIONS.md) · [Exact replay](evolution.py)

**Result.** In a smooth polarized vacuum model on a spatial circle, two null Ricci readings imposed on the whole cylinder force the entire field equation if there is spatial variation anywhere on the cylinder. In the spatially homogeneous branch one scalar equation remains free. We give explicit failures for two polarizations and approximate consistency. Separately, two incoming characteristic records determine a local solution with sharp slope stability.

## 1. The measured geometry and the two assumed laws

On a connected time interval $I\subset(0,\infty)$ and a spatial circle $z\bmod 2\pi$, take smooth polarized Gowdy geometry in areal gauge, in fixed units,

$$
g=A(-dt^2+dz^2)+t(e^Pdx^2+e^{-P}dy^2),
\qquad A=e^{\lambda/2}/\sqrt t .
$$

The two commuting transverse symmetry directions have marked normalizations. From the [EMK pairing](TRANSLATION.md) $g_{ij}=\tau(E_iE_j)$ recover
$t=\sqrt{g_{xx}g_{yy}}$, $P=\tfrac12\log(g_{xx}/g_{yy})$ and $\lambda=2\log(g_{zz}\sqrt t)$. Thus $P$ is a signed relative length reading. The areal coordinate is available where its gradient is timelike. It is generally different from proper time. Fix vacuum, $\Lambda=0$. Denote $\partial_\pm=\partial_t\pm\partial_z$.

Assume only these two field components **on the cylinder**, with the displayed metric ansatz,

$$
0=2t\,\mathrm{Ric}(\partial_\pm,\partial_\pm)
 =\partial_\pm\lambda-t(\partial_\pm P)^2 .\tag{1}
$$

These are calibrated null contractions of the curvature recovered by [EFE-12](COMPASS.md). A scalar metric-proportional ambiguity cancels. They prescribe the response to each squared directional change. The classical field equations in this chart appear in [Ringström, §§2 and 6.1, equations (11)–(14)](https://doi.org/10.12942/lrr-2010-2) with the second polarization set to zero. Our question runs the usual reduction backwards.

Write $D=P_{tt}+P_t/t-P_{zz}$. In the transverse directions the mixed Ricci entries are $D/(2A)$ and $-D/(2A)$, with the off-diagonal and base-to-transverse terms zero. Equations (1) give $\mathrm{Ric}_{tz}=\mathrm{Ric}_{tt}+\mathrm{Ric}_{zz}=0$ and

$$
\lambda_t=t(P_t^2+P_z^2),\qquad
\lambda_z=2tP_tP_z .\tag{2}
$$

Differentiating (2) in $\mathrm{Ric}_{tt}-\mathrm{Ric}_{zz}$ gives $-t P_tD$. Thus (1) and $D=0$ are together equivalent to the full vacuum equation. [The program](evolution.py) obtains these identities from the metric and checks all six curvature matrices by the spin route.

## 2. Compatibility theorem and the missing homogeneous equation

The mixed derivative of (2) gives

$$
0=\partial_z[t(P_t^2+P_z^2)]-\partial_t(2tP_tP_z)
  =-2tP_z D .\tag{3}
$$

The periodic return of $\lambda$ also requires $\int_{S^1}P_tP_z\,dz=0$ at each time. This global condition matters if constructing $\lambda$ from local data.

**Theorem.** Under (1), either $D=0$ everywhere or $P$ is spatially constant throughout $I\times S^1$.

**Proof.** Where $P_z\ne0$, $D$ vanishes on an open set. On the interior of $\{P_z=0\}$, $P$ locally depends only on time. Both alternatives give $D_z=0$. Their union is dense, so continuity gives $D_z=0$ everywhere. Hence $D=d(t)$, and $Q=P_z$ obeys $Q_{tt}+Q_t/t-Q_{zz}=0$ globally.

If $d(t_*)\ne0$, (3) forces $Q=0$ on a whole time strip about $t_*$. Integrate the wave equation against $Q_t$ on the circle. For $\mathcal E=\tfrac12\int(Q_t^2+Q_z^2)\,dz$, periodicity gives

$$
\mathcal E'=-t^{-1}\int Q_t^2\,dz,\qquad
(t^2\mathcal E)'=t\int Q_z^2\,dz .
$$

The first identity propagates zero energy forward, the second backward. Thus $Q$ is constant and zero. This proves the dichotomy without dividing at a node. ∎

**Minimal repair.** The single additional law
$\partial_t(t\int_{S^1}P_t\,dz)=0$
eliminates the missing function because the left side equals $2\pi t d(t)$. It is the familiar conserved mean momentum of the polarized wave. On the homogeneous branch (2) alone allows any $P(t)$ with $\lambda_t=tP_t^2$. For example $P=t$, $\lambda=t^2/2$ has $D=1/t$. The repaired solutions are $P=b\log t+c$, $\lambda=b^2\log t+u$. The extra law concerns a whole interval. One number measured at one time cannot enforce it.

### Limits of the inference

- **Near homogeneity.** Let $P=t+\epsilon\sin z$ and $\lambda=t^2/2+2\epsilon t\sin z$. The second equation of (2) holds, and the first has defect $2\epsilon\sin z-\epsilon^2t\cos^2 z$. On a compact time interval this tends uniformly to zero while $D=1/t+\epsilon\sin z$ stays away from zero for small $\epsilon$. Spatial variation alone supplies no uniform stability margin.
- **Two polarizations.** Replace the transverse block by $t[e^P(dx+Udy)^2+e^{-P}dy^2]$. The two costs in (1) now include $t e^{2P}(\partial_\pm U)^2$. Put $V=e^{-P}=4/(5+3\cos z)$ and $U=3\sin z/(5+3\cos z)$. Then $(U_z^2+V_z^2)/V^2=9/16$, so $\lambda=9t^2/32$ satisfies both null laws. Yet the first wave equation has residual $-P_{zz}+e^{2P}U_z^2=15/16$ at zero. A scalar compatibility relation can miss a change of direction in the two-dimensional field space.

## 3. From two incoming records to a prediction

Now work locally, with $D=0$ on a lifted characteristic rectangle. Set $t=t_0+r+s$, $z=z_0+r-s$, $t_0>0$, $r,s\ge0$. Take $a=P_r$, $b=P_s$. The complete equations reduce to

$$
a_s=b_r=-(a+b)/(2t),\qquad
\lambda_r=t a^2,\quad \lambda_s=t b^2 .\tag{4}
$$

Prescribe $a(r,0)$ and $b(0,s)$ and both corner values $P_0,\lambda_0$. To solve, set $X=\sqrt t\,a$, $Y=-\sqrt t\,b$. Then $X_s=Y/(2t)$ and $Y_r=X/(2t)$. Integrate each equation from its incoming edge and iterate. On a finite rectangle the $n$-fold integral operator has sup bound $[(r+s)/(2t_0)]^n/n!$ on the subrectangle ending at $(r,s)$, by induction. The series gives existence and uniqueness. Smooth data give smooth solutions by differentiating the integral equations. Both one-forms $a\,dr+b\,ds$ and $ta^2dr+tb^2ds$ are closed by (4). Their integrals recover $P,\lambda$ from the corner along either route. Conversely differentiation returns the prescribed data. Periodic extension needs the separate global condition of §2.

**Sharp slope bound.** For uniform errors at most $\epsilon$ on both incoming slopes, $|\delta a|,|\delta b|\le\epsilon$ everywhere. The integral kernels for $X,Y$ are positive. Both absolute differences are bounded by $\epsilon\sqrt t$, the exact solution with this upper envelope prescribed at both edges. If both slopes are bounded by $M$ for one solution and $N$ for the other, path integration gives

$$
|\delta P|\le|\delta P_0|+\epsilon(r+s),\qquad
|\delta\lambda|\le|\delta\lambda_0|
 +(M+N)\epsilon(t^2-t_0^2)/2 .
$$

Taking $P=c(z-z_0)$ and changing $c\ge0$ to $c+\epsilon$ attains the slope and $\lambda$ bounds with identical corners. This example is local. Finite sampling needs additional interpolation bounds. The estimates propagate errors **within** the field law, distinct from inferring it from approximate constraints.

**Reverse cost test.** Given $D=0$, suppose $C^2$ costs $\lambda_r=F(t,a)$ and $\lambda_s=H(t,b)$ have minima zero at zero slope. Demand compatibility for every solution. The corner slopes are arbitrary, so
$F_t-H_t=(a+b)(F_a-H_b)/(2t)$.
Mixed differentiation in $a,b$ forces $F_{aa}=H_{bb}$ independently of both slopes. The minima imply $F=k(t)a^2$, $H=k(t)b^2$. Substitution gives $k'=k/t$, hence $k=ct$ with $c\ge0$. This fixes the shape. The normalization $c=1$ in (1) still uses the metric null law. This converse assumes the evolution it tests.

## 4. What even all jets on one incoming cut can miss

For an independent vacuum control use the exact [Brinkmann wave](SOLUTIONS.md) with $H=B(u)(x^2-y^2)$. Choose a smooth nonnegative function $f$ compactly supported inside $(0,1)$ with integral one. In fixed units set

$$
X(u)=1+\int_{-\infty}^u(u-v)f(v)\,dv,\qquad B=X''/X .
$$

Here $X\ge1$. The metric agrees with flat space on the whole past half-space $u\le0$, including every jet at $u=0$. A transversely separated pair of geodesics with initial $x$ separation one and zero relative velocity has separation $X$ because $X''=BX$ in affine parameter $u$. After the pulse the relative velocity is one, versus zero in the flat control. A second solution $X(u)\int_0^u X(v)^{-2}dv$ gives unit Wronskian and an invertible transfer once the profile is supplied.

This illustrates [plane-wave velocity memory](https://arxiv.org/abs/1704.05997). The null cut is not a spacelike Cauchy surface. No failure of the Einstein initial-value problem is implied. The exact checks cover local algebra and the transfer identities. The interval, positivity and uniqueness arguments above are analytic proofs.
