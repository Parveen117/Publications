# ES-40–42 · Which relative acceleration can we infer?

**24 December 2026 · Tests using the contact records**

[ES-37–39](RELATION_METRIC.md) fix a distance scale on the quotient, distinguish a free law from a driven contact and derive its tangent curvature. We ask which measurements determine that curvature and when it predicts the change of separation. Here acceleration means covariant change per squared affine parameter. No physical clock or gravitational dynamics is supplied.

## ES-40 · Recover the contact plane from the two original interventions

Use any $m\ge3$ equally weighted records. Choose $e=AB,f=BC$, with horizontal contact directions $X=i(D_e-pI)n$, $Y=i(D_f-qI)n$. Write

$$
p=p_{AB},\quad q=p_{BC},\quad r=p_{AC},\quad
p_{ij}=\frac{|z_i-z_j|^2}{2M},\qquad
C=\frac{\det[z_A-z_B,z_C-z_B]}{2M}.
$$

$M$ includes **all** centered roles. The signed ES-32 reading is $C=\mathcal F(X,Y)$. Let $q_\pm$ be the BC shares after the two opposite quarter-turns at AB on copies of the same preparation. They contain more than just a difference,

$$
\boxed{C=\frac{q_+-q_-}{2},\qquad r=q_++q_- -q.}
$$

Indeed with $u=z_A-z_B$, $v=z_C-z_B$, the two new BC differences are $v-u/2\pm Ru/2$. Averaging their squares and dividing by $2M$ gives $(q+r)/2$. Thus the old acquisitions suffice even when the three-number summary of ES-33 ceases to suffice.

### How much of the centered record lies outside the active triple?

Let $\Pi$ be the projection on the two complex contrasts supported on A, B and C. Define $\ell=1-\|\Pi n\|^2$. Summing the three squared internal differences gives $3$ times the squared norm about the triple's own mean. Hence

$$
\ell=1-\tfrac23(p+q+r),\qquad
G=\begin{pmatrix}p(1-p)&b\\ b&q(1-q)\end{pmatrix},
\quad b=\frac{p+q-r}{4}-pq .
$$

$G$ is the **real** tangent Gram matrix. To verify the off-diagonal entry use $X^\dagger Y=n^\dagger D_eD_f n-pq$ and polarize $u,v$. Its imaginary part is $C/2$. Therefore the real Gram determinant $\Delta$ exceeds the complex Gram determinant by $C^2/4$.

The two horizontal projections of the unit role differences have complex Gram determinant $(3/4)\ell$. To see this, take the Gram determinant of $n,u_e,u_f$ in two orders. Eliminating $n$ first gives the projected determinant. Eliminating the pair first gives $1-|u_e^\dagger u_f|^2=3/4$ times the squared residual of $n$. Multiplication by the two contact coefficients contributes $pq$. Combining with ES-39,

$$
\boxed{4\Delta=C^2+3pq\ell,\qquad
K_{\rm rel}=1+\frac{3C^2}{C^2+3pq\ell}\quad(\Delta>0).}
$$

At three roles $\ell=0$ and an independent plane always has $K_{\rm rel}=4$. At $C=0$ with $pq\ell>0$ the phase response vanishes but $K_{\rm rel}=1$. If both terms vanish the probes do not span a real plane. No sectional value can be assigned to that pair.

**Exact consistency and reverse preparation.** The constraints are $p,q\ge0$, $C^2=pq-(p+q-r)^2/4$ and $\ell\ge0$, with $\ell=0$ required for three roles. For $p>0$ set $M=1$ and choose

$$
u=(\sqrt{2p},0),\qquad v=(p+q-r,2C)/\sqrt{2p}.
$$

These reproduce all three gaps and the determinant. Center the triple $(u,0,v)$ in its three slots. Its squared norm is $1-\ell$. Complete the norm using any unit direction in the centered complement with amplitude $\sqrt\ell$ when needed. This is possible with at least four roles. At $p=0$, $C=0$ and $r=q$, use $u=0$ and $v=(\sqrt{2q},0)$. Thus the conditions are sufficient as well as necessary. The completion recovers one compatible preparation. A larger network generally has other preparations with the same local readings.

### A lost sum changes the inferred acceleration

Use complex coordinates for real doublets and the following two centered four-role preparations,

$$
w_1=(2-i,-1-i,2+2i,-3)/3,\qquad
w_2=(3-i,-i,-3+2i,0)/3 .
$$

Both have $M=8/3$. The first is the centered triple $(1-i,-2-i,1+2i)/3$ extended by zero, plus $(1,1,1,-3)/3$. The second has no component outside its triple.

| Reading | First preparation | Second preparation |
|---|---|---|
| $p,q,C$ | $3/16,3/8,3/16$ | $3/16,3/8,3/16$ |
| $q_+,q_-$ | $15/32,3/32$ | $27/32,15/32$ |
| $r$ | $3/16$ | $15/16$ |
| $\ell$ | $1/2$ | $0$ |
| $K_{\rm rel}$ | $7/4$ | $4$ |

The same phase component and the same two initial shares permit different sectional curvatures. Retaining the sum of the already measured outputs resolves this ambiguity. No additional AC intervention is necessary.

### Reproduce the inverse

From this directory run the following in a Python 3.12 session with SymPy 1.14.0. The first call takes two signed interventions on copies. The inverse then uses only their readings and the two baseline shares.

```python
from sympy import Matrix
from geodesic import acquire, infer, prepare

z = Matrix([[2, -1], [-1, -1], [2, 2], [-3, 0]])/3
data = acquire(z)
print(data)
print(infer(4, *data))
print(acquire(prepare(4, *data)) == data)
```

The expected curvature is $7/4$ and the last comparison returns true. The functions require exact feasible data. A null sectional value denotes a dependent pair, distinct from zero curvature. The separate function `acceleration_bounds` accepts interval errors for the two-overlap test in ES-38. It does not solve a noisy multi-contact inverse.

## ES-41 · The relative acceleration of free histories

Consider a smooth family of trajectories $x(t,\epsilon)$ on the quotient, with velocity $T=\partial_t x$, separation vector $W=\partial_\epsilon x$ and acceleration $a=\nabla_T T$. Because the parameters commute and the connection is torsion free, $\nabla_T W=\nabla_W T$. Commuting their next derivatives gives

$$
\boxed{\nabla_T^2 W=\nabla_W a-\mathcal R(W,T)T.}
$$

Here $\nabla_W a$ denotes the covariant derivative across the family, including any change of its velocities or drive. For the ES-38 free law it vanishes. Substitution of ES-39 gives

$$
\boxed{\nabla_T^2W=-\|T\|^2W+g(W,T)T-3g(W,JT)JT.}
$$

This is geodesic deviation, an equation for the **separation vector** of nearby histories. Even for free motion a scalar distance may have positive second derivative due to initial relative velocity. For $W\ne0$,

$$
\frac12\frac{d^2}{dt^2}\|W\|^2
=\|\nabla_TW\|^2+g(W,\nabla_T^2W).
$$

### A direct comparison with the earlier interaction

Initialize $T=X$, $W=Y$ from the two contact directions at the same point and now use the free law. No further active contact is implicit. At the initial instant the acceleration contraction is

$$
\boxed{
-g(Y,\nabla_T^2W)=\Delta+\tfrac34 C^2
=\Delta+\frac{3\phi_{\rm IF10}}{8M^2}
=C^2+\tfrac34 pq\ell .}
$$

The second equality uses the calibrated [ES-32 bridge](COLLECTIVE_SCREEN.md) $\phi_{\rm IF10}=2M^2 C^2$. The identity compares quantities for a shared preparation. It does not derive free motion by adding the IF-10 momentum kick. For the two examples above this contraction is $63/1024$ and $9/256$ respectively. Dividing by $\Delta$ gives the sectional response per unit area squared. For a prescribed unit $T$ and unit perpendicular $W$ the initial longitudinal projection of relative acceleration along $W$ is $-K_{\rm rel}$.

**Retaining the size.** In the second metric of ES-39, take geodesics with initially angular $T=X$ and $W=Y$, expressed as the same angular coordinates. The corresponding acceleration contraction is
$$
-g_{\rm size}(Y,\widehat\nabla_T^2W)
=M\left(\Delta+\tfrac34 C^2-\Delta\right)
=\frac{3\phi_{\rm IF10}}{8M}.
$$

This follows directly from the angular curvature operator. The angular coordinate vectors have squared lengths multiplied by $M$. If instead one normalizes both probes in the size metric, the sectional comparison uses $K_{\rm size}$. The two geodesic experiments have different continuations. In either model actual IF-1 or IF-10 driving needs its own acceleration term.

### Solve the free separation and check it without a marker

Along a unit-speed geodesic $n=n_0\cos s+u\sin s$, the tangent $T$, its quarter-turn $JT$ and constant vectors complex orthogonal to $n_0,u$ are parallel. In that frame,

| Separation component | Equation | Solution for initial value $a$ and derivative $b$ |
|---|---|---|
| Along $T$ | $j''=0$ | $a+bs$ |
| Along $JT$ | $j''=-4j$ | $a\cos(2s)+b\sin(2s)/2$ |
| Remaining complex-orthogonal directions | $j''=-j$ | $a\cos s+b\sin s$ |

Only the first two components occur with three roles. For a finite test start two free paths together. Turn the initial velocity from $u$ to $u_\epsilon=u\cos\epsilon+(\beta i u+w)\sin\epsilon$ with real $\beta$, $w\perp_\mathbb C n_0,u$ and $\beta^2+\|w\|^2=1$. Their representative overlap is exactly

$$
\cos^2 s+\sin^2 s(\cos\epsilon+i\beta\sin\epsilon).
$$

Its squared magnitude gives the observable $\operatorname{tr}(P P_\epsilon)$ without transporting any marker. Differentiating the second path at zero and projecting horizontally gives $W=\beta\sin(2s)JT/2+\sin s\,w$, independently reproducing the two transverse rates. At $s=\pi/2$ the pure $iu$ family refocuses. For a pure $w$ variation and $\cos\epsilon=4/5$, the squared overlap is $16/25$ at the same parameter.

## ES-42 · How to tell curvature, contact drive and projection apart

### An identical prescribed contact sequence preserves separation

Apply the same unitary word $U$ to both histories. Then $|(Un_1)^\dagger(Un_2)|=|n_1^\dagger n_2|$ exactly. This holds even for noncommuting successive contacts. The distance between the two full normalized histories cannot shrink under that common drive. Internal gaps **within** either history can change. Choosing different words in response to different records changes the experiment.

Take the AB interpolation $\theta=t$ on the three-role chart. At $p=1/2$ the central path is geodesic with speed $1/2$. Its neighbors at $p=1/2+\epsilon$ have the same drive. From the metric in ES-39, $a^p=2p(1-p)(2p-1)$ and $a^\theta=0$. Along the central orbit $W=\partial_p$ is parallel since the metric coefficients have zero first derivative there. At this orbit,

$$
\mathcal R(W,T)T=W,\qquad
\nabla_W a=W,\qquad \nabla_T^2 W=0 .
$$

Thus the acceleration gradient cancels the geometric focusing term. A family of **free** geodesics with those initial positions and initial velocities instead has parallel-frame separation coefficient $\cos t$ to first order.

### Matched finite preparations

Use the orthonormal two-mode basis of ES-33. Let $p_-=1/5$, $p_+=4/5$ and for either share put

$$
u_p=(\sqrt{1-p},\sqrt p),\quad
v_p=i(-\sqrt p,\sqrt{1-p}),\qquad c=\sqrt{p(1-p)}=2/5.
$$

The actual horizontal AB contact starts at $u_p$ with velocity $c v_p$. Start a free path with exactly the same data, $g_p(t)=u_p\cos(ct)+v_p\sin(ct)$. With $D=\sqrt{1-\operatorname{tr}(P_-P_+)}=\sin d$, the two separations are

$$
D_{\rm contact}=3/5,\qquad
D_{\rm free}=\tfrac35|\cos(4t/5)|.
$$

For instance the determinant of the two free columns is $(3/5)\cos(2ct)$, whose modulus equals $D$ for two unit complex columns in dimension two. At $t=\pi/2$ the free value is $3(\sqrt5-1)/20$. At $5\pi/8$ the free rays coincide, while the driven histories remain separated. Initial data alone cannot establish the continuation law.

### An apparent meeting in a reduced display

Set $p=1/2$ for both histories. In the first protocol take $\theta_1=t,\theta_2=\pi+t$. In the second take $\theta_1=t,\theta_2=\pi-t$. Both protocols have the same two histories of $p,q$ in the reduced display,

$$
q_{1,2}=\tfrac12\mp\tfrac{\sqrt3}{4}\cos t .
$$

The difference of the displayed scalars satisfies an oscillator equation and vanishes at $t=\pi/2$. Yet the full chord is always one for the first protocol and $|\cos t|$ for the second. At that instant the first protocol gives opposite signed readings $C_1=+\sqrt3/4,C_2=-\sqrt3/4$. In the second both are positive. The latter meeting is between two oppositely moving points on a single geodesic. Their intrinsic distance is $\pi/2-t$ before the meeting, with zero second derivative. Neither an oscillating scalar nor coincidence by itself diagnoses a tidal force.

### Scope and test order

1. Calibrate equal gains, the common phase action and the contact convention. Compare the candidate metric against the invariance of **each** available contact. A single successful word is insufficient.
2. Hold the sources fixed and vary the marker transport as in ES-39. Compare the phase reading with the unmarked projector overlaps. Preserve the sum as well as the difference of the two BC trials.
3. Test the actual continuation against free and driven predictions using the matched initial conditions. Fit no clock or force to the endpoint.

These are exact synthetic comparisons. The curvature and acceleration refer to a specified space of normalized relations. A link to the physical tidal readings discussed in [H266](../native-winding-inertia/H266.md) would require a calibrated map to measured displacements and clocks, a justified continuation law and independent source tests. The results do not establish spacetime curvature, attraction or Einstein's equations.

[Implementation](geodesic.py) · [Exact verifier](verify_geodesic.py) · [Record](geodesic.json)
