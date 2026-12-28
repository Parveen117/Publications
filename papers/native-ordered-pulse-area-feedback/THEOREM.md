# QG-H228 — Ordered native pulses repair the area at one corner

A fixed finite-wave preparation can use an ordered R36 response as its
mixed input. The order gives the sign and magnitude required by the
electrovac area equation at a marked two-cut corner, simultaneously
producing its spin and native current exchange. Reversing the pulse
order with the two incident channels held fixed doubles the corner area
residual. The correctly ordered protocol itself fails the area equation
on every open patch with nonzero incident wedge. For nonzero spin and
wedge this failure is already visible in third derivatives. Both tests
follow from one explicit free source preparation.

## 1. Two native readings of one ordered response

Let \(r,s\in\mathbb R^2\) be two input pulse tags. R36.2 uses actual
first response generators \(A(r)=r_1 A_x+r_2 A_y\) and
\(J=[A_x,A_y]\), with \(A_i^\dagger=A_i,\ J^\dagger=-J,\ J^2=-I\),
and proves
\[
 A(r)A(s)=\tfrac12(r\cdot s)I+\tfrac12\det(r,s)J.
\]
For any nonzero matched probe coefficient \(v\) define the ordinary
reading and the reading after the ordered output is quarter-turned by
\(J\):
\[
 \mu=\frac{\operatorname{Re}\langle v,A(r)A(s)v\rangle}{\|v\|^2}
      =\tfrac12r\cdot s,\qquad
 \lambda=\frac{\operatorname{Re}\langle v,JA(r)A(s)v\rangle}{\|v\|^2}
      =-\tfrac12 w,\qquad w=\det(r,s).
 \tag{H228.1}
\]
The second equation follows by multiplying the source identity by \(J\)
on the left and taking a real matching reading. The result is independent
of the trial coefficient \(v\). Reversing the product to \(A(s)A(r)\)
preserves \(\mu\) and reverses \(\lambda\).

The preparation below declares a common oriented basis for two roles
in the R36 plus-cut image and for its phase-direction tags, as in the
extra calibration of H195/H205. It uses \(r,s\) as incident cut
velocities and \(\lambda\) as the gain of a *fixed* set of native
waves. This is an input prescription: the free linear block does not
compute \(\lambda\) spontaneously. The nonlinear gain comes from the
ordered response of the two independently selectable tags. The
operators here are response generators; their product is not assumed
to be a unitary gate or a fabricated measuring device.

## 2. The preset finite source

Use H211's characteristic channels and
\(u=t/\sqrt2-x,\ v=t/\sqrt2+x\) for the observed slice \(y=0\).
Here \(v\) is a coordinate; the trial coefficient in (H228.1) is
no longer used. Put
\[
 C_{\rm in}=I+r e_1^{\mathsf T}\sin u+s e_2^{\mathsf T}\sin v.
\]
Its two sine columns are pure native characteristic waves.
The remainder of the preparation has one permanent specification for
all pulse tags. Use \(n,m\in\{1,4\}\),
\(\eta_1=+1,\eta_4=-1,\ c_{nm}=-\eta_n\eta_m/9\).
For each sign \(\sigma=\pm1\) prepare the wave with matrix amplitude
\(c_{nm}D^\sigma_{nm}\) and phase
\[
 \begin{aligned}
 D^\sigma_{nm}&=\tfrac12
  \begin{pmatrix}1&\sigma\sqrt{m/n}\\
                  \sigma\sqrt{n/m}&1\end{pmatrix},\\
 \Phi^\sigma_{nm}
 &= (n+m)t/\sqrt2+(m-n)x+\sigma\,2\sqrt{nm}\,y .
 \end{aligned} \tag{H228.2}
\]
Set the real initial field at any chosen \(t_0\) to \(C_{\rm in}(t_0,x)\)
plus \(\lambda\sum_{n,m,\sigma}c_{nm}
\operatorname{Re}[D^\sigma_{nm} e^{\mathrm i\Phi^\sigma_{nm}(t_0,x,y)}]\).
This formula gives all initial addresses from the tags, the ordered
readout and preset wave numbers. It calls for no inverse solution,
Einstein–Maxwell trajectory, off-slice target history, or choice of
Maxwell polarizations. The frequencies, signs, gain wiring and channel
assignment are declared design choices. The factor \(9=(4-1)^2\)
normalizes the product of the two frequency differences.

For each row of \(D^\sigma_{nm}\) the minus/plus channel ratio is
\(\sigma\sqrt{m/n}\). It therefore lies on the R36 positive-time
dispersion branch for the spatial phase
\((m-n,\sigma2\sqrt{nm})\), by H211.5. The two signs sum to \(I\)
on \(y=0\). The resulting slice of this unmodified two-spatial-direction
leading evolution is exactly
\[
 \begin{aligned}
 C(u,v)&= C_{\rm in}(u,v)+\lambda F(u,v)I,\\
 F(u,v)&=-\tfrac19\operatorname{Re}
  [(e^{\mathrm i u}-e^{4\mathrm i u})
   (e^{\mathrm i v}-e^{4\mathrm i v})].
 \end{aligned} \tag{H228.3}
\]
The source's two spatial wavenumbers are integers; one common
\(2\pi\) spatial period is possible. Both entire incoming cut traces
equal the one-way sine traces since \(F=0\) on both axes. At the
corner \(F_{uv}=1,\ F_{uuv}=F_{uvv}=0\). These normalizations can
be measured on the preset unit-gain packet before either tag is
chosen.

## 3. The corner test and the first rejection

Near \(C(0)=I\) set \(G=C^{\mathsf T}C\) and
\(\rho=\sqrt{\det G}=\det C>0\). Mark the signed spin using H205's
\(J_{21}=1\) convention for the transverse component frame. For the
ordinary native quadratic density and current put
\(K=\partial_t n+\partial_xj_x=\sqrt2(G_{11,v}+G_{22,u})\).
All native leading roles of this construction lie in the specified
two-plane. The following values are in the chosen dimensionless
coordinates:
\[
 \boxed{\quad C_{uv}(0)=-wI/2,\qquad
 \rho_{uv}(0)=0,\qquad
 \varsigma(0)=\mu=\tfrac12r\cdot s,\qquad K_t(0)=-2w.\quad}
 \tag{H228.4}
\]
Indeed \(C_{uv}(0)=\lambda I\) by the wave construction. With the
one-way data the determinant rule gives \(\rho_{uv}(0)=w+2\lambda\).
The first-Gram commutator, independently of the area equation, gives
\(\varsigma=(r\cdot s)/2\). Both pure wrong-channel derivatives
vanish on the axes. Hence
\(K_u(0)=K_v(0)=2\sqrt2\lambda\) by H205.7, and \(K_t(0)=4\lambda\).
The mixed norm is \(\|C_{uv}\|_F=|w|/\sqrt2\), the minimum for the
specified trace constraint. The squared current-gradient norm is
\(4w^2\), attaining the separate H205 bound. In H211's free bulk
current this exchange is balanced by \(\partial_yj_y=-K\).

Keeping the incident tags in their original channels and reversing
*only the ordered response* gives \(C_{uv}=+wI/2\) at the corner,
\(\rho_{uv}(0)=2w,\ K_t(0)=+2w\), and the same marked spin.
Order is detectable through the area and current whenever \(w\ne0\).
For instance \(r=(a,0), s=(b,b)\) give \(w=ab\),
\(\varsigma=ab/2\), and a sign reversal of the order-sensitive
current derivative. No physical Einstein equation was needed to
obtain the source fields in either control.

**Exact limitation of this packet.** Since a solution of
\(\rho_{uv}=0\) with these axes must have
\(\rho_{\rm ax}=1+r_1\sin u+s_2\sin v\), compare the full determinant:
\[
 \rho-\rho_{\rm ax}
 = w\sin u\sin v+\lambda F(2+r_1\sin u+s_2\sin v)+\lambda^2F^2.
 \tag{H228.5}
\]
Here the formula represents \(\det C\) globally as a trigonometric
polynomial and the positive area on the local oriented patch.
On the ordered branch,
\[
 \rho_{uuv}(0)=-w r_1,\qquad \rho_{uvv}(0)=-w s_2 .
 \tag{H228.6}
\]
Thus any incident data with both \(w\ne0\) and \(\mu\ne0\) already
fail the necessary area equation at the next derivative order:
\(r_1=s_2=0\) would force \(r\cdot s=0\).
For the example above these residuals are \(-a^2b,-ab^2\).

There is even an exact rejection when those two derivatives both
vanish at nonzero \(w\). The \((4,4)\) complex Fourier coefficient
of \(F\) is \(-1/18\); in (H228.5) the coefficient at \((8,8)\) is
\(\lambda^2/324\) coming only from \(F^2\). The other terms have
no such frequency. Therefore the trigonometric polynomial cannot
agree with the additive area on a nonempty open patch when
\(\lambda\ne0\); equivalently its mixed derivative cannot vanish on
any open patch. When \(w=0\) the ordered gain vanishes, and the free
sine matrix has exactly the additive determinant. This establishes an
if-and-only-if statement for the **area condition of this particular
packet**, with no claim that the other Einstein equations hold.

## 4. Meaning for the actual R35 block

Feed the explicit real samples of (H228.2) and the seed into the
sixteen-role R36 isometric decoder at \(t_0\), using the signed
R35 parity/address conventions. For every fixed \(r,s\), all waves
have \(|k_x|+|k_y|\le8\). The sum of their matching amplitude norms,
including the seed, is at most
\[
 A_*=\sqrt2+\|r\|+\|s\|+|\lambda|.
\]
In fact \(\sum_\sigma\|D^\sigma_{nm}\|_F=(n+m)/\sqrt{nm}\),
whose four values \(2,5/2,5/2,2\) sum to nine. The real-part
conjugate weights introduce no extra factor. H218.3 thus bounds
the finite signed block error on a fixed slice time interval \(T\) by
\(\epsilon A_*[89T\,8^2+12]\) for \(8\epsilon\le1/2\), plus optional
initial precision error. This case has zero analytic approximation
tail: it starts from a specified finite native packet. H218's
backward stencil gives a finite initial support on every compact
observation window.

With exact initial samples or H220.8's tighter rational rounding,
its order-two tangential estimates recover the displayed corner
spin and \(K_t\) in the sampling limit. In particular the actual signed
block's single-cell transverse face-flux derivative tends to \(+2w\)
for the ordered branch and \(-2w\) for the reversed branch. This
statement uses H219's signed routed flux and the linear native block,
not a continuum current formula imposed at finite spacing.
The displayed equalities in (H228.4–6) are exact for the native
finite-mode **leading** field. The block statements are controlled
limits, with no exact equality of lattice and continuum derivatives
at a fixed regulator.

The ordered response determines the numerical gain in this declared
protocol. Its coupling to the preset waves and the cut-to-phase
calibration remain extra inputs. The third-order and Fourier failures
give direct tests that rule out this particular source as a complete
electrovac interaction, even though it passes the corner diagnostics.

[Source map and exact checks](SOURCE_MAP.md)
