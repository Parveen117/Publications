# ES-28–30 · How many real readings can follow every turn?

**24 December 2026 · Single acquisition.** [ES-25](PARITY.md) bounds how much a *matched linear projection* misses. Can a clever nonlinear screen encode what left the original subspace? For three real input coordinates and three continuous real readings there is still a blind angle. With four readings we can build a single fixed linear receiver that works for every angle. We derive the general result and identify its assumptions.

## Experiment and quantifiers

Keep the calibrated active EMK space $V$, the real $k$-dimensional input subspace $E$ and $U_\theta=e^{\theta R}K$ from ES-25. The unknown is $x\in E$ with $\|x\|\le1$. The experiment produces

$$
y=F(U_\theta x)+e,\qquad \|e\|\le\varepsilon,\qquad
\widehat x=g_\theta(y).
$$

- The upstream cut passes the turned vector to the receiver. The same continuous $F:V\to\mathbb R^q$ operates at every setting. It can be designed for the known subspace and menu of settings. It receives no separate angle tag.
- The decoder knows the actual signed angle and may be arbitrary. Each trial uses **one** setting and one vector of readings. Multiple independent views of the same unknown are a different experiment.
- Errors are adversarial in the Euclidean norm **after** encoding. For error bounds, require $F$ to be 1-Lipschitz on the unit ball. This fixes the gain budget. No such bound is needed for the exact collision.
- Continuous angles are an additional family of operations built from the primitive pair. They are not forced as a physical control by two discrete operators. Angles separated by $\pi$ yield the same input set with labels $x,-x$ exchanged.

## ES-28 · A collision that survives nonlinear encoding

**Theorem.** Suppose $k$ is odd and $q\le k$. For every fixed $E$, continuous $F$ and radius $0<r\le1$, there exist a setting $\theta$ and a unit vector $u\in E$ such that

$$
\boxed{ F(U_\theta r u)=F(-U_\theta r u). }
$$

The worst reconstruction error over all angles and the unit ball is at least one, even in the absence of noise. The zero decoder attains one. The colliding direction and angle can depend on the radius and the hardware.

**Proof.** Pad the output with zeros to dimension $k$. Choose orthonormal coordinates in $E$. On its unit sphere form

$$
h_\theta(u)=\tfrac12\big(F(U_\theta r u)-F(-U_\theta r u)\big).
$$

This map is odd in $u$ even when $F$ has a bias or an even nonlinear part. Also $h_{\theta+\pi}=-h_\theta$. For $k=1$ the sign reversal gives a zero by continuity. Otherwise suppose all values are nonzero. Normalize $h_\theta$ to unit length. Over a half-turn this gives a homotopy between an odd self-map of $S^{k-1}$ and its negative. By [Borsuk's odd degree theorem, M. Taylor, Theorem 1.1](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2021/11/borsuk.pdf), the first map has odd integer degree. Composing with the antipodal map multiplies degree by $\operatorname{sign}\det(-I_k)=(-1)^k=-1$. Homotopy invariance would force the degree to be zero. Hence a collision occurs. At the shared reading the triangle inequality forces at least one of the two errors to be at least $r$. Set $r=1$.

Only the sign reversal of the action and continuity of the path entered this topological proof. The EMK pair supplies an isometric path with known distances between settings. Noncommutativity alone does not imply this theorem for arbitrary menus.

### When the geometric setting returns, must the response remember orientation?

Allow the encoder itself to move continuously, as a jointly continuous $F_\theta(z)$. A projectively periodic screen $F_{\theta+\pi}=F_\theta$ still has the same collision, by the identical argument. The subspace already returns after a half-turn, $U_{\theta+\pi}E=U_\theta E$. Recovering the input through every setting requires a distinction at that return.

More precisely, take $q=k$ odd and a radius $r>0$. Suppose all antipodal half-separations of the moving receiver are at least $r\sigma>0$ at that radius. For **every** starting angle $a$,

$$
\boxed{\max_{z\in U_aE,\ \|z\|=r}
\|F_{a+\pi}(z)-F_a(z)\|\ \ge 2r\sigma.}
$$

Indeed the normalized $h_a$ and $h_{a+\pi}$ with moving encoders are homotopic along the path. Hence $h_a$ and $-h_{a+\pi}$ after normalization have opposite degrees. At some common $u$ they point in opposite directions, since otherwise normalized straight interpolation would be a homotopy. For $k=1$ continuity keeps the sign of $h_\theta(1)$ fixed and gives the same conclusion. Thus $\|h_a(u)+h_{a+\pi}(u)\|\ge 2r\sigma$. With $z=U_a r u$ the sum is half the difference of the response changes evaluated at $z$ and $-z$, up to overall sign. At least one response change is as large as the sum's norm.

An orthonormal basis matrix $X$ for $E$ gives equality with $F_\theta=\sigma X^\top U_\theta^\top$. This receiver can use an external signed angle. If only the returned subspace is available, it cannot tell the two orientations apart. The bound concerns the distinguishing response. It does not select its mechanism, require dissipative storage or identify it with thermodynamic entropy.

**Consequence for bounded noise.** Suppose a moving screen is allowed a normalized change at return of at most $\rho\in[0,1]$. That means the left side in the box is at most $2r\rho$ at every starting angle and every radius $0<r\le1$. With all angles allowed, the best achievable worst error over such nonexpansive continuous moving receivers and decoders, for **each** fixed odd $E$, is

$$
\mathcal E_{\rm move}(\rho,\varepsilon)=
\begin{cases}
1 & \rho=0,\\
\min(1,\varepsilon/\rho)&0<\rho\le1 .
\end{cases}
$$

At a fixed radius, compactness over a closed half-turn and the unit sphere gives a minimum antipodal half-separation. If positive, the return bound applied on that interval shows it is at most $r\rho$. For $\rho=0$ this forces a collision, including at zero noise. Otherwise, at radius $r=\min(1,\varepsilon/\rho)>0$ the two error balls meet at their midpoint. Zero radius gives the trivial lower bound. Equality follows from the scaled moving receiver above at $\sigma=\rho$ by division by $\rho$ or by returning zero. In particular, targeting worst error at most $0<\tau<1$ at positive noise requires $\rho\ge\varepsilon/\tau$, attainable when this is at most one. This is a minimum change conditional on a task and a noise scale. There is no positive universal choice of $\rho$.

## ES-29 · Exact finite-menu price of bounded noise

Take $q=k$ odd and a nonempty finite set of distinct settings modulo $\pi$. Sort their representatives in $[0,\pi)$ and close the list with the first angle plus $\pi$. Let $\Delta$ be the **largest** adjacent gap, including this last gap. Put $s=\sin(\Delta/2)>0$. Then

$$
\boxed{\inf_{E,F,(g_\theta)}\ \sup_{\theta,x,e}
\|g_\theta(F(U_\theta x)+e)-x\|=\min(1,\varepsilon/s).}
$$

The supremum uses the stated menu, unit ball and error budget. The infimum allows the designer to choose the input subspace of given rank in $V$ and a fixed nonexpansive encoder. The lower bound holds for **each** fixed subspace. The upper construction gives an optimal design and need not work for a prescribed subspace.

**Lower bound.** At any radius $r>0$ in the ball, if some sampled $h$ vanishes the half-separation is zero. Otherwise normalize all the sampled maps. Somewhere along the closed list two neighbors have different degrees, since the last is the negative of the first. For $k=1$ use a sign switch at $u=1$. For higher $k$, at some common $u$ those neighbors point in opposite directions. Otherwise their straight interpolation followed by normalization is a homotopy. Write $a,b$ for the adjacent angles there. The Lipschitz bound on each of the two terms of $h$ gives

$$
\|h_a(u)\|+\|h_b(u)\|=\|h_a(u)-h_b(u)\|
\le r\|(U_a-U_b)u\|=2r\sin((b-a)/2)\le2rs.
$$

The distance identity follows from $R^\top=-R$ and $R^2=-I$. Thus some sampled antipodal pair has half-separation at most $rs$. The virtual endpoint only swaps the pair at the first setting. Choose $r=\min(1,\varepsilon/s)$, with zero noise giving the trivial lower bound zero. Both readings can be moved to their midpoint by admissible errors, forcing worst error at least $r$.

**Attainment.** Keep $(k-1)/2$ whole blocks and a line of angle $b$ on one more. Let $F$ report orthonormal coordinates of the projection onto $E$. On the whole blocks the action is isometric. On the line it has coefficient $\cos(\theta-2b)$. Put its zero $2b+\pi/2$ at the midpoint of a largest gap modulo $\pi$. The smallest absolute sampled coefficient is exactly $s$. Apply the inverse at each setting, or use the zero decoder if $\varepsilon\ge s$. For even $k$ the best design uses whole blocks and gives $\min(1,\varepsilon)$ for finite or continuous menus. The matching lower bound follows from a pair of radius $\min(1,\varepsilon)$ at any one angle by nonexpansiveness.

| Menu, odd $k$ | Best guaranteed gain $s$ in the design | Worst error at $\varepsilon=1/100$ |
|---|---|---|
| One known turn | $1$ | $1/100$ |
| $K,L$ | $1/\sqrt2$ | $\sqrt2/100$ |
| $0,\pi/3,2\pi/3$ | $1/2$ | $1/50$ |
| $0,\pi/6,\pi/2$ | $1/\sqrt2$ | $\sqrt2/100$ |
| All angles | Collision | $1$ even at zero noise |

For $N$ equally spaced settings modulo $\pi$ the denominator is $\sin(\pi/(2N))$. At zero noise every finite menu admits exact reconstruction in the optimal design. Requiring a single receiver to cover a continuum changes that conclusion. Enlarging the menu increases the range of possible actions before one observation. Acquiring additional measurements of the same input can instead help, as in [ES-13](AUTONOMY.md).

## ES-30 · One additional real output always suffices with a redesigned receiver

**Theorem.** For every odd-dimensional $E$ one can choose a fixed linear receiver with $k+1$ orthonormal rows such that for all angles and all $x\in E$,

$$
\boxed{\|x\|/\sqrt2\le\|F U_\theta x\|\le\|x\|.}
$$

Thus the minimal output count for uniform exact decoding over the whole turn is $k+1$, even against continuous nonlinear competitors. A known-angle left inverse has worst error at most $\sqrt2\,\varepsilon$, capped at one by switching to the zero decoder.

**Construction.** Let $H=KE$, $A=\Pi_H R|_H$. In $H$ choose orthonormal pairs $u_j,v_j$ and one remaining unit vector $d$ with

$$
Au_j=c_jv_j,\quad Av_j=-c_ju_j,\quad 0\le c_j\le1,\quad Ad=0.
$$

Indeed $A$ is skew and a contraction. For a positive eigenvalue $c^2$ of $-A^2$, take a unit eigenvector $u$ and $v=Au/c$. They are orthonormal and the pair's orthogonal complement is invariant. Repeat, then pair off the kernel arbitrarily except for one vector. For each pair take

$$
w_j=\frac{u_j-Rv_j}{\sqrt{2+2c_j}},\qquad
Rw_j=\frac{Ru_j+v_j}{\sqrt{2+2c_j}} .
$$

Use $w_j,Rw_j$ and the final $d,Rd$ as the rows of $F$ after transposition. They are orthonormal since mixed products between different pairs and their turns vanish. On the input pair $u_j,v_j$ the two respective rows give $\sqrt{(1+c_j)/2}\,I_2$. On $d$ the last rows give $(1,0)^\top$. All other blocks vanish. The row space is $R$-invariant, so each further turn just rotates the output pairs. Equivalently, with $X$ an orthonormal basis matrix of $E$ and $M_\theta=F U_\theta X$, use

$$
\widehat x=X(M_\theta^\top M_\theta)^{-1}M_\theta^\top y.
$$

Every squared singular value lies between $1/2$ and one. For one input coordinate the construction is isometric. For three, take $H$ spanned by the first three positive axes in $V=\mathbb R^6$. The first two axes share a plane of readings with gain $1/\sqrt2$. The third uses a whole plane with unit gain. The same four output rows work through the full turn.

**Sharp uniform linear constant.** For odd $k\ge3$ and $m\ge k$, take $H$ spanned by $k$ positive axes, so $H\perp RH$. Suppose a linear contraction into $\mathbb R^{k+1}$ had minimum gain greater than $1/\sqrt2$ on both $H$ and $RH$. Their two $k$-dimensional images must intersect in dimension at least $k-1$. For a common unit output $y$ there are preimages $a\in H,b\in RH$ with norms strictly below $\sqrt2$. From $\langle F^\top y,a\rangle=\langle F^\top y,b\rangle=1$ each orthogonal component of $F^\top y$ on $H,RH$ has norm greater than $1/\sqrt2$. This contradicts contractivity. This sharpness assertion concerns linear receivers and the worst subspace in the stated dimensions.

**Two ways to change the experiment.** The construction can reorient all rows. Simply appending a scalar to the old matched projection can fail. On the three positive axes just used, at $L$ all three old rows vanish and a fourth linear row cannot distinguish three unknowns. Conversely, when the angle is supplied **before** compression, the moving receiver $F_\theta=X^\top U_\theta^\top$ recovers the coordinates isometrically with $k$ outputs. Neither operation can recover a vector already erased upstream.

### Reproduce the three-input receiver

From this directory, with Python 3.12 and SymPy 1.14.0, run the following in a Python session.

```python
import sympy as s
from parity import operators, receiver, decoder, menu

X = s.eye(6)[:, :3]
K, L, R = operators(3)
F = receiver(X)
U = (3*K + 4*L)/5
G = decoder(X, F, s.Rational(3, 5), s.Rational(4, 5))
print(F)
print(G * F * U * X)  # identity of order three
print(menu([0, s.Rational(1, 2)], s.Rational(1, 100)))
```

The last line tests the separate three-output finite menu. It returns a gap $\pi/2$, a line angle $\pi/8$, gain $1/\sqrt2$ and worst error $\sqrt2/100$. Angles in the function use units of $\pi$. The construction requires exact orthonormal input columns. A symbolic eigensolver can fail on complicated spectra. The code rejects unresolved checks rather than certifying a floating approximation.

## Verification and scope

[Exact construction](parity.py) · [Checks](verify_parity.py) · [Record](parity.json)

The replay checks finite witnesses, symbolic relations, control cases, equality designs and the receiver construction. The all-dimensions arguments above use real linear algebra and classical topological degree. The finite checks do not prove the degree theorem. This is a constraint on accurate representation under specified operations. A minimum physical motion, a source of entropy and an equation for gravity would each require additional dynamics and calibration.
