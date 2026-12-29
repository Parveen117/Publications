# EFE-9B · Can longitudinal warping rescue the R12 geometry?

[Programme](README.md) · [Product model and R12 test](STRANDS.md) · [Exact checks](warp.py)

**Answer.** For the two massless scalars of EFE-7 with positive constant kinetic coefficient, even an arbitrary smooth longitudinal warp fails near the seam. The field equations demand a negative squared radial gradient there. A positive field-dependent coefficient can fit a nonconstant warp locally, but every smooth realization of the full R12 profile on the entire proper-distance line requires an unbounded sampled coefficient when the winding is nonzero. These are tests of the identification of the information metric with a physical transverse metric under the stated matter and geometry assumptions.

## 1. Independent inputs and reduction

Use signature $(-,+,+,+)$, $v$ proper distance, $u$ periodic of period $L$ and

$$
g=e^{2F(v)}g_L+dv^2+A(v)^2du^2,\qquad
g_L=-B(z)^2dt^2+dz^2 .
$$

Take smooth fields with $A,B>0$, $A$ even, $A(0)=1$. We impose no parity on $F$. Write $Y=e^{2F}$, $W=A^2$, $h=A'/A$, $f=F'$, $K=-A''/A$ and $K_L=-B_{zz}/B$. A prime on a function of $v$ denotes its derivative there. Include a cosmological term with $\mu=-\Lambda$. Use the EFE-7 matter action

$$
S_m=-\int D(\psi)(|d\phi|_g^2+|d\psi|_g^2)\,dV_g,\qquad
\phi=pu,\quad p=2\pi m/L,\quad\psi=\psi(v),\quad D>0 .
$$

The two phases are locally $\theta_\pm=\psi\pm\phi$. A constant $D$ is the canonical coefficient. Do **not** keep the old radial solution fixed when changing the metric. In the constant case the radial equation gives $YA\psi'=\text{constant}$, allowing any radial flux including zero.

Varying first and trace reversing in four dimensions gives
$\mathrm{Ric}=-\mu g+2\kappa D(d\phi\otimes d\phi+d\psi\otimes d\psi)$ with $\kappa>0$.
Write

$$
C(v)=2\kappa p^2D(\psi(v)),\qquad P(v)=2\kappa D(\psi(v))\psi'(v)^2 .
$$

Both must be nonnegative. The longitudinal Christoffel symbols inherit those of $g_L$, with mixed additions $\Gamma^a_{vb}=f\delta^a_b$, $\Gamma^v_{ab}=-fg_{ab}$ for longitudinal indices $a,b$. The other pair is $\Gamma^u_{vu}=h$, $\Gamma^v_{uu}=-Wh$. Lower indices are symmetric. Contracting the curvature gives the following three equations. Mixed Ricci entries vanish.

$$
\begin{aligned}
r_L&=K_L/Y-f'-2f^2-hf=-\mu,\\
r_u&=K-2hf=-\mu+C/W,\\
r_v&=K-2(f'+f^2)=-\mu+P .
\end{aligned} \tag{1}
$$

Here $r_L$ multiplies the **warped** longitudinal metric, $r_u=\mathrm{Ric}_{uu}/W$ and $r_v=\mathrm{Ric}_{vv}$. The first equation requires constant $K_L$ and is equivalent to

$$
Y''+hY'-2\mu Y=2K_L. \tag{2}
$$

The angular scalar equation holds identically. The radial equation is

$$
2D\big(\psi''+(2f+h)\psi'\big)+D_{,\psi}(\psi'^2-p^2/W)=0 . \tag{3}
$$

For the product $F=0$, (1) returns $K_L=\Lambda$ and $P=C/W=K-\Lambda$. At constant $D$, this gives the original $A''=-\Lambda A-C/A$, with $\psi'=\pm p/A$ for nonzero winding.

## 2. Seam obstruction with arbitrary longitudinal response

**Theorem.** Let $b=A''(0)>0$ and $j_4=A^{(4)}(0)$. Every solution of (1) satisfies

$$
\boxed{\mu=b+C(0),\qquad
C''(0)=b^2-j_4+2bP(0)+\frac{C'(0)^2}{b}.} \tag{4}
$$

**Proof.** The angular equation gives $C=\mu A^2-AA''-2AA'f$. At the seam it fixes $\mu$, then $C'(0)=-2bf(0)$ and $C''(0)=2bC(0)+b^2-j_4-4bf'(0)$. Substitute $P(0)=C(0)-2(f'(0)+f(0)^2)$ from the radial equation. ∎

For the [tagged R12 profile](TRANSLATION.md) $W=1+bv^2$ one has $K=-b/W^2$ and $j_4=-3b^2$. Consequently

$$
C''(0)=4b^2+2bP(0)+C'(0)^2/b\ge4b^2 .
$$

This is a condition on the **sampled** coefficient as a function of proper distance. Every constant coefficient fails, as does any induced $C$ locally concave at the seam. Zero winding fails even with a variable coefficient. For constant $C=C_0$, (4) requires $P(0)=-2b$. Independently, the angular equation uniquely forces

$$
f(v)=\frac{v}{2}\left(b+C_0+\frac bW\right)
$$

off the seam, extending there with $f(0)=0$, $f'(0)=b+C_0/2$. The radial equation again requires $P(0)=-2b$. Thus changing the longitudinal warp or the radial flux cannot repair this matter model.

## 3. Nonconstant coupling gives actual local solutions

A local converse prevents extending the obstruction to arbitrary positive matter functions. Fix $b>0$, $p\ne0$, $\delta>0$, $\mu=b+\delta$ and $K_L=-b-3\delta/4$, realized for example by $B(z)=\cosh(\sqrt{-K_L}z)$. Solve (2) with $Y(0)=1$, $Y'(0)=0$ and the R12 $A$. Smooth linear ODE theory supplies a unique local solution, positive near zero. Set $F=\tfrac12\log Y$ and reconstruct $C=W(r_u+\mu)$, $P=r_v+\mu$. Then

$$
F''(0)=\delta/4,\qquad C(0)=\delta,\qquad P(0)=\delta/2 .
$$

Both $C$ and $P$ stay positive on a seam neighborhood. Define

$$
\psi(v)=\int_0^v |p|\sqrt{P(s)/C(s)}\,ds,\qquad
D(\psi(v))=\frac{C(v)}{2\kappa p^2}.
$$

Strict positivity of $\psi'$ makes this a smooth local function of the field. These definitions solve all three gravitational components. To check the independent radial variation, put $\mathcal L=-r_L-\mu$. Direct differentiation of the reconstructed quantities gives

$$
P'+2(2f+h)P-C'/W=-2(\mathcal L'+2f\mathcal L).
$$

The left side equals $2\kappa\psi'$ times the left side of (3). Equation (2) sets $\mathcal L=0$, so division by $\psi'\ne0$ proves (3). This is a constructed matter law. A preassigned $D$ must still be tested separately.

## 4. A whole-line constraint

**Theorem.** Suppose $W=1+bv^2$, $b>0$, the warp is smooth and positive at every finite $v\in\mathbb R$, and (1) holds with $P\ge0$. Write $s=\sqrt{\mu/2}$, real and positive by (4). Then

$$
|f|\le s,\qquad
\left|C(v)-\mu W+\frac bW\right|\le2bs|v|,
\qquad \lim_{v\to\pm\infty}\frac{C(v)}{W(v)}=\mu . \tag{5}
$$

**Proof.** The radial equation gives $f'\le s^2-f^2$. If $f<-s$ anywhere then $y=-f>s$ obeys $y'\ge y^2-s^2$ going forward. It cannot stay finite for the entire future because $\int_{y_0}^\infty dy/(y^2-s^2)<\infty$. The same argument in reversed distance for $y(t)=f(v_0-t)$ excludes $f>s$. The angular equation becomes $C=\mu W-b/W-2bvf$, giving the bound and limit. ∎

For fixed nonzero $p$, (5) forces $D(\psi(v))\sim \mu b v^2/(2\kappa p^2)$. It excludes every globally bounded coefficient, including smooth periodic couplings on a compact phase target. The unwrapped product solution of [EFE-7 §D](STRANDS.md) gives $C=\mu W-b/W$ and $P=\mu-b/W^2$ with $\mu>b$, realizing the required growth. The whole-line hypothesis concerns the transverse coordinate only. It does not imply spacetime geodesic completeness or guarantee extension of the local family in §3.

## 5. Which part uses the null energy condition?

For arbitrary matter in this warped geometry, Einstein's equation gives $\kappa T(k,k)=\mathrm{Ric}(k,k)$ on null vectors. In an orthonormal frame the longitudinal time and space contributions cancel against one another up to the transverse components of a null vector. Thus the null energy condition (NEC) is equivalent to $N_v=r_v-r_L\ge0$ and $N_u=r_u-r_L\ge0$. In particular

$$
N_v=K-A(f/A)'-K_L/Y,\qquad
N_u+N_v=2(K+f^2-K_L/Y).
$$

For R12 and a reflection-symmetric warp, the seam requires $K_L\le-bY(0)$. Without reflection symmetry, if $K_L>0$ then $|(e^F)'|\ge\sqrt{K_L}$ with fixed sign, impossible for positive $e^F$ on the whole line. If $K_L=0$ then $f^2\ge b/W^2$ and $(f/A)'<0$. The fixed sign of $f$ implies $|f|\ge cA$ for some $c>0$ on one tail, so the longitudinal sectional curvature $K_L/Y-f^2$ is unbounded there. By contrast, $F=0$ and constant $K_L\le-b$ satisfy both NEC inequalities everywhere. The obstruction to constant kinetic winding in §2 uses the specified matter tensor, a stronger premise than the NEC.

## Checks and limits

Run `python3.12 -IB warp.py` with SymPy 1.14.0. The replay checks the coordinate Ricci tensor, scalar and gravitational identities, product reduction, seam jet, R12 contradiction, variable-coupling seed, null inequalities' expressions and limiting envelopes. The global comparison, inversion and local existence arguments are written proofs. Twists, longitudinal matter gradients, potentials, other matter sectors and modified gravitational equations are outside (1). No empirical calibration or claim of priority is made.
