# QG-H257 — What can an Euler pair recover from a moving cut?

15 December 2026 · Written derivation · Conditional classical inverse problem

An observer sees a transverse shape change along two ordered families of cuts.
Can those readings supply the two field strengths and the common step
calibration used in [H254](../native-common-calibration-mixed-law/THEOREM.md)?

**Answer.** On a regular interacting patch, two real tests come from
the modulus and phase of one complex product. When their coefficients
are independent they give the only possible strengths directly from
the shape and its derivatives. A differential check decides existence.
Even an entire patch of shapes can admit two distinct answers or a
continuum. One additional scalar at one crossing resolves this strength
ambiguity for a compatible patch. A constant phase choice remains.

The inputs include the *evolved* shape in a neighbourhood. We assume the
H254 equations for the purpose of testing and inverting them. This does
not select them from R36, predict the evolution from two bare incident
cuts, or quantize the gravitational field.

## 1. What survives a half-turn?

Let $n(\theta)=(\cos\theta,\sin\theta)^{\mathsf T}$. In a Euclidean
readout plane, opposite endpoints are $O\pm Cn(\theta)$ with a possibly
moving midpoint $O$ and a real, invertible, oriented map $C$. Their
midpoint condition holds for **every** choice of $O,C$, even ones
with arbitrary accelerations. It imposes no force law. In the language
of the [direction note](../../QUANTUM_GRAVITY_DIRECTION.md), choosing
the comparison is the cut and its zero balance is a reading. Śūnya
does not require a numerical coordinate.

The signed displacement changes sign since $e^{i\pi}=-1$.
Its squared half-separation is

$$
 d_\theta=\|Cn(\theta)\|^2
 =\tfrac12\operatorname{tr}G+
 \tfrac12(G_{11}-G_{22})\cos 2\theta+G_{12}\sin 2\theta,
 \qquad G=C^{\mathsf T}C .
$$

The direction of an unmarked diameter is unchanged since
$e^{2i(\theta+\pi)}=e^{2i\theta}$. It is this doubled angle that
identifies opposite ends. Three marked diameters give the whole Gram,

$$
 G_{11}=d_0,\qquad G_{22}=d_{\pi/2},\qquad
 G_{12}=d_{\pi/4}-(d_0+d_{\pi/2})/2 .
$$

These are three functions on the patch, in common units. A single
diameter, its two ends, or their sum cannot supply the same information.
The angular convention here is for the column probe. In
[H246 §1](../native-two-moving-cuts/THEOREM.md) the projector angle
already equals twice its eigenline angle.

## 2. Which geometry could carry the H254 field?

Work on a small open rectangle about $(0,0)$ in **fixed** labels $u,v$,
with smooth positive definite $G$. Use any smooth oriented lift, for
example $C=G^{1/2}$. Put $\rho=\det C$, $s=(\log\rho)_u$,
$t=(\log\rho)_v$. As in H254, define

$$
 C_jC^{-1}=\tfrac12((\log\rho)_j I+H(z_j))+\alpha_jJ,\quad
 H(a+ib)=\begin{pmatrix}a&b\\b&-a\end{pmatrix},\quad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

Here $j=u,v$ labels the direction, $C_j=\partial_j C$,
$(z_u,z_v)=(z,Z)$ in this definition, and $\alpha_u,\alpha_v$
are connection components. Write $D_j=\partial_j-i d\alpha_j$
on a quantity of rotation weight $d$.

First require $\rho_{uv}=0$ and $D_v z=D_u Z$ (weight two).
The latter follows from differentiating the lift and taking the
trace-free symmetric part. Form the measured mixed residual

$$
 \boxed{E=-\rho(2D_v z+tz+sZ)},\qquad P=|E|^2.                 \tag{1}
$$

Throughout require $st\ne0$ and $P>0$. This excludes a vanishing
channel, turning areas and phase singularities. No division at those
points is used.

H254 (5) says exactly that the two unknown weight-one readings
$x=\sqrt{\rho}\,w$, $y=\sqrt{\rho}\,W$ satisfy

$$
 xy=E,\qquad D_v x=\tfrac12 z\bar y,\qquad
 D_u y=\tfrac12 Z\bar x.                                      \tag{2}
$$

In particular the product fixes a **sum** of phases. A simultaneous
sign change is invisible, reversing just one field reverses $E$.
More generally $(x,y)\mapsto(e^{i\gamma}x,e^{-i\gamma}y)$ with
constant $\gamma$ preserves (2). This freedom is distinct from rotating
the common readout frame.

## 3. Two equations for the two strengths

Set

$$
 X=|x|^2,\quad Y=|y|^2,\quad a=z\bar E,\quad b=Z\bar E,\quad
 A=\operatorname{Re}a,\quad B=\operatorname{Re}b,\quad L=\log P.
$$

All coefficients below can be formed before choosing a field. Define

$$
 \begin{aligned}
 U&=\partial_u a-aL_u,\qquad V=\partial_v b-bL_v,\\
 D&=2P\left[\partial_u\partial_v\log E
        -i(\partial_u\alpha_v+\partial_v\alpha_u)\right]-aB-bA .
 \end{aligned}                                                 \tag{3}
$$

Only derivatives of a local logarithm occur. In particular
$\partial_u\partial_v\log E=\partial_u(E_v/E)$. Under a smooth
left rotation by $\eta$, $E,z,Z$ acquire $e^{2i\eta}$ and
$\alpha_j$ gains $\partial_j\eta$. The two added mixed terms in
(3) cancel. The **sum** of the connection derivatives is essential.
The expression is invariant under this frame choice, with the step
labels and column marking held fixed.

**H257-T1 (local inverse).** A solution of H254 exists on the
regular rectangle exactly when there are smooth positive $X,Y$ with

$$
 \boxed{XY=P,\qquad X_v=A,\qquad Y_u=B,\qquad UY+VX=D.}        \tag{4}
$$

The last equation is complex. Where
$[U,V]=\operatorname{Im}(\bar U V)\ne0$, the only candidates are

$$
 \boxed{X=[U,D]/[U,V],\qquad Y=[D,V]/[U,V].}                 \tag{5}
$$

One must still check positivity, the product and the two derivatives.
The algebraic candidates use up to fourth derivatives of $G$.
Differentiating them to check (4) can use fifth derivatives.

**Necessity.** Divide the two transport equations by the corresponding
nonzero field,

$$
 \partial_v\log x=i\alpha_v+a/(2X),\qquad
 \partial_u\log y=i\alpha_u+b/(2Y).
$$

Their real parts give the two strength derivatives. From the product,
$X_u/X=L_u-B/Y$ and $Y_v/Y=L_v-A/X$. Thus

$$
 2\big(\partial_{uv}\log E-i(\partial_u\alpha_v+\partial_v\alpha_u)\big)
 =\partial_u(a/X)+\partial_v(b/Y)
 =U/X+V/Y+(aB+bA)/P .
$$

Multiply by $P$ and take oriented areas to obtain (4) and (5).

**Sufficiency.** Choose a smooth argument $\phi$ of $E$ on the rectangle.
Demand

$$
 \theta_v=\alpha_v+\operatorname{Im}a/(2X),\qquad
 \theta_u=\phi_u-\alpha_u-\operatorname{Im}b/(2Y).             \tag{6}
$$

Equality of the cross derivatives in (6) is precisely the imaginary
part of the last equation in (4), by the same product identities.
Integrate this closed real form and take
$x=\sqrt X e^{i\theta}$ and $y=E/x$. The strength derivatives give
the real parts of both logarithmic equations, while (6) gives their
imaginary parts. Hence (2) holds. For fixed strengths any two solutions
differ by the constant opposite-phase rotation above.

Put $w=x/\sqrt\rho$, $W=y/\sqrt\rho$. Subtracting their transport
equations gives H254 (4). Consequently the real two-component form
$C^{\mathsf T}(w\,du+W\,dv)$ is closed and integrates to a potential
$\psi$, unique up to a constant for a chosen field. The real pair is
identified with a complex number in the oriented frame.

The two candidate calibration slopes are

$$
 M_u=-\frac{2s_u+s^2+|z|^2+X/\rho}{2s},\qquad
 M_v=-\frac{2t_v+t^2+|Z|^2+Y/\rho}{2t}.                      \tag{7}
$$

For example $s_v=-st$ gives $\partial_v(-s_u/s)=t_u=-st$.
Also $\partial_v |z|^2=-t|z|^2-s\operatorname{Re}(\bar z Z)-A/\rho$
by (1), and $\partial_v(X/\rho)=A/\rho-tX/\rho$.
The $A$ terms cancel, giving
$\partial_v M_u=(\operatorname{Re}(\bar z Z)-st)/2$.
Interchange the directions to obtain the same $\partial_u M_v$.
Thus one $M$ exists up to an additive constant and all H254
equations hold. This recovers the calibration **within** that
prescription. It leaves its physical origin open. $\square$

## 4. How much is missing when the two tests align?

**H257-T2 (one scalar or a quadratic obstruction).** For a compatible
patch a single positive value $k=X(0,0)$ determines the two strengths
throughout. In particular, one independently calibrated slope $M_u$
at that corner fixes $k$ by (7). No absolute value of $M$ at a single
point plays the same role.

The following test also works if (5) is singular everywhere. Define

$$
 f(u)=\int_0^u B(r,0)\,dr,\quad g(v)=\int_0^v A(0,r)\,dr,\quad
 F(u,v)=\int_0^v A(u,r)\,dr,\quad H_*(u,v)=\int_0^u B(r,v)\,dr .
$$

The candidates are

$$
 X_k=\frac{P(u,0)k}{P(0,0)+kf(u)}+F(u,v),\qquad
 Y_k=\frac{P(0,v)}{k+g(v)}+H_*(u,v).                         \tag{8}
$$

Use only positive denominators and positive outputs. Indeed integrate
$Y_u=B$ on the first axis starting at $P(0,0)/k$, use the product
there and integrate $X_v=A$. Reverse the construction for $Y_k$.
The two derivative tests hold by construction.

At every point test $X_kY_k=P$ and $UY_k+VX_k=D$. Clearing both
denominators gives real polynomial constraints in $k$ of degree at
most two (split the complex test). If even one polynomial at one
point is nonzero as a polynomial, at most two values survive on the
whole patch. If three distinct values work then all these polynomials
vanish identically in $k$ at every point. Every $k$ passing positivity
then works. On a closed subrectangle with strict positive margins
around a working solution this includes an open interval by continuity.
Here and below we count solutions locally, shrinking the rectangle
if needed. The phase and additive constants are excluded from the count.
This proof uses equalities on a patch, not a finite sampling claim.
$\square$

## 5. A common next operation can supply that scalar

Use the [H255 §1](../native-transported-relation-spin/THEOREM.md)
response law in a parallel frame. On the same earlier path subtract
two crossing probes with equal area increment. The affine shift cancels.
For the difference $\xi$ take $\xi(0)=(1,0)^{\mathsf T}$. Then

$$
 \xi'=\tfrac12\begin{pmatrix}0&-w\\\bar w&0\end{pmatrix}\xi,
 \qquad
 \boxed{\lim_{h\to0}\frac{|\xi_2(h)|^2}{h^2}
     =\frac{|w(0)|^2}{4}=\frac{k}{4\rho(0,0)}.}               \tag{9}
$$

Here $h$ is the change of the same $u$ label used in the inverse.
The input difference has unit norm and $|\xi_2|^2$ is a classical
squared response. This comparison requires the ability to vary the
crossing data at fixed earlier path and read the two components in
common units. It does not assume that two probes are recorded in the
same solution. It is a proposed check of a family of preparations.
The limit loses the constant duality phase. For bounded second derivative
$|\xi_2''|\le K$ over the step, Taylor's integral remainder gives

$$
 \left|\frac{|\xi_2(h)|^2}{h^2}-\frac{k}{4\rho(0,0)}\right|
 \le \frac{|w(0)|K}{2}|h|+\frac{K^2}{4}h^2 .
$$

Two alternatives with a gap in (9) separate at sufficiently small
nonzero steps under the same preparation. A laboratory comparison
would additionally need calibrated errors and control of noise.

[Four worked patches and an H199 check](EXAMPLES.md) ·
[Scope and sources](SOURCE_MAP.md)
