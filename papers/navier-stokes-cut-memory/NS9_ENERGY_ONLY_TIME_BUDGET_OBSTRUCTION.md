# NS-9 — Why energy alone cannot bound positive stretching in time

9 December 2026. NS-1's all-scale continuation gate permits a
bound depending on the **full** initial datum. This stage tests the
stronger, tempting assertion that its positive stretching budget
could depend only on viscosity, elapsed time and the initial
kinetic energy. A smooth rank-three family disproves that
assertion. This does not disprove a scale-sensitive or
viscosity-compensated continuation criterion.

## 1. NS9-T1 — an energy-preserving frequency covering

Take the explicit smooth divergence-free rank-three datum in
[NS-4 (6)](NS4_SCALE_MOMENT_AND_STRAIN.md) with
`N=1,M=3,L=7,A=B=D=1,C=-1`; call it `v_0`. NS-4 (8)
calculates its strictly positive initial stretching source

\[
 m_0:=\int_{\mathbb T^3}
  (\nabla\times v_0)^{\mathsf T}S(v_0)
  (\nabla\times v_0)\,dx=32\pi^3>0.
                                                        \tag{1}
\]

The four orthogonal initial waves have `||v_0||_2²=13/2`.
For each positive integer `ell`, set

\[
 u_0^{(\ell)}(x)=v_0(\ell x),\qquad x\in\mathbb T^3.
                                                        \tag{2}
\]

The torus covering `x -> ell*x modulo 1` preserves normalized
integrals. Therefore every datum (2) is smooth, divergence free,
has rank-three Fourier support, and has **exactly the same**
initial L2 energy: `||u_0^(ell)||²=13/2`. Its gradients scale
with `ell`; no uniform H1 bound is claimed.

Let `v^epsilon(y,s)` solve on the unit torus

\[
 \partial_s v^\epsilon+
  \epsilon\,\mathbb P[(v^\epsilon\cdot\nabla)v^\epsilon]
 =\nu\Delta v^\epsilon,\qquad v^\epsilon(0)=v_0,
 \quad\epsilon=1/\ell.                            \tag{3}
\]

Then the **actual** unforced Navier–Stokes solution originating
at (2), on its local smooth interval, is

\[
 u^{(\ell)}(x,t)=v^{(1/\ell)}(\ell x,\ell^2t).
                                                        \tag{4}
\]

Indeed `partial_t` and `Delta_x` contribute `ell²`, while
advection contributes `ell`; division by `ell²` gives (3).
The viscosity remains the fixed original `nu`.

## 2. A divergent positive budget with fixed initial energy

For smooth fields set
`M(v)=integral (curl v)^T S(v) (curl v)`. From (4),

\[
 M(u^{(\ell)}(t))=\ell^3
 M(v^{(1/\ell)}(\ell^2t)).                    \tag{5}
\]

The heat flow `v^0(s)=exp(nu*s*Delta)v_0` has `M(v^0(0))=m_0>0`.
Smooth local existence and continuous dependence on
`epsilon` and `s` give a common `tau>0` and `ell_0` for which
all `ell>=ell_0` exist on `0<=s<=tau` and
`M(v^(1/ell)(s))>=m_0/2` there. This follows directly from
continuity at `(epsilon,s)=(0,0)` on a small common smooth
interval; it does **not** need a global regularity assumption.
Combining this with (5) gives

\[
 \boxed{\int_0^{\tau/\ell^2}
    \big(M(u^{(\ell)}(t))\big)_+dt
 =\ell\int_0^\tau
    \big(M(v^{(1/\ell)}(s))\big)_+ds
 \ge\tfrac12\ell\tau m_0\ \longrightarrow\infty.} \tag{6}
\]

For any fixed `T>0`, `tau/ell²<T` once `ell` is large.
Thus there is **no finite bound** valid for every smooth
unforced periodic datum of the form

\[
 \int_0^t(M(u(s)))_+ds
 \le F(\nu,T,\|u_0\|_2)
 \quad\hbox{for all }t<\min(T,T_{max}),            \tag{7}
\]

where `F` is finite at the fixed input `||u_0||_2=sqrt(13/2)`.
The same conclusion holds if `F` uses only the corresponding
fixed kinetic energy instead of the norm.

**Interpretation and limit.** The ordinary energy identity still
bounds `nu*integral||grad u||²` by the unchanged initial energy;
this does not bound the positive enstrophy-source integral.
The viscous term in the **enstrophy** equation involves
`||grad omega||²` and grows at a higher frequency order than
the source in this family. Hence (6) is not evidence of
blowup or a contradiction of dissipative smoothing.

NS-1 (13) allows `C(T,nu,u_0)` to depend on the complete datum;
that conditional statement is untouched. An actual proof would
need scale-sensitive initial information, cancellation with the
correct viscous budget, or another lawful complete-source
mechanism. A bound for individual fixed modes or kinetic energy
alone cannot be promoted to it.

| Claim | Status |
| --- | --- |
| Fixed-energy covering and local scaled solution (2)–(5) | Exact periodic scaling |
| Energy-only positive-budget obstruction (6)–(7) | Analytic contradiction using local continuity |
| Scale-sensitive or viscosity-compensated uniform budget | Open |
| Global regularity or admissible blowup | Not established |
