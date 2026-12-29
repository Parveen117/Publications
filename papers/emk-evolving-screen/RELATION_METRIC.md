# ES-37–39 · Which paths do the contacts permit?

**24 December 2026 · Centered EMK relations**

Two preparations can have the same initial velocity and the same first change of separation. One pair can then meet while the other stays a fixed distance apart. To explain the difference, first specify what distance the contacts preserve, then which law advances the records. [ES-40–42](RELATIVE_ACCELERATION.md) give the signed probes, deviation calculation and finite controls.

## ES-37 · A metric selected by the discrete contacts

**Data and choice of comparison.** Retain the equal-weight roles of [ES-31](COLLECTIVE_SCREEN.md) with $m\ge3$. Write $i$ for the calibrated EMK quarter-turn $R=LK$. The centered carrier is $H=\{w\in\mathbb C^m:\sum_j w_j=0\}$, $d=\dim_{\mathbb C}H=m-1$. Remove common translation, normalize by $\sqrt M=\|w\|>0$, and identify common phase. The resulting relation is the ray $[n]$ of $n=w/\sqrt M$. Its matrix $P=nn^\dagger$ is also the static screen of ES-31. The moving axis on that screen is extra data.

Before taking this quotient, the equal-weight vector space of centered differences has its ordinary flat metric. We will call curvature on the **quotient of relations** intrinsic only in the sense that its computation needs no transported marker. Changing the equivalences or the distance test changes the geometry. This construction has no underlying spacetime.

The [IF-1 contacts](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/INTERACTION.md) available on a connected graph are

$$
u_e=(e_i-e_j)/\sqrt2,\qquad D_e=u_e u_e^\dagger,\qquad
U_e=I+(i-1)D_e.
$$

**Metric rigidity.** Suppose a smooth positive Riemannian metric on the full quotient makes every available $U_e$ an isometry. Then the metric is unique up to one positive constant. With the scale set by the original unit norm, it is

$$
\boxed{g(X,Y)=\operatorname{Re}(X^\dagger Y),\qquad
X=(I-P)\,\delta n,\quad
ds^2=\| (I-P)dn\|^2=\tfrac12\operatorname{tr}((dP)^2).}
$$

Here $X,Y$ are horizontal representatives, complex orthogonal to $n$. The norm is the least instantaneous squared change of a normalized representative over the free phase rate, since $\min_b\|\dot n+i b n\|^2=\|(I-P)\dot n\|^2$ for real $b$. Differentiating $P$ gives the trace formula. Equivalently one can sum squared changes of pair differences after alignment and divide by $m$, using $\sum_{j<k}|x_j-x_k|^2=m\sum_j|x_j|^2$ for centered $x$. These descriptions construct a metric. Its uniqueness under the **finite quarter-turns** needs a separate argument.

### Why the discrete hypothesis suffices

1. **An adjacent pair generates a continuous symmetry in closure.** Let $A,B$ act on two incident edges. Their normalized differences have squared inner product $1/4$. On the complex plane $W$ spanned by the two differences, $\det(BA)=-1$ and $\operatorname{tr}(BA)=3i/2$. Both fix $W^\perp$ pointwise. Hence on $W$, $F=(BA)^2$ has determinant one and trace $-1/4$, as in [IF-2](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/WINDING.md). Its eigenvalues are $e^{\pm i\alpha}$ with $\cos\alpha=-1/8$. They cannot be roots of unity. Otherwise $2\cos\alpha$ would be a rational algebraic integer and hence an integer. Equivalently IF-2's reduced-denominator proof excludes every period. The powers are dense in the associated circle. Indeed an infinite subgroup of a circle has arbitrarily small nonzero angles by subdivision, and their multiples approximate any angle.
2. **A second axis supplies all of $SU(W)$.** Conjugate that circle by $A$. Its axis cannot reverse since conjugation by $A$ has eigenvalues among $1,i,-i$ on matrices. Nor can the axis stay fixed. On $W$ the identity $F=(3i/2)BA+I$ would force $A$ to commute with $BA$, hence with $B$, contrary to the two noncommuting edge projectors. Thus the two traceless skew-Hermitian circle generators are independent. Their bracket is nonzero and perpendicular to both for the real inner product $-\operatorname{tr}(XY)$. To see nonvanishing, diagonalize the first generator. Its traceless skew-Hermitian commutant in dimension two is just its real span. These three directions span $\mathfrak{su}(W)$.
3. **Expand along a spanning tree.** Order the tree edges by attaching one new vertex at a time. Their differences are independent by deleting leaves, and span $H$. Suppose the closure already contains $SU(W)$ on the span of the old differences. The next edge meets an old edge with unit vector $u$. The adjacent-pair result gives $SU(2)$ on their plane. Choose a unit vector in this plane perpendicular to $u$ and write it as $v+c r$, with $v\in W\cap u^\perp$, unit $r\perp W$ and $c>0$. The pair supplies both generators $u(v+cr)^\dagger-(v+cr)u^\dagger$ and $i(u(v+cr)^\dagger+(v+cr)u^\dagger)$. Subtract their $v$ parts in $\mathfrak{su}(W)$. This gives the two couplings to $r$. Conjugating by $SU(W)$ moves $u$ to each basis vector of $W$, and brackets supply the diagonal differences. These span $\mathfrak{su}(W+\mathbb C r)$.

For clarity, the closure contains the exponential of every real linear combination and bracket used here. For already available generators $X,Y$, products of $e^{tX/N}e^{tY/N}$ repeated $N$ times give the sum in the limit. The four-factor commutator at step $h$ is $I+h^2[X,Y]+O(h^3)$. Take $h=\sqrt{|t|/N}$ and reverse the order for negative $t$. The accumulated remainder vanishes. Every special unitary has a traceless skew-Hermitian logarithm by diagonalization and adjusting one phase by a multiple of $2\pi$. Thus the **closure** contains $SU(H)$. This proves a symmetry statement. It promises neither an exact finite word for every rotation nor convergence of the intermediate path to a chosen path.

The isometry condition passes to this closure by continuity, including the induced tangent actions. Special unitaries act projectively as all unitaries because a scalar phase can correct the determinant. They move any ray to any other. At a ray the stabilizer acts as every unitary on its horizontal tangent space. Any invariant quadratic norm is therefore constant on the horizontal unit sphere. Polarization and transitivity leave exactly one global scale.

**Limits of the argument.** This requires invariance under each available contact. Observing only a repeated four-visit block gives less information. With just AB available, multiplying $g$ by $1+p_{AB}$ gives another invariant metric. A single protocol does not establish symmetry under all contacts. Neither the quotient nor the demand for a positive metric follows from $R^2=-I$.

## ES-38 · Free law, path and distance

**What selects free motion?** Consider a continuous autonomous second-order law on this quotient. Its only state is position and tangent velocity. Require covariance of the law under every available contact applied to a whole history. Also require that reversing the affine parameter gives a solution with the same law. A contact here *transforms* a history. Applying a prescribed sequence of driving contacts *during* the history is a different experiment.

Write $\nabla_TT=a([n],T)$ with the metric connection of ES-37. The vector $a$ is the covariant acceleration and can represent any such second-order law. Covariance extends to the closure just proved. At any ray the isometry represented by $2P-I$ fixes that ray and acts by $-I$ on its tangent space. Thus $a([n],-T)=-a([n],T)$. Parameter reversal instead gives $a([n],-T)=a([n],T)$. Consequently

$$
\boxed{\nabla_TT=0.}
$$

This derives geodesic motion within the stated class. The initial direction and speed remain free. The condition is stronger than invertibility of a step. For example $a=\lambda JT$ with $JX=iX$ is covariant but fails parameter reversal at fixed nonzero $\lambda$. A marked source, a preferred edge or a memory variable can change the conclusion. Combining reversal with complex conjugation would also be a different symmetry, since conjugation changes the sign of $J$.

### Solve and reverse the path

Choose a lift with $n^\dagger\dot n=0$. The horizontal derivative of a tangent representative $Z$ along this lift is $(I-P)\dot Z$ as justified in ES-39. A geodesic then satisfies $\ddot n=-\|\dot n\|^2 n$ by differentiating horizontality. The speed is constant. At unit speed,

$$
\boxed{n(s)=n_0\cos s+u\sin s,\qquad n_0^\dagger u=0,\quad \|u\|=1.}
$$

Conversely this path is horizontal and its acceleration has zero horizontal component. Thus the geodesic formula also verifies the differential equation. For a prescribed endpoint $n_1$ put $c=|n_0^\dagger n_1|$. Rephase $n_1$ to $b$ with $n_0^\dagger b=c$. For $0<c<1$ take

$$
u=\frac{b-c n_0}{\sqrt{1-c^2}},\qquad
d([n_0],[n_1])=\arccos c .
$$

The horizontal lift of any competing path has length at least the ordinary unit-sphere angle between its endpoints, in turn at least $\arccos c$. The displayed path attains the bound. For $c=1$ the shortest path is constant. For $c=0$ every final phase gives a minimizing segment of length $\pi/2$ and there is no preferred phase. The chord $\sqrt{1-c^2}$ is $\sin d$, so its second derivative is generally different from that of $d$.

### Which actual contacts travel on geodesics?

For an isolated edge use the [ES-32](COLLECTIVE_SCREEN.md) smooth interpolation $T_e(t)=I+(e^{it}-1)D_e$ with contact angle $t$ and share $p=n_0^\dagger D_e n_0$. The horizontal lift is $n(t)=e^{-ipt}T_e(t)n_0$. By $D_e^2=D_e$,

$$
T=i(D_e-pI)n,\qquad \|T\|^2=p(1-p),\qquad
\boxed{a=(I-P)\ddot n=(1-2p)JT.}
$$

The two poles are stationary. The only moving geodesic of this contact family has $p=1/2$. At that share the finite four-cut marker of [ES-35](RETURN_WINDING.md) also reverses. The two statements concern different observables. The acceleration is perpendicular to velocity, so a change of speed cannot straighten a nonzero bend.

**A finite test using no derivatives of data.** Starting at the same ray, take $f_j=\operatorname{tr}(P_0P_j)$ after $j$ identical positive quarter-turns. Directly $f_1=1-2p(1-p)$ and $f_2=(1-2p)^2=2f_1-1$. Hence

$$
\boxed{f_2-(2f_1-1)^2=4\|a\|^2.}
$$

At $p=1/4$, $f_1=5/8$, $f_2=1/4$ and $\|a\|^2=3/64$. At $p=1/2$ the two one-step lengths are $\pi/4$ each, the total endpoint distance is $\pi/2$ and the residual vanishes. More generally $2d_1=d_2$ exactly at the moving geodesic or the stationary poles, since $2d_1\le\pi/2$. A different interpolation through the same samples could bend between them. The acceleration interpretation uses the specified contact law.

With bounded errors $|f_j-\widehat f_j|\le\epsilon_j$, intersect $[0,1]$ with the reported second interval and with $[2(\widehat f_1-\epsilon_1)-1,2(\widehat f_1+\epsilon_1)-1]$. An empty intersection rejects this contact model or the error budget. Otherwise its points $b$ are exactly the compatible $f_2$ values, realized by $p=(1\pm\sqrt b)/2$. The squared acceleration range is the range of $b(1-b)/4$ there. The endpoints give the minimum, and the maximum can also occur at $1/2$. This is a two-reading test under independent interval constraints.

## ES-39 · The marker and tangent connections are different

Put $Q=I-P$ on the centered carrier. In a local representative $n$ the phase form for closest-axis transport is $A=\operatorname{Im}(n^\dagger dn)$ and its curvature is $\mathcal F=dA$. The screen marker acquires the opposite integrated angle. A **tangent** representative $Z$ is horizontal and transforms as $Z\mapsto e^{i\chi}Z$ when $n\mapsto e^{i\chi}n$. Its derivative is

$$
\nabla Z=Q\,dZ-iA Z.
$$

Indeed $A\mapsto A+d\chi$ cancels the derivative of the new phase. The formula preserves the real inner product by the product rule. For the tangent coframe $Q\,dn$, $Q\,d(Q\,dn)=-Q\,dn\wedge(n^\dagger dn)=i A\wedge(Q\,dn)$, so torsion vanishes. This proves it is the Levi-Civita derivative. Its curvature convention is $\mathcal R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$. Differentiating the projector and compressing now gives

$$
\begin{aligned}
\mathcal F(X,Y)&=2\operatorname{Im}(X^\dagger Y),\\
\mathcal R(X,Y)Z&=Q[d_XP,d_YP]Q Z-i\mathcal F(X,Y)Z\\
&=X(Y^\dagger Z)-Y(X^\dagger Z)-i\mathcal F(X,Y)Z .
\end{aligned}
$$

For independent real tangent probes let $\Delta=g(X,X)g(Y,Y)-g(X,Y)^2>0$. Their metric sectional curvature is

$$
\boxed{K_{\rm rel}(X,Y)=
\frac{g(X,\mathcal R(X,Y)Y)}{\Delta}
=1+\frac{3\mathcal F(X,Y)^2}{4\Delta}.}
$$

The range is $1$ to $4$ by complex Cauchy–Schwarz. With three roles every independent plane has curvature $4$. With four or more roles, two complex-orthogonal unit directions give $\mathcal F=0$ and $K_{\rm rel}=1$. A unit direction and its quarter-turn give $K_{\rm rel}=4$. For dependent probes $\Delta=0$ there is no sectional measurement.

**Same relations, different marker.** On the three-role chart of ES-36 the metric and canonical phase form are

$$
ds^2=\frac{dp^2}{4p(1-p)}+p(1-p)d\theta^2,\qquad A=p\,d\theta .
$$

Keeping every contact, distance and preparation fixed, change the rule for the transported marker to $A'=A+\lambda p(1-p)d\theta$. Its measured curvature density is $1+\lambda(1-2p)$. At $p=3/4$ the values for $\lambda=0,2,4$ are $1,0,-1$. The metric curvature is always $4$. This changes the transport rule, unlike rephasing a local representative which adds only an exact differential and preserves curvature. Only the canonical $\mathcal F$ enters the boxed metric identity. Replacing it by an arbitrary marker reading would change the inferred acceleration incorrectly.

**Classical comparison.** The quotient is Kendall's planar shape space with its Fubini–Study metric. See [Kendall, *Shape Manifolds, Procrustean Metrics, and Complex Projective Spaces*](https://doi.org/10.1112/blms/16.2.81) and [Terek, *Projective spaces, the Fubini–Study metric and a little bit more*](https://math-terek.github.io/texts/projective_space.pdf). The paths and sectional curvature agree with classical geometry. The contact group argument explains why the metric appears under the EMK invariance hypothesis. Multiplying the metric by $\ell^2$ divides sectional curvatures by $\ell^2$. The contacts do not set a physical unit.

### Keep the size and change only the cut

There is a second distinction, independent of the marker. Keep the actual size $\rho=\sqrt M>0$, remove only the common phase after centering and use the least-displacement metric inherited from the same raw vectors $w=\rho n$. Since $\operatorname{Re}(n^\dagger dn)=0$, minimizing over the phase rate gives

$$
g_{\rm size}=d\rho^2+\rho^2g.
$$

This is a different quotient. The raw centered vector space with a retained phase reference is flat. For fields $X,Y$ lifted from the normalized space, independent of $\rho$, the metric and torsion identities give

$$
\widehat\nabla_XY=\nabla_XY-\rho g(X,Y)\partial_\rho,\qquad
\widehat\nabla_X\partial_\rho=\widehat\nabla_{\partial_\rho}X=X/\rho,\qquad
\widehat\nabla_{\partial_\rho}\partial_\rho=0 .
$$

Indeed the radial derivative of the angular metric is $2\rho g$, which fixes the two mixed terms by metric compatibility. Substitution gives zero curvature on radial planes. The angular curvature operator subtracts $g(Y,Z)X-g(X,Z)Y$ from $\mathcal R(X,Y)Z$. Thus on an independent angular plane

$$
\boxed{K_{\rm size}=\frac{K_{\rm rel}-1}{M}
=\frac{3\mathcal F(X,Y)^2}{4M\Delta}.}
$$

This isolates the contribution of normalization. For example a complex-orthogonal plane has sectional value one on the normalized quotient and zero when size is kept. For three roles the angular value is $3/M$ when size is kept. An angular plane at an instant does not constrain the subsequent motion to constant size.

The free geodesic **of this inherited metric** satisfies $\ddot\rho=\rho\|T\|_g^2$ and $\nabla_T T=-2\dot\rho T/\rho$ with $T$ the shape velocity along the path. Equivalently, for initial horizontal data its representative before normalizing can be taken as the straight line $w_0+t v_0$ as long as it avoids zero. Its phase momentum $\operatorname{Im}((w_0+t v_0)^\dagger v_0)$ vanishes throughout if initially zero. Writing $w=\rho n$ and separating the radial and horizontal parts of $\ddot w=0$ gives the two equations. In contrast a constant-size contact has radial covariant acceleration $-\rho p(1-p)$. Even a moving balanced contact requires this acceleration to keep its size fixed. The symmetry argument of ES-38 acts on the normalized quotient. With size present, contact symmetry permits radial terms and no longer selects a unique force-free continuation.
