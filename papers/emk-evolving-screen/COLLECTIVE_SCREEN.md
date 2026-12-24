# ES-31–33 · How one contact changes the screen for the next

**24 December 2026 · Collective orientation in active EMK planes**

Two histories start with the same records at A, B and C. One uses the positive EMK quarter-turn at AB, the other its inverse. Compare only the squared discrepancy at BC. That difference reads out a signed component of screen curvature **exactly at a full quarter-turn**. The squared component recovers an earlier reciprocal comparison. We can also predict when a contact with initially zero signed response will produce a nonzero response on the next trial.

The underlying [IF-1 contact](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/INTERACTION.md) and [IF-10 reciprocal potential](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/RECIPROCAL.md) are pinned to the companion derivation. We use the contact before any IF-10 momentum kick or drift. The carrier, cut and transport are specified separately. No position of an event in spacetime, physical clock, potential for gravity or field equation enters.

## ES-31 · What is preserved?

Take $m$ equal-weight records in the active real EMK doublet of [ES-25](PARITY.md). Write $i$ for the same positive quarter-turn $R=LK$ in every doublet, and $h(x,y)=x^\dagger y=x\cdot y+i(Rx)\cdot y$ for the two calibrated comparisons. Complex notation abbreviates pairs of reals. Roles label records. On this carrier we **choose** to ignore a common offset, scale and absolute orientation. Center the records $z_j$ and normalize,

$$
w_j=z_j-\bar z,\qquad \bar z=\frac1m\sum_j z_j,\qquad
M=\sum_j |w_j|^2>0,\qquad n=w/\sqrt M .
$$

Here the bar on $z$ denotes the mean. The all-agreement input has no such orientation. A fixed upstream cut makes the collective relative products available. Its record is the rank-one complex projector

$$
P=nn^\dagger .
$$

This is a real rank-two screen, $nn^\top+(Rn)(Rn)^\top$ in real coordinates. The entries of $P$ give every normalized centered product and conversely. This screen acts in the collective signal space. It is allowed to mix roles even when the upstream transfer stays fixed. Equal projectors imply the normalized columns differ by a single common rotation. Choosing a unit vector $v$ on the screen marks its first axis and $Rv$ its second. The continuous freedom of this **frame angle** is distinct from the sign of an oriented basis. A common rotation has been removed from the static record. Recovering the original absolute angle requires an external reference. Transport can instead retain a comparison to a chosen starting axis.

[ES-28](EXTRA_CHANNEL.md) asks for enough outputs to recover every input through a turn. Here we ask how to carry an axis on a specified collective quotient. The earlier odd-rank obstruction alone does not imply this quotient or an evolution.

### The screen moves by the shared contact

For an edge $e=ij$ define $D_e=(e_i-e_j)(e_i-e_j)^\top/2$ on the **role indices** and

$$
T_e(t)=I+(e^{it}-1)D_e,\qquad p_e=\operatorname{tr}(P D_e)
=\frac{|z_i-z_j|^2}{2M}.
$$

Use $t=\pm\pi/2$ for the two primitive contacts. The smooth extension uses the same action on the difference through intermediate angles. A lossless linear contact fixing all pair agreements fixes the common mode and acts orthogonally on its complement. Requiring an order-four action there leaves the two signed quarter-turns. The marked sign selects one. Both preserve the mean and $M$. In real records the positive contact gives $z_i'=z_i-Z(z_i-z_j)$ and $z_j'=z_j+Z(z_i-z_j)$ with $Z=(I-R)/2$. In particular the updated $z_j'$ is what the next relation uses.

The induced screen law and exact signed observables are

$$
\boxed{P'=T_e P T_e^\dagger,\qquad
\partial_t P=[iD_e,P],\qquad p_e'=p_e.}
$$

The derivative is along this contact. A list of contacts supplies order, with no duration assigned. The law holds for actions on the centered carrier. A protocol retaining only one value $p_e$ lacks the data to implement it in general.

### Which axis goes with the new screen?

A rule that keeps the frame orthonormal and preserves its handedness can add any common rotation. To select a rule, retain the closest unit first axis in the next plane. For nonorthogonal screens,

$$
\boxed{v'=\frac{P'v}{\|P'v\|}
=T_e(t)v\ \frac{\overline{h(v,T_e(t)v)}}{|h(v,T_e(t)v)|},\qquad
h(v,T_e(t)v)=1-p_e+p_e e^{it}.}
$$

Indeed maximizing the real overlap with $v$ in the new plane gives the normalized projection. The same choice minimizes the sum of the squared motions of both axes. A primitive step always works because $(1-p_e)^2+p_e^2\ge1/2$. An orthogonal jump admits no preferred nearest axis.

**An alternative derivation.** Require instead a continuous rule depending only on the ordered pair of nonorthogonal rays and the incoming frame. Require identity on unchanged rays, exact inverse on reversal, covariance under a common change of incoming phase and under every unitary change of centered basis. Relative to normalized projection any such rule differs by one unit phase. Unitary covariance reduces it to a function of the overlap magnitude alone. Indeed representatives can be rephased to have that real overlap, after which equal Gram matrices give a unitary by extending the span isometry. Reversal therefore squares the phase to one. Continuity on $(0,1]$ and identity force it to be one. Full unitary symmetry is stronger than covariance under the original $K,L$ or relabeling of the contacts. [ES-35](RETURN_WINDING.md) will drop it and the closest-axis condition together.

## ES-32 · The signed curvature is a finite intervention reading

Use the connection of the nearest-axis rule. For a local unit representative $n$ and marker $v=e^{i\alpha}n$ the differential of the rule is $P\,dv=0$. Hence

$$
A=\operatorname{Im}(n^\dagger dn),\quad d\alpha=-A
\quad\text{along a lifted path},\qquad
\mathcal F=dA .
$$

Equivalently the marker along one contact solves $\dot v=i(D_e-p_e I)v$. Its phase correction after angle $t$ is $e^{-itp_e}$. A single finite projection and continuous tracking need not give the same answer. For two normalized variations $X,Y$,

$$
\mathcal F(X,Y)=2\operatorname{Im}\big[X^\dagger(I-P)Y\big].
$$

Differentiate $A$ and use that $n^\dagger X$ and $n^\dagger Y$ are purely imaginary. Equivalently $P[d_X P,d_Y P]P=i\mathcal F(X,Y)P$. The signed **parallel return** in [ES-6](CURVATURE.md) is $\Omega=-\mathcal F$. An infinitesimal positively oriented circuit returns angle $-\int\mathcal F$. We give connection curvature and marker rotation with their respective signs throughout.

For two contacts $e,f$ take $X_e=iD_e n$, $X_f=iD_f n$. These tangent probes come from the two derivatives at the origin of the preparation $T_f(s)T_e(t)n$. Put $c_{ef}=\mathcal F(X_e,X_f)$. Then

$$
\boxed{
c_{ef}=2\operatorname{Im}(n^\dagger D_eD_f n)
=\frac1i\operatorname{tr}(P[D_e,D_f])
=\left.\frac{d}{dt}p_f(T_e(t)n)\right|_{t=0}
=\frac{p_f^+-p_f^-}{2}.
}
$$

Here $p_f^\pm=p_f(T_e(\pm\pi/2)n)$, measured on separate preparations. To prove the last two equalities put $x=(I-D_e)n$, $y=D_en$. Only $2\operatorname{Re}(e^{it}x^\dagger D_f y)$ in $p_f(x+e^{it}y)$ depends on $t$. Its sine coefficient is $-2\operatorname{Im}(x^\dagger D_f y)=c_{ef}$. More generally the half-difference at opposite angles is $c_{ef}\sin t$. The quarter-turn maximizes its magnitude. No small-angle extrapolation is required.

Disjoint contacts give zero. Reversing the probes reverses the sign. Even when $[D_e,D_f]\ne0$ its expectation can vanish. A sequence of four noncommuting source operations need not close. The two-probe curvature calculation uses a family of preparations and makes no assumption that such a sequence is a closed screen loop.

### A bridge back to mutual feedback

For $e=AB,f=BC$, write $u=a-b$, $v_0=c-b$ for the **uncentered** differences and $d=\det[u,v_0]=(Ru)\cdot v_0$. The shared index alone contributes to $(D_e n)^\dagger D_f n$, giving $h(u,v_0)/(4M)$. Thus with $C=c_{AB,BC}$,

$$
\boxed{C=\frac{d}{2M},\qquad
d=M(p_{BC}^+-p_{BC}^-),\qquad
\phi_{\rm IF10}=\frac{d^2}{2}=2M^2 C^2.}
$$

This is the IF-10 scalar at its unit calibration. Conversely given the two unnormalized squared gaps $g_\pm=|c-b'_\pm|^2$ one has $d=(g_+-g_-)/2$ and $\phi=(g_+-g_-)^2/8$. The derivative of that scalar in the original three coordinates is

$$
G=(-dRv_0,\ dR(v_0-u),\ dRu).
$$

It sums to zero. Both $M$ and $C$ must vary in differentiating $2M^2 C^2$. The quotient by itself has lost the scale and external frame needed for the original vector response. The signed reading separates mirror inputs with the same scalar. IF-10's extra rule assigning an impulse $G(Fz)-FG(z)$ after a chosen block $F$ remains an independent assumption.

**Error budget.** With measured gaps $\widehat g_\pm$ and absolute squared-gap errors $\eta_\pm$, put $\widehat d=(\widehat g_+-\widehat g_-)/2$ and $b_*=(\eta_++\eta_-)/2$. Then

$$
|d-\widehat d|\le b_*,\qquad
\tfrac12\max(0,|\widehat d|-b_*)^2\le\phi\le
\tfrac12(|\widehat d|+b_*)^2 .
$$

A common additive offset cancels. Separate gain errors, state changes and unequal offsets require calibrated bounds. At exact positive $M$ divide the first interval by $2M$ for $C$. The sign is certified when $|\widehat d|>b_*$. A zero-compatible interval alone cannot establish flatness.

## ES-33 · A closed law on three real readings

Use exactly three roles, with $p=p_{AB}$, $q=p_{BC}$ and signed reading $C$ above. Two real orthonormal directions in the centered role space are

$$
d_0=(1,-1,0)/\sqrt2,\qquad b_0=(1,1,-2)/\sqrt6 .
$$

Up to a common rotation write $n=\sqrt{1-p}\,b_0+\sqrt p\,e^{i\theta}d_0$. At either pole $\theta$ is redundant. Define $B(p)=(3-2p)/4$. Substituting into the BC gap and determinant gives

$$
B(p)-q=\frac{\sqrt3}{2}\sqrt{p(1-p)}\cos\theta,\qquad
C=\frac{\sqrt3}{2}\sqrt{p(1-p)}\sin\theta.
$$

Consequently the feasible records are **exactly**

$$
\boxed{0\le p\le1,\qquad (B(p)-q)^2+C^2=\tfrac34 p(1-p).}
$$

The equations recover both sine and cosine away from the poles, hence the whole screen. In the ordered basis $(b_0,d_0)$ the actual inverse is
$$
P=\begin{pmatrix}1-p&\bar h\\ h&p\end{pmatrix},\qquad
h=\frac{2}{\sqrt3}\big(B(p)-q+iC\big).
$$

Here $\bar h$ means complex conjugate. The feasibility constraint makes this Hermitian matrix have trace one and determinant zero. At the poles the ray is already fixed. These are three scalar state coordinates with one constraint. Their acquisition in the two-intervention protocol uses repeated preparations. In particular $|C|\le\sqrt3/4$ with equality for a nondegenerate equilateral triple in the record plane. These are internal comparisons, with no prior spatial triangle of physical locations.

The positive AB contact advances $\theta$ by $\pi/2$. Exchanging A and C interchanges $p,q$ and negates $C$. This yields the following two maps, closed on the record alone,

$$
\boxed{
\begin{aligned}
AB:\ (p,q,C)&\mapsto (p,\ B(p)+C,\ B(p)-q),\\
BC:\ (p,q,C)&\mapsto (B(q)-C,\ q,\ p-B(q)).
\end{aligned}}
$$

The inverses are their third powers. Each map preserves the displayed constraint and its fourth power is identity. For any chosen word, these recurrences plus the carried-axis rule specify the evolution without an external trajectory. The scalar state alone does not specify the initial marked axis. A schedule such as [IF-7 alternation](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/SCHEDULE.md) has its own transmission hypothesis. The maps do not select a universal schedule.

### Two tests

1. **Same gaps, opposite next responses.** For $(1,0,i)$ and $(1,0,-i)$ all initial pair lengths coincide. Both have $M=4/3$, $p=q=3/8$ and $\phi=1/2$. Their $C$ values are $3/8$ and $-3/8$. The next positive AB contact gives BC readings $15/16$ and $3/16$ respectively. The two initial gaps miss a sign that a later reading resolves.
2. **Zero now, nonzero on the next comparison.** Start with $(1,0,-1)$, so $(p,q,C)=(1/4,1/4,0)$. After AB the state is $(1/4,5/8,3/8)$. More generally for a non-polar triple with $C=0$, the next $|C'|=\sqrt{3p(1-p)}/2>0$. The contact changes which two directions the next probes span. The underlying curvature form already exists, even where this particular component vanishes.

One centered doublet pair has just one complex relative coordinate and a single ray. Three records are the minimum for a nontrivial centered family of these screens. The local component test extends to more records, while the three-number closure uses exactly three. [ES-34–36](RETURN_WINDING.md) derive a collective criterion and show which integrated effect survives changes of transport.
