# QG-H170 — Full transverse ADM chart and a constrained spin-shape separation

10 December 2026. H86's canonical and H154–H165's repaired-bracket
calculations keep a transverse metric \(B I_2\). H155's sourced
transverse loop requires two noncommuting shape changes in a general
positive \(2\times2\) matrix \(G\). This note restores the full
transverse canonical pair to the **already admitted** Einstein–Maxwell
sector. The ADM constraints and their classical bracket are inherited
exactly. A pair of positive-energy, exactly constrained data then have
the same area, longitudinal normal rate, electric energy and even the
same transverse metric, but opposite selected spin curvature. Thus an
area/rate-only trial cannot select that loop. This is a canonical
interface and separation test, not gravity derived from a native cut.

## 1. Full transverse canonical reduction

On the marked periodic longitudinal coordinate \(x\), let all fields
be independent of \(y,z\) and write

\[
 q_{ij}dx^i dx^j=A(x)dx^2+G_{ab}(x)dX^a dX^b,
 \quad A>0,\ G=G^{\mathsf T}>0,\quad X=(y,z),
 \quad \pi^{ij}=\operatorname{diag}(\Pi,P^{ab}),\quad
 P^{ab}=P^{ba}.                                      \tag{H170.1}
\]

The mixed canonical components and transverse coordinate dependence
are set to zero. Denote \(\rho=\sqrt{\det G}\),
\(T=G_{ab}P^{ab}=\operatorname{tr}(GP)\), and
\(U=G_{ac}G_{bd}P^{ab}P^{cd}=\operatorname{tr}[(GP)^2]\).
Per unit marked transverse coordinate area the symplectic potential is

\[
 \Theta=\int_0^{2\pi}(\Pi\,\delta A+P^{ab}\delta G_{ab})dx,
 \qquad \{G_{ab}(x),P^{cd}(x')\}
 =\delta_{(a}^{c}\delta_{b)}^{d}\delta(x-x').       \tag{H170.2}
\]

With \(D_s=A^{-1/2}\partial_x\), define the transverse shape
velocity and area rate along spatial proper length by

\[
 K=\tfrac12G^{-1}D_sG,
 \qquad k=\operatorname{tr}K=D_s\log\rho,
 \qquad R^{(3)}=-2D_s k-k^2-\operatorname{tr}K^2.    \tag{H170.3}
\]

The last identity follows by computing the spatial Christoffel symbols
in proper-length gauge; the fibers have zero intrinsic curvature.
In exactly H86's \(\kappa=\kappa_g\) convention, the gravitational
constraint and longitudinal shift are

\[
 \boxed{\begin{aligned}
 h_G={2\kappa\over\sqrt A\rho}
  \left[A^2\Pi^2+U-\tfrac12(A\Pi+T)^2\right]
       -{\sqrt A\rho\over2\kappa}R^{(3)},\\
 D_G[\xi]=\int_0^{2\pi}
    [\xi(\Pi A'+P^{ab}G'_{ab})+2A\Pi\xi']dx .
 \end{aligned}}                                         \tag{H170.4}
\]

Keep two transverse Maxwell components
\(\mathcal A=a_a(t,x)dX^a\), with momenta \(\pi^a\) and positive
coupling \(e^2\), zero \(a_x,\pi^x\). Their reduced densities are

\[
 \boxed{h_{EM}={e^2\over2\sqrt A\rho}G_{ab}\pi^a\pi^b
     +{\rho\over2e^2\sqrt A}G^{ab}a'_a a'_b,
 \qquad d_{EM}=\pi^a a'_a.}                           \tag{H170.5}
\]

They follow from the standard \(-F^2/(4e^2)\) Maxwell action
by its canonical Legendre transform. We choose the representative
\(a_x=\pi^x=0\), including zero longitudinal Wilson line on the
circle, and fixed compatible multipliers. Its reduced Gauss density
\(\partial_x\pi^x+\partial_a\pi^a\) is then zero; unrestricted
Maxwell gauge transformations need not preserve this representative. Put
\(H[N]=\int N(h_G+h_{EM})dx\) and
\(D[\xi]=D_G[\xi]+\int\xi d_{EM}dx\).

**H170-T1 (exact inherited closure).** The block reduction is
preserved by these smooth x-dependent lapse and longitudinal-shift
flows. On its full canonical chart, not merely on a constraint branch,

\[
 \boxed{\{H[N],H[M]\}
    =D[(NM'-MN')/A],\qquad
 \{D[\xi],H[N]\}=H[\xi N'],\qquad
 \{D[\xi],D[\zeta]\}=D[\xi\zeta'-\zeta\xi'].}       \tag{H170.6}
\]

This is the standard Einstein–Maxwell hypersurface-deformation
identity restricted to an invariant sector; it adds no new dynamics.
The Maxwell Gauss term that accompanies a general vector-potential
description vanishes identically on the stated gauge-invariant
reduced sector. The full positive transverse \(G,P\) chart is closed
under these x-dependent lapse and shift flows: no transverse
derivatives or mixed gravitational/Maxwell momentum flux generate
an \(x\)-transverse metric or momentum component. The bracket of
the restricted functions therefore equals the full ADM bracket
restricted to this symplectic sector. Here “gauge-invariant” refers
to the Gauss constraint; the displayed \(a_x=0\) potential is one
fixed representative. For example the canonical flows include

\[
 \dot A={2\kappa N A\over\sqrt A\rho}(A\Pi-T),\qquad
 \dot G_{ab}={4\kappa N\over\sqrt A\rho}
 \left(G_{ac}G_{bd}P^{cd}-\tfrac12(A\Pi+T)G_{ab}\right)
                                                        \tag{H170.7}
\]

when the shift vanishes; the Maxwell Hamiltonian has no direct
momentum derivative in these equations.

**H86/H87 reduction.** Set \(G=B I_2\) and
\(P^{ab}=\mathcal R\delta^{ab}\). Then
\(\rho=B,\ T=2B\mathcal R,\ U=2B^2\mathcal R^2\),
\(\Theta=\int(\Pi\delta A+2\mathcal R\delta B)dx\), and

\[
 -{\sqrt A B\over2\kappa}R^{(3)}
 ={1\over2\kappa}\left({2B''\over\sqrt A}
       -{A'B'\over A^{3/2}}-{(B')^2\over2\sqrt A B}\right).
                                                        \tag{H170.8}
\]

The kinetic term reduces to
\(\kappa A^{3/2}\Pi^2/B-4\kappa\sqrt A\Pi\mathcal R\),
and \(D_G\) to H86.6 before the thermo cotangent rechart.
One Maxwell component gives exactly H87.3:
\((e^2\pi^2+e^{-2}(a')^2)/(2\sqrt A)\).
This is an **algebraic specialization of densities and symplectic
forms** and is not an invariant truncation for arbitrary Maxwell
data. One polarized Maxwell field generally has
unequal \(y,z\) stresses and excites tracefree transverse momentum
from \(G=B I\). H87.14 explicitly checks the exception:
on its chiral/null branch \(e^2\pi^2=e^{-2}(a')^2\),
the transverse anisotropic stress vanishes. H87 already
restricts its full-sector wording to that balanced branch and
keeps general non-null dynamics separate.

## 2. H155's local metric fits; the diagonal sector misses its spin

For any time/base coordinates \(t,x\) with zero transverse cross
components, the transverse Levi-Civita curvature is

\[
 R^a{}_{btx}=-\tfrac14
  [G^{-1}\partial_tG,G^{-1}\partial_xG]^a{}_b.   \tag{H170.9}
\]

If \(G=B I\) the commutator and the transverse SO(2) spin
connection vanish, even when the three-dimensional scalar curvature
is nonzero. A general \(G\) carries an area mode and two unimodular
shape modes, making noncommuting transverse changes possible.

H155's local solution has
\(g=-2e^{-M}du\,dv+G_{ab}dX^a dX^b\). The change

\[
 t=(u+v)/\sqrt2,\quad x=(v-u)/\sqrt2,\quad
 u=(t-x)/\sqrt2,\quad v=(t+x)/\sqrt2                 \tag{H170.10}
\]

puts its metric in shift-zero ADM form with
\(N=e^{-M/2}\), \(A=e^{-M}\), and the same full \(G\).
Its transverse Maxwell potential has
\(a_{a,t}=(f_a+h_a)/\sqrt2\) and
\(a'_a=(h_a-f_a)/\sqrt2\).
The action normalization must also match: H170's Einstein equation
has \(R_{\mu\nu}=(\kappa/e^2)T_{\mu\nu}[F]\) for tracefree
Maxwell stress \(T[F]\) without its coupling factor, whereas H155
uses \(R_{\mu\nu}=2T_{\mu\nu}[F]\). For the **same** H155 metric
and unscaled field to solve H170's equations, choose
\(\kappa/e^2=2\); at another positive ratio use
\(F_{\rm ADM}=\sqrt{2e^2/\kappa}\,F_{\rm H155}\).
The collision interaction wedge \(u,v>0\) maps to \(t>|x|\);
it is not a global periodic x-circle. H170 supplies a local
canonical hosting chart, without importing a periodic constraint
repair into H155's wedge.

## 3. H170-T2: exact on-constraint opposite-spin pair

The H112 longitudinal normal rate has a natural full-chart
extension
\(\Gamma=\{A,H[1]\}=2\kappa\sqrt A(A\Pi-T)/\rho\),
\(q=\Gamma/A\). Fix \(\kappa=e^2=A=1\) and the matrices
\(K_d=\operatorname{diag}(1,-1)\),
\(L_d=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\),
\([K_d,L_d]=-2J\), \(J=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}\).
On the x-circle set

\[
 \sigma(x)=\eta\sin x,\quad
 G=e^{\sigma L_d},\quad \rho=1,\quad \Pi=3,\quad
 P_\pm=G^{-1/2}(I\pm\beta K_d)G^{-1/2},
 \qquad \beta=\eta=\tfrac14.                         \tag{H170.11}
\]

The two data have the **same configuration metric** and all its
spatial derivatives; also \(T=2\), \(q=2\), and
\(U=2(1+\beta^2)\), independent of the sign.
Their longitudinal spatial constraint vanishes because
\(P_\pm^{ab}G'_{ab}=\sigma'\operatorname{tr}[(I\pm\beta K_d)L_d]=0\)
and \(A,\Pi\) are constant. The spatial scalar curvature is
\(R^{(3)}=-\sigma'^2/2\); H170.4 therefore gives
\(h_G=-3+4\beta^2+\sigma'^2/4\).
Choose \(a'_a=0\) and **the same** electric momentum field for
both signs such that

\[
 \frac12G_{ab}\pi^a\pi^b
   =E(x)=3-4\beta^2-\frac{\sigma'^2}{4}
   \ge\frac{175}{64}>0.                            \tag{H170.12}
\]

For example \(\pi=\sqrt{2E}\,G^{-1/2}(1,0)^{\mathsf T}\)
does this smoothly and periodically. Its reduced Gauss and spatial
momentum constraints vanish. Equation (H170.12) cancels \(h_G\)
pointwise; hence **both signs satisfy the full reduced classical
constraints exactly**, with identical Maxwell data, area,
longitudinal rate and gravitational scalar kinetic/curvature
densities. The claimed lower bound is a conservative rational
margin: \(E=11/4-\sigma'^2/4\ge175/64\).

Set lapse \(N=1\), shift zero. At \(x=0\),
\(G=I,\ G_x=\eta L_d\), and H170.7 gives
\((G_t)^{\rm tf}=\pm4\beta K_d\). Thus the induced
four-dimensional mixed spin curvature is

\[
 \boxed{R^a{}_{btx}\big|_{t=0,x=0}
  =-\tfrac14[\pm4\beta K_d,\eta L_d]^a{}_b
  =\pm2\beta\eta J^a{}_b
  =\pm\tfrac18J^a{}_b.}                         \tag{H170.13}
\]

The two signs have opposite oriented loop response at leading
local area while their **instantaneous** H112 scalar normal-rate and
transverse-area data, including all spatial derivatives, coincide.
Their later scalar evolutions have not been compared. H157's
flat-electric branch counterterms are
functions of those selected scalar normal-rate data and their
means/derivatives; no such scalar-only reading can select the
sign in (H170.13). This **does not** prove H157's Hamiltonian
fails on this full chart: it was never defined there, and a
shape-sensitive extension may behave differently. It does prove
that a joint bracket/loop test must retain transverse shear and
its conjugate momentum. The pair's electric momenta are held
equal by the explicit \(G^{-1/2}\) choice; their spin difference
comes from gravitational shear momentum, not a hidden source
change. [Sources and exact checks](SOURCE_MAP.md).
