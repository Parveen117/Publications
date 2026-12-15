# H257 examples — When identical shapes give different next responses

Use the notation and regularity of the [inverse theorem](THEOREM.md).
Each example uses a neighbourhood of $(u,v)=(0,0)$ and
$r=\rho=1+u+v>0$. Thus $s=t=1/r$ and the area test holds.
Counts below are for distinct pairs of squared strengths $(X,Y)$,
modulo the constant phase freedom and additive constants.

## 1. Exactly two possibilities, separated by a factor of four

Use an aligned lift

$$
 C=\sqrt r\,\operatorname{diag}(e^{h/2},e^{-h/2}),\qquad h=h(r).
$$

The frame rates vanish, $z=Z=h'$ and (1) gives $E=-2(rh')'$.
Choose the local solution

$$
 -2(rh')'=\sinh h,\qquad h(1)=\log 3,\qquad h'(1)=0 .
$$

This is a regular analytic ODE near 1. Keep $h>0$. This choice builds
a test geometry, with no claim that the ODE follows from antipodes.

Two different fields fit **the very same function** $G(u,v)$,

$$
 (x,y)=\sqrt2\,(\cosh(h/2),\sinh(h/2))
 \quad\text{or}\quad
 (x,y)=\sqrt2\,(\sinh(h/2),\cosh(h/2)).
$$

In either order $xy=\sinh h$ and differentiation gives
$x_v=h'y/2$, $y_u=h'x/2$. Thus (2) holds throughout, with
$(X,Y)=(\cosh h+1,\cosh h-1)$ or the reverse.

To exclude any others, at the corner $E=4/3$, $P=16/9$,
$h''=-E/2$, $a=b=0$, $U=V=-P/2$. Since
$(\log E)''=h''\coth h=-\cosh(h)/2$, (3) gives
$D=-P\cosh h$. The real test in (4) forces
$X+Y=2\cosh h=10/3$. The product then fixes the unordered pair.
By H257-T2 the two assignments exhaust the possibilities.

| Same marked geometry, fixed $u$ probe | $X(0,0)$ | $Y(0,0)$ | $M_u(0,0)$ | Coefficient in (9) |
| --- | --- | --- | --- | --- |
| Larger first channel | $8/3$ | $2/3$ | $-5/6$ | $2/3$ |
| Smaller first channel | $2/3$ | $8/3$ | $1/6$ | $1/6$ |

Both can have $M(0,0)=0$. Swapping the labels exchanges the solutions,
so keeping the earlier path marked is essential. Only the **transverse**
geometry agrees. The full metric with its calibration distinguishes them.
The factor four compares leading squared-response coefficients in a
chosen classical example. It is neither a universal coupling nor a
measured gravitational amplification.

## 2. Exactly one pair, even though the determinant vanishes

In the same diagonal lift use $h=-2\log(1+r)$. Then
$E=4/(1+r)^2$ and $x=y=2/(1+r)$ solve (2).
All coefficients in (3) are real. The determinant in (5) vanishes.

Here $A=B=E'$, so any solution has $X=E+f(u)$ and $Y=E+g(v)$.
The product requires $E(f+g)+fg=0$. If either function vanishes
at any point, both vanish identically on this rectangle. Otherwise
$1/E=-1/f-1/g$ has zero mixed derivative, contradicting
$\partial_{uv}(1/E)=1/2$. Thus $X=Y=E$ is forced.
Rank loss by itself does not prove nonuniqueness.

## 3. A continuum of compatible calibrations

In the same diagonal formula take $h=u$ instead. Then
$z=1$, $Z=0$, $E=-1$, $\alpha_u=\alpha_v=0$.
For any $\lambda>0$ near a sufficiently small corner patch with
$v<\lambda$,

$$
 x=-\sqrt{\lambda-v},\qquad y=1/\sqrt{\lambda-v}.
$$

The signed product is fixed. Direct differentiation gives $x_v=y/2$
and $y_u=0$. Equations (7) integrate, with zero corner calibration, to

$$
 M=\tfrac12\log r-\tfrac12(1+\lambda)u-\tfrac14u^2+
    \tfrac12\log((\lambda-v)/\lambda).
$$

Indeed $M_u=1/(2r)-(1+u+\lambda)/2$ and
$M_v=1/(2r)-1/[2(\lambda-v)]$. The freedom changes (9) to
$\lambda/4$. The entire set of antipodal diameter readings on any
common small rectangle is blind to this change.

## 4. No field, even though the strengths pass every magnitude test

Let $z=Z=e^{ir}/r$ in a parallel frame. To realize the input as a
genuine Gram, solve

$$
 C'(r)=\tfrac12(r^{-1}I+H(e^{ir}/r))C(r),\qquad C(1)=I .
$$

The trace gives $\det C=r$. Both connection components vanish and the
specified shears follow from the symmetric generator. Therefore

$$
 E=-2(rz)'=-2i e^{ir},\qquad P=4,\qquad a=b=2i/r .
$$

All constant positive pairs $XY=4$ pass $X_v=Y_u=0$ and the real
test. But $U=V=-2i/r^2$ and $D=0$, so the imaginary test would need
$X+Y=0$. No positive solution exists.

An independent check uses the phase itself. Equation (6) would give
$\theta_v=1/(rX)$ and $\theta_u=1-1/(rY)$ with both strengths
constant by the product and derivative equations. Their cross derivatives
have opposite signs. Thus measuring only the magnitudes would miss
a genuine incompatibility.

## 5. Check in the existing H199 family

Does the invertible branch of (5) occur in a prior gravity example?
Use [H199 (1)–(3)](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md)
in the incident area labels of [H206](../native-relational-matter-strength-inverse/THEOREM.md),
called $u,v$ here. Take positive incident label orientations. In the
H199 lift the incident matrices are

$$
 C(u,0)=\begin{pmatrix}1+u&0\\0&1\end{pmatrix},\qquad
 C(0,v)=\begin{pmatrix}1&v\\0&1+v\end{pmatrix}.
$$

Choose both normalized H199 polarizations $p_0=q_0=1/\sqrt2$.
Since $\psi=\sqrt2\,\beta$, at the corner $x=1,y=i,E=i$.
The incident matrices give $z=1$, $Z=-1+i$, $\alpha_u=0$,
$\alpha_v=-1/2$. On each own axis the shear scales as $1/r$.
At the corner the covariant derivatives therefore give

$$
 D_u z=-1,\qquad D_v Z=(-1+i)Z .
$$

From the prescribed axis fields, $D_u x/x=1/2$ and
$D_v y/y=(1+i)/2$. The two crossing equations supply
$D_u y/y=(1+i)/2$ and $D_v x/x=-i/2$. Hence
$D_u E/E=1+i/2$ and $D_v E/E=1/2$.
Differentiating $a=z\bar E$, $b=Z\bar E$ in (3) gives

$$
 U/\bar E=D_u z-zD_u E/E=-2-i/2,\qquad
 V/\bar E=D_v Z-ZD_v E/E=1/2-5i/2.
$$

In particular $[U,V]=21/4$. The inverse is nonsingular on a
neighbourhood by continuity. The already existing H199 solution
guarantees compatibility, so this geometry selects $X=Y=1$ at
the corner even if its H199 polarization ansatz is dropped during
reconstruction. The equality of strengths is asserted at the corner only.

This last calculation evaluates the rank on a known solution. It does
not use unevolved incoming geometry to infer the two incident fields.
H206 uses fewer readings within its more restricted family.
