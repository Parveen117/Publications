# EFE-16D · A complementary clock test for free fall in arbitrary smooth spacetime

[Research map](PATHS.md) · [Directional equality seam](SEAM.md) · [Frame table](COMPASS.md) · [Exact checks](clocks.py)

There is a second, operational meaning of a seam. Compare equal and opposite clock displacements from a trial worldline. Ask whether the **first signed response** vanishes. This selects precisely timelike geodesics, without assuming a field equation. The **second response** can remain nonzero and measures tidal curvature in a nonrotating frame. We also exhibit two ways an exact equality check at finite spacing can fail, even in vacuum.

This experiment differs from comparing the two symmetry-axis lengths of EFE-16A–C. It requires a spacetime metric and a prescription for coordinating clocks. It cannot supply either from uncalibrated readings.

## 1. Two positive readings on a cut

Take a smooth unit timelike path $\gamma(\tau)$ with tangent $U$, acceleration $a=\nabla_U U$ and a marked spatial unit field $e\perp U$. Use the [EFE-1](TRANSLATION.md) sign convention. In a small normal tube define

$$
X(\tau,s)=\exp_{\gamma(\tau)}(s e(\tau)),\qquad
J=\partial_\tau X,\qquad L(s)=\sqrt{-g(J,J)} .
$$

At fixed $\tau$ the coordinates $s=\pm h$ are at opposite proper distances. $L(s)$ compares the proper time rate on the fixed-$s$ trajectory with central proper time, using this simultaneity convention. The side clocks can require support. Light propagation delays and raw reception frequencies must be modeled separately. Use $L(0)=1$. In EMK coefficients $L^2=-\tau_{\rm tr}(E_J^2)$ with the normalized real trace. The swap exchanges $L(+h)$ and $L(-h)$.

**First and second coefficients.** Decompose $\nabla_U e=a_e U+\omega$, $a_e=g(a,e)$, with spatial $\omega\perp e$. Fermi–Walker axes have $\omega=0$. Along the normal geodesic, writing primes for covariant derivatives in $s$, the variation field is Jacobi with

$$
J(0)=U,\quad J'(0)=\nabla_U e,\quad J''(0)=-R(U,e)e .
$$

These follow by commuting the two variation derivatives, using torsion freedom and the curvature commutator. Twice differentiating the norm gives

$$
\boxed{L'(0)=a_e,\qquad L''(0)=R(U,e,U,e)-|\omega|^2.}
$$

In particular the $a_e^2$ contribution cancels when taking the rate instead of its square. The first coefficient is independent of rotation. The second needs zero or calibrated rotation.

**Free-fall equivalence.** Impose $[h]\big(L(h)-L(-h)\big)=0$ for three spanning spatial axes at every event on the path. In [EFE-3](CALCULUS.md) this is a signed jet coefficient. Since $a$ is spatial these conditions are equivalent to $a=0$. With a starting event and unit timelike tangent they select the locally unique geodesic by the geodesic ODE. One direction alone misses two components. At a single event this tests only instantaneous acceleration. The same path may have nonzero $[h^2]\big(L(h)+L(-h)-2\big)$, giving a tidal effect with opposite sign in the Jacobi acceleration.

## 2. A finite design for the exact coefficients

For each unit observer $U$ the second coefficients with calibrated rotation give the quadratic form $e\mapsto R(U,e,U,e)$. Its symmetric bilinear extension in the two spatial slots is recovered by polarization. Repeating spatial directions within the same rest space gives at most six independent scalars.

**Five observer velocities are necessary for arbitrary algebraic curvature.** For four independent velocities use them as a basis, which need not be orthogonal. By antisymmetry, knowing the full form on each rest space also gives it on the entire tangent space by projection. The available components are $R_{ijik}$ in that basis. They miss the three disjoint-pair entries, of which two are independent after Bianchi. Thus the rank is 18. The rank cannot increase on a dependent tuple since all larger minors vanish on the dense set of independent tuples and depend continuously on the velocities. This argument uses all possible axes for each velocity and no prior vacuum constraint.

**Five suffice with four directions each.** Use frames **1, 2, 3, 6, 7** of the [EFE-12 table](COMPASS.md), with columns $U,e_1,e_2,e_3$. For each take $e_1,e_2,e_3,(3e_1+4e_2)/5$. The first three odd coefficients determine $a$. The fourth must equal $(3a_1+4a_2)/5$. For the even coefficients use the EFE-12 bivector packing with rows $m(U,e)$ instead of spatial pairs. The resulting $20\times20$ matrix $M$ has determinant

$$
\frac{50794447250287206853435350246214781108224}
{241551110328374878585338592529296875}\ne0 .
$$

Thus $M^{-1}y$ returns all components. Substitution returns every input. The dimensions make twenty directional tidal scalars minimal in this linear channel. We chose this design by testing frame subsets, without optimizing over all possible designs. The [program](clocks.py) verifies the inverse on every basis component. A constant sectional curvature of one gives twenty readings of $-1$, as the observer is timelike. The first-order acceleration coefficients and second-order curvature coefficients are different data. Twenty is a count of directional jets, **not a number of individual clock samples**.

This scheme and the seven spatial triads in EFE-12 have different data types and redundancy. Here a general set of twenty scalar errors has no spare consistency equation for curvature. For common absolute error at most $\delta$ on each second coefficient, the largest sharp coordinate radius in the given packing is $\|M^{-1}\|_\infty\delta\approx26.51377\delta$. Choose error signs matching a row of the inverse for attainment. The record gives the rational row sums.

## 3. What finite readings can certify

Take exact $h>0$, matched units and absolute error at most $\epsilon$ on each side rate. For $|L'''|\le M_3$ and $|L^{(4)}|\le M_4$ throughout the interval, Taylor's theorem gives

$$
\begin{aligned}
\left|\frac{\widehat L(h)-\widehat L(-h)}{2h}-a_e\right|
&\le\epsilon/h+M_3h^2/6,\\
\left|\frac{\widehat L(h)+\widehat L(-h)-2}{h^2}-L''(0)\right|
&\le2\epsilon/h^2+M_4h^2/12 .
\end{aligned}
$$

Opposite errors maximize the first noise term. Equal errors maximize the second. The program checks the cubic and quartic extremizers separately for these scalar estimates. An interval excluding zero rejects geodesic motion. An interval including zero leaves it possible. Unknown central normalization, uncertain distances, angular error and estimated rotation need additional budgets.

## 4. Exact finite equality is neither necessary nor sufficient

Use a local Brinkmann vacuum
$g=-2\,du\,dv+dx^2+dy^2+H(x,y)du^2$
with $H$ harmonic and $H(0,0)=0$. Direct contraction gives just $\mathrm{Ric}_{uu}=-(H_{xx}+H_{yy})/2$. The line $x=y=0,\ u=\tau,\ v=\tau/2$ has transverse acceleration $-\nabla H(0)/2$. At its origin choose Fermi–Walker axes momentarily equal to $\partial_x,\partial_y,\partial_u-\partial_v/2$.

**A geodesic that fails exact finite equality.** With $H=x^3-3xy^2$ the central line is geodesic and $L(\pm h)^2=1\mp h^3$ on the first axis. The leading odd response vanishes even though the two readings differ.

**An accelerated line that passes any prescribed finite set of opposite transverse comparisons at an event.** Prescribe nonzero complex displacements $\zeta_j=h_j e^{i\theta_j}$ with $h_j>0$. For real $a\ne0$ define

$$
P(\zeta)=-a\zeta^2\prod_j\left(1-\frac{\zeta^2}{\zeta_j^2}\right)^2,\qquad
H(x,y)=\Re P'(x+i y).
$$

The harmonic function has $H_x(0)=-2a$, $H_y(0)=0$, so the central acceleration is $a\partial_x$. For an axis with angle $\theta$ set $\mu=a\cos\theta$, $H_\theta(s)=H(s\cos\theta,s\sin\theta)$ and $I(s)=\int_0^s H_\theta(w)\,dw$. On its transverse radial geodesic the variation field has

$$
J^u=1+\mu s,\qquad J^v=(1-\mu s)/2+\mu I(s),\qquad J^x=J^y=0 .
$$

Indeed at the center $\nabla_U e=\mu U$ gives initial coordinate derivatives $(\mu,-\mu/2,0,0)$ by the Brinkmann connection. Radial $u$ is constant on the unvaried ray. Varying its affine equation gives $(J^u)''=0$. The transverse accelerations are quadratic in the radial $u$ velocity, so their variation is zero. Vary the conserved radial momentum $H u'-v'$ to obtain $H_\theta(J^u)'-(J^v)'=\mu/2$. Integration gives the claimed field.

At both signed endpoints of every selected ray, $H_\theta=I=0$ because $P$ and $P'$ vanish there and $I(s)=\Re[e^{-i\theta}P(se^{i\theta})]$. Hence

$$
L(+h_j)^2=L(-h_j)^2=1-\mu^2 h_j^2 .
$$

On the third, longitudinal axis the isometry $(u,v)\mapsto(-u,-v)$ reverses both the central tangent and this axis at the origin. Its initial Jacobi derivative is zero. Uniqueness therefore gives equal rates on its two sides as well. Choose $|a|$ sufficiently small for the finite set of segments to remain in a valid timelike clock tube, by continuity from flat space. Thus even all three axis comparisons can give exact equality in an accelerated experiment. This construction concerns finite **pair differences at one event**. It makes no assertion of equal full records or equality at every time.

## Comparisons

The rate expansion agrees with [proper reference frame calculations](https://doi.org/10.1007/s10714-022-02983-8) and the [gravitational clock compass](https://arxiv.org/abs/1805.10673). The local [Brinkmann wave](SOLUTIONS.md) is a conventional vacuum family. The present comparison fixes the complementary clock protocol, a rational design for its coefficients and explicit finite-spacing failures. No new force or hardware sensitivity is inferred.
