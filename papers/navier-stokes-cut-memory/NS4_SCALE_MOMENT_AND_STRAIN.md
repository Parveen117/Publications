# NS-4 — The complete signed scale moment and strain source

8 December 2026. Continuation of [NS-1](THEOREM.md),
[NS-2](NS2_RETURN_AND_ZERO_READING.md) and
[NS-3](NS3_DISSIPATIVE_RETURN_GATE.md). All statements below concern
smooth, unforced, divergence-free flow on the unit three-torus, at a
time before its maximal smooth endpoint. This is an exact organization
of standard PDE identities, not a proof of global regularity or blowup.

## 1. NS4-T1 — one finite vorticity source is a moment **with a boundary**

Extend the Fourier cuts from integer `N` to real `r>=0`, with
`P_r` retaining `|k|<=r`. Define `u_r=P_ru`,
`B=P[(u·grad)u]`, `Pi_r=<u_r,R_r>` and the *complete* projected
vorticity source `G_r` exactly as in NS-1 (10). The zero Fourier mode
causes no difficulty: `Pi_r=0` below the first nonzero frequency.
For every finite real `R>0`,

\[
 \boxed{G_R(t)=4\pi^2\int_0^R 2r\,\Pi_r(t)\,dr
                 -4\pi^2R^2\Pi_R(t).}             \tag{1}
\]

The second term is the **boundary flux at the observed cut**. In
particular, replacing `G_R` by only the integrated lower-cut flux is
false. No pointwise sign of `Pi_r` or `G_R` is assumed.

**Proof.** The low/low advective term has zero pairing with `u_r`,
while the full advective pairing is zero, so

\[
 \Pi_r=\langle u_r,B\rangle=-\langle (I-P_r)u,B\rangle. \tag{2}
\]

Commutation of curl with the cut and integration by parts on the
torus give, with `omega=curl u`,

\[
 G_R=-\langle\omega_R,P_R\nabla\times B\rangle
    =-\langle-\Delta u_R,B\rangle.                \tag{3}
\]

The identity `curl B=(u·grad)omega-(omega·grad)u` supplies the sign.
For each Fourier coefficient, integrate `2r` over the interval for
which that coefficient lies in `P_r`. Thus

\[
 \int_0^R2r\,\Pi_r\,dr
 =\sum_{|k|\le R}(R^2-|k|^2)
      \operatorname{Re}\big(\overline{\widehat u(k)}\cdot\widehat B(k)\big).
                                                        \tag{4}
\]

The first sum after expanding `(R²-|k|²)` is `R² Pi_R`; the second,
multiplied by `-4*pi²`, is (3). This proves (1). Only finitely many
Fourier modes occur in (4) for fixed `R`, so this finite-cut statement
needs no interchange with an infinite tail. QED.

## 2. NS4-T2 — the full moment equals three-dimensional stretching

For a smooth field, `||Q_r u||_2` decays faster than any power and
`B(u,u)` is square integrable. Equation (2) therefore implies
`R² Pi_R -> 0`, and the complete weighted integral converges. Taking
`R->infinity` in (1) gives the exact all-scale identity

\[
 \boxed{4\pi^2\int_0^\infty 2r\,\Pi_r(t)\,dr
       =\int_{\mathbb T^3}\omega^{\mathsf T}S\omega\,dx
       =-4\int_{\mathbb T^3}\det S\,dx,}
 \quad S=\tfrac12(\nabla u+\nabla u^{\mathsf T}).      \tag{5}
\]

The first equality follows from the full vorticity equation and
the vanishing tail in (1). The second is the classical periodic
strain identity; see the source discussion below. One direct check
is to write `A=grad u=S+Omega`. Periodic integration by parts and
`div u=0` give `integral tr(A³)=0`; skew symmetry gives
`tr(A³)=tr(S³)+3*tr(S Omega²)`, with
`Omega²=(omega tensor omega-|omega|² I)/4`.
Since `tr S=0`, `tr(S³)=3 det S`. Combining these yields
`integral omega^T S omega=-4 integral det S`.

The identity is a precise way to read a *balance across cuts*: the
full signed scale moment, rather than any one low observer's flux,
is the cubic source of the vorticity budget. It is an identity,
**not** an estimate for the positive part of that source. In
particular, positive flux at one cut may be canceled at other cuts.

For the NS-1 waves, `u_3=0` and the velocity is independent of `x_3`.
Here `omega` points in the third direction while `S` has zero third
row and column. Therefore the stretching integrand and the full
moment in (5) are **exactly zero**, even though NS-1 (8) has a
nonzero flux at its low cut. That initial example tests visibility
and source sign; it does not activate three-dimensional stretching.

## 3. NS4-T3 — a signed stretching witness with active 3D coupling

The zero-stretch limitation above can be audited explicitly. Fix an
integer `N>=1`, `M>=N+2`, and an integer
`L>sqrt((M+1)^2+1)`. Write `X=2*pi*x_1`, `Y=2*pi*x_2`,
`Z=2*pi*x_3`. For nonzero real `A,B,C,D`, set

\[
 \begin{aligned}
 w&=A e_3\sin X,\\
 v&=B(1,-M,0)\cos(MX+Y),\\
 z&=C e_3\cos((M+1)X+Y),\\
 s&=D e_1\cos(LZ),\qquad u_0=w+v+z+s.
 \end{aligned}                                         \tag{6}
\]

This is a smooth divergence-free datum with nontrivial dependence
on all three coordinates. Direct projection at the initial time gives

\[
 \boxed{P_Nu_0=w,\quad R_N(u_0)=-\pi BC\sin X\,e_3,
 \quad\Pi_N(u_0)=-\frac{\pi}{2}ABC.}             \tag{7}
\]

Only the `v,z` difference pair returns to `k=(1,0,0)`; products with
`s` carry nonzero third wave number and are above `N`. The visible
derivative is consequently `P_N u'(0)=-4*pi²*nu*w-R_N(u_0)`.

The nonlinear part of the full gradient-energy derivative can be
calculated from the three original `w,v,z` frequencies. The
interaction makes the `sin X e_3` coefficient change at rate
`+pi*B*C` and the `cos((M+1)X+Y)e_3` coefficient at rate `-pi*A*B`;
the original `v` coefficient receives no nonlinear contribution.
Products involving `s` create different frequencies, orthogonal to
all the original ones in the cubic energy pairing. Because
`(1/2)||omega||²=(1/2)||grad u||²`, the result is

\[
 \boxed{\int\omega_0^{\mathsf T}S_0\omega_0,dx
       =-2\pi^3(M+1)^2ABC,
 \qquad\int\det S_0,dx
       =\frac{\pi^3}{2}(M+1)^2ABC.}              \tag{8}
\]

In particular, `A=B=1,C=-1` gives a **positive** stretching source;
changing only `C` to `+1` gives a negative one, with the same
visible velocity `P_Nu_0=w`. The `D` wave is dynamically coupled:
for `p=(M,1,0)` and `s_*=(0,0,L)`, the Fourier coefficient of
`B(u_0,u_0)` at `p+s_*` is

\[
 \widehat B(p+s_*)=	frac{i\pi}{2}MBD(1,-M,0)\ne0. \tag{9}
\]

Leray projection leaves this coefficient transverse. Thus the
third-coordinate wave is not an uncoupled linear spectator. The
initial cubic in (8) still comes from the `w,v,z` triad, which by
itself is a two-dimensional velocity with an advected third
component. Neither this witness nor its positive source is a
singularity example; viscosity and later mode interactions remain
present in the full equation.

**Limited independent check.** A finite Fourier-coefficient
enumeration at `N=1,M=3,L=7,A=B=1,C=-1,D=0.7` gives both sides of
(5) as `992.200853769594...`, the low `R_N` amplitude as `+pi`,
and a nonzero `(M,1,L)` nonlinear coefficient. Direct cubic
convolution of `omega,S,omega` and of `tr(S³)` also agrees with (8).
This checks signs and factors for one datum; the analytic derivation
above proves the stated family.

## 4. What remains to be proved

The new exact relation identifies a concrete target: control the
*positive time integral of the complete signed moment* in (5),
with viscosity, for all smooth data in the claimed class. A proposed
estimate must retain the boundary correction in (1), work uniformly
as `R` grows, and survive the positive and negative witnesses (8).
The identity alone supplies no bound. Nor does the determinant
formula give a sign for general strain.

The determinant identity and associated strain criteria already
appear in E. Miller, [*A regularity criterion for the Navier–Stokes
equation involving only the middle eigenvalue of the strain tensor*
](https://arxiv.org/abs/1710.05569), especially (4.23)–(4.35).
Its paper works in `R³`; the smooth periodic form above follows from
the displayed periodic integrations by parts. The layer-cake
flux/strain bridge here is presented as a source-preserving way to
organize the programme, without a claim that the general spectral
method or classical determinant identity is new.

| Claim | Status |
| --- | --- |
| Finite-cut boundary identity (1) | Exact for smooth periodic flow |
| Full signed moment and determinant identity (5) | Exact; strain identity is prior work |
| Signed, three-coordinate-dependent witness (6)–(9) | Exact initial-data calculation |
| Uniform positive time budget from initial energy and viscosity | Open |
| Global regularity or admissible blowup | Not established |
