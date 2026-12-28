# QG-H221 — A sharp long-time packet law for the signed block evolution

R35 gives a finite-range sixteen-role block, its exact two phase bands and a sharp bound on their derivatives. Here their complete norm distribution is computed at positions scaled by the number of blocks. Every nonzero finite-support preparation has the entire closed disk of radius \(1/\sqrt2\) as the support of its limiting distribution, with zero mass on the boundary. A single occupied cell has a role-independent limiting radial mean-square speed. The Fourier and measure-theoretic statements use an explicit mathematical realization of the completed role coefficients. The general quantum-walk weak-limit method has published precedents. The conclusions below concern this particular source and its count units.

## 1. Fourier realization and packet limit

Realize the derived phase unit by \(i\) and the sixteen-role matching norm by its Euclidean coefficient norm. Real initial coefficients are included by complexification. On the **unwrapped** component lattice take a normalized packet \(\psi\in\ell^2(\mathbb Z^2;\mathbb C^{16})\), with no physical Hilbert, detector or probability axiom inferred from this choice. The Fourier convention, first on finite support and then by the Plancherel isometry, is
\[
 f(q)=\sum_{r\in\mathbb Z^2}e^{iq\cdot r}\psi(r),\qquad
 d\nu(q)=dq_xdq_y/(2\pi)^2,\qquad q\in\mathbb T^2 .
\]
R35's update \((Z\psi)(r)=\sum_d Z_d\psi(r-d)\) becomes multiplication by its unitary Laurent symbol \(Z(q)=\sum_d e^{iq\cdot d}Z_d\). This convention gives **positive** spatial velocity for the eigenphase \(+\omega\). Put
\[
 x=(1-\cos q_x)/2,\quad y=(1-\cos q_y)/2,\quad
 \ell=2(x+y)-xy,\quad \cos\omega=1-\ell/2,\quad 0\le\omega\le2\pi/3 .
\]
Except at \(q=0\) modulo the torus, R35.7–8 give distinct eigenvalues \(e^{\pm i\omega}\) of multiplicity eight, with orthogonal projectors \(P_\pm\). Write \(g(q)=\nabla\omega(q)\). R35.9 gives
\[
 g_x=\frac{(2-y)\sin q_x}{2\sqrt{\ell(4-\ell)}},\qquad
 g_y=\frac{(2-x)\sin q_y}{2\sqrt{\ell(4-\ell)}}.             \tag{1}
\]
No arbitrary value assigned to this decomposition at the one exceptional point can change an integral.

Let \(\psi_n=Z^n\psi\) and \(\mu_n=\sum_r\|\psi_n(r)\|^2\delta_{r/n}\) for \(n\ge1\). These are normalized **squared matching-norm distributions**. For any Borel set \(B\), define the probability measure
\[
 \mu_f(B)=\sum_{a=\pm1}\int_{\mathbb T^2}
       \mathbf1_B(a g(q))\,\|P_a(q)f(q)\|^2\,d\nu(q).
                                                                    \tag{2}
\]
Then \(\mu_n\Rightarrow\mu_f\), meaning convergence against every bounded continuous function of the scaled position.

**Proof.** The characteristic function of \(\mu_n\) at \(k\in\mathbb R^2\) is
\[
 \int f(q)^\dagger Z(q)^{\dagger n} Z(q+k/n)^n f(q+k/n)\,d\nu(q).
\]
Replacing the last factor by \(f(q)\) costs at most \(\|f(\cdot+k/n)-f\|_2\) by unitarity and translation continuity in \(L^2\). At every regular \(q\), the cross-band projector products \(P_a(q)P_{-a}(q+k/n)\) tend to zero. The same-band products tend to \(P_a(q)\), with phase multipliers tending to \(e^{ia k\cdot g(q)}\) by differentiability of \(\omega\). The integrand is bounded by \(\|f(q)\|^2\) after the replacement. Dominated convergence gives the characteristic function of (2). The continuity theorem for characteristic functions gives the claimed weak convergence. This argument handles the whole \(\ell^2\) space directly. It concerns the many-block distribution. [H219](../native-exact-block-information-current/THEOREM.md) computes the individual-block coherent current, whose interband part can be nonzero even when both eigenphase velocities vanish.

## 2. The exact velocity disk and compact preparations

Let \(c=1/\sqrt2\). R35.11 gives \(|g(q)|<c\) at every regular point. The image of \(g\) is exactly the **open** disk of radius \(c\). Indeed uniform Taylor expansion of (1) on a small circle gives \(g(q)=c q/|q|+O(|q|^2)\), independently of the approach direction. Fix \(|w|<c\). If \(g-w\) were nowhere zero on the punctured torus, its normalized direction on a sufficiently small circle around the puncture would have winding one, by homotopy to \(c q/|q|-w\). On the complement of that small disk the one-form
\[
 \frac{F_1\,dF_2-F_2\,dF_1}{F_1^2+F_2^2},\qquad F=g-w ,
\]
would be smooth and closed. Stokes' theorem gives integral zero on the sole oriented boundary circle. That contradicts winding of magnitude one. Hence some regular point of the band chart has \(g(q)=w\). Here “regular point of the band chart” permits a critical value of the velocity map itself.

The measure (2) is absolutely continuous with respect to planar Lebesgue measure for every \(\ell^2\) preparation. Off the puncture, \(g\) is real analytic. At \((\pi,\pi)\), (1) has derivative \(Dg=-I_2/(2\sqrt3)\). The analytic function \(\det Dg\) is nonzero there and has a null zero set on the connected punctured torus. The complement has a countable cover by inverse-function charts, on each of which the change of variables sends the integrable input density to an absolutely continuous output measure. The exceptional input set has zero norm mass. This argument does not require a bounded density near critical velocities.

For **every** nonzero finite-support initial packet, the support of (2) is the whole closed disk. To prove this for arbitrary choices of the incoming roles, its Fourier coefficient vector \(f(q)\) is a nonzero trigonometric polynomial. Each \(P_a(q)f(q)\) is real analytic on the punctured torus. If it vanished on an open set, analytic continuation would force it to vanish throughout. Let \(f_m(k)\) be the first nonzero homogeneous Taylor term at the origin, and choose a real direction \(k\ne0\) with \(f_m(k)\ne0\). R35.6 gives
\[
 Z(tk)=I+itA(k)+O(t^2),\qquad A(k)=k_x A_x+k_y A_y .
\]
Taking \(t\downarrow0\) along each of \(k,-k\), the projector of fixed label \(a\) has the two respective limits \((I+a A(k)/(c|k|))/2\) and \((I-a A(k)/(c|k|))/2\). The leading vectors in these directions are \(f_m(k)\) and \((-1)^m f_m(k)\). The two complementary limit projectors cannot both annihilate that nonzero vector. Consequently each band weight is positive on a dense open subset of the punctured torus. Every open target region meeting the open velocity disk has a nonempty open inverse image and positive norm mass. Together with the strict pointwise speed bound, this proves the support assertion and zero mass on the boundary. Compact support is material. General \(\ell^2\) data may be restricted to one band or a proper phase region.

In particular, for every normalized \(\ell^2\) packet,
\[
 \lim_{n\to\infty}\sum_{|r|\ge cn}\|\psi_n(r)\|^2=0 .          \tag{3}
\]
This follows from weak convergence on the closed exterior and the zero mass there. For a nonzero finite-support packet, every fixed open ball inside the disk has positive limiting mass. Boundaries of such balls have zero limiting mass by absolute continuity. R35's finite stencil also gives exact finite propagation in the coordinate square. Small amplitudes at the finite-support front and a transient current above the phase-speed bound are compatible with (3).

## 3. Single-cell second moments in closed form

For a packet initially supported at one cell with any normalized retained vector, \(\|f(q)\|=1\). For every even test observable \(b(-v)=b(v)\) its limit is \(\int b(g(q))d\nu(q)\), since the two band weights add to one. All polynomial moments of a finite-support packet converge under (2), since the finite stencil puts \(r/n\) in a common bounded region after accounting for the initial support. In particular the uncentered second-moment tensor of a single-cell packet tends to \(C I_2\): interchange of axes gives equal diagonal entries and reflection of either phase coordinate makes the off-diagonal integrand odd.

For the coefficient \(C=\int g_x^2 d\nu\), the independent \(x,y\) above have arcsine density \(dt/(\pi\sqrt{t(1-t)})\) on \((0,1)\). Since \(4-\ell=(2-x)(2-y)\), equation (1) gives
\[
 g_x^2=\frac{x(1-x)(2-y)}{(2-x)[2x+(2-x)y]} .
\]
Using \(\mathbb E_y[(a+b y)^{-1}]=1/\sqrt{a(a+b)}\) for \(a>0,a+b>0\), obtained by a half-angle substitution, the inner average leaves
\[
 C=\mathbb E_x\left[\frac{x(1-x)}{(2-x)^2}
              \left(\frac4{\sqrt{2x(2+x)}}-1\right)\right].
\]
The second expectation \(\mathbb E_x[x(1-x)/(2-x)^2]\) equals \(-1+3/(2\sqrt2)\) by decomposing the integrand as \(-1+3/(2-x)-2/(2-x)^2\) and differentiating the reciprocal integral. The first contribution is
\[
 \frac4{\pi\sqrt2}\int_0^1\frac{\sqrt{1-x}}{(2-x)^2\sqrt{2+x}}\,dx
 =\frac{24}{\pi\sqrt2}\int_0^{1/\sqrt2}
                    \frac{t^2}{(1+4t^2)^2}\,dt ,
 \qquad t=\sqrt{\frac{1-x}{2+x}} .
\]
Its value is \(3\arctan(\sqrt2)/(2\sqrt2\pi)-1/(2\pi)\). Thus
\[
 \boxed{\lim_{n\to\infty}\sum_r\frac{|r|^2}{n^2}\|\psi_n(r)\|^2
       =2C=2-\frac3{\sqrt2}-\frac1\pi+
                    \frac{3\arctan(\sqrt2)}{\sqrt2\pi}.}        \tag{4}
\]
The value is approximately \(0.2054351241\), with root-mean-square speed approximately \(0.4532495163\). This is an uncentered moment, so a drifting packet's mean has not been subtracted. Length is measured in R35 component addresses and time in eight-source-event blocks. There is no measured speed calibration, induced metric field equation, or coupled quantum constraint construction in these identities.

[Source map and verification](SOURCE_MAP.md)
