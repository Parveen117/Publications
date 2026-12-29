# EFE-6 and EFE-7 · Does a double helix select a gravitational source?

[Overview](README.md) · [EMK algebra and R12](TRANSLATION.md) · [Replay](helix.py) · [Sources](SOURCES.md)

**Main result.** The R12 quadratic observation metric and an Einstein solution with two canonically coupled winding fields can match on the seam and still give opposite signs for the change of Gaussian curvature just off it when $b,C>0$. The disagreement has a finite-distance lower bound. A different matter coupling gives an exact Einstein realization of the entire R12 profile. These statements use a specified product geometry. Which, if either, describes a physical experiment remains open.

## EFE-6 · What survives a return?

### Three distinct meanings of two strands

**Bilateral flow.** A bounded generator $M$ with $JMJ=-M$, $J^2=I$, has $JU_sJ=U_{-s}$ for $U_s=\exp(sM)$ by the series. Then $(U_s+U_{-s})^2-(U_s-U_{-s})^2=4I$. R12 gives the exact square-zero realization $M=c_s N$, $U_{\pm v}=I\pm c_s vN$ with $J=\mathrm{diag}(1,1,-1,1)$. The odd displacement cancels in the mean and survives in the second moment. These identities hold without gravitational feedback.

**Helical lift.** Use [EMK-G3](../emk-recognition-geometry/README.md) and the [integer-sheet example](../uncut-cut-measurement/NATIVE_IOTA_HELICAL_RESPONSE.md). A positive circuit of the periodic coordinate $u$ of length $L$ acts by

$$
\rho(\phi,\sigma,k)=(\phi+3\bmod 6,\sigma+2/5,k+2).
$$

Pair the two returns $\rho^n,\rho^{-n}$ on the lifted records. Starting at zero, after two circuits the base and phase have returned on both strands. The scales are $\pm4/5$ and the sheets $\pm4$. Recording only local curvature, or only phase return, cannot recover these integers. A lifted angle in [EFE-3](CALCULUS.md) refers to calibrated frame transport. Identifying that winding with this sheet requires further evidence.

**Matter model.** Below we separately assign two opposite winding numbers to two fields. This is a possible physical interpretation of a paired helix, not a consequence of either construction above. A pair of curves drawn in space would supply neither the action nor the conversion between winding and energy.

### Descent versus feedback

Use the R10–R11 block connection $D_i=\partial_i+a_i$ on tangent plus retained modes, with $a_i=\left(\begin{smallmatrix}\Gamma_i+S_i&E_i\\L_i&H_i\end{smallmatrix}\right)$. Here the block $E_i$ is a return map, distinct from the Clifford coframe. Let $P=(I\ 0)$ denote the tangent projection. Exact descent $P D_i=\nabla_iP$ for every section is equivalent to $S_i=E_i=0$ in this splitting throughout the patch. $L_i$ can still write hidden memory. The upper curvature block is

$$
F_{ij}^{11}=R_{ij}+\nabla_i^{\mathrm{End}} S_j-\nabla_j^{\mathrm{End}} S_i+
 [S_i,S_j]+E_iL_j-E_jL_i .
$$

This follows by block multiplication in commuting coordinates. In particular, a marker that reads a hidden state and a new return map feeding that state into later transport are different interventions. In a toy split $3+1$, writing $E_{41}$ is killed by projection, while following it by $E_{24}$ yields visible $E_{21}$. The latter map breaks descent. The numerical dimensions in this control are internal. No hidden contribution follows in the exact quotient. For a genuine extra gravitational source one must specify its variation and conservation.

## EFE-7 · Compare independently stated dynamics

Fix a **direct product**, without cross terms or warping between the factors,

$$
g=g_L+g_S,\qquad g_L=-B(z)^2dt^2+dz^2,\qquad
g_S=A(v)^2du^2+dv^2 .
$$

$A,B>0$, $A$ even, $A(0)=1$, $v$ is proper distance and $u$ is periodic with calibrated period $L$. Use signature $(-+++)$, $\kappa>0$ and lengths in one declared unit. Set $K_L=-B''/B$, $K_S=-A''/A$. The two Christoffel systems separate, giving

$$
\mathrm{Ric}=K_L g_L+K_S g_S,\quad R=2(K_L+K_S),\quad
G=-K_S g_L-K_L g_S . \tag{1}
$$

[geometry.py](geometry.py) computes these expressions through the spin lift and compares them with direct coordinate curvature.

**Control with no additional field.** Vacuum on this patch requires and suffices that $K_L=K_S=\Lambda$. For $b>0$, $A=\cosh(\sqrt b\,v)$ has $K_S=-b$. With $B=1$ a null vector $k=B^{-1}\partial_t+\partial_v$ gives $\kappa T(k,k)=K_S-K_L=-b$, violating the null energy condition irrespective of $\Lambda$. Keep the same $A$ and set $B=\cosh(\sqrt b\,z)$. The product is now a vacuum solution with $\Lambda=-b$. This is within the classical direct-product family. Even exact knowledge of this seam does not fix the other factor.

### A. Constant kinetic coefficient

Supply two massless fields with action $-\tfrac12 f^2\int\sum_\pm |d\theta_\pm|_g^2\,dV_g$, $f^2>0$. Let

$$
w(v)=\int_0^v\frac{ds}{A(s)},\quad p=\frac{2\pi m}{L},\quad
\theta_\pm=p(w\pm u),\qquad m\in\mathbb Z.
$$

The phases are circle-valued and wind oppositely around $u$. On a cylinder their lifts are straight in $(u,w)$, with opposite slopes. Only derivatives enter the action. The choice $m=q_{\rm sheet}$ would be an extra calibration. One can keep $m$ independent. The equations $\Box\theta_\pm=0$ hold because $A\partial_v\theta_\pm=p$ and $\partial_u^2\theta_\pm=0$.

For more general linear fields with coefficient vectors $a,d\in\mathbb R^2$ along $u,w$, the transverse metric in those coordinates is $A^2(du^2+dw^2)$. Their transverse stress is traceless. Equation (1) requires it to be proportional to $g_S$, hence zero. This is equivalent to $a\cdot d=0$, $|a|=|d|$, so a nonzero pair requires $d=\pm R_*a$. The **quarter turn** is thus forced by the product equations within this field class. Opposite winding along $u$ alone fails. Orientation and the allowed winding lattice remain separate data.

Vary the metric at fixed fields before inserting the profiles. The gradient sum has equal transverse diagonal weights and zero cross term. Thus

$$
T=f^2\sum_\pm(d\theta_\pm\otimes d\theta_\pm
 -\tfrac12 |d\theta_\pm|_g^2 g)
=-\frac{2 f^2p^2}{A^2}g_L .
$$

Set $C=2\kappa f^2p^2\ge0$, with units of inverse length squared. Both signs of $m$ have the same stress. All Einstein and scalar equations in this sector reduce to

$$
\boxed{K_L=\Lambda,\qquad K_S=\Lambda+C/A^2,\qquad
A''=-\Lambda A-C/A.} \tag{2}
$$

Conversely any positive solution with $B''=-\Lambda B$ gives the full equations when the fields above are restored. The first integral $(A')^2+\Lambda(A^2-1)+2C\log A=0$ follows by multiplication by $2A'$. The integral alone must not replace the second-order law at a turning point.

### B. A fourth-order decision and its inverse

Let $b=A''(0)$, so the seam requires $\Lambda=-b-C$. In particular $b>0$ excludes $\Lambda\ge0$ here. This sector does not explain today's cosmic acceleration. The right side of (2) is analytic near $A=1$, giving a unique local even solution by reflection and initial-value uniqueness. Differentiating twice gives

$$
A^{(4)}(0)=b(b+2C),\qquad K_S''(0)=-2bC.
$$

For $b\ne0$ the inverse reads $C=(A^{(4)}(0)/b-b)/2$, $\Lambda=-b-C$. A negative inferred $C$ contradicts this positive kinetic model. At $b=0$ uniqueness gives $A=1$ for $\Lambda=-C$. The seam alone cannot identify $C$ there. A calibrated longitudinal curvature can. The two derivatives give necessary conditions, never a substitute for (2) on an interval.

In contrast [R12 §5](SOURCES.md) gives $A_R=\sqrt{1+bv^2}$ with

$$
A_R^{(4)}(0)=-3b^2,\qquad K_R''(0)=4b^2 .
$$

**Incompatibility theorem.** For $b>0$ and $C\ge0$, the exact R12 profile cannot be the transverse metric on any seam neighborhood in (2). The fourth derivative gap is $2b(2b+C)>0$. Both metrics have the same value, zero first derivative and identical curvature at the seam. Equating an information metric with a physical one is the additional premise tested here. R12 itself remains intact.

**An alternative observation law.** In R12 replace $v$ in the moves by an independently specified odd $h(v)=v+d v^3+O(v^5)$. The same tagged calculation gives $W=1+b h^2$. Here $v$ remains fixed proper distance. Only the response moves change. For $b>0$ matching the fourth derivative requires $d=(2b+C)/12$. Indeed the coefficient of $v^4$ in $A^2$ is $A^{(4)}(0)/12+b^2/4$. Fitting $h$ from $A$ would remove predictive power. A separate measurement of the moves can test this condition.

### C. A finite-distance experiment without fourth derivatives

For $b>0$, (2) is $A''=bA+C(A-1/A)$. Starting from $A=1,A'=0$, the solution stays above one for $v>0$ since its acceleration is positive there. With $D=A-\cosh(\sqrt b\,v)$, $D''-bD=C(A-1/A)\ge0$ and its initial data vanish. The positive integral kernel $\sinh(\sqrt b(v-s))/\sqrt b$ gives $D\ge0$. The upper comparison $A\le\cosh(\sqrt{b+C}\,v)$ follows from $A''\le(b+C)A$ by the same argument. These bounds keep the solution away from zero and prevent finite-distance blow-up. Consequently

$$
\boxed{W_{\rm pair}(v)-W_R(v)\ge
 \cosh^2(\sqrt b\,v)-1-bv^2\ge b^2 v^4/3.} \tag{3}
$$

The last inequality uses the positive even Taylor series. This tests metric lengths at one additional distance. If an independent calibration gives $b\in[b_-,b_+]$, $b_->0$, and $|v|\in[v_-,v_+]$, separate the predicted intervals whenever

$$
1+b_-v_-^2+b_-^2v_-^4/3-(1+b_+v_+^2)>2\epsilon_W .
$$

Here $\epsilon_W$ bounds error in the squared circumference ratio, including the baseline. With exact inputs a sufficient common radius is $\epsilon_W<b^2v^4/6$. Failure of this bound is inconclusive. A report can also miss both models.

**Rational example.** Choose $r=1/3$, $c_s=1/2$, $\chi=1/2$, $\ell^2=4$, $\kappa=1$, $f^2=1/2$, $p=1/2$ (one turn for $L=4\pi$). Then $b=1/8,C=1/4,\Lambda=-3/8$ in the chosen units.

| Reading | Tagged R12 used as metric | Einstein with constant pair |
|---|---:|---:|
| $K_S(0)$ | $-1/8$ | $-1/8$ |
| $K_S''(0)$ | $1/16$ | $-1/16$ |
| $A^{(4)}(0)$ | $-3/64$ | $5/64$ |
| $W(2)$ | $3/2$ | at least $19/12$ |

The guaranteed finite gap is $1/12$. Two common closed error intervals stay disjoint if their radius is below $1/24$. This is a sufficient bound in normalized squared length. The derivative difference $1/8$ belongs to another observable.

### D. Can the full R12 metric also satisfy general relativity?

Yes, with different matter. Keep $\phi=pu$ a circle variable and $\psi=pw$ a real lifted variable, $p\ne0$. In this version $\theta_\pm=\psi\pm\phi$ locally. Replace the matter action by

$$
-\int D(\psi)\big(|d\phi|_g^2+|d\psi|_g^2\big)\,dV_g .
$$

Varying $\phi$ gives $\nabla_\mu(D\nabla^\mu\phi)=0$. Varying $\psi$ gives
$\nabla_\mu(D\nabla^\mu\psi)=D'(\psi)(|d\phi|^2+|d\psi|^2)/2$.
Each gradient has squared length $p^2/A^2$, so the second equation holds on both sides with value $D' p^2/A^2$. This uses two independent matter variations. The gravitational equations again have $K_L=\Lambda$ and now $K_S=\Lambda+2\kappa p^2D/A^2$.

For the exact R12 metric and $b>0$, $w=\mathrm{arsinh}(\sqrt b\,v)/\sqrt b$. The required kinetic coefficient, unique on the sampled field range within this ansatz, is

$$
\boxed{D(\psi)=\frac{-\Lambda\cosh^2(\sqrt b\,\psi/p)
-b\,\mathrm{sech}^2(\sqrt b\,\psi/p)}{2\kappa p^2}.} \tag{4}
$$

It is strictly positive everywhere for $\Lambda<-b$. Substitution gives all field equations. This construction uses an unwrapped $\psi$ because (4) is not periodic. Two independently compact phases would need a different global model. In the example $D(0)=1/2$ and $D(\psi(2))/D(0)=23/12$. The constant coupling instead gives one. Measuring the kinetic coefficient away from the calibration point would distinguish them. Equation (4) is an inverse construction. It cannot count as independent evidence for the R12 metric.

### E. Allow the gravitational law to change too

As an explicitly separate classical comparator take metric $f(R)=R-2\Lambda+\alpha R^2$ with the same matter. This modifies the action class of MG-2. Its equations include
$F R_{\mu\nu}-fg_{\mu\nu}/2+(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)F=\kappa T_{\mu\nu}$ with $F=1+2\alpha R$. The trace residual relative to GR is $6\alpha\Box R$. On (2), $R=4\Lambda+2C/A^2$ and $\Box R=(A R')'/A$. At the seam the added trace is $-24\alpha bC$. The difference of the mixed $vv$ and $uu$ residuals is $-2\alpha(R''-A'R'/A)=8\alpha bC$. An adjustable constant $\Lambda$ alone cannot absorb that anisotropy. If $\alpha bC\ne0$ this **same** geometry and scalar configuration fail the modified equations. For $C=0$ a four-dimensional Einstein vacuum with constant Ricci scalar still passes. No value of $\alpha$ is inferred. This is a test of a fixed record, not a solution of the alternative initial-value problem.

### F. What would count as evidence?

Fix the physical identification of $u,v$, the static product symmetries, stress law, orientation, calibration of $b$ and the noise budget before looking at a second distance. Verify both scalar gradients, the longitudinal curvature and constancy or variation of the kinetic coefficient independently. Exchange the winding signs and check that the marked $u$-gradient reverses while the stress stays fixed. Keep the tag-erased record as a distinct observation. Compare held-out circumference ratios and the full field residual with propagated error. If no model passes, retain the discrepancy. If more than one passes, report ambiguity. A successful optical analogue would establish its own transport law. It would still need an independent map to physical spacetime curvature.

