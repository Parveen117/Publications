# ES-16–18 · Does the next screen follow from the current relation?

[ES-13–15](AUTONOMY.md) gave an intrinsic continuation test and an order defect. Here we distinguish a closed update once an interaction is chosen from a unique update selected by the primitive identities.

## ES-16 · An obstruction with the original input access

In [ES-9](PRESENT.md) a screen could steer using only the current planar signal $p=(x,y)$. Remove the calibrated gain input. If it responds only to the direction, then $Q(\lambda p)=Q(p)$ for all $\lambda>0$. Differentiating on a smooth patch gives $xQ_x+yQ_y=0$. Off zero, the two derivatives are linearly dependent, so

$$
\boxed{Q[Q_x,Q_y]Q=0.}
$$

The screen may still wind around the missing point. A nontrivial global return on a punctured domain need not be a nonzero local two-form. Homogeneity is the direction-only hypothesis. Allowing absolute amplitude dependence would introduce a radial response law. For example ES-6 with $\psi=\phi+\pi/2$ gives $\Omega=-a'(\rho)d\rho\wedge d\phi$ for a visible radius $\rho$ and any smooth tilt cosine $a(\rho)$ in $(0,1)$. The algebra does not specify that function.

## ES-17 · A closed comparison model with no prescribed gain

**Change of access.** The upstream cut still delivers $w=(x,y,z)$, but now the whole current field can enter a reference path before compression. This is a strictly different receiver from ES-9. No decoder is given $z$ or a baseline reading. The following interaction is proposed for testing. It is not implied by $R^2=-I$.

1. Prepare the reference by a negative EMK quarter-turn on the first two components and leave the third alone, $T=\operatorname{diag}(-R,1)$.
2. Use the two-dimensional orthogonal screen whose response to that reference is zero. Among rank-two orthoprojectors this fixes the screen uniquely since its kernel must contain $Tw$.
3. To test evolution, repeat the ES-8 turn $U(x,y,z)=(-z,y,x)$. The two rotations act on different pairs. No new clock is defined.

For $w\ne0$, put $r=\|w\|$, $n=Tw/r$. All settings and their next values follow from the current relation,

$$
Q(w)=I-nn^\top,\qquad M=TUT^\top,\qquad
\boxed{Q_{j+1}=M Q_j M^\top.}
$$

Indeed $TUw=M Tw$ and both maps preserve the norm. Explicitly $M(x,y,z)=(x,z,-y)$. Thus $M^4=I$ and every initialized plane returns within four turns. This evolution is autonomous and reversible for this interaction. It can be implemented algebraically by evaluation on the present state or by conjugating the previous plane. The plane alone forgets the sign and magnitude of $w$.

### Derive the readout

Write $\rho=\sqrt{x^2+y^2}>0$, $h=(x,y,0)/\rho$, $g=Rh$ in the visible plane and $e=e_3$. Then $n=(-\rho g+ze)/r$. A calibrated oriented frame of the screen is $[h,q]$ with $q=(z g+\rho e)/r$. Reporting components in this frame is part of the readout. The ideal outputs are

$$
u=h^\top w=\rho,\qquad v=q^\top w=\frac{\rho z}{r},\qquad
z=\frac{uv}{\sqrt{u^2-v^2}},\qquad u>|v|.
$$

Thus the previous first component in the chosen ES-8 orbit is readable from the current output. The azimuth remains hidden. In particular this two-scalar display is not faithful for all EMK futures. At $\rho=0$ and $z\ne0$ the projected vector is zero and the displayed frame is undefined. At $w=0$ even the plane is undetermined.

### Sensitivity and a derived stability radius

Holding the plane and its ports fixed gives the geometric coupling $b=q^\top e=\rho/r$. Recomputing the reference when the signal varies instead gives the total differential response at fixed $x,y$,

$$
\boxed{\frac{\partial v}{\partial z}=\frac{\rho^3}{r^3}=b^3,\qquad
\left.\frac{\partial z}{\partial v}\right|_u=b^{-3}.}
$$

This cubic law follows by differentiating the output. Direct calibration with a frozen screen overestimates sensitivity for $0<b<1$. Separately, the exact distance of $(u,v)$ to the nearest boundary of the invertible output wedge is

$$
\boxed{m=\frac{u-|v|}{\sqrt2}.}
$$

Every closed Euclidean error disk of radius less than $m$ lies in a compact subset of the wedge and gives a bounded set of compatible third coordinates. At equality the disk touches a nonzero boundary point. Interior points on the segment to that point have unbounded inverse. This is the first loss of bounded inversion, not a claim that every smaller error is acceptable. If $u$ is exact and only $v$ varies by $\epsilon<u-|v|$, the sharp inverse endpoints are $z(u,v-\epsilon)$ and $z(u,v+\epsilon)$ by strict monotonicity.

## ES-18 · Curvature of the initialized family

Use the projected derivative of [ES-12](WINDING.md). For any two independent variations $\xi,\eta$ of the **present** input, the signed coefficient in the oriented frame above is

$$
\Omega_w(\xi,\eta)
=n\cdot(\partial_\xi n\times\partial_\eta n)
=\frac{\det[w,\xi,\eta]}{r^3}.
$$

To verify this, differentiate $n=Tw/r$. The two normalization terms parallel to $n$ drop out of the determinant, and $\det T=1$. Equivalently compress the commutator of the two derivatives of $Q$. This is the classical area form on the normal sphere pulled back to input space. Compare [sphere transport, Example 18.10](https://math.ucla.edu/~sucharit/120A-notes.html). At fixed $z$ the result is

$$
\boxed{\Omega_{xy}=\frac{z}{r^3}
=\frac{z}{\rho^3}\left.\frac{\partial v}{\partial z}\right|_{x,y}.}
$$

The relation to sensitivity is specific to the chosen ports. The oriented coefficient uses the normal $Tw/r$. Reversing the chosen normal changes the scalar sign. The operator $Q[dQ,dQ]Q$ evaluated as a commutator does not depend on that sign convention.

**Closed transport of curvature.** For transported probes one has
$\Omega_{Uw}(U\xi,U\eta)=\Omega_w(\xi,\eta)$.
The matrix response also closes, with no oriented-frame choice. Differentiate $Q(Uw)=M Q(w)M^\top$ along two variations and compress their commutator. This gives
$$
F_{Uw}(U\xi,U\eta)=M F_w(\xi,\eta)M^\top .
$$
For fixed laboratory probes the vector of coefficients
$H=(\Omega_{yz},\Omega_{zx},\Omega_{xy})=w/r^3$
obeys $H_{j+1}=U H_j$. Its initial sign and scale require more information than the unoriented plane alone. This describes a two-parameter family of preparations advanced by the same update. A single discrete orbit does not sample a two-form by itself.

**Exact witness.** At $(3,4,12)$ the screen reports $(5,60/13)$, from which the inverse returns $12$. The frozen gain is $5/13$, the total sensitivity $125/2197$, the local curvature coefficient $12/2197$, and the stability radius $5/(13\sqrt2)$. Four steps give successive fixed-axis coefficients $(12,3,-12,-3)/2197$ before return. Under $w\mapsto\lambda w$ for $\lambda>0$, the plane and total sensitivity stay fixed, $m$ scales by $\lambda$ and the laboratory density scales by $\lambda^{-2}$. Growing density along a shrinking ray therefore coexists with a shrinking reliable output margin.

### What is and is not selected

| Same primitives, varied operation | Outcome |
|---|---|
| Direction-only planar steering | Zero local two-form off the centre by ES-16. |
| Full current reference $Tw$ | The autonomous screen, cubic response and curvature above. |
| Full current reference $w$ instead of $Tw$ | The same signed sphere area formula, yet $Q(w)w=0$ for every input. The two projected components alone carry no signal. |
| Same reference $Tw$, identity continuation | A stationary plane at every state. The family still has a nonzero area form. |

Even norm-preserving choices admit these incompatible receivers. The algebra supplies a branch order law, while a unique autonomous screen dynamics requires a selection principle for the reference, its access and the next arrow. A closed conditional law has been exhibited. The examples exclude a universal inference from curvature to information recovery, an irreversible time direction or a gravity law.

**Discrimination experiment.** Keep the upstream transfer fixed and compare the reference on, frozen and bypassed. Withhold $z$ for scoring. Vary it symmetrically about a nonzero bias at fixed $x,y$ and compare the shrinking-step slopes $b^3$ and $b$. Independently calibrate the planes at nearby $x,y$ to estimate the commutator. Reverse the order of the probes and run the unturned-reference control. Orientation leakage and the physical cost of splitting or retaining the incident signal must be tested separately. These are model predictions with no laboratory measurements.
