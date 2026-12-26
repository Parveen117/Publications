# EFE-16C · Can a free-fall zero keep moving forever?

[Local seam criterion](SEAM.md) · [Evolution and assumptions](EVOLUTION.md) · [Exact checks](persistence.py)

**Result.** In a smooth, spatially inhomogeneous polarized vacuum on the full expanding Gowdy cylinder, a marked equal-length seam followed in free fall for all future areal times must remain at a fixed spatial coordinate. Such a path exists exactly at a reflection axis where the signed length contrast is odd. A finite test below can exclude a proposed fast track using a single initial field profile and its velocity.

## 1. Hypotheses and local consequence

Use the polarized branch $r=0$ of [EFE-16A/B](SEAM.md), with $s=P$ of [EFE-15](EVOLUTION.md). Let $z$ have period $2\pi$, $t\ge t_0>0$, and let $\lambda$ also be periodic in $z$. In fixed units the metric and field equations are

$$
\begin{aligned}
g&=A(-dt^2+dz^2)+t(e^s dx^2+e^{-s}dy^2),\qquad
 A=e^{\lambda/2}/\sqrt t,\\
s_{tt}+s_t/t-s_{zz}&=0,\qquad
\lambda_t=t(s_t^2+s_z^2),\qquad \lambda_z=2t s_t s_z .
\end{aligned}
$$

The transverse cycles have fixed markings. The seam condition $s=0$ compares their lengths. Take $x,y$ constant on the observer path and write a lift as $z=Z(t)$, with $v=Z'$, $d=1-v^2>0$. A path staying on the seam has $s_t=-v q$ there, $q=s_z$. The free-fall equation in this parameter gives

$$
4v'=-d[\lambda_z+v(\lambda_t-1/t)]
    =vd[1/t+t d q^2].
$$

No division by $q$ occurs. By uniqueness either $v$ vanishes identically or it has fixed nonzero sign. In the latter case

$$
\frac{d}{dt}\log\frac{|v|}{\sqrt{1-v^2}}
=\frac{1/t+t d q^2}{4}\ge\frac1{4t}.
$$

Hence $|v|/\sqrt d$ grows at least by the factor $(t/t_0)^{1/4}$ and $v\to\pm1$. This compares the coordinate track to the characteristic directions. It implies no local speed above light.

## 2. Two traveling profiles and a conserved balance

Write $m(t)$ for the spatial mean of $s$ and $V=\sqrt t(s-m)$. Then $m=a+b\log t$, and $V$ has zero mean and satisfies

$$
V_{tt}-V_{zz}=-V/(4t^2),\qquad
E(t)=\tfrac12\int_{S^1}(V_t^2+V_z^2+V^2/(4t^2))\,dz .
$$

By integration by parts and the circle Poincaré inequality $\|V\|_2\le\|V_z\|_2$,

$$
-E/(2t^3)\le E'=-\int_{S^1}V^2/(4t^3)\,dz\le0 .
$$

In particular $E(t)\ge E(T)e^{-1/(4T^2)}$ for $t\ge T$. Also $\|V\|_\infty\le\sqrt{2\pi}\|V_z\|_2$ by integrating from a zero. A persistent zero thus forces $m=0$ since $a+b\log t=O(t^{-1/2})$ requires $a=b=0$.

The expanding free-wave asymptotics are classical, see [Ringström's account of Jurke's result and the inverse problem](https://doi.org/10.1088/0264-9381/22/9/012). Here is the needed estimate. On pairs of mean-zero functions take the norm $\|(f_z,h)\|_2$ of the state $(f,h)$. The ordinary wave group preserves this norm. Evolve the state $(V,V_t)$ backwards by the free group to a fixed origin. Its derivative has norm $\|V/(4t^2)\|_2\le\sqrt{2E(T)}/(4t^2)$ for $t\ge T$ by variation of constants. It therefore converges with tail $O(t^{-1})$. Evolving the limit freely gives periodic $H^1$ profiles $F,B$ such that

$$
V=F(z-t)+B(z+t)+O_{H^1}(1/t),\qquad
V_t=-F'(z-t)+B'(z+t)+O_{L^2}(1/t).
$$

The first error is uniformly small in space by the same mean-zero estimate. The metric supplies a crucial equality. Integrate $\lambda_z$ over one period to obtain

$$
0=\int t s_t s_z\,dz=\int V_t V_z\,dz,
\qquad\text{hence}\qquad
\|F'\|_2=\|B'\|_2 .
$$

The equality of the integrals uses periodicity of $V$ and $V^2$. The equality of the norms follows by passing to the free waves in the product. If either profile is constant, both are constant, forcing $E\to0$. The lower energy bound then gives $V\equiv0$.

## 3. Classification and converse

**Moving case.** Suppose $v\to+1$. On $[t,t+\pi]$ the phase $Z-t$ moves by $o(1)$ while $Z+t$ sweeps $2\pi+o(1)$. By uniform continuity of the profiles and the uniform remainder bound, the oscillation of $V$ on this track approaches $\max B-\min B$. A persistent zero implies $m=0$, so this oscillation must be zero. The preceding balance forces $s\equiv0$. Reflect $z$ for $v\to-1$. In fact this phase argument excludes any such nearly null track with $s(t,Z(t))=o(t^{-1/2})$ in a spatially varying solution, even without a geodesic assumption.

**Stationary case.** If $Z=z_0$, the periodic function $F(z_0-t)+B(z_0+t)$ tends to zero, so vanishes identically. Thus $B(y)=-F(2z_0-y)$ and the free wave is odd about $z_0$. The reflection-even part of $V$ solves the same linear equation, has zero mean and has energy tending to zero. The lower bound gives exact oddness. Conversely, $s(t,2z_0-z)=-s(t,z)$ gives $s=s_t=\lambda_z=0$ at $z_0$. The fixed path is a timelike geodesic after reparametrization. Oddness can equivalently be tested on $s$ and $s_t$ on one time slice, by uniqueness of the reflected wave problem. Two such axes separated by an irrational multiple of $\pi$ force invariance under a dense translation subgroup, hence $s\equiv0$.

**Controls.** An exact inhomogeneous example with stationary seams at $0,\pi$ is

$$
s=J_0(t)\sin z,\qquad
\lambda=\tfrac12t^2[J_0(t)^2+J_1(t)^2]-tJ_0(t)J_1(t)\sin^2 z ,
$$

where $J_j$ are Bessel functions. The geodesics persist even through zeros of $J_0$. For $s\equiv0$, $\lambda$ constant, every point is a zero and freely falling moving paths exist with $v^2/(1-v^2)=K\sqrt t$, $K>0$. They track no distinct equality axis.

## 4. A finite exclusion test

At one time $T$ define periodic profiles $F_T,B_T$ by

$$
F_T'=(V_z-V_t)/2,\qquad B_T'=(V_z+V_t)/2
$$

using the state at $T$ and choosing constants so $F_T+B_T=V(T,\cdot)$. Both slopes have the same norm $L$ by the momentum identity. For elapsed time $h\in[0,\pi]$ the free prediction is $F_T(z-h)+B_T(z+h)$. Integrating the source estimate of §2 only over this interval bounds the uniform displacement error by

$$
R_T=\frac{\sqrt{2\pi}\sqrt{2E(T)}\,\pi}{4T(T+\pi)} .
$$

Take a right-moving timelike track and let $\Delta=\pi-[Z(T+\pi)-Z(T)]$. The first phase sweeps length $\Delta$, so its oscillation is at most $L\sqrt\Delta$ by Cauchy–Schwarz. The second sweeps length $2\pi-\Delta$. Its observed oscillation falls short of its full oscillation by at most the variation on the omitted arc, also at most $L\sqrt\Delta$. Therefore

$$
\boxed{\sup_{T\le t\le T+\pi}\sqrt t\,|s(t,Z(t))-m(t)|
\ge \tfrac12\operatorname{osc} B_T-L\sqrt\Delta-R_T .}
$$

For $T=16$, take $m=m'=0$, $V(T,z)=\sin z$, $V_t(T,z)=0$. These data have zero momentum. Then $\operatorname{osc} B_T=1$, $L=\sqrt\pi/2$, $2E(T)=\pi(1+1/1024)$. At $\Delta\le1/64$ the right side exceeds $87/256>1/3$, using $\pi<4$. Even a track without the free-fall requirement cannot maintain a scaled error of $1/3$ or less. This example assumes calibrated continuous data. Any input uncertainty needs propagation into the bound, and when the mean is nonzero the displayed test concerns deviation from that mean.

The proof uses an expanding periodic cylinder with one polarization. Local moving seams, nonperiodic longitudinal data, unmarked axes, transverse velocities and the second polarization need separate analysis. The [Python certificate](persistence.py) checks local and finite identities. Convergence, interval bounds and the classification are proved above.
