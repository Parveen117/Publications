# Five shape scores and an averaged vacuum continuation test

[Overview](README.md) · [Earlier nine-direction test](EINSTEIN.md) · [Proof dependencies](SOURCES.md) · [Exact controls](continuation.py)

Two histories can share all five directional shape rates and have different
volume rates. [H26, equations 8–9](../native-local-shape-tomography/THEOREM.md)
isolates this loss. [H27, equations 4–5](../native-two-channel-metric-reconstruction/THEOREM.md)
restores the missing scalar at an instant. Here the target is different.
We bound its **accumulated contribution near the tip** by using the vacuum
equations over an interval.

Keep every geometric hypothesis of [E0](EINSTEIN.md) from Truth Mines
[#993](https://github.com/tomato414941/truth-mines/pull/993), including
maximality of the original development, a smooth controlled finite strip at
each positive distance from the tip and the specified lateral condition.
The lapse, shift and three-metric are $n,\beta,q$, and the future unit
normal is $T=n^{-1}(\partial_t-\beta^i\partial_i)$. Use
$\Lambda^{-1}\le n\le\Lambda$ and $\Lambda^{-1}I\le q\le\Lambda I$.
Set $B(X,Y)=g(\nabla_X T,Y)$ on spatial vectors, $b=\operatorname{tr}_q B$,
$S=B-bq/3$, and $a=\nabla_T T=\operatorname{grad}_q\log n$.
Thus the squared norm tested in E0 is

$$
N^2=|a|^2+|S|^2+b^2/3.
$$

All spatial tensor norms use $q$ and $\Delta_q=\operatorname{div}_q\operatorname{grad}_q$. In the synchronous case $n=1,\beta=0$,
only the five shape scores below and the E0 window bounds are needed for
the criterion. The extension to other charts specifies extra inputs.

## G1. A calibrated shear measurement

The H26 symbol is
$V=h(\det q)^{-1/2}(\omega^\top q^{-1}\omega)^{-3/2}$.
Hold the calibration $h$ and the rod covector $\omega$ fixed during
differentiation. For $H$ a metric variation write $A=q^{-1/2}Hq^{-1/2}$,
$\nu=q^{-1/2}\omega/|q^{-1/2}\omega|$. Differentiating the determinant and
inverse gives $\delta\log V=(3\nu^\top A\nu-\operatorname{tr}A)/2$.
Supply the normal variation $H=(\partial_t q-\mathcal L_\beta q)/n=2B$,
the last equality following from the definition of $B$ and the induced Lie
derivative on spatial vectors. In the orthonormal frame the score becomes

$$
\sigma(\nu)=3\nu^\top S\nu .
$$

This uses the algebraic symbol response. Its identification with observations
requires the calibrated probe model, the normal variation and a matched frame.
The high-frequency construction of H26 in its selected Gaussian model is
not asserted as a detector law on an arbitrary vacuum spacetime.

Use $e_1,e_2,(e_1+e_2)/\sqrt2,(e_1+e_3)/\sqrt2,(e_2+e_3)/\sqrt2$.
Write the corresponding scores as $x,y,z,u,v$. The entries of $3S$ are

$$
(3S_{11},3S_{22},3S_{33})=(x,y,-x-y),\qquad
(3S_{12},3S_{13},3S_{23})=(z-(x+y)/2,u+y/2,v+x/2).
$$

This is polarization with trace zero. If every absolute error is at most
$\delta$, the squared norm error of the tensor is at most

$$
\|\widehat S-S\|^2 \le
\frac{6+2(4+9/4+9/4)}9\delta^2=\frac{23}{9}\delta^2 .
$$

Indeed the diagonal error magnitudes before division are bounded by
$(1,1,2)\delta$ and the cross errors by $(2,3/2,3/2)\delta$.
The pattern $(1,1,-1,1,1)\delta$ attains all bounds simultaneously.
Define $S^+=\|\widehat S\|+\sqrt{23}\delta/3$. Independent errors in the
frame or calibration must be accounted for in the score budget.

**Pointwise alternative.** If an independent value of the intrinsic scalar
curvature $R_q$ is supplied, contraction of the Gauss equation in vacuum gives
$R_q+b^2-|B|^2=0$. Since $|B|^2=|S|^2+b^2/3$,

$$
b^2=\tfrac32(|S|^2-R_q),\qquad
N^2=|a|^2+\tfrac32|S|^2-\tfrac12 R_q .
$$

Inconsistent exact data with $R_q>|S|^2$ must be rejected. Neither the
scalar-curvature reading nor the sign of $b$ enters the following argument.

## G2. A shell criterion

Put $\tau=-t$, $s=\log(R/\tau)$ and take all spatial suprema on $|x|\le\tau$.
For an ADM chart assume the one-sided coordinate bound
$\operatorname{div}_{x}\beta\le\gamma/\tau$ for some $0\le\gamma<3$.
Define

$$
F(s)=\tau^2\sup_x \left((S^+)^2+|\Delta_q n/n|\right),\quad
f_j=\int_j^{j+1}F(s)\,ds,\quad
g_j=\int_j^{j+1}\tau^2\sup_x|a|^2\,ds .
$$

**Theorem.** If the budgets are measurable, finite on bounded intervals and

$$
\lim_{k\to\infty}\frac1k\sum_{j=0}^{k-1}(f_j^2+g_j)=0 ,
$$

then the logarithmic deformation average of E0 is zero. The cited
[Truth Mines continuation theorem](https://github.com/tomato414941/truth-mines/blob/7504cf5f5d12de253f828d1f1511073719a47cdf/TruthMines/VacuumShrinkingEndContinuation/Main.lean)
gives uniform convergence to one regular point of the original development.
In synchronous coordinates $\gamma=0$, $g_j=0$ and the lapse term in $F$
vanishes. The condition squares **shell integrals**. It allows arbitrarily
narrow peaks within individual shells. It still needs spatial coverage.

### Proof, step 1. The scalar equation along a normal

For $A(X)=\nabla_X T$, commute the covariant derivatives in
$\nabla_\mu(T^\nu\nabla_\nu T^\mu)$. This gives
$\operatorname{div}a=\operatorname{tr}(A^2)+T(\operatorname{div}T)+
\operatorname{Ric}(T,T)$. In a normal orthonormal frame the time output row of
$A$ vanishes, so $\operatorname{tr}(A^2)=|B|^2$ and $\operatorname{div}T=b$.
The acceleration formula follows by differentiating $T^\flat=-n\,dt$ and
restricting $dT^\flat(T,\cdot)$ to the spatial directions. Its divergence
is $(n\sqrt{\det q})^{-1}\partial_i(n\sqrt{\det q}\,a^i)=\Delta_q n/n$.
In vacuum this yields

$$
T b=\Delta_q n/n-|S|^2-b^2/3 .
$$

Follow the normal lines $dx/dt=-\beta$, oriented toward increasing $t$,
with proper parameter $d\ell=n\,dt$. Each point follows back to the base.
Indeed the defining function of the side is $t+|x|$. Its nonzero differential
is nonnegative on all future causal vectors there by the E0 side condition.
It is strictly positive on the interior timelike vector $T$, since otherwise
a small perturbation would give a negative value. Thus the backward normal
points inward. Smoothness on every closed finite strip permits continuation
of the line back to $-R$.

Let $J$ be the positive coordinate Jacobian of the flow from the base and
$v=(\sqrt{\det q}\,J)^{1/3}$ along that line. Differentiating the flow gives
$d\log J/dt=-\operatorname{div}_x\beta$. Along the same line
$d\log\sqrt{\det q}/dt=nb+\operatorname{div}_x\beta$ by the metric variation
in G1. Therefore with a prime denoting proper differentiation,

$$
3v'/v=b,\qquad 3v''/v=\Delta_q n/n-|S|^2 .
$$

For $\tau\le r\le R$ the determinant bounds and the integrated upper bound
on shift divergence give
$v(-r)/v(-\tau)\le\Lambda(r/\tau)^{\gamma/3}$, where the arguments label
coordinate time on this normal. The sign of the divergence bound matters.

### Step 2. A past integral controls the missing rate

Let $\alpha=1-\gamma/3>0$. If $s\ge\log 2$ the proper duration $D$ from
the base is at least $R/(2\Lambda)$. Compare the endpoint derivative $v'$
with its mean over this duration. Their absolute difference is bounded by
$\int|v''|\,d\ell$ by the fundamental theorem of calculus. Multiply the
result by $3\tau/v(-\tau)$. The endpoint difference term is bounded by
$3\tau[1+\Lambda(R/\tau)^{\gamma/3}]/D$. For the integral use
$d\ell\le\Lambda |dr|$, the ratio bound and $F(\log(R/r))/r^2$.
Taking the spatial supremum yields

$$
\tau\sup_x|b|\le
6\Lambda(1+\Lambda)e^{-\alpha s}
+\Lambda^2\int_0^s e^{-\alpha(s-u)}F(u)\,du .
$$

The kernel is the exact change of variables $u=\log(R/r)$ in
$\tau (r/\tau)^{\gamma/3}\,dr/r^2$ with reversed endpoints.
No initial expansion value has been assumed.

### Step 3. The tail and the continuation implication

On shell $j$ the convolution is bounded by
$f_j+\sum_{k<j}e^{-\alpha(j-k-1)}f_k$.
The nonnegative weights sum to $W=1+1/(1-e^{-\alpha})$.
Weighted Cauchy–Schwarz followed by summation over $j<k_0$ bounds the sum
of the squared shell maxima by $W^2\sum_{j<k_0} f_j^2$.
The initial exponential term has finite square integral. The compact initial
strip omitted in step 2 has finite contribution by smoothness. Thus the
logarithmic mean of $\tau^2\sup |b|^2$ vanishes. The same holds for the shear
because the arithmetic mean of $f_j$ is bounded by the square root of the
mean of $f_j^2$, and for acceleration by the hypothesis on $g_j$.
Add the three terms of $N^2$ and bound a final partial shell by the full
shell. This proves the E0 hypothesis without using its unknown threshold.

## G3. What ambiguity remains?

A pure trace tangent has all five scores zero. In flat spacetime, planar
slices have $B=0$ and expanding Milne slices have $B=q/\ell$ at proper time
$\ell>0$. For the latter, the future normal is the position vector divided by
$\ell$ on a timelike-radius hyperboloid, so every spatial derivative is the
tangent divided by $\ell$. Both have zero shear and acceleration but different
instantaneous $N$. Hence G2 does not invert H27's missing instantaneous
volume score. It bounds that score in the required average by using a
vacuum history and chart bounds. The nine-reading minimality in E1 concerned
arbitrary local jets measured by fixed linear scalars.

For example, in a regular synchronous Kasner patch with $T_0>R$ as in E5,
$|S|^2=2/[3(T_0+t)^2]$. In the absence of observation error, $F(s)$ is
bounded by $2R^2e^{-2s}/[3(T_0-R)^2]$, so the shell criterion holds.
No finite collection of shells proves the tail condition. The argument does
not infer existence of an admissible chart from arbitrary initial data.
