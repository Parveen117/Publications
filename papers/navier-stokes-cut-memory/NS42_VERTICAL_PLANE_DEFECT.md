# NS-42 — The exact quadratic off-plane defect in the net-source ledger

9 December 2026. NS-40 pays the complete high-pass net
source in a planar 2D-plus-passive-scalar solution. NS-41
shows a sufficiently small genuinely 3D perturbation of
each selected planar trajectory also stays globally smooth.
For a general 3D flow, this note splits the **exact** plane
equation and the NS-26 signed high-pass source. Vertical
averaging eliminates every term *linear* in the off-plane
field; the remaining plane forcing is quadratic, and the
mixed stretching has a concrete quadratic bound. The pure
off-plane cubic source remains unbounded by this identity.

## 1. Plane return has no linear off-plane term

Let `P_0` average over the third periodic coordinate, let
`U=P_0u`, `z=(I-P_0)u`, and let `B(a,b)` be the full
Leray-projected bilinear convection `P((a dot grad)b)`.
Both fields are solenoidal, `U` is independent of `x_3`,
and `P_0z=0`. The Leray projection, Laplacian and `P_0`
commute in Fourier coordinates. Moreover

\[
 P_0B(U,z)=P_0B(z,U)=0.
                                                        \tag{1}
\]

Indeed `U dot grad z` averages to zero because `U` has
no `x_3` dependence and the vertical derivative of a
periodic `z` averages to zero; `z dot grad U` averages to
zero because `P_0 z=0` and `partial_3 U=0`.
Projecting the unforced full equation gives the **exact**
forced planar equation

\[
 \partial_tU-\nu\Delta_hU+B(U,U)
 =-P_0B(z,z),
 \quad
 \partial_tz-\nu\Delta z
 =-(I-P_0)[B(U,z)+B(z,U)+B(z,z)].
                                                        \tag{2}
\]

Thus the planar channel remains autonomous if `z=0`,
but otherwise receives the full complementary-pair
Reynolds forcing. Equation (2) does not estimate the
force; its exact quadratic type matters.

## 2. NS42-L1 — the complete high-pass source split

At any fixed Fourier cut `N`, put `w=Q_Nu`,
`a=P_0w`, `b=(I-P_0)w`. Since `P_0` commutes with
`Q_N`, `a=Q_NU` and `b=Q_Nz`. Write
`Omega=curl a`, `eta=curl b`, and `S(f)` for the
symmetric velocity gradient. The vertical mean of
`b`, `eta` and `S(b)` is zero, so expanding the exact
stretching source and integrating gives

\[
 \boxed{\displaystyle
 \mathcal M(w)
 =\mathcal M(a)+\mathcal M(b)
  +\int_{\mathbb T^3}
       \left[\eta^T S(a)\eta
              +2\Omega^T S(b)\eta\right]dx.}
                                                        \tag{3}
\]

For example, the apparently linear terms
`2 Omega^T S(a) eta` and `Omega^T S(b) Omega`
integrate to zero exactly, rather than being bounded
by an unsigned inequality. The high-pass viscous loss
also splits orthogonally:

\[
 \|\Delta w\|_2^2
  =\|\Delta a\|_2^2+\|\Delta b\|_2^2.
                                                        \tag{4}
\]

Define `Gamma(a)=M(a)-nu*||Delta a||_2^2` and likewise
for `b`. Equations (3)–(4) yield the exact NS-26 net
balance at this cut:

\[
 \Gamma_N(u)=\Gamma(a)+\Gamma(b)+\mathcal D(a,b),
 \quad
 \mathcal D(a,b)=\int
  [\eta^T S(a)\eta+2\Omega^T S(b)\eta]dx.
                                                        \tag{5}
\]

This is a split of one signed source, not three
independent evolution equations. In particular the
planar part `a` is forced by (2), so NS-40's autonomous
planar time budget cannot simply be applied to `a` for
arbitrary `u`.

## 3. NS42-L2 — a quadratic defect estimate

Since `a` is planar, `||Omega||_infinity` and
`||S(a)||_infinity` are at most
`C||grad a||_infinity`. Cauchy–Schwarz and the
pointwise strain bound give

\[
 \boxed{\displaystyle
 |\mathcal D(a,b)|
 \le C\|\nabla a\|_\infty
          \|\nabla b\|_2^2.}                  \tag{6}
\]

No smallness of `b` is assumed in (6). It identifies
the first off-plane cost as **quadratic** in its
enstrophy, with an explicitly typed planar Lipschitz
coefficient. In particular

\[
 (\Gamma_N(u))_+
 \le(\Gamma(a))_++(\Gamma(b))_+
   +C\|\nabla a\|_\infty\|\nabla b\|_2^2.
                                                        \tag{7}
\]

On the exactly planar manifold `b=z=0`, (2) is
unforced and (5) reduces to the NS-40 source allowance.
For a general three-dimensional datum, (7) requires
new control of the **pure off-plane cubic source**
`Gamma(b)`, the full-plane forcing `P_0B(z,z)`, and
the time integral of the mixed product in (6).
Kinetic energy alone does not pay those quantities at
the derivatives displayed. NS-26's complete signed
all-data gate therefore remains open; no sign or
smallness is inferred from the exact cancellation of
the terms linear in `b`.

## 4. The part of the plane return already paid by energy

The quadratic forcing in (2) does possess a genuine
energy-class time budget. Put
`R=P_0(z tensor z)`, a tensor on the horizontal
two-torus. Jensen's inequality in the vertical variable
and the three-dimensional Gagliardo–Nirenberg inequality
for the mean-zero `z` give

\[
 \|R(t)\|_{L^2(\mathbb T^2)}
 \le\|z(t)\|_{L^4(\mathbb T^3)}^2
 \le C\|z(t)\|_2^{1/2}
        \|\nabla z(t)\|_2^{3/2}.
                                                        \tag{8}
\]

The full energy law and orthogonal projection imply
`sup_t||z(t)||_2^2<=E=||u(0)||_2^2` and
`int_0^T||grad z||_2^2dt<=E/(2nu)`. Raising (8) to
the power `4/3` and integrating yields the uniform
energy-paid bound

\[
 \boxed{\displaystyle
 \int_0^T\|P_0(z\otimes z)(t)\|_2^{4/3}dt
 \le C\frac{E^{4/3}}{\nu}.}                  \tag{9}
\]

Since the plane forcing is `-P_0 P div(z tensor z)`,
(9) pays it in `L_t^(4/3) H_h^(-1)` with norm at most
`C E*nu^(-3/4)`. This is a positive estimate for the
**whole plane** return, not merely one fixed retained
mode. It falls short of the `L_t^2 L_h^2` forcing level
that would pair directly with `-Delta_h theta` in the
NS-40 scalar-gradient balance; there is both a spatial
derivative loss and a time-integrability gap. The mixed
source (6) and pure off-plane cubic term remain separately
unpaid. Equation (9) is not an all-data regularity proof.

| Claim | Status |
| --- | --- |
| Quadratic off-plane return (1)–(2) | Exact vertical Fourier averaging |
| Source decomposition (3)–(5) | Curl/strain expansion and orthogonality |
| Mixed quadratic bound (6)–(7) | Cauchy–Schwarz and planar Lipschitz rate |
| Energy-class plane stress (8)–(9) | Jensen, 3D interpolation and energy law |
| All-data bound for pure off-plane source or forcing | Not established |
