# NS-6 — Exact plane return and a delayed hidden-source witness

8 December 2026. Continuation of [NS-5](NS5_TRIAD_PLANES_AND_COUPLING.md).
For smooth unforced periodic flow, a whole invariant wavevector
plane is a useful observer. Its complement is an exact source
channel, and its temporal response can be zero at one instant while
its first source derivative is nonzero. This is a local, exact
statement; no global regularity or blowup is inferred.

## 1. NS6-T1 — only two off-plane waves can return to a plane

Let `V` be a rational two-dimensional wavevector plane (the span
of two independent integer wavevectors). Let `P_V` project onto
all Fourier modes `k in V intersect Z³`, in the divergence-free
sector, and `Q_V=I-P_V`. Set `v=P_Vu`, `h=Q_Vu` and
`B(a,b)=Leray[(a·grad)b]`. The exact projected equation is

\[
 \boxed{\partial_t v-\nu\Delta v+P_VB(v,v)+F_V=0,
 \quad F_V=P_VB(h,h).}                            \tag{1}
\]

There are **no mixed plane/complement terms** in (1): if `p` lies
in `V` and `q` does not, then `p+q` cannot lie in `V`. Hence
`P_VB(v,h)=P_VB(h,v)=0` *exactly*. The complement can return
only when two off-plane wavevectors have opposite components
normal to `V` and sum to a plane wavevector. Pressure/Leray
projection leaves this frequency geometry unchanged.

The plane energy satisfies

\[
 \tfrac12\partial_t\|v\|_2^2+\nu\|\nabla v\|_2^2
       =-\langle v,F_V\rangle.                   \tag{2}
\]

This is the exact source-preserving version of the fixed-plane
system in NS-5: when `h=0`, (1) is its autonomous 2D velocity plus
advected-scalar evolution. For a fixed output `k in V`, NS-2's
return-frequency cancellation also gives

\[
 |\widehat F_V(k)|\le 2\pi|k|\|h\|_2^2.     \tag{3}
\]

Equation (3) holds at each fixed mode and does not provide a
uniform bound after summing the infinitely many plane modes.

## 2. NS6-T2 — zero plane source, then a nonzero return

Take the `x_1,x_2` wavevector plane, integers `M>=1,L>=1`,
`p=(M,1,0)`, `s_*=(0,0,L)`, `a=(1,-M,0)`, and nonzero real `B,D`.
Let `X_p=2*pi*(M*x_1+x_2)` and `Z_L=2*pi*L*x_3`. Start from

\[
 u_0=B a\cos X_p+D e_1\cos Z_L.
                                                        \tag{4}
\]

The datum is smooth and divergence free. Its plane projection is
`v(0)=B a cos X_p`; its complement is `h(0)=D e_1 cos Z_L`.
The complement self-advection vanishes, so

\[
 \boxed{F_V(0)=0,
 \qquad\partial_tF_V(0)
     =2\pi^2M^2BD^2,a\cos X_p\ne0.}           \tag{5}
\]

**Proof of the coefficient.** The original `s_*` shear advects
the `p` wave. At `p+s_*` and `p-s_*`, the nonlinear coefficient
of `B(u_0,u_0)` is `i*pi*M*B*D*a/2`; the vectors are transverse,
so Leray projection does not alter them. Thus the corresponding
off-plane coefficients of `h'(0)` are the negatives of these.
Differentiate `F_V=P_VB(h,h)`. Returning `p` from
`(p+s_*)+(-s_*)` and `(p-s_*)+s_*` gives, at the positive `p`
Fourier coefficient, `pi²*M²*B*D²*a`. Reality supplies the
negative `p` coefficient and doubles it into the cosine in (5).
The viscous derivative of the original `s_*` mode cannot
contribute: its self-advection is zero. Hence the leading source
derivative in (5) is independent of `nu` and `L`. QED.

Since the isolated plane wave has zero self-advection, its
source-free plane evolution is `exp(nu*t*Delta)v(0)`. Smooth
local evolution and (1),(5) yield the short-time consequence

\[
 \boxed{v(t)-e^{\nu t\Delta}v(0)
       =-\pi^2 M^2BD^2,t^2 a\cos X_p+O(t^3),} \tag{6}
\]

in every fixed smooth norm on a sufficiently short local interval.
Likewise the signed plane flux begins with

\[
 \boxed{\langle v(t),F_V(t)\rangle
       =\pi^2M^2B^2D^2(1+M^2)t+O(t^2).}      \tag{7}
\]

Thus the plane observer initially sees **zero complementary source**,
yet the complement and its interaction history are nonempty and
change the next plane reading. This is a precise second-order
memory effect, not a vacuum model or a finite-time singularity.
The coefficients are initial Taylor coefficients; the size of
their valid time interval and later viscous behavior can depend
on `L`, `nu`, `B` and `D`.

**Coefficient check.** A finite Fourier convolution for
`M=3,L=7,B=1,D=0.7` gives the positive-`p` coefficient of
`F_V'(0)` as `43.524955408804...*(1,-3,0)`, equal to
`pi²*M²*B*D²*a`, for `nu=0,0.1,1`. This is a sign/factor
check for (5), not a substitute for the above derivation.

## 3. NS6-T3 — an exact global benchmark and its geometric limit

The two-wave datum (4) admits an exact smooth evolution for **all**
physical times, which further checks the return mechanism. Put
`phi=2*pi*(M*x_1+x_2)` and `z=x_3`. Seek

\[
 u(x,t)=U(z,t)e_1+a f(\phi,z,t),\qquad
 U(z,t)=D e^{-4\pi^2\nu L^2t}\cos(2\pi Lz),
                                                        \tag{8}
\]

with `f(phi,z,0)=B cos phi`. Direct substitution into the full
three-dimensional incompressible equation gives constant pressure
and the **linear** advection-diffusion equation

\[
 \partial_t f+2\pi M U(z,t)\partial_\phi f
 =\nu\big((2\pi)^2(M^2+1)\partial_{\phi\phi}f
                 +\partial_{zz}f\big).             \tag{9}
\]

Indeed `a·(M,1,0)=a_z=0`: the self-advection of `a f` and its
advection of `U e_1` vanish, while `U e_1` advects `a f`.
The advective field is divergence free; its smooth coefficient
`U` and positive viscosity give a unique global smooth periodic
solution of (9). This is an exact, nontrivial Navier–Stokes
solution family, with the delayed return (5)–(7).

There is an important geometric limit. All frequencies created by
(8)–(9) lie in the *tilted* plane spanned by `p=(M,1,0)` and
`s_*=(0,0,L)`. Thus the family is a fixed-plane 2D-plus-scalar
solution when viewed in that plane, even though it depends on all
three standard coordinates and returns hidden modes to the
`x_1,x_2` observer plane. It is a sharp test of observer/source
history, **not** a genuinely rank-three Fourier-support example.
The four-wave NS-4 family does have rank-three initial support,
but its exact results there concern the initial source and
stretching sign only.

## 4. Where the proof programme now stops

The fixed-plane equation can be read exactly only with `F_V`.
Equation (3) controls each finite output, and the example (5)
shows that zero *instantaneous* plane source does not close the
subsequent dynamics. A global argument would have to control
the time history of all complementary-pair returns on every
relevant plane, their signed radial mismatch from NS-5, and
the viscous budget in NS-4/NS-1 at once. The present work has
no such uniform estimate.

| Claim | Status |
| --- | --- |
| Exact plane/complement equation (1)–(3) | Proved for smooth periodic flow |
| Delayed source and plane response (5)–(7) | Exact local calculation |
| Global special-family solution (8)–(9) | Exact linear reduction, fixed tilted plane |
| All-plane, all-scale positive source budget | Open |
| Global regularity or admissible blowup | Not established |
