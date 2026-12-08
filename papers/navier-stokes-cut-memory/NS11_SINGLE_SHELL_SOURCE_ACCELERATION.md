# NS-11 — An active zero on one Fourier shell

9 December 2026. For an initial field supported on one Fourier
radius, the full stretching source is zero at that instant by
energy orthogonality. The *next* source derivative has an exact
spectral formula. It can be positive, negative, or zero according
to the generated modes; this is an initial Taylor statement,
not a global sign law or a blowup criterion.

## 1. NS11-T1 — exact acceleration identity

Let `u_0` be a smooth, real, mean-zero, divergence-free
trigonometric polynomial on the unit three-torus, with every
nonzero Fourier mode on the same sphere `|k|=K>0`. Put

\[
 \lambda=4\pi^2K^2,\quad -\Delta u_0=\lambda u_0,
 \quad B_0=\mathbb P[(u_0\cdot\nabla)u_0],
 \quad\mathcal M(t)=\int\omega^{\mathsf T}S\omega.
                                                        \tag{1}
\]

For the smooth local unforced solution of viscosity `nu>0`,

\[
 \boxed{\mathcal M(0)=0,
 \qquad\mathcal M'(0)=\|\nabla B_0\|_2^2
                         -\lambda\|B_0\|_2^2
 =4\pi^2\sum_k(|k|^2-K^2)|\widehat B_0(k)|^2.} \tag{2}
\]

In particular, it is the **radius of the actual generated
nonlinear field**, not an assumed sign of a single cut flux,
that sets the initial source acceleration. The coefficient is
independent of `nu` at this first derivative; viscosity remains
in the full enstrophy equation.

**Proof.** In the notation of NS-7 (7),
`M(u)=-<-Delta u,B(u,u)>`. Since `<u_0,B_0>=0` by
incompressibility and `-Delta u_0=lambda*u_0`, the initial
source vanishes. Differentiate at time zero and substitute
`u'(0)=-nu*lambda*u_0-B_0`.
The contribution involving `-nu*lambda*u_0` is
`-3*nu*lambda*M(u_0)=0`, since `M` is homogeneous cubic.
The remaining terms give

\[
 \mathcal M'(0)=\langle-\Delta B_0,B_0\rangle
 +\lambda\langle u_0,
       B(B_0,u_0)+B(u_0,B_0)\rangle.           \tag{3}
\]

Differentiate the identity `<u,B(u,u)>=0` at `u=u_0`
in the divergence-free direction `B_0`:

\[
 \|B_0\|_2^2+
 \langle u_0,B(B_0,u_0)+B(u_0,B_0)\rangle=0.
                                                        \tag{4}
\]

Insert (4) into (3), then apply Parseval. This proves (2).
No Galerkin truncation or sign assumption is used. QED.

## 2. A unit-shell rank-three control

If `K=1` on the integer lattice, the only nonzero wavevectors
are `+/-e_1,+/-e_2,+/-e_3`. Self-interaction of a single
divergence-free wave vanishes. Distinct-axis sums and
differences have `|k|²=2`; the zero mode has no advective
source. Hence `B_0` is supported entirely on `|k|²=2`, and

\[
 \boxed{\mathcal M'(0)=4\pi^2\|B_0\|_2^2\ge0,
 \quad\hbox{strict if }B_0\ne0.}                \tag{5}
\]

This applies even when the initial unit-shell support spans
three independent wavevector directions. For example the
first two waves of NS-7 at unit amplitude,
`u_0=e_2 cos(2*pi*x_1)+e_3 cos(2*pi*x_2)`, have
`B_0=-2*pi*e_3*cos(2*pi*x_1)*sin(2*pi*x_2)`,
`||B_0||²=pi²`, and `M'(0)=4*pi^4`.
Adding the independent third unit-shell wave from NS-7
gives a rank-three initial support with the same strict
positivity for these specified polarizations.

The identity (5) explains the NS-7 two-wave coefficient `4`
in units of `pi^4`. The NS-7 hidden `|k|=sqrt(3)` mode
changes the next source derivative through a distinct
four-wave term. Initial source zero is therefore an **active
balance**, not proof that the nonlinear history is absent.

## 3. NS11-T2 — an exact negative response from a higher shell

The sign in (2) can really be negative; it is not just an
indefinite-looking formula. Take the planar wavevectors and
three-component polarizations

\[
 p=(1,2,0),\quad q=(-2,-1,0),\quad
 a=(-2,1,1),\quad b=(1,-2,-1),
 \qquad u_0=a\cos(2\pi p\cdot x)+b\cos(2\pi q\cdot x).
                                                        \tag{6}
\]

They obey `p·a=q·b=0`, `|p|²=|q|²=5`,
`a·q=3`, `b·p=-3`. The two cross interactions before Leray
projection have outputs at `p+q=(-1,1,0)` and
`q-p=(-3,-3,0)`:

\[
 (u_0\cdot\nabla)u_0
 =-3\pi\{(b-a)\sin[2\pi(p+q)\cdot x]
           +(b+a)\sin[2\pi(q-p)\cdot x]\}.
                                                        \tag{7}
\]

Here `b+a=(-1,-1,0)` is parallel to `q-p`, so the
high-frequency second term is a pure gradient and disappears
under Leray projection. The in-plane part of
`b-a=(3,-3,-2)` is parallel to `p+q`; its transverse
part is `-2e_3`. Thus the **entire** nonlinear field is

\[
 \boxed{B_0=6\pi\sin[2\pi(p+q)\cdot x]e_3,
 \quad\|B_0\|_2^2=18\pi^2,
 \quad |p+q|^2=2<5.}                            \tag{8}
\]

Insert (8) in (2) with `K²=5` to get the exact sign and value

\[
 \boxed{\mathcal M(0)=0,
 \qquad\mathcal M'(0)=4\pi^2(2-5)(18\pi^2)
 =-216\pi^4<0.}                                 \tag{9}
\]

This datum is independent of `x_3`: its horizontal velocity
solves the globally smooth 2D Navier–Stokes equation, and its
third component is a passive scalar. The negative initial
source response, like the positive one in section 2, is
compatible with global smoothness. The cancellation of the
high output uses the **Leray projection**; omitting it would
give the wrong sign ledger.

There is a sharper matched pair at the *same* shell and with
the *same horizontal velocity*. Keep `p,q,a` in (6), and change
only `b` to `b_+=(1,-2,+1)`; denote the field in (6) by
`u_-` and the changed field by `u_+`. At `p+q`, the normal
part of `b_+-a` vanishes, while at `q-p` the normal part of
`b_++a` is `2e_3`. The same projection calculation gives

\[
 \boxed{B(u_+,u_+)
   =-6\pi\sin[2\pi(q-p)\cdot x]e_3,
 \quad\mathcal M_+'(0)
   =4\pi^2(18-5)(18\pi^2)=936\pi^4>0.}       \tag{10}
\]

The two data `u_-,u_+` have the same wavevector support,
initial energy `6`, enstrophy `W=60*pi²`, dissipation
`V=2400*pi⁴`, integrated helicity `H=0`, and stretching
`M=0`; both have `W'=-nu*V`. Yet their **next complete
source derivatives have opposite signs**, `-216*pi⁴` and
`+936*pi⁴`. They are both globally smooth 2D/advected-scalar
solutions. The normal-polarization relation, which the scalar
record loses, sends the nonlinear driver below or above the
initial shell after Leray projection.
An independent exact Gaussian-rational Fourier convolution
in [check_source_algebra.py](check_source_algebra.py) also returns
`-216` and `+936` in units of `pi^4`, both at zero and at
positive viscosity. This checks factors and signs for the
displayed pair; the algebra above establishes its formula.

## 4. What this does not decide

For a general shell `K`, generated modes can lie on both sides
of `K`; (6)–(9) show explicitly that (2) has no universal sign.
Even the strict positive
derivative in (5) describes only one instant. The enstrophy
equation is `W'=M-nu*||grad omega||²`; the viscous term is
already nonzero at `t=0`. Neither (2) nor (5) yields a
uniform positive time integral, a global H1 bound, or a
singularity. Those remain the all-scale gate from NS-1.

| Claim | Status |
| --- | --- |
| Single-shell source acceleration (2) | Exact smooth periodic identity |
| Unit-shell sign (5) | Exact support geometry |
| Negative higher-shell response (6)–(9) | Explicit polarization and Leray calculation |
| Matched opposite-response pair (9)–(10) | Same energy, enstrophy, dissipation, helicity and support; signed exact derivatives |
| All-scale continuation or admissible blowup | Open |
