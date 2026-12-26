# Survival | A local signal in the interacting Wilson vacuum

[Overview](README.md) · [Transfer conventions](TRANSFER.md) · [Finite observations](MOMENTS.md) · [Sources](SOURCES.md)

A constant correlation may come entirely from the vacuum. Can a single local
plaquette distinguish two strictly positive times, even as the time mesh
shrinks and the spatial volume grows? This addresses the non-collapse issue
raised by Truth Mines [#1156](https://github.com/tomato414941/truth-mines/pull/1156)
in a specified anisotropic model. The spatial spacing stays fixed throughout.
A channel estimate is different from a lower bound on **all** energies.

## S1. Statement and order of limits

Use the SU(2) transfer and time units of [T1](TRANSFER.md). Fix any finite
$\theta\ge0$. At each $N\ge4$ take the vacuum of the transfer, with positive
unit vector $h_\varepsilon$ and eigenvalue $\lambda_0$. Define

$$
R_\varepsilon=T_\varepsilon/\lambda_0,\quad
B_\varepsilon=(I-R_\varepsilon)/\varepsilon,\quad
L_\varepsilon=-\log(R_\varepsilon)/\varepsilon,\quad
\psi_\varepsilon=W h_\varepsilon
$$

for a single elementary spatial half-trace $W$. Let $\nu_\varepsilon$ be the
spectral measure of $L_\varepsilon$ at this vector and
$C_\varepsilon(n)=\int e^{-n\varepsilon E}\,d\nu_\varepsilon(E)$.
The vacuum has already been selected, as justified in [T5](TRANSFER.md).

Along **every** sequence $\varepsilon\downarrow0$ with arbitrary $N\ge4$
(including $N\to\infty$), these finite measures are tight. Each weak limit
$\nu$ has mass $m\le1$ and satisfies

$$
\int E\,d\nu=1-m,\qquad
\int(E-3)^2\,d\nu\le(16\theta)^2(1-m). \tag{1}
$$

In particular for $0\le\theta\le1/100$,

$$
\nu((2,4))\ge\frac{13143}{62500}>\frac{21}{100},\qquad
\liminf [C_\varepsilon(n)-C_\varepsilon(2n)]
\ge\frac{21}{100}e^{-4s}(1-e^{-2s})\quad(n\varepsilon\to s>0). \tag{2}
$$

The mass is absolute, for the normalization $W=\operatorname{Tr}/2$.
Centering removes the vacuum atom and leaves the band and contrast unchanged.
The schedule of T4 is **unnecessary** for (1)–(2). On that schedule, the
additional gap conclusion of T4 excludes all moving energies below $8/125$
in the finite systems and their channel limits, using the YM93 gap input.

## S2. The continuous-time benchmark

First consider $A=K-V$ and its normalized positive ground state $h$.
For clarity we reproduce the local estimate of [YM93 §2](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md).
Put $\chi=\log h$. The equation is
$\Delta\chi+|\nabla\chi|^2+V=-E_0$.
Product splitting and the Bochner identity on the radius-two sphere give
for $U_e=d_e\chi$

$$
\tfrac12(\Delta+2\nabla\chi\cdot\nabla)|U_e|^2=
|\nabla U_e|^2+\tfrac12|U_e|^2-\langle U_e,d_e V\rangle .
$$

Indeed commuting the one-factor differential with the product Laplacian
contributes the factor Ricci curvature $1/2$. Differentiating the squared
gradient gives the displayed drift. A unit derivative of one half-trace costs
at most $1/2$, and four spatial plaquettes use a link. The maximum principle
on the compact product therefore gives $|d_e\chi|\le4\theta$.

With the other links fixed, $W$ is a unit linear functional of the unit
quaternion at any one of its four links. Thus
$KW=3W$ and $|\nabla_e W|^2=(1-W^2)/4$ on those links.
For $\psi=Wh$ the product rule gives
$(A-E_0-3)\psi=-2h\nabla W\cdot\nabla\chi$.
This has pointwise magnitude at most $16\theta h\sqrt{1-W^2}$.
Integration by parts with the ground equation gives
$\langle\psi,(A-E_0)\psi\rangle=\int|\nabla W|^2 h^2d\Phi=1-\|\psi\|^2$.
These are exactly (1) at finite spatial volume in continuous time.
To exchange the order of estimates across growing volumes we need more than
fixed-volume convergence. The next proof works directly with Wilson links.

## S3. Uniform concentration for a fixed set of links

Put $\beta=2/\varepsilon$ and $r=I_2(\beta)/I_1(\beta)$.
Work with unit quaternions in $\mathbb R^4$ with chord norm, keeping the
radius-two metric for derivatives. Under the one-link kernel at $x$, write
$u=x\cdot Y$. Then $\mathbb E u=r$,
$1-r=3/(2\beta)+O(\beta^{-2})$ by the two bounds in T2.
For every Euclidean unit $v\perp x$,

$$
\mathbb E (v\cdot Y)^2=r/\beta.
$$

Indeed integrating the derivative of $e^{\beta u}(1-u^2)^{3/2}$ gives
$\mathbb E(1-u^2)=3r/\beta$ and the tangent law is rotation invariant.

For at most four independent outputs define $\rho=\sum_i|Y_i-x_i|$.
For each fixed positive integer $j$, $\mathbb E\rho^j=O_j(\beta^{-j/2})$.
In fact $t=1-u$ has density proportional to
$t^{1/2}e^{-\beta t}\sqrt{(2-t)_+}$ on the positive line. The last factor
is decreasing, so expectations of increasing functions are bounded by those
of the gamma law with shape $3/2$ and rate $\beta$. This follows by expanding
the nonpositive product of opposite monotone increments on two independent
copies. Use $|Y-x|^2=2t$ and the gamma moments, then sum over at most four links.

If the law is tilted by a positive $f$ with $|d_i\log f|\le M$ on those
links, each observable $Q$ bounded by $C\rho^j$ changes in expectation by
$O_{M,C,j}(\beta^{-(j+1)/2})$. Indeed the radius-two distance is at most
$\pi$ times the chord, hence
$|f(Y)/f(x)-1|\le C_M\rho$ and $f(Y)/f(x)\ge e^{-8\pi M}$
on those links. Expand the covariance divided by the mean weight.
All estimates hold conditionally at fixed outside outputs, by comparing
with the value at the input on the selected links only. They are uniform
in the input, the outside outputs and the volume. This last qualification
prevents a product of errors over all links.

## S4. A volume-uniform bound on the discrete vacuum score

Let $D=e^{\varepsilon V/2}$ and $f=Dh_\varepsilon$. Then
$D^2 P f=\lambda_0 f$. For every fixed $M>4\theta$ and all sufficiently
large $\beta$ depending only on $M,\theta$, we claim
$|d_e\log f|\le M$ on every link.

Take any smooth positive trial function with that bound. Move input $x$
in one link by a rotation of the plane $(x,v)$ with angular speed $1/2$,
a unit-speed motion in the group metric. Rotate the corresponding output
$Y$ by the same rotation in the kernel integral, preserving Haar and
$x\cdot Y$. Its speed in the group metric is
$\sqrt{u^2+(v\cdot Y)^2}$. Differentiating gives a bound on the directional
log derivative of $Pf$ by $M$ times the tilted mean of that speed.
The deficit $z=1-u^2-(v\cdot Y)^2$ is nonnegative and bounded by the squared
chord. Its conditional tilted mean is $2r/\beta+O_M(\beta^{-3/2})$ by S3.
Using $\sqrt{1-z}\le1-z/2$ gives

$$
|d_e\log(D^2 P f)|\le 4\theta/\beta+
 M(1-r/\beta+O_M(\beta^{-3/2}))\le M
$$

for all sufficiently large $\beta$, since $r\to1$ and $M>4\theta$.
Here the multiplication term is bounded by
$\varepsilon |d_e V|\le4\theta/\beta$.

Iterate from 1. At fixed volume $D^2P=D T_\varepsilon D^{-1}$, so after
normalization the powers converge in $L^2$ to a positive multiple of
$Dh_\varepsilon$ by simplicity and strict dominance of the leading eigenvalue.
One additional application maps $L^2$ continuously to continuous functions by
the continuous kernel on the compact product, so convergence is uniform there.
The one-link ratio bounds pass to the positive limit, whose smoothness follows
from the kernel. This proves the claim. The iteration count may depend on volume.
The invariant bound does not.

## S5. Two moments on actual Wilson time steps

At fixed input $X$ use the conditional law
$P(X,dY)f(Y)/(Pf)(X)$ and denote its mean by $\mathbb E_f$.
This is the ground-state transition because
$R_\varepsilon(h_\varepsilon F)/h_\varepsilon=P(fF)/(Pf)$.
It is reversible with invariant law $h_\varepsilon^2d\Phi$ by symmetry of
the transfer. In particular

$$
\langle\psi_\varepsilon,B_\varepsilon\psi_\varepsilon\rangle=
\int\frac{\mathbb E_f[(W(Y)-W(X))^2]}{2\varepsilon}
\,h_\varepsilon^2d\Phi.
$$

Expand $W$ in the four varying links at their input values. Inversion is
quaternion conjugation, so the expansion is multilinear over real coordinates.
Write $L=\sum_i v_i\cdot Y_i$ for the tangent part. Each $v_i\perp x_i$ has
length $\sqrt{1-W(X)^2}$. The radial terms are quadratic in chord since
$x_i\cdot(Y_i-x_i)=-|Y_i-x_i|^2/2$. Products of at least two increments
are bounded by a constant times $\rho^2$. Thus
$W(Y)-W(X)=L+Q$ with $|Q|\le C\rho^2$ uniformly.
The unweighted second moment of $L$ is $4(1-W(X)^2)r/\beta$ by independence
and zero tangent means. The cross term and squared remainder cost
$O(\beta^{-3/2})$ by S3. Tilting the squared increment costs that same order.
Consequently, writing $m_\varepsilon=\|\psi_\varepsilon\|^2$,

$$
\langle\psi_\varepsilon,B_\varepsilon\psi_\varepsilon\rangle
=1-m_\varepsilon+O_M(\beta^{-1/2}). \tag{3}
$$

For the **first** increment we need a sharper tilted estimate. For a unit
tangent $v$ rotate only $Y_i$ with unit angular speed in the plane $(x_i,v)$,
with generator $\mathcal R$ sending $x_i$ to $v$. The derivative of
$x_i\cdot Y_i$ is $-v\cdot Y_i$. Integrating the total derivative against
Haar, with all other outputs fixed, gives
$\beta\,\mathbb E_f[v\cdot Y_i]=\mathbb E_f[\mathcal R\log f]$.
The speed is at most two in the radius-two metric. Thus the absolute
tilted mean of $L$ is at most $8M\sqrt{1-W(X)^2}/\beta$.
The change in mean of $Q$ costs $O_M(\beta^{-3/2})$.
The untilted mean of $W(Y)$ is $r^4W(X)$ by multilinearity.
Since $(1-r^4)/\varepsilon=3+O(\beta^{-1})$, we get

$$
\|(B_\varepsilon-3)\psi_\varepsilon\|
\le 4M\sqrt{1-m_\varepsilon}+O_M(\beta^{-1/2}). \tag{4}
$$

Only the four observed links entered these estimates. All other links were
conditioned on before using S3 and the rotation identity.

## S6. Passing to the limit and extracting a band

The spectral variable for $B_\varepsilon$ is
$b_\varepsilon(E)=(1-e^{-\varepsilon E})/\varepsilon\ge E/(1+\varepsilon E)$.
Equations (3)–(4) bound its second moment by a constant $K_*$ independent
of volume for all sufficiently small steps. Thus
$\nu_\varepsilon(E>R)\le K_*(1/R+\varepsilon)^2$.
For any sequence as in S1 this proves tightness by first controlling the tail
of the sequence and then its finitely many initial measures.
Take a weakly converging subsequence. The masses converge. On every compact
energy interval $b_\varepsilon(E)\to E$ uniformly. The first moments pass by
truncation because the integral of $b_\varepsilon$ on $E>R$ is at most
$K_*(1/R+\varepsilon)$ by Cauchy–Schwarz. The same compact cutoffs first
show that the limit has second moment at most $K_*$. Nonnegative continuous
compact cutoffs on $(b_\varepsilon-3)^2$ give lower semicontinuity of the
limiting centered second moment by increasing the cutoff. Apply (4) for each
$M>4\theta$, then decrease $M$ to $4\theta$. This proves (1).

Cauchy–Schwarz now gives $|1-4m|\le16\theta\sqrt{m(1-m)}\le8\theta$.
In the small window $m\ge23/100$. Outside $(2,4)$ the integrand $(E-3)^2$
is at least one. Therefore the retained mass is at least
$23/100-(4/25)^2(77/100)=13143/62500$.
Integrating $e^{-sE}(1-e^{-sE})$ gives (2). Every subsequence has a weakly
converging further subsequence, and the time-dependent integrands converge
uniformly for $n\varepsilon\to s>0$. This justifies the liminf. At $s=1/4$
one can use $e<3$ and $e^{1/2}\ge3/2$ to get a contrast at least $7/300$.

**Every fixed finite coupling.** Put $k=16\theta$, $y=1-m$,
$r_*=9/(16+k^2)$ and $B_*=9+k^2$.
From $|4y-3|\le k\sqrt{y(1-y)}$ one gets
$3\le\sqrt y(4\sqrt y+k\sqrt{1-y})\le\sqrt{y(16+k^2)}$.
Thus $y\ge r_*$. The triangle inequality in (1) gives
$\|E\|_{L^2(\nu)}\le3\sqrt m+k\sqrt{1-m}\le\sqrt{B_*}$.
Below or at $a=r_*/4$ the first-moment contribution is at most $r_*/4$.
Above or at $b=4B_*/r_*$ it is at most $B_*/b=r_*/4$.
By Cauchy–Schwarz on the remaining band,

$$
\nu((a,b))\ge r_*^2/(4B_*)>0 .
$$

This gives a contrast at least $[r_*^2/(4B_*)]e^{-bs}(1-e^{-as})$.
The constants deteriorate as $\theta$ grows. There is no assertion for
$\theta$ increasing with the cutoff. At $\theta=0$ the exact answer is
$\nu=\tfrac14\delta_3$ since the vacuum is constant, a check on all factors.

## S7. What this argument leaves to a separate proof

This proves survival for a specific bounded local observable with **fixed
spatial spacing** and time measured in the chosen Hamiltonian units. No
uniqueness of the spatial limit was needed. For the small-coefficient range
[U1](UNIFORM_GAP.md) now gives a direct gap without the T4 schedule and
[J2–J4](JOINT_LIMIT.md) prove local uniqueness and distinguish the spatial
refinement obstruction. One visible band can coexist
with arbitrarily low energies. For a relativistic four-dimensional result one
still needs a spatial scaling theory, matched renormalized observables, common
limiting correlations with the required symmetries and a physical lower gap
on the entire non-vacuum space. The bounds above do not assert these.
