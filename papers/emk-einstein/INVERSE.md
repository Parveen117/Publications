# EFE-9A and EFE-10 · Which observations separate the matter laws?

[Starting equations](STRANDS.md) · [Exact checks](inverse.py)

One winding can admit an exact inverse fit. Two different absolute winding densities can rule out a *shared* kinetic law. Even infinitely many stationary backgrounds in this class miss an interaction detectable by a wave.

## EFE-9A · Two windings at one calibration

Use the product geometry and the scalar action of [EFE-7 D](STRANDS.md), with $H=-\Lambda$, $K_L=\Lambda$, $\kappa>0$, $p=2\pi m/L\ne0$, $q=p^2$, $\phi=pu$ and the real lifted field $\psi=pw$, $dw/dv=1/A$. Set $A(0)=1$, $A'(0)=0$, $\psi(0)=0$ and take $D(\psi)$ smooth, positive and even, $d=D(0)$. Fix the same gravitational constants, field units, origin, period and function $D$ in both preparations. The matter equations hold for this ansatz. The transverse Einstein equation and the seam give

$$
A''=HA-\frac{2\kappa q D(\psi)}{A},\qquad b=A''(0)=H-2\kappa qd .
$$

Only cases with $b>0$ enter the comparison. In particular $H>0$. We allow **different** $b$ in the two records, as long as each satisfies this seam constraint. Insisting on the same $b$ at distinct $q$ would fail at the seam already.

### Rigidity and the sharp fourth-derivative error

For the R12 profile $A_R=\sqrt{1+bv^2}$, put $x=b/q$ and $s=\psi$. The required kinetic coefficient from EFE-7 is

$$
D_x(s)=\left(d+\frac{x}{2\kappa}\right)\cosh^2(\sqrt{x}s)
       -\frac{x}{2\kappa}\operatorname{sech}^2(\sqrt{x}s),\qquad
L_x=D_x''(0)=2dx+\frac{2x^2}{\kappa}.
$$

**Theorem.** Two distinct $q_1<q_2$ cannot realize both R12 profiles with a single law in this class. Indeed $x_i=H/q_i-2\kappa d$ decreases strictly with $q_i$, while $L_x$ increases strictly with positive $x$. Their second field derivatives disagree. Conversely, matching $x$ and $d$ with common $\kappa$ gives identical inverse functions. Reversing the winding sign, changing the period to keep $|p|$ fixed or rescaling $H$ with $q$ can therefore defeat the test. Independently shifted, disjoint field ranges allow separate fits if a common calibration is abandoned.

Let $l=D''(0)$ and $L_i=L_{x_i}$. Since $\psi'(0)=p$ and $\psi''(0)=0$, differentiating the equation twice yields

$$
A_i^{(4)}(0)=b_i(2H-b_i)-2\kappa q_i^2 l,\qquad
\delta_i=A_i^{(4)}(0)-(-3b_i^2)=2\kappa q_i^2(L_i-l).
$$

For equal absolute tolerances on the two fourth derivatives the exact smallest possible maximum discrepancy is

$$
\boxed{\min_D\max_i|\delta_i|
=\frac{2\kappa q_1^2q_2^2}{q_1^2+q_2^2}|L_1-L_2|.}
$$

The triangle inequality gives the lower bound by writing $L_1-L_2=\delta_1/(2\kappa q_1^2)-\delta_2/(2\kappa q_2^2)$. The choice $l=(q_1^2L_1+q_2^2L_2)/(q_1^2+q_2^2)$ equalizes the opposite errors. The positive function $D(s)=d+l s^2/2$ attains it. Smooth local solutions exist for the coupled initial data since $A(0)>0$. This is a distance from the specified pair of target derivatives with fixed calibration. It is not a global profile fit.

Take $\kappa=1$, $H=3/8$, $d=1/2$, $L=8\pi$ in common units.

| Winding $m$ | $q$ | $b$ | $x$ | Required $D''(0)$ | Optimal signed error |
|---:|---:|---:|---:|---:|---:|
| 1 | 1/16 | 5/16 | 5 | 55 | 27/68 |
| 2 | 1/4 | 1/8 | 1/2 | 1 | −27/68 |

The optimal shared second derivative is $71/17$. The two individual inverse functions each attain zero error on their own record.

### A finite-interval check without fourth derivatives

Compare profiles at equal **field value** $s$, generally at different proper distances. Let $W_i(s)=A_i(v_i(s))^2$ and $y_i=\log W_i/2$. Because $d/ds=(A_i/p_i)d/dv$, we have $y_i''=A_i A_i''/q_i=H W_i/q_i-2\kappa D(s)$, where the middle double prime is in $v$. Subtract and integrate twice from the common seam. Every shared law requires, for each $S>0$ in range,

$$
\mathcal I(S)=\tfrac12\log[W_1(S)/W_2(S)]
-H\int_0^S(S-s)\big[W_1(s)/q_1-W_2(s)/q_2\big]\,ds=0.
$$

For R12, $W_i=\cosh^2(\sqrt{x_i}s)$ and the individual weighted integral is $S^2/4+(\cosh(2\sqrt{x_i}S)-1)/(8x_i)$. Substitution gives $\mathcal I=-2\kappa\int_0^S(S-s)(D_{x_1}-D_{x_2})\,ds$. Now $D_x-d=d\sinh^2(\sqrt{x}s)+x[\sinh^2(\sqrt{x}s)+\tanh^2(\sqrt{x}s)]/(2\kappa)$. Retain the leading term of the positive power series of each hyperbolic sine square in the difference. The weighted hyperbolic tangent square is increasing with $x$. Hence

$$
-\mathcal I(S)\ \ge\
\frac{\kappa S^4}{6}
\left[d(x_1-x_2)+\frac{x_1^2-x_2^2}{2\kappa}\right] >0 .
$$

Uniform absolute errors $\epsilon_i$ on $W_i$, with true and reported endpoint values at least $w_0>0$, give an error at most
$(\epsilon_1+\epsilon_2)/(2w_0)+H S^2(\epsilon_1/q_1+\epsilon_2/q_2)/2$ by the log derivative bound and kernel integral. The example at $S=1$, $w_0=1/2$ and $\epsilon_i=1/16$ gives a gap of at least $39/16$ and error at most $23/64$ per hypothesis. This requires interval-wide bounds. Sampled profiles require separate quadrature and field-registration error budgets. A zero at one endpoint alone does not establish compatibility.

## EFE-10 · A covariant interaction invisible on the entire family

Set $X=g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi$, $Y=g^{\mu\nu}\partial_\mu\psi\partial_\nu\psi$. Consider the independent matter action

$$
S_\lambda=\int\sqrt{-g}\left[-D(\psi)(X+Y)+\tfrac{\lambda}{2}(X-Y)^2\right]\,d^4x .
$$

The constant $\lambda$ has units such that $\lambda X$ has units of $D$. This modification respects the periodic shift of $\phi$. On every background above, $X=Y=p^2/A^2$. The added density and its entire first variation vanish, including variations of the determinant, both fields and the inverse metric. Therefore the background stress and all field equations agree at every winding of this ansatz for any $\lambda$. The result holds for each admitted background separately. It does not repair a failed common-law test.

**Separating observable.** Use a local orthonormal frame in the order $(t,z,\hat u,v)$ and freeze the metric and coefficients for the scalar principal symbol. Write $a=p/A$, $D_*=D(\psi)>0$, $\chi=\delta\phi$, $\xi=\delta\psi$. The background covectors are $a\,d\hat u$ and $a\,dv$ at the event. The first gradient change in $X-Y$ is $2a(\partial_{\hat u}\chi-\partial_v\xi)$. The principal quadratic part of the action density is therefore

$$
-D_*[(\partial\chi)^2+(\partial\xi)^2]
+2\lambda a^2(\partial_{\hat u}\chi-\partial_v\xi)^2 .
$$

Derivatives of the coefficient contribute lower-order terms. For $k^2=-\omega^2+k_z^2+k_{\hat u}^2+k_v^2$, $r=(k_{\hat u},-k_v)^\top$, the symbol up to an overall factor is $D_*k^2 I-2\lambda a^2 rr^\top$. For $r\ne0$ the orthogonal polarization has $k^2=0$ and the parallel one has

$$
\omega^2=k_z^2+c_\perp^2(k_{\hat u}^2+k_v^2),\qquad
c_\perp^2=1-\frac{2\lambda a^2}{D_*}.
$$

With $k_z=0$, the squared speed gives $\lambda=D_*(1-c_\perp^2)/(2a^2)$ if $a,D_*$ are independently calibrated. A purely longitudinal wave has no splitting. Reversing both gradients leaves the speeds invariant. This concerns the scalar polarizations, not the speed of gravitational waves.

The time kinetic form is positive. For $0<4\lambda a^2<D_*$ even the pointwise spatial principal energy is strictly positive by $(s-t)^2\le2(s^2+t^2)$. At the second seam above $a=1/2$, $D_*=1/2$, $\lambda=7/16$ gives margin $D_*-4\lambda a^2=1/16$ and transverse speeds $1$ and $3/4$ in units $c=1$. The strict inequalities persist locally. For this same normalization $\lambda=0,-1,1,2$ give $c_\perp^2=1,2,0,-1$ respectively. Negative squared speed fails the real transverse propagation test. The local principal calculation establishes neither nonlinear stability nor a full coupled perturbation spectrum.

For general context on mode-dependent propagation see [Langlois and Renaux-Petel](https://arxiv.org/abs/0801.1085). Their cosmological model differs from the spacelike gradients and specific interaction used here. The calculations above follow directly from the displayed actions. No observations or priority claim are supplied.
