# NS-5 — Triad-plane selection and the genuine 3D coupling gate

8 December 2026. This stage specifies which part of the exact signed
moment in [NS-4](NS4_SCALE_MOMENT_AND_STRAIN.md) belongs to an
individual Fourier triad and which part needs interactions among
different triad planes. All identities are for smooth, unforced,
incompressible periodic solutions. They are a structural decomposition,
not an all-scale regularity estimate.

## 1. NS5-T1 — one invariant wavevector plane

Let `V` be a two-dimensional plane spanned by integer wavevectors and
let `n` be a fixed unit normal. Suppose the initial Fourier support
is in `V`, so that `n·grad u=0`. Convolution in the nonlinearity,
Leray projection, viscosity and the local smooth evolution preserve
this condition. Decompose

\[
 u=v+\theta n,\qquad n\cdot v=0,\qquad
 \nabla_V\cdot v=0,\qquad n\cdot\nabla v=n\cdot\nabla\theta=0.
                                                        \tag{1}
\]

The exact equations are the two-dimensional incompressible system
for `v` and a scalar advection-diffusion equation for `theta`:

\[
 \partial_t v+(v\cdot\nabla_V)v+\nabla_V p=\nu\Delta_V v,
 \qquad
 \partial_t\theta+v\cdot\nabla_V\theta=\nu\Delta_V\theta.
                                                        \tag{2}
\]

Let `xi=n·curl v` be the scalar vorticity of `v`, and let
`S_v=(grad_V v+(grad_V v)^T)/2`. Curling and differentiating (2)
give the two separate budgets

\[
 \tfrac12\partial_t\|\xi\|_2^2+
 \nu\|\nabla_V\xi\|_2^2=0,                       \tag{3}
\]

\[
 \tfrac12\partial_t\|\nabla_V\theta\|_2^2+
 \nu\|\nabla_V^2\theta\|_2^2
 =-\int(\nabla_V\theta)^{\mathsf T}S_v
                       (\nabla_V\theta)\,dx.       \tag{4}
\]

**Proof.** `n·grad=0` eliminates the `theta n·grad` advective
channel. The `V` and normal components of the original vector
equation give (2), with pressure in the plane. The scalar curl
of the first equation is transported and diffused, which gives
(3). Apply `grad_V` to the second equation, pair with
`grad_V theta`, and integrate the transport term away. The
remaining contraction of `grad_V theta` with `grad_V v` only sees
its symmetric part, giving (4). QED.

The full vorticity decomposes orthogonally as
`omega=xi*n+(grad_V theta) cross n`. Consequently, its cubic
stretching source is **exactly**

\[
 \boxed{\int\omega^{\mathsf T}S\omega\,dx
       =-\int(\nabla_V\theta)^{\mathsf T}S_v
                    (\nabla_V\theta)\,dx.}       \tag{5}
\]

This source need not be zero: a passive out-of-plane velocity can
have growing gradient energy even though the in-plane vorticity
has no stretching source. Equation (4) accounts exactly for the
signed example in NS-4 with `D=0`. Standard smooth two-dimensional
Navier–Stokes regularity, followed by the linear equation for
`theta`, gives smooth evolution for this *fixed-plane class*;
its positive instantaneous stretching does not imply blowup.

## 2. NS5-T2 — a selection rule for every noncollinear cubic triad

The full stretching integral is a cubic Fourier convolution. In
each noncollinear resonant triple `p+q+r=0` the wavevectors span a
plane `V_(p,q)` and possess a normal `n_(p,q)`. Restricting the
cubic monomial to the six real modes `+/-p,+/-q,+/-r` permits the
decomposition (1). Equation (5) then proves the selection rule:

> A nonzero integrated stretching contribution from a single
> noncollinear triad has exactly two velocity-polarization factors
> normal to its own wavevector plane and one in-plane factor.

Terms with zero normal factors are two-dimensional and cancel in
the integrated cubic source. Terms with one or three normal
factors vanish because (5) is quadratic in `theta` and linear in
`v`. Collinear triples have no advective transfer because a
divergence-free Fourier polarization is perpendicular to its
wavevector, hence to the other collinear wavevectors. Smoothness
ensures the complete triad sum is absolutely convergent at a
smooth time.

The normal `n_(p,q)` is **specific to that triad**. A given Fourier
mode can participate in other triads with different normals;
its in-plane/normal decomposition changes accordingly. Summing
separate fixed-plane two-dimensional estimates is therefore not a
proof of a three-dimensional bound. This is the precise geometry
that an all-scale signed-source estimate must keep.

## 3. NS5-T3 — a sharper equal-radius cancellation

There is an explicit scale factor behind the selection rule. On one
fixed plane, let `theta_hat(a)` and `v_hat(b)` be Fourier coefficients
of the normal scalar and in-plane velocity. The complete cubic source
in (5) has the *ordered* resonant sum

\[
 \boxed{\mathcal M_V
  =4\pi^3 i\!\sum_{a+b+c=0}
   (|c|^2-|a|^2)
   (\widehat v(b)\cdot c)
   \widehat\theta(a)\widehat\theta(c).}       \tag{6}
\]

The sum is real after conjugate resonances are paired. To derive it,
write the nonlinear part of `d||grad theta||²/2dt` as
`-<-Delta theta,v·grad theta>`. Its ordered Fourier sum has the
factor `-8*pi³*i*|a|²*(v_hat(b)·c)`. Average that sum with the
same sum after exchanging `a` and `c`, and use
`v_hat(b)·a=-v_hat(b)·c` because `a+b+c=0` and
`b·v_hat(b)=0`. The averaged factor is (6). This derivation
preserves every resonant term and its sign.

For **one triad**, if its two normal-polarization inputs have
`|a|=|c|`, the contribution in (6) vanishes exactly. The same fact
has a short operator proof: if `theta` lies entirely on a single
Fourier radius, `-Delta theta` is a scalar multiple of `theta`,
so `-<-Delta theta,v·grad theta>=0` at that instant. Unequal
normal-mode radii are necessary for nonzero instantaneous
stretching in this triad channel, but they give no positive sign.
An evolving scalar can immediately populate other radii.

## 4. NS5-T4 — noncoplanar planes meet dynamically

In NS-4 (6), the `w,v,z` wavevectors lie in the `x_1,x_2` plane.
The fourth wave `s=D e_1 cos(2*pi*L*x_3)` has wavevector
`s_*=(0,0,L)` outside that plane. Direct convolution gives

\[
 \widehat{B(u_0,u_0)}(p+s_*)
       =\frac{i\pi}{2}MBD(1,-M,0),\quad p=(M,1,0). \tag{7}
\]

For nonzero `B,D` this is a nonzero new mode, transverse to
`p+s_*`. The evolving field therefore cannot be treated as one
fixed-plane solution. The initial signed source (NS-4 (8)) still
comes from its three-mode subset; (7) identifies an actual
cross-plane interaction that occurs immediately. Neither fact
bounds the later sum of all interacting planes.

## Research decision

The next mathematically decisive lemma would control the *positive
time integral of the total triad-plane sum*, together with viscosity,
without treating the changing normals as separate conserved
sectors. The radial mismatch in (6) is one exact cancellation to
retain, but it does not control the remaining sum. Alternatively
an admissible blowup construction would
have to verify its original-data and force class. NS-4 (1) must
retain its finite-cut boundary term in either route. A static
single-triad sign or a fixed-plane two-dimensional estimate is
insufficient to settle the all-scale gate.

The fixed-plane two-dimensional regularity used above is a standard
PDE fact; the [Clay problem description](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)
also distinguishes the solved two-dimensional case from the
three-dimensional question. The selection rule and coupling witness
are exact Fourier consequences stated here for this programme;
no novelty claim is made for the underlying two-dimensional
decomposition.

| Claim | Status |
| --- | --- |
| Fixed-plane equations and budgets (2)–(5) | Exact for smooth periodic fields |
| Per-triad polarization selection | Exact cubic algebra |
| Equal-radius cancellation (6) | Exact resonant algebra |
| Cross-plane interaction (7) | Exact initial Fourier coefficient |
| Uniform control of all changing triad planes | Open |
| Global regularity or admissible blowup | Not established |
