# EFE-16A and B · When is the EMK seam a path of free fall?

[Research map](PATHS.md) · [Evolution equations](EVOLUTION.md) · [Long-time result](PERSISTENCE.md) · [General clock test](CLOCKS.md) · [Exact checks](seam.py)

**Hypothesis.** Two equally calibrated directional readings agree all along a path. Would a freely falling probe released tangent to it remain on the path?

For one polarization of a symmetry-reduced gravitational wave, the answer is exactly determined by one normalized velocity. A regular analytic moving geodesic seam even determines a local analytic solution given one clock calibration and a choice of side. With two polarizations, three exact local vacuum solutions have the same seam, clock and entire transverse metric on the seam. At the reference event their required signed accelerations are $0,+3/10,-3/10$. We derive the missing measurement and the full interval of possibilities.

There are two distinct physical questions. Free fall of a massive probe uses a timelike geodesic. Wave propagation uses the null characteristics. We treat both. This is a test **within** a metric and field family, with no assertion that a seam creates gravity.

## 1. Which seam?

[EMK-G1 T4](../emk-recognition-geometry/README.md) proves that the fixed diagonal of a reflection-symmetric surface is an intrinsic geodesic. [H266](../native-winding-inertia/H266.md) uses the paired readings $(e^s,e^{-s})$ and shows how a single equality can miss a tidal sign. Here the paired readings vary with both time and position. A trace of their equality through spacetime is an inverse image of the EMK diagonal. The cut swap on readings need not be an isometry on spacetime.

Take the areal coordinates of [EFE-15](EVOLUTION.md), $t>0$, with two marked commuting symmetry directions $x,y$, equally normalized. Use fixed reference units, $c=1$, vacuum and zero cosmological constant. On a local patch let

$$
g=A(-dt^2+dz^2)+t\,dX^\top Q\,dX,\quad X=(x,y)^\top,\qquad
A=e^{\lambda/2}/\sqrt t,\quad
Q=\begin{pmatrix} e^s\cosh r&\sinh r\\ \sinh r&e^{-s}\cosh r\end{pmatrix}.
$$

$Q$ is positive with determinant one. From the orbit Gram matrix $G_{ij}=\tau(E_iE_j)$ for $i,j=x,y$, recover $t=\sqrt{\det G}$, $Q=G/t$, $s=\frac12\log(Q_{11}/Q_{22})$, $r=\operatorname{arsinh} Q_{12}$. Swapping the axes sends $(s,r)$ to $(-s,r)$. The seam means $s=0$. The second polarization $r$ can remain visible there. The diagonal sector $r\equiv0$ has $s=P$ of EFE-15. The symbol $Q$ here is a real orbit metric, distinct from the Hermitian carrier in [EFE-13](SIGNATURE.md).

Consider a graph $z=Z(t)$ on which $s=0$, at fixed $x,y$ (zero conserved orbit momenta). The full equality set includes the symmetry orbits. This choice singles out a path orthogonal to them. Angles and coordinates are marked. Changing unequal axis gains moves the seam. The areal gauge fixes $t$ by the orbit area and $z$ locally by its conjugate up to sign and origin for the chosen normalization. A line of constant slope on an arbitrary plot has no invariant significance.

The shape variables $F=(r,s)$ have metric
$\tfrac12\mathrm{tr}[(Q^{-1}dQ)^2]=dr^2+\cosh^2 r\,ds^2$, where the trace is of the matrix product. Write its inner product as $\langle\, ,\,\rangle$. The vacuum equations in these variables are

$$
D_t F_t+t^{-1}F_t-D_z F_z=0,\qquad
\lambda_t=t(|F_t|^2+|F_z|^2),\qquad
\lambda_z=2t\langle F_t,F_z\rangle . \tag{1}
$$

Here $D$ uses the shape metric. Equivalently, for $L=\partial_{tt}+t^{-1}\partial_t-\partial_{zz}$,
$Lr=\sinh r\cosh r(s_t^2-s_z^2)$ and $Ls=-2\tanh r(r_ts_t-r_zs_z)$. These follow also from the usual Gowdy fields $P=s+\log\cosh r$, $U=e^{-s}\tanh r$ in $e^P(dx+Udy)^2+e^{-P}dy^2$. Substitution gives the displayed $Q$ and $dP^2+e^{2P}dU^2=dr^2+\cosh^2r\,ds^2$. The constraints for $\lambda$ are compatible by the first equation. [The certificate](seam.py) constructs the coordinate connection and verifies all sixteen Ricci components after substitution.

## 2. The force required to follow a seam

Primes on quantities along the path mean total derivatives in $t$. Set

$$
v=Z',\quad d=1-v^2>0,\quad N=\frac{d\tau}{dt}=\sqrt{A d},\qquad
W=\frac{v}{\sqrt t\,N}=\frac{1}{\sqrt t}\frac{dZ}{d\tau}.
$$

The physical tangent and chosen unit normal are $T=(\partial_t+v\partial_z)/N$ and $n=(v\partial_t+\partial_z)/N$. Since the tangent is unit and the orbit momenta vanish, its acceleration has just one possible component $a_n=g(n,\nabla_T T)$. This is the signed thrust per unit mass needed to follow the graph. A freely falling probe has $a_n=0$ even when nearby probes accelerate relative to it.

**Identity.** Put $R=(r|_{\rm seam})'$, $u=r_z|_{\rm seam}$, $q=s_z|_{\rm seam}$, $C=\cosh r$. Then

$$
\boxed{a_n=\sqrt t\,W' +\frac{t}{2N} R (d u+vR).} \tag{2}
$$

**Proof.** In the conformal base the projection of the geodesic equation gives
$N a_n=v'/d+[\lambda_z+v(\lambda_t-1/t)]/4$.
The lapse satisfies $N'/N=(\lambda'-1/t)/4-vv'/d$ with $\lambda'=\lambda_t+v\lambda_z$. Subtracting $N\sqrt t\, W'$ leaves
$[(1+v^2)\lambda_z+2v\lambda_t]/4=t\langle F_t+vF_z,F_z+vF_t\rangle/2$.
On the equality path $s_t=-v q$ and $r_t=R-vu$. This gives (2). The same substitutions in the other constraint give

$$
\lambda'=t[R^2+d(u^2+C^2 q^2)] . \tag{3}
$$

Only the two first-order metric laws enter these identities. For the local existence and tidal claims below we use the full vacuum equations.

## 3. EFE-16A · A complete criterion for one polarization

For $r\equiv0$, the graph is a free-fall path **if and only if $W$ is constant throughout it**. Equivalently

$$
\boxed{v'=\frac{v d}{4}\left(\frac1t+t d\,q^2\right).} \tag{4}
$$

Indeed $\lambda_z=-2tvq^2$ and $\lambda_t=t(1+v^2)q^2$. This result includes $q=0$ when a seam path is supplied separately. A stationary seam is always geodesic. On a connected interval a geodesic seam that is at rest once stays at rest, since $N,\sqrt t>0$ and $W$ is conserved. A moving one has fixed sign of $v$ and strictly increasing $|v|$ in increasing areal time. These are calibrated velocity statements. The proper acceleration remains zero.

**Two controls.** The exact local solution $s=kz$, $\lambda=k^2t^2/2+\lambda_0$ admits a stationary regular seam at $z=0$ for $k\ne0$. In contrast,

$$
s=z-\tfrac12\log t,\qquad
\lambda=t^2/2+\tfrac14\log t-z+\lambda_0
$$

solves the same equations and has a regular timelike equality path for $t>1/2$. Its $v=1/(2t)$ decreases. At $t=1$ with $\lambda_0$ chosen so that $N=1$, $a_n=-85/96$. Exact equality everywhere along that path fails to guarantee free fall. These solutions are local on the lifted coordinate, with no periodicity assumed.

**Finite rejection without differentiating the velocity.** For a moving geodesic set $B(w)=w^2/(1-w^2)$ for speed $w=|v|$. Equation (4) integrates to

$$
\log\!\left[\left(\frac{B(w_2)}{B(w_1)}\right)^2\frac{t_1}{t_2}\right]
=\int_{t_1}^{t_2} t d q^2\,dt\ge0 .
$$

For independently bounded endpoint speeds in $(0,1)$, substitute the largest second speed and smallest first speed. An upper ratio below one rules out a geodesic in this model. The drifting control at $t=1,4$ with errors at most $1/32$ gives an upper ratio $638401/323352324<1$. Passing the inequality is only necessary. If clock readings are available, disjoint intervals for $W$ also reject free fall in the polarized model.

### What nearby free probes should do

On a geodesic seam the two Killing variation fields have the same length $\ell=\sqrt t$. Their unit directions are parallel along the trajectory by the diagonal connection. Translations in $x$ and $y$ map geodesics to geodesics, hence these are Jacobi fields. Writing overdots for proper time, one obtains

$$
E=-\frac{\ddot\ell}{\ell}
=\frac{1}{N^2}\left(\frac{1}{4t^2}+\frac{N'}{2tN}\right)
=\frac{d(1+t^2 d q^2)}{8t^2 N^2}
=\frac{v'}{2tvN^2}\quad (v\ne0\text{ for the last equality}).
$$

The last two forms use (4). The two transverse fractional relative accelerations are $-E,-E$. The longitudinal one is $+2E$ because the vacuum Ricci trace vanishes and reflection in each orbit axis removes mixed tidal terms. The program also checks both transverse entries directly from the Riemann tensor. Thus an accelerometer on the central path can read zero while surrounding separations change. The identification of the tidal field requires the stated symmetry and field laws.

### Reverse construction from a moving graph

Let $Z(t)$ be real analytic with $0<|v|<1$ and define

$$
Q_0(t)=\frac{4v'/(v d)-1/t}{t d}.
$$

**Local inverse theorem.** There is a regular polarized vacuum equality graph in free fall with this trajectory near a point exactly when $Q_0>0$ there. Here regular means $s_z\ne0$. The reconstruction is unique among analytic solutions after choosing the sign of $s_z$ and one positive clock calibration in the marked gauge.

Necessity follows from $Q_0=q^2$. For sufficiency prescribe $s|_Z=0$, $s_z|_Z=\pm\sqrt{Q_0}$. In coordinates $(t,\zeta=z-Z(t))$ the coefficient of $s_{\zeta\zeta}$ in $Ls=0$ is $-d\ne0$. The analytic noncharacteristic Cauchy theorem gives a unique local solution on both sides. Integrate the closed pair for $\lambda$ with one additive constant, fixed by $N$ at one point. Equation (4) now proves free fall. Conversely, the reconstructed $N$ is a positive constant times $|v|/\sqrt t$, and swapping the two axes exchanges the signs of $q$. Choosing $q$ separately at every point would generally break smoothness. This is a local analytic inverse using a timelike record, with no claim of a general stable spacetime initial-value problem.

For instance $Z=t^2/4$ near $t=1$ has $v=t/2$, $Q_0=(4-d)/(t^2d^2)>0$. At $t=1$, $q^2=52/9$. Setting $N(1)=1$ gives tidal rates $(-1/2,-1/2,+1)$ in the chosen units. This solution is defined by the analytic construction. A stationary graph alone leaves $q$ free. With its full lapse history, (3) supplies $q^2$ there too. See [EFE-16C](PERSISTENCE.md) for the stronger restrictions under periodicity and indefinite expansion.

## 4. EFE-16B · Exactly what is hidden with two polarizations?

Keep the complete records $Z(t),N(t),Q|_Z(t)$, including the off-diagonal value. From these data compute $R$, $C$, $W$ and $\lambda=4\log N-2\log d+\log t$ along the graph. Define

$$
B^2=\frac{\lambda'/t-R^2}{d},\qquad
a_0=\sqrt t\,W'+\frac{tvR^2}{2N},\qquad
w=\frac{t d |R| B}{2N}.
$$

$B$ in this section is a nonnegative gradient magnitude. A regular seam requires $B^2>0$. If $R=0$ the acceleration is $a_0$. At an event with $B^2>0$ and $R\ne0$ the **exact set of possible signed accelerations** for local analytic regular realizations of these analytic data is

$$
\boxed{\quad a_0-w<a_n<a_0+w .\quad}
$$

**Proof.** Equation (3) fixes $u^2+C^2q^2=B^2$ and regularity excludes $q=0$. Thus $-B<u<B$. Equation (2) sends this interval onto the displayed interval. For attainment choose any constant $-1<p<1$, set $u=pB$ and $q=\pm B\sqrt{1-p^2}/C$ along the graph. Use these $z$ derivatives with the given $r|_Z$ and $s|_Z=0$ as analytic data. Both wave equations in (1) have leading normal coefficient $-d$. Solve locally, then integrate the closed constraints. Equation (3) reproduces the prescribed $\lambda'$ along the graph, so matching at one point gives exactly the original clock record. This proves attainability for each interior value. The endpoints arise only as limits of regular data.

With $R\ne0$ a single **additional signed spatial derivative**

$$
u=\partial_z Q_{12}/\sqrt{1+Q_{12}^2}
$$

settles the acceleration. Conversely an accelerometer gives $u=2N(a_n-a_0)/(t d R)$. At fixed other data an absolute derivative error $\epsilon$ in $u$ produces acceleration uncertainty $t d |R|\epsilon/(2N)$. Unknown derivatives of the clock and path need separate budgets. If a whole analytic free-fall history is hypothesized where $R\ne0$, setting $a_n=0$ fixes $u$ pointwise. The strict interval test at each point is locally sufficient by the same analytic construction with variable $p=u/B$.

### Three vacuum histories indistinguishable on the seam

For $z=0$ prescribe $s=0$, $r=\log t$, $B=1$ and

$$
r_z=p,\qquad s_z=\sqrt{1-p^2}/\cosh r,\qquad
\lambda|_{z=0}=\log t+(t^2-1)/2 .
$$

Equation (3) gives $\lambda'=1/t+t$ for every $p$. Thus $N=\exp[(t^2-1)/8]$ and the entire Gram history are identical. However $\lambda_z=2p$ and $a_n=p/(2N)$.

| $p$ | $s_z$ at $t=1$ | $W$ throughout | Signed acceleration at $t=1$ |
|---:|---:|---:|---:|
| $0$ | $1$ | $0$ | $0$ |
| $3/5$ | $4/5$ | $0$ | $3/10$ |
| $-3/5$ | $4/5$ | $0$ | $-3/10$ |

Reversing the chosen normal reverses the signed acceleration. Reflecting $z$ together with the swap of $x,y$ interchanges the last two constructions while preserving the positive sign of $s_z$. Zero versus nonzero acceleration is independent of orientation. These are local vacuum solutions by the preceding existence proof. They are not observational datasets.

**What restores the original mirror argument?** At $z=0$ a spacetime reflection $z\mapsto-z$ combined with $x\leftrightarrow y$ preserves the metric when $s$ is odd and $r,\lambda$ are even. It gives $u=0$ and $W=0$, hence free fall. Merely reading equal diagonal entries does not enforce this symmetry off the seam. In the example, the first row has the reflection by analytic uniqueness. This is an explicit case of the [cut-record completeness criterion](../native-cut-record-completeness/THEOREM.md). Two histories with identical retained records can require different continuations.

## 5. Does a seam carry the gravitational wave itself?

The wave equations in (1) have principal part $\partial_{tt}-\partial_{zz}$. Their two characteristic directions in the base are $dz/dt=\pm1$, also the null directions of $A(-dt^2+dz^2)$. A timelike seam has $|v|<1$ and cannot itself be either characteristic. A null seam, if supplied, is a different case. The proper-time formulas above do not extend to it. With $|v|>1$ the equality pattern is spacelike in this chart and a massive probe cannot follow it.

A freely falling body may remain on an equality path while the wave characteristics cross it. A path by itself need not identify the field. The moving polarized inverse, the extra derivative in the two-polarization model and the long-time periodic constraint are separate statements with different data.

## Sources and scope

[Ringström's review](https://doi.org/10.12942/lrr-2010-2) develops the classical Gowdy equations. [Szybka and Cieślik](https://arxiv.org/abs/2010.12549) examine free fall and deviation in a particular standing wave, including stationary geodesics at antinodes. A zero of the marked log-length difference here need not be an antinode. The inverse construction uses the [analytic Cauchy theorem](https://encyclopediaofmath.org/wiki/Cauchy-Kovalevskaya_theorem). No global extension of arbitrary local analytic graphs, experimental calibration or priority is asserted. The [certificate](seam.py) checks the metric reduction, mixed derivative identity, force, reverse algebra, explicit controls and independent tidal calculation. The existence and interval theorems rely on the written proofs.
