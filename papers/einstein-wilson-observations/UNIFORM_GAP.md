# A volume-independent step size for the SU(2) Wilson transfer

[Overview](README.md) · [Thermodynamic limit](JOINT_LIMIT.md) · [Earlier comparison](TRANSFER.md) · [Exact arithmetic](continuation.py)

[YM62, T2–T3](../yang-mills-certified-benchmark/YM62_GAUGE_LATTICE_GAP.md)
used time blocks in a heat-kernel model. [T4](TRANSFER.md) compared a
Wilson step with that Hamiltonian but needed a time step shrinking with
spatial volume. We use an entire time history of **one spatial link** as a
conditional update. The one-link kernel below is the Wilson kernel itself.
The proof keeps the two directions in time when summing influences.

## U1. Statement

Use the normalization, time units and gauge projection of [T1](TRANSFER.md).
Spatial spacing is one. Allow an open cubic box or a periodic spatial cube
of side $N\ge4$. Each elementary face has its own real coefficient
$|\theta_p|\le\eta=1/100$. An absent face has coefficient zero. Put

$$
V=\sum_p\theta_p W_p,\quad
\beta=2/\varepsilon,\quad
P=\bigotimes_e P_\beta,\quad
T=e^{\varepsilon V/2}P e^{\varepsilon V/2},\quad
H=-\varepsilon^{-1}\log T .
$$

**Theorem.** For every $0<\varepsilon\le1/100$, the full finite-volume
gap and hence the gauge-invariant gap of $H$ are at least $16/125$.
The same constant works for all these volumes and face coefficients.
This proof uses the free multipliers in T2. It does not assume the
interacting YM93 gap.

The homogeneous parameters are $\beta_t=2/\varepsilon$ and
$\beta_s=\varepsilon\theta$. They are far from the isotropic weak-coupling
trajectory. All energies refer to the specified dimensionless time.

On any finite integer interval of time, start each spatial link at Haar,
transition independently by $P_\beta$ and multiply the path density by
$\exp(\varepsilon\sum_t V(X_t))$, with free temporal ends. Normalize to a
probability $\mu$. We also allow the face coefficients to vary with time
during comparison. Conditional on the other spatial links, one column has
the free chain tilted by $\prod_t e^{w_t(x_t)}$. Each $w_t$ is a linear
functional of the unit quaternion, since a plaquette uses the link or its
conjugate once. Four incident faces give

$$
|w_t|\le4\eta\varepsilon,\qquad
|\nabla w_t|\le2\eta\varepsilon .
$$

The radius-two metric accounts for the factor $1/2$ in the gradient.
These inequalities also hold when interpolating two fields linearly.

## U2. Propagation of a one-link density bound

Call a message the conditional weight of the segment from a given time to
a free end, including the field at the given time. It obeys the recursion
$f_t=e^{w_t}P_\beta f_{t+1}$ in one direction and the same recursion with
time reversed in the other. We claim $|\nabla\log f_t|\le M=1/16$.
Write $R_0=3/2$. A positive input with this gradient bound has
$\sup f/\inf f\le e^{2\pi M}<R_0$, by the diameter. For example
$\pi<16/5$ and $e^{2/5}\le(1-(2/5)/32)^{-32}<3/2$.

Here are the details of the contraction used in [S4](SURVIVAL.md).
For Haar output $Y$ tilted by $\exp(\beta x\cdot Y)$ and a Euclidean
unit tangent $v$ at the unit quaternion $x$, put
$z=1-(x\cdot Y)^2-(v\cdot Y)^2$. By the one-link identity of S3,
$\mathbb E z=2r/\beta$ with $r=I_2/I_1\ge1-3/(2\beta)\ge397/400$.
Tilting also by $f$ gives $\mathbb E_f z\ge2r/(\beta R_0)$ since $z\ge0$.
Rotate the input and output together in the $(x,v)$ plane at angular
speed $1/2$. The input has unit metric speed and the output has speed
$\sqrt{1-z}$. Differentiation under the integral and
$\sqrt{1-z}\le1-z/2$ give

$$
|\nabla\log P_\beta f|\le M(1-r/(\beta R_0)).
$$

Since $Mr/R_0\ge397/9600>4\eta$, adding the field gradient
$4\eta/\beta$ preserves the bound. Induct starting at the constant 1.
The one-time conditional marginal has density proportional to a message
including its own field times a propagated message from the other side.
Consequently its log gradient is at most $2M$, also at endpoints.

For any unit linear functional $\ell$ on unit quaternions,
$-\Delta\ell=3\ell/4$ and $|\nabla\ell|^2=(1-\ell^2)/4$.
Thus $-\Delta\ell^2=2\ell^2-1/2$ and $|\nabla\ell^2|\le1/2$.
Integration by parts against such a marginal $\rho$ gives

$$
2\mathbb E_\rho\ell^2-1/2
=\mathbb E_\rho\langle\nabla\ell^2,\nabla\log\rho\rangle
\le M,\qquad \sqrt{\mathbb E_\rho\ell^2}\le\sqrt{9/32}<8/15 .
$$

Change a single exterior link $j$ at time $s$. For a column $i\ne j$ let
$c_{ij}$ count shared spatial faces, with multiplicity. Only $w_s$ changes.
Its difference is a linear functional of Euclidean coefficient norm at
most $2c_{ij}\eta\varepsilon$. Along linear interpolation the derivative of
the marginal density at $s$ is that centered difference times the density.
Half the integrated absolute derivative is bounded by half the standard
deviation. Integrating in the interpolation parameter shows that the total
variation distance at $s$ is at most

$$
a_{ij}=(8/15)c_{ij}\eta\varepsilon .
$$

For deletion of one face of magnitude $\le\eta$ at one time the same
argument gives the simpler upper bound $\eta\varepsilon/2$.
The effects on the other times are estimated next.

## U3. Propagation along a column

Set $m=\lceil5/(2\varepsilon)\rceil$, so $5/2\le m\varepsilon\le251/100$.
The free $m$-step kernel has total variation diameter at most $5/16$.
Indeed, in the representation of dimension $n$, $k_n=(n^2-1)/4$.
The multiplier $p_n$ of T2 satisfies

$$
p_n^{2m}\le(1+\varepsilon k_n)^{-5/\varepsilon}
\le(1+k_n/100)^{-500}\le(1+k_n/2)^{-10}.
$$

The middle inequality follows because $\log(1+x k)/x$ decreases in $x>0$,
and the last follows by Bernoulli's inequality. By Peter–Weyl the squared
$L^2$ distance of a free row to Haar is $\sum_{n\ge2} n^2 p_n^{2m}$.
The multiplicity follows by summing squared matrix coefficients at the
starting group element, or by translation invariance and the trace.
Use the middle bound at 2 and 3, the final bound at 4 and
$8^{10}n^{-18}$ for the summand for $n\ge5$. Bounding this decreasing
tail by its first term plus the integral from 5 gives

$$
4(400/403)^{500}+9(50/51)^{500}+16(8/23)^{10}
+8^{10}5^{-18}(1+5/17)<(5/16)^2 .
$$

Triangle inequality via Haar and half the $L^1$ distance prove the TV claim.

In a conditional column, given a starting value, the endpoint $m$ steps
later has this free row reweighted by a common terminal message and a
bridge factor. The latter is the conditional mean of the product of the
interior tilts given those endpoints. Its range is inside
$[e^{-4m\eta\varepsilon},e^{4m\eta\varepsilon}]$.
Two probability laws at TV distance $d$ reweighted by a common positive
function of ratio at most $R_0$ have distance at most
$R_0d/(1+(R_0-1)d)$. After scaling the function to have minimum one,
the common part has weighted mass $C\ge1-d$ and each remaining part
has weighted mass at most $R_0d$. The overlap is at least $C/(C+R_0d)$.

For a single row, the additional bridge tilt costs at most
$\tanh(2m\eta\varepsilon)\le2m\eta\varepsilon$ in TV by the likelihood
ratio calculation of [P2](PRESSURE.md). The endpoint TV diameter in
either direction is therefore at most

$$
\frac{(3/2)(5/16)}{1+(1/2)(5/16)}+4m\eta\varepsilon
\le\frac{46787}{92500}<p:=51/100 .
$$

Couple the two time-$s$ values maximally. Conditional on agreement, use
identical paths elsewhere because only the time-$s$ tilt changed.
On disagreement, couple each half by maximal endpoint couplings in successive
blocks of length $m$, drawing interiors from their conditional bridges.
After endpoint agreement the remaining paths may be identical. A final
partial block needs only the bound one conditional on incoming disagreement.
All kernels have positive densities and the constructions can use the
common minimum of the densities followed by the residuals. Thus the
probability of a mismatch at time $t$ is bounded by the initial TV cost times

$$
D(t-s)=p^{\lfloor|t-s|/m\rfloor}.
$$

We allow all interior coordinates of a mismatched block to disagree, even
when its far endpoints meet. This explains the floor in the exponent.

## U4. A weighted contraction on a finite cylinder

For a real bounded function $F$ write $\delta_{i,t}F$ for its maximum
oscillation under change of coordinate $(i,t)$ alone, using supremum if
necessary. Let $K_i$ redraw the entire column $i$ conditionally,
$K=d^{-1}\sum_i K_i$ for $d$ spatial links. With column vectors indexed by
space and time define the nonnegative matrix

$$
C_{(i,t),(j,s)}=a_{ij}D(t-s),\qquad c_{ii}=0 .
$$

For an input change in the resampled column the output law is independent
of that old column. Otherwise retain its direct oscillation and use the
coupling from U3, summing changed coordinates one at a time. Therefore

$$
\delta(KF)\le[(1-1/d)I+C^\top/d]\delta(F).
$$

Use $w_{i,t}=e^{-\kappa\varepsilon t}$, $\kappa=16/125$, and
$J(F)=\sum w_{i,t}\delta_{i,t}F$. Signed times are allowed. Each spatial
row has $\sum_{j\ne i}c_{ij}\le12$. For
$r_*=\exp(\kappa m\varepsilon)\le7/5$, pair the positive and negative
time offsets. For $k\ge0$ the sum of the two exponential weights at offset
$km+l$, $0\le l<m$, is $2\cosh((k+l/m)\log r_*)$.
By convexity and monotonicity on the nonnegative axis its sum over the
block is at most $m$ times the sum of the two endpoint coshes. Counting
the zero offset twice is harmless. Hence

$$
\sum_{u\in\mathbb Z}D(u)e^{\kappa\varepsilon u}
\le m B(r_*),\qquad B(r)=\tfrac12\left(
\frac{1+r}{1-pr}+\frac{1+r^{-1}}{1-p/r}\right).
$$

The summed coshes are increasing for $r\ge1$ up to $pr<1$.
The exponential bound uses $e^x\le(1-x/32)^{-32}$ at
$x=(16/125)(251/100)$. We have $B(7/5)=70560/12727$. Thus

$$
Cw\le Qw,\qquad
Q=12(8/15)\eta(251/100)B(7/5)=7084224/7954375<9/10 .
$$

In particular $J(KF)\le[1-(1-Q)/d]J(F)$.
For constant weights the ordinary row sum is at most
$Q_0=12(8/15)\eta(251/100)2/(1-p)=4016/6125<2/3$.
Neither contraction depends on the duration or spatial volume.

## U5. Decay gives the spectral gap

Let $G=G(X_0)$ be real with $|G|\le1$ and tilt the cylinder by
$1+G/2$, normalizing to get $\mu'$. The corresponding random-column
redraw $K'$ preserves $\mu'$ and $K$ preserves $\mu$.
For fixed exterior data the density ratio depends only on the time-zero
value of the redrawn column. Given that value both tails are unchanged. U3 applies
with initial cost one, since its block estimates use only the unchanged
tail fields. Therefore

$$
\|(K'-K)F\|_\infty\le d^{-1}\sum_{i,t}D(t)\delta_{i,t}F
\le (7/5)J(F)/d.
$$

Here $D(t)\le r_*e^{-\kappa\varepsilon|t|}$ follows from $pr_*<1$.
Iterate
$(\mu'-\mu)F=\mu'(K'-K)F+(\mu'-\mu)KF$.
The last difference vanishes under iteration since the finite cylinder has
positive minimum weight and the total oscillation bounds the difference of
any two expectations. Sum the geometric series and use
$\operatorname{Cov}_\mu(G,F)=(2+\mu G)(\mu'-\mu)F$.
For $F=F(X_n)$, $n\ge0$, we obtain

$$
|\operatorname{Cov}_\mu(G,F)|
\le\frac{3(7/5)}{1-Q}\, e^{-\kappa\varepsilon n}
\sum_i\delta_i F .
$$

Pad both ends by a length tending to infinity at fixed volume and step.
The free-end cylinder is the transfer product with boundary vectors
$e^{\varepsilon V/2}$. They have nonzero overlap with the positive leading
unit eigenfunction $h$. Compactness, positivity improvement and T2 give a
simple top eigenvalue $\lambda_0$ and strictly positive lower eigenvalues
accumulating only at zero. The padded expectations converge to the vacuum
ones by the spectral expansion.

For a real nonleading eigenfunction $u$ of eigenvalue $\lambda>0$, $u/h$
is bounded at fixed volume by continuity on the compact configuration
space and strict positivity of $h$. Take $F=G$ equal to a nonzero rescaling
of this ratio with norm at most one. Its vacuum mean is zero and its
two-time covariance is its positive variance times $(\lambda/\lambda_0)^n$.
Taking $n$th roots and sending $n$ to infinity gives
$\lambda/\lambda_0\le e^{-\kappa\varepsilon}$. This proves U1 for the full
operator. The leading vector is gauge invariant by uniqueness, and restriction
to the gauge-invariant subspace cannot lower the gap. The prefactor was only
required to be finite for each fixed system.

**Consistency check.** At zero coupling the one-link spin-half eigenvalue is
$I_2/I_1$, whose logarithmic energy tends to $3/4$. Our bound is conservative.
The earlier T4 comparison still provides an independent resolvent estimate.
U1 removes its volume-dependent time-step condition for this gap conclusion.
