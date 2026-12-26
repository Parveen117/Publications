# Einstein vacuum | From local null observations to continuation

[Overview](README.md) · [Exact checks](verify.py) · [Sources](SOURCES.md)

Two histories can have the same readings along all three axes yet differ in a mixed spatial derivative. Even complete local readings along a few paths can miss a concentration between the paths. We separate the two losses.

## E0. The external geometric theorem used here

Work in signature $(-,+,+,+)$. Keep **all** the hypotheses of Truth Mines
[#993](https://github.com/tomato414941/truth-mines/pull/993), in particular its
[admissible window](https://github.com/tomato414941/truth-mines/blob/7504cf5f5d12de253f828d1f1511073719a47cdf/TruthMines/VacuumShrinkingEndContinuation/Defs.lean)
in a smooth four-dimensional maximal globally hyperbolic vacuum development. The
shrinking chart has $-R\le t<0$, $|x|\le -t$, uniformly controlled lapse, shift
and spatial metric, an acausal base margin in the future of the initial surface,
causal lateral outflow and regular finite strips. Use its future unit slice normal
$T$, metric $G=g+2T^\flat\otimes T^\flat$, $A(X)=\nabla_XT$,
$N=|A|_G$ and $H(t)=\sup_{|x|\le-t} N(t,x)$. All tensor norms below are
Hilbert–Schmidt norms for $G$ unless specified.

The [external implication](https://github.com/tomato414941/truth-mines/blob/7504cf5f5d12de253f828d1f1511073719a47cdf/TruthMines/VacuumShrinkingEndContinuation/Main.lean)
`shrinking_vacuum_end_continuation` uses a constant $\epsilon_\Lambda>0$ determined by the chart bounds. If

$$
\limsup_{r\downarrow0}\frac{\int_r^R\tau H(-\tau)^2\,d\tau}{\log(R/r)}
<\epsilon_\Lambda^2,
$$

the cone converges uniformly to one regular point in the **original** development.
We give two sufficient routes to its hypothesis. We take that implication as an
input. A failed upper test is inconclusive. No choice of physical foliation is
derived from native curvature. The comparison with [H270](../native-winding-inertia/H270.md)
and [H273](../native-winding-inertia/H273.md) concerns lost signs and uncertainty.
Their endpoint data do not supply the differential readings below.

For a different test using H26 shape measurements across scales and the
vacuum equation for the volume rate, see [G1–G3](SHEAR.md).

## E1. Minimal number of fixed signed readings

Use an orthonormal frame $(T,e_1,e_2,e_3)$ at one event. Set
$a_i=g(A(T),e_i)$ and $B_{ij}=g(A(e_i),e_j)$. All outputs of $A$ are spatial
since $g(T,T)=-1$. For slice tangent fields $X,Y$, the skew part of $B$ is
$-g(T,[X,Y])=0$. Thus $N^2=|a|^2+\|B\|_F^2$.
For a spatial unit vector $u$, the normalized future null vector $k=T+u$ gives

$$
R(u)=g(\nabla_k T,k)=a\cdot u+u^\top B u .
$$

Here $R(u)$ denotes a reading, distinct from the base radius $R$.
Use the six signed axes and $u_{ij}=(3e_i+4e_j)/5$ for $i<j$.
Adding, subtracting and substituting into the quadratic expression gives

$$
a_i=\tfrac12(R(e_i)-R(-e_i)),\qquad B_{ii}=\tfrac12(R(e_i)+R(-e_i)),
$$

$$
B_{ij}=\frac{25R(u_{ij})-15a_i-20a_j-9B_{ii}-16B_{jj}}{24}.
$$

Nine suffice. Fewer fixed linear scalars have a nonzero kernel on this
nine-dimensional space. A kernel vector and zero have different norms. These
jets occur even locally in flat vacuum. In Minkowski space set
$s=t-ta\cdot x-x^\top Bx/2$ and normalize $-\operatorname{grad}_g s$.
Its gradient is timelike near zero. At zero the spatial components of the
derivative give exactly $a,B$, since normalization changes only the component
parallel to $T$ there. Thus even the norm requires nine in this class. This
count concerns arbitrary local jets and fixed signed linear measurements.

**Sharp error for this design.** For independent absolute reading errors at
most $\delta$, each pair gives $|\Delta a_i|+|\Delta B_{ii}|\le\delta$
by the half-sum and half-difference identity. For $0\le c\le1$ this bounds
$|c\Delta a_i+c^2\Delta B_{ii}|$ by $c\delta$. The mixed error is at most
$(25/24)(1+3/5+4/5)\delta=5\delta/2$. The reverse triangle inequality gives

$$
|\widehat N-N|\le\|(\Delta a,\Delta B)\|
\le\sqrt{3+6(5/2)^2}\,\delta=C\delta,\qquad C=9/\sqrt2 .
$$

For the zero jet, errors $-\delta,+\delta$ on each positive and negative
axis respectively and $+\delta$ on every mixed reading attain equality.
The sharpness is for this inverse. No optimality across designs is assumed.

## E2. What a finite light link actually measures

Let $K$ be the affine tangent of a future null geodesic, $E=-g(T,K)>0$,
$d\ell=E\,d\lambda$ and $V=K/E=T+u$. Metric compatibility and $\nabla_KK=0$
give $dE/d\lambda=-g(\nabla_KT,K)$. Consequently

$$
-\frac{\log(E_{\rm end}/E_{\rm start})}{L}
=\frac1L\int_0^L R(u(\ell))\,d\ell .
$$

This is independent of affine normalization. The observer length $L$, the two
frequencies and the matched frame are inputs. A light link must lie in a region
with the stipulated controls. Near the side, use a controlled extension or omit
that sample and account for the resulting mesh radius.

For comparing jets use
$D_XY=\nabla_XY+g(T,Y)A(X)-g(A(X),Y)T$.
The correction is skew for $g$ and sends $T$ to $-A(X)$, so $Dg=DT=DG=0$.
Transport back to the initial frame by $D$. Write $J=(a,B)$ and
$q(u)=(u,uu^\top)$ in the Euclidean plus Frobenius direct sum. Along the ray
$|V|_G=\sqrt2$. If $|DA|_G\le B_*$ there, the transported jet changes by at
most $\sqrt2 B_*\ell$. Since $|q|=\sqrt2$, averaging costs at most $B_* L$.
Two endpoint log-frequency errors bounded by $e$ cost $2e/L$ more.

Suppose each transported mean row is within $\kappa$ of its ideal E1 row.
This can be checked using directional data since
$|q(u)-q(v)|^2=(2+u\cdot v)|u-v|^2$.
With $\delta=\max_{\rm links}(B_*L+2e/L)$, the errors against ideal point
readings are at most $\delta+\kappa N$. Applying E1 and rearranging gives

$$
N\le N^+=\frac{\widehat N+C\delta}{1-C\kappa}\quad(C\kappa<1).
$$

The certificate uses $C\le 51/8$ for a conservative rational test. When a
denominator fails the sign test the corresponding rule must abstain. Without
angular control a redshift average alone does not implement the E1 design.

## E3. Explicit finite meshes on each scale

Put $\tau=-t$, $s=\log(R/\tau)$, $y=x/\tau$, $F=\tau N$ and
$J_1=\tau^2|DA|_G$. Then E0 averages $(\sup_y F)^2$ in $s$. In each
$[j,j+1]\times\overline B_1$ assume a covering mesh of radius $h_j<1$
in the Euclidean product and an independent bound $J_1\le b_j$ there.
At samples use E1 or E2 to bound $N$ by $N_m^+$.
For coordinate velocity $(a,v)$ the chart velocity is
$(\tau a,\tau(v-ay))$. The ADM observer norm squared is
$\tau^2[n^2a^2+h(v+a(\beta-y),v+a(\beta-y))]$ with lapse $n$, shift
$\beta$ and spatial metric $h$. Thus its square root is bounded by
$\tau C_\Lambda|(a,v)|$, where
$C_\Lambda^2=\Lambda^2+\Lambda[1+(\Lambda+1)^2]$ under the E0 bounds.

Join a sample to a point by a straight segment in the convex shell.
Metric transport gives $|dN|\le |DA|_G$ in unit directions, with the integrated
inequality also holding at zeros. Along the segment the ratio of the target
$\tau$ to any intermediate $\tau$ is at most $e^{h_j}\le1/(1-h_j)$.
Integrating the derivative bound yields

$$
\sup_{\text{shell }j} F\le
U_j=\frac{\max_m\tau_mN_m^++C_\Lambda h_j b_j}{1-h_j}.
$$

Hence $\limsup_{n\to\infty}n^{-1}\sum_{j<n}U_j^2<\epsilon_\Lambda^2$
suffices. Indeed each unit shell contributes at most $U_j^2$ and rounding the
last partial shell up costs a normalization ratio tending to one. A vanishing
average avoids the need to know the numerical threshold. No finite list of
shells proves a tail bound.

## E4. An integral criterion with no pointwise derivative input

Here is a second route, independent of E2 and E3. Use Lebesgue norms on the
unit $y$-ball at fixed $s$ and write $\langle f\rangle_S=S^{-1}\int_0^S f\,ds$.
Assume for some finite $p>3$

$$
\left\langle\int_{B_1}\sum_{i=1}^9|\tau R(u_i)|^2dy\right\rangle_S\longrightarrow0,
\qquad \limsup_{S\to\infty}\langle\|J_1\|_p^2\rangle_S<\infty.
$$

**Conclusion.** The E0 continuation condition holds with left side zero.
In particular this test requires no spatial supremum in either input.

**Proof.** E1 bounds $F^2$ by $(81/2)\sum_i|\tau R(u_i)|^2$. Also
$|\partial_y F|\le\sqrt\Lambda J_1$ by unit-direction differentiation at
fixed $\tau$ using $D$. Write $V_3=4\pi/3$. For $y$ in the closed ball and
$0<r\le1$, $U=B(y,r)\cap B_1$ contains the open ball of radius $r/2$ at
$(1-r/2)y$. Average the segment estimate
$F(y)\le F(z)+r\int_0^1|\partial_y F(y+t(z-y))|\,dt$ over $z\in U$.
The norm derivative may be justified by smoothing $N$ to
$\sqrt{N^2+\varepsilon^2}$ then passing to zero. Cauchy–Schwarz on the first
term and Hölder with the change of variables of Jacobian $t^3$ on the second give

$$
\sup F\le (8/V_3)^{1/2}r^{-3/2}\|F\|_2+
\frac{(8/V_3)^{1/p}\sqrt\Lambda}{1-3/p}r^{1-3/p}\|J_1\|_p .
$$

Square using $(x+y)^2\le2x^2+2y^2$, average in $s$, take limsup at fixed
$r$ and then let $r$ decrease to zero. The first term vanishes by the readings
and the second by the positive exponent. This proves the claim.

**Why the exponent matters.** Use flat spacetime with ambient time $q$ and
spatial coordinate $x$. Set $w=\tau/(mR)$, $z=x/(\tau w)$ and

$$
q=t+b\tau w^2\phi(z)
$$

where $b>0$, $m$ is large, and $\phi$ is smooth, supported in $|z|<1/2$ and
equal to $z_1^2/2$ near zero. First, second and third derivatives of the
perturbation are respectively $O(bw),O(b/\tau),O(b/(\tau^2w))$. This follows
by $\partial_x z=I/(\tau w)$ and $\partial_t z=2z/\tau$ on its support.
For fixed $b$, choose $m$ large so that the chart is uniformly regular on
finite strips, the slices spacelike and the side unchanged. A base margin is
obtained by extending the graph slightly beyond the base and placing the initial
flat Cauchy surface earlier. The normal is a smooth function of the graph slope,
so $F=O(b)$ and $J_1=O(b/w)$ on $|y|\le w/2$ and both vanish elsewhere.
At the center the perturbation and its first derivatives vanish but
$\partial_{11}q=b/\tau$, hence $\sup F\ge b$.
The squared readings have spatial integral $O(b^2w^3)$ while
$\|J_1\|_3=O(b)$. Thus $p=3$ cannot replace $p>3$ in the implication to
vanishing supremum. The flat tip is regular. This is a counterexample to an
estimate, not to geometric continuation.

## E5. Checks on two exact geometries

On standard Minkowski slices $A=0$. For the regular Kasner patch
$g=-dt^2+\sum_i(T_0+t)^{2p_i}dx_i^2$, $T_0>R$ and
$p=(-1/3,2/3,2/3)$, the spatial Christoffel terms with one time index
are $p_i/(T_0+t)$ on the diagonal. The normal is geodesic and
$N^2=\sum p_i^2/(T_0+t)^2=(T_0+t)^{-2}$. Thus the E0 numerator is at most
$R^2/[2(T_0-R)^2]$. The bound concerns the deformation part of the test.
For complete admissible chart examples see Truth Mines
[ModelChecks.lean](https://github.com/tomato414941/truth-mines/blob/7504cf5f5d12de253f828d1f1511073719a47cdf/TruthMines/VacuumShrinkingEndContinuation/ModelChecks.lean).
Neither this calculation nor E4 asserts generic trapped-surface formation.
