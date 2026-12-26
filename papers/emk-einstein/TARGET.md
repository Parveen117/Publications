# EFE-8 · Does the tagged EMK response predict the kinetic law?

[Overview](README.md) · [R12 translation](TRANSLATION.md) · [Winding sector](STRANDS.md) · [Exact checks](target.py)

Consider the following **candidate matter law** for a circle-valued phase $\phi$ and an unwrapped response $\psi$ in signature $(-+++)$.

$$
S_m=-\int D_T(\psi)(|d\phi|_g^2+|d\psi|_g^2)\,dV_g,\qquad
\boxed{D_T(\psi)=D_0\cosh^2(\sqrt{b_T}\,\psi/p_0)}. \tag{1}
$$

Here $D_0,p_0>0$ and $b_T\ge0$ are set by the target calibration. The shape follows from the tagged R12–R13 experiment **if** one universal conversion turns its infinitesimal response cost into the kinetic quadratic form. That hypothesis is testable. We formulated this comparison after seeing [EFE-7](STRANDS.md). The deduction of (1) uses no Einstein equation or fit to its solution. These are theoretical comparisons with no prospective data.

**Result.** Using the R12 metric on the space of field values and using it for the physical transverse geometry are different proposals. In this winding sector with positive response curvature parameter $b$ and nonzero winding, they cannot both hold over a neighborhood. Even when the target scale is unknown, two off-seam kinetic readings suffice to test the incompatibility under exact geometric calibration.

## 1. From a local contrast to an action

Write $(U,V)$ for **target** coordinates. In the fixed chart of [R12 §5, (13)–(16)](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/OBSERVER_METRIC_FOUNDATION_R12.md) the moves are $I\pm c_s V N$ with $N=E_{31}$ and $N^2=0$. Retain the two branch labels with equal probabilities. For continuation $0<r<1$ and terminal score pairing $Q_0=\mathrm{diag}(1,1,1,0)$, the completed information pairing satisfies

$$
M=Q_0+\frac{r c_s^2 V^2}{1-r}N^\top M N.
$$

The correction map squares to zero. Restricting the unique solution to the first two modes gives

$$
h=(1+b_T V^2)dU^2+dV^2,\qquad b_T=\frac{r c_s^2}{1-r}.
$$

These are local contrasts anchored at zero displacement at each base point. They specify a smooth metric on the chosen chart. A single global family of sufficient statistics does not follow.

**Matched experiment.** [R13 §§6–8, (17)–(23)](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/COMPLEMENT_MEMORY_NOISE_R13.md) uses two balanced outcomes with probabilities $1/2$ and local derivatives $\pm1/2$, giving unit score per response mode. For the monitored rotation $r=\cos^2\theta$, choose $c_s=\sin\theta$ in native units. Then $b_T=r$. If target length is restored by scaling both chart coordinates by $\ell_T$, the coefficient in those units is $r/\ell_T^2$, with the constant metric normalization absorbed in the conversion. Erasing the tags **before** forming the anchored score removes the entire quadratic increment. Under this alternative preparation the proposed law would have $b_T=0$. Discarding data after the fact has no demonstrated effect on physical matter.

**Added postulate.** At every field value, require the symmetric two-derivative target bilinear $H$ to satisfy $H(X,X)=\zeta h(X,X)$ for every target displacement $X$, with the **same** $\zeta>0$ throughout the chart. Polarization on $X+Y$ and $X-Y$ fixes $H(X,Y)=\zeta h(X,Y)$. Choose minimal metric contraction on spacetime, with no potential, curvature coupling or other derivative terms. Neither the polarization identity nor the meter experiment demands that nature choose this action. If $\zeta$ is allowed to depend on $V$, even this restricted shape ceases to be unique.

Set $s_T(V)=\int_0^V(1+b_T y^2)^{-1/2}dy$. For $b_T>0$ the inverse is $V=\sinh(\sqrt{b_T}s_T)/\sqrt{b_T}$. For $b_T=0$ use $V=s_T$. Thus

$$
h=\cosh^2(\sqrt{b_T}s_T)(dU^2+ds_T^2).
$$

Choose a target identification $U\sim U+L_T$ and one cycle of the marked phase per period. With $\phi=p_0U$, $\psi=p_0s_T$, $p_0=2\pi/L_T$, the pullback gives (1) with $D_0=\zeta/p_0^2$ in this action convention. The common scaling of the two conformal coordinates preserves equal kinetic weights. The period, the map to physical field units and the value of $D_0$ from the seam cost are independent inputs. Local response data alone leave $p_0$ open. From the kinetic profile alone one can recover $D_T''(0)/(2D_0)=b_T/p_0^2$, without separating $b_T$ from $p_0$.

The [R14 log-contrast Hessian, §8](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/NATIVE_SOURCE_FOUNDATION_R14.md) yields $4\,d\theta^2$ for a regular normalized binary phase experiment. It does not fix $\zeta$, the length scale or the global field identification. The [R14 scope correction](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/R14_SCOPE_CORRECTION.md) applies.

## 2. A fixed law and several possible windings

Use EFE-7's direct product with $g_S=A(v)^2du^2+dv^2$, physical period $L$, $A(0)=1$, $A'(0)=0$ and $A>0$. Define $w'=1/A$, $w(0)=0$, $\phi=pu$, $\psi=pw$, $p=2\pi m/L$. Keep the target parameters in (1) fixed as $m$ changes. Define

$$
C=2\kappa D_0 p^2,\qquad a=b_T p^2/p_0^2,\qquad F(w)=\cosh^2(\sqrt a\, w).
$$

Here $a,C$ have dimensions of inverse physical length squared. The two gradients have equal squared length $p^2/A^2$ and are orthogonal. Metric variation at fixed fields yields $T=-2D_0p^2 F(w)g_L/A^2$. The $\phi$ equation holds by translation invariance. Both sides of $\nabla_i(D_T\nabla^i\psi)=D_T^\prime(|d\phi|^2+|d\psi|^2)/2$ equal $D_T'(\psi)p^2/A^2$, as in EFE-7 §D. The complete field system on this ansatz is therefore

$$
K_L=\Lambda,\qquad A''=-\Lambda A-C F(w)/A,\qquad w'=1/A. \tag{2}
$$

Conversely any positive solution of (2) with these initial data restores the original scalar and metric equations with the specified fields. This reverse check uses the full stress and both scalar variations. The analytic local solution has $A$ even and $w$ odd by uniqueness. Write $b=A''(0)=-\Lambda-C$ and $K_S=-A''/A$. Two differentiations give

$$
K_S''(0)=2C(a-b),\qquad A^{(4)}(0)=b^2+2C(b-a). \tag{3}
$$

Given $K_L$ and $b$, recover $C=-K_L-b$. If $C>0$, recover $a=b+K_S''(0)/(2C)$. Negative $a$ or $C$ excludes (1) under the stated assumptions. These observations do not recover the sign of $m$. At $m=0$ the stress vanishes and the metric cannot identify the target law.

**Fixed-law test.** At fixed $L,\kappa,\Lambda$ and fixed target preparation, replacing $m$ by $jm$ multiplies both $a$ and $C$ by $j^2$. Then $b$ changes to $b-(j^2-1)C$. A match $a=b$ at one nonzero winding does not generally persist. Resetting $p_0=|p|$ at every winding would silently change the theory. In the matched example below, doubling $m$ changes $(a,C,b)$ from $(1/8,1/4,1/8)$ to $(1/2,1,-5/8)$. The second solution is still locally regular. Its negative $b$ already contradicts interpreting its geometry as the positive R12 warp.

## 3. Matched comparison in proper distance

Suppose independent inputs give $a=b>0$, $C>0$. For example, take $b_T=b$ in aligned units and $|p|=p_0$. Equation (3) gives $K_S''(0)=0$, $A^{(4)}(0)=b^2$. EFE-7's constant pair gives $-2bC$ and $b(b+2C)$. The physical R12 profile gives $4b^2$ and $-3b^2$. In particular the same seam curvature permits three different responses.

**Finite bound.** Put $y(w)=\log A(v(w))$ and $y_0(w)=\log\cosh(\sqrt b\,w)$. Since $dv/dw=A$, the equation for $\delta=y-y_0$ is

$$
\frac{d^2\delta}{dw^2}
=(b+C)(e^{2y}-e^{2y_0})+
 b\big(\cosh^2(\sqrt b\,w)-\operatorname{sech}^2(\sqrt b\,w)\big).
$$

Both initial data vanish. The exponential difference equals $\delta$ times a positive continuous divided difference. On any compact interval of existence, integrating twice yields a Volterra equation with nonnegative kernel and strictly positive forcing for $w>0$. Iteration converges by the iterated-integral factorial bound and gives $\delta>0$. Hence $F(w)/A^2=e^{-2\delta}<1$ away from the seam. Equation (2) now bounds $bA\le A''\le(b+C)A$. Comparison with the corresponding hyperbolic cosines gives global continuation in $v$ with positive $A$ and

$$
A(v)^2-(1+bv^2)\ \ge\ \cosh^2(\sqrt b\,v)-1-bv^2\ \ge\ b^2v^4/3 .
$$

These bounds refer to the mathematical solution with the target continued over its full range. The physical interpretation requires a calibrated chart covering the interval. The first nonzero term of $\delta$ is $b^2w^4/6$, so $K_S^{(4)}(0)=-8Cb^2$ even though its second derivative vanishes.

## 4. Can recalibrating the target rescue the full quadratic spacetime profile?

**Two-distance theorem.** Fix $b,C>0$, and suppose independent measurements prescribe $A_R^2=1+bv^2$ on the interval, including the measured conformal coordinate $w_R=\operatorname{arsinh}(\sqrt b\,v)/\sqrt b$. Let $F=D/D_0$ be measured in the same marked field units. No fixed $a\ge0$ in (1) can agree with the required kinetic ratios at two distinct positive distances.

**Proof.** Put $s=bv^2$, $x=\operatorname{arsinh}\sqrt s$, $d=b/C$ and $\lambda=\sqrt{a/b}$. On the proposed profile $K_S=-b/(1+s)^2$. Solving the longitudinal Einstein equation for the kinetic ratio, as in EFE-7 §D, gives

$$
F_{\rm req}=(1+d)(1+s)-d/(1+s),\qquad F_T=\cosh^2(\lambda x).
$$

Consequently

$$
H_{\rm req}=\frac{F_{\rm req}-1}{s}=1+d+\frac d{1+s},
\qquad H_T=\frac{F_T-1}{s}=\frac{\sinh^2(\lambda x)}{\sinh^2 x}.
$$

The first function strictly decreases and exceeds one. For $0\le\lambda\le1$, $H_T\le1$. For $\lambda>1$, $H_T$ strictly increases since its logarithmic derivative in $x$ is $2(\lambda\coth(\lambda x)-\coth x)>0$. Indeed $z\coth z$ increases for $z>0$ because $\sinh z\cosh z-z$ vanishes at zero and has derivative $2\sinh^2z>0$. Thus at most one distinct positive distance can match. One point alone can always be fitted if the target scale is free, since $\lambda=\operatorname{arsinh}\sqrt{F_{\rm req}-1}/x$ works there. ∎

There is also a local trap. Setting $a=b+2b^2/C$ reproduces the fourth derivative of $A_R$ in (3). It still fails this two-distance criterion. Independently retuning $a$ at each point or admitting a free state-dependent factor $\zeta$ removes the test. This result constrains the stated identifications and matter law. It does not exclude the Einstein equations or invalidate R12's observation experiment.

**Error budget.** Let $0<s_1<s_2$ be fixed and $\Delta=d[(1+s_1)^{-1}-(1+s_2)^{-1}]$. For $\lambda>1$, monotonicity implies $\sum_i |F_T(s_i)-F_{\rm req}(s_i)|/s_i\ge\Delta$. For $\lambda\le1$ the first normalized discrepancy alone exceeds $\Delta$. If each reported ratio is within $\epsilon$ of both hypotheses, the same sum is at most $2\epsilon(1/s_1+1/s_2)$. The two sets of reports are disjoint whenever

$$
\boxed{\epsilon<\frac{\Delta}{2(1/s_1+1/s_2)}} .
$$

This sufficient bound permits arbitrary correlation between the two ratio errors. Include the common denominator uncertainty in each ratio budget. It assumes calibrated $b,C$, distances, winding and the proposed profile, including its local curvatures. Two circumference readings by themselves cannot establish that profile. Uncertainty in these inputs needs separate propagation. A report can miss both sets.

## 5. Exact comparison in the EFE-7 units

Choose $r=1/8$, $c_s^2=7/8$ in the matched binary protocol, with unit target length. This yields the same $b_T=1/8$ as EFE-7's distinct R12 example $r=1/3$, $c_s=1/2$. Choose $L_T=L=4\pi$, $m=1$, $p_0=p=1/2$, $D_0=1/2$, $\kappa=1$, $\Lambda=-3/8$. Then $b=a=1/8$, $C=1/4$. The following table **conditions on** the R12 spacetime profile to compare the kinetic ratios at identical field values. The last column instead gives the metric derivative predicted when the corresponding coupled system is solved.

| Kinetic rule | $F$ at $\psi=pw_R(2)$ | $F$ at $\psi=pw_R(4)$ | $A^{(4)}(0)$ |
|---|---:|---:|---:|
| Constant, also from the tag-erased contrast under the same postulate | 1 | 1 | $5/64$ |
| Tagged target (1) with $a=b$ | $3/2$ | 3 | $1/64$ |
| Inverse coupling required by the R12 profile | $23/12$ | $13/3$ | $-3/64$ |

At $v=2$ alone the matched and inverse ratios differ by $5/12$. Common absolute ratio error below $5/24$ separates them **if the match is fixed in advance**. With a free fixed target scale and two distances, $s_1=1/2$, $s_2=2$, $\Delta=1/6$. The sufficient radius is then $1/30$. These are synthetic predictions. A measurement would need independent access to the kinetic response and the geometry, with the same field normalization throughout.

[Exact replay](target.py) checks the rational and symbolic identities, a wrong-order tag-averaging control, the field variations, derivative inversion, winding dependence and separation arithmetic. Positivity and uniqueness on continuous intervals use the written arguments.
