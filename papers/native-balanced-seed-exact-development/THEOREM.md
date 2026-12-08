# QG-H93 — Exact local-time development of the flat balanced seed

8 December 2026. H87-T4 constructed a smooth noncompact Einstein–Maxwell
constraint datum with flat spatial metric, a nonzero null wave and nonzero
gravitational momenta. H92 found its first canonical time jet. Here an
explicit double-null metric solves the **full** selected MG-7 field equations
and matches **all** of that datum for orientation \(\sigma=-1\). It exists
on a uniform short-time slab over the whole x-line and stays in H86's
regular thermo chart. This closes the particular classical evolution
target left by H92; it does not address the quantum constraint algebra.

## 1. H93-T1: construct the development from H87's source

Let \(\alpha_0\in C_c^\infty(\mathbb R)\),
\(u_0(x)=\alpha_0'(x)\not\equiv0\), \(e^2,\kappa_g>0\), and choose
\(P_0>\int_{\mathbb R}u_0^2dx/(2e^2)\). H87's \(\sigma=-1\) initial
data are
\[
P(x)=P_0-\frac1{2e^2}\int_{-\infty}^x u_0(s)^2ds>0,\quad
\mathcal R(x)=\frac P4+\frac{u_0(x)^2}{4\kappa_g e^2P},\quad
\pi_0=-u_0/e^2.                                      \tag{H93.1}
\]
Set \(U=(t-x)/\sqrt2\), \(V=(t+x)/\sqrt2\). Define
\[
\alpha(U)=\alpha_0(-\sqrt2U),\quad
W'(U)=-\sqrt2\kappa_gP(-\sqrt2U),\quad
Z(V)=1-W(-V).                                        \tag{H93.2}
\]
The additive constant in \(W\) cancels from the geometry. H87's momentum
constraint \(P_x=-u_0^2/(2e^2)\) implies
\[
W''(U)=-\frac{\kappa_g\alpha_U^2}{2e^2},\qquad
Z'(V)=W'(-V)<0.                                      \tag{H93.3}
\]
On the positive patch put
\[
Q(U,V)=W(U)+Z(V)=1+W(U)-W(-V),\qquad
E(U,V)=\frac{Z'(V)}{W'(U)\sqrt Q}>0.                  \tag{H93.4}
\]
Then the claimed exact fields are
\[
\boxed{ds^2=-2E\,dU\,dV+Q(dy^2+dz^2),\qquad
\mathcal A=\alpha(U)\,dy.}                           \tag{H93.5}
\]
The transverse geometry depends on both null coordinates, unlike H88's
different pure Rosen profile.

## 2. H93-T2: all Einstein–Maxwell equations and a uniform patch

Direct connection calculation, with \(F_0=\tfrac12\log E\), gives
\[
\boxed{R_{UU}=-2W''/Q,\quad
R_{VV}=R_{UV}=R_{yy}=R_{zz}=0,\quad R=0.}             \tag{H93.6}
\]
All other Ricci components vanish. The Maxwell field
\(F=\alpha_UdU\wedge dy\) has \(F^2=F{}^\star F=0\), but
\[
\sqrt{-g}=EQ,\quad \sqrt{-g}F^{Vy}=-\alpha_U,\quad
T_{UU}=\frac{\alpha_U^2}{e^2Q}>0
\quad\text{where }\alpha_U\ne0.                     \tag{H93.7}
\]
Its divergence is zero because \(-\alpha_U\) is independent of \(V\).
Equation (H93.3) makes \(R_{UU}=\kappa_g T_{UU}\); hence the **entire**
source-free Einstein–Maxwell system holds, with active stress despite
vanishing scalar readings.

The solution is uniform in x for a short time. Since \(P\) is bounded and
positive, \(M=\sup|W'|<\infty\) and \(\inf|W'|>0\). At \(t=0\),
\(V=-U\) and \(Q=E=1\). At finite t,
\[
Q(t,x)=1+\int_{-V}^{U}W'(s)\,ds,\qquad
|Q(t,x)-1|\le\sqrt2M|t|.                            \tag{H93.8}
\]
Thus \(|t|<1/(2\sqrt2M)\) ensures \(Q\ge1/2\) for every x;
the ratio in \(E\) is smooth and positive. The gravitational momenta
have nondecaying end values, so this is no asymptotically flat or
global-in-time assertion.

**Proof.** With \(Q=W+Z\) and
\(F_0=\tfrac12\log|Z'|-\tfrac12\log|W'|-\tfrac14\log Q\),
the transverse Ricci components contain \(Q_{UV}=0\).
The \(VV\) and \(UV\) components cancel between the conformal base and
transverse warp; the remaining component reduces to \(-2W''/Q\).
An independent symbolic four-dimensional Christoffel/Ricci expansion
confirms each component. The Maxwell determinant and raised field in
(H93.7) prove its equation. The integration interval in (H93.8)
has length \(|U+V|=\sqrt2|t|\). \(\square\)

## 3. H93-T3: exact recovery of all initial canonical data

In \(t,x\) the metric is
\[
ds^2=E(-dt^2+dx^2)+Q(dy^2+dz^2),\quad
N=\sqrt E,\quad\xi=0,\quad A=E,\ B=Q.                \tag{H93.9}
\]
At \(t=0\), \(A=B=N=1\). Differentiating (H93.4) there gives
\[
\boxed{\dot B=-2\kappa_gP,\qquad
\dot A=\kappa_gP-\frac{u_0^2}{e^2P}.}                \tag{H93.10}
\]
These are H92's first metric rates in its equal-clock gauge. With
\(K_{ij}=\dot q_{ij}/(2N)\) at zero shift and H86's convention
\(\pi^{ij}=\sqrt q(K^{ij}-q^{ij}K)/(2\kappa_g)\), one obtains
\[
\boxed{\pi^{xx}=P,\qquad
\pi^{yy}=\pi^{zz}=\frac P4+\frac{u_0^2}{4\kappa_g e^2P}
=\mathcal R.}                                       \tag{H93.11}
\]
Also \(\alpha(0,x)=\alpha_0(x)\),
\(\alpha_x(0,x)=u_0(x)\), and the normal electric momentum is
\[
\boxed{\pi^y(0,x)=\frac{\sqrt A}{e^2}\frac{\dot\alpha}{N}
=-\frac{u_0(x)}{e^2}.}                               \tag{H93.12}
\]
Thus the **entire** H87 \(\sigma=-1\) datum matches, rather than only
its constraints. At every later event on the positive patch,
\(\pi^y=\alpha_U/(\sqrt2e^2)\) and
\(\alpha_x=-\alpha_U/\sqrt2\), so \(e^2\pi^y=-\alpha_x\):
the active null balance persists exactly. Reflection of x with the
corresponding integration constant covers the opposite orientation.

**Proof.** On \(t=0\), \(Z'=W'\), \(Q=E=1\).
Differentiate \(\log E=\log|Z'|-\log|W'|-\tfrac12\log Q\)
and \(Q=1+W(U)-W(-V)\) in t. Insert
\(W'=-\sqrt2\kappa_gP\) and
\(W''=-\kappa_g u_0^2/e^2\), obtaining (H93.10).
There \(K_{yy}=K_{zz}=-\kappa_gP\),
\(K_{xx}=\dot A/2\); the momentum formula gives (H93.11).
The Maxwell normal component gives (H93.12). \(\square\)

## 4. H93-T4: closed finite-time thermo coordinates

For a sufficiently short uniform slab, both \(\sqrt E,\sqrt Q\) are
near one in H86's invertible local branch. Indeed \(W'\) has a positive
lower bound in magnitude and bounded derivative \(W''\), so
\(Z'(V)/W'(U)\to1\) uniformly as \(t\to0\), while (H93.8) controls \(Q\).
The exact selected thermo
coordinates are
\[
\boxed{
v_x(t,x)=\frac15\!\left[\frac9{(7-6\sqrt E)^2}-9\right],
\qquad
v_\perp(t,x)=\frac15\!\left[\frac9{(7-6\sqrt Q)^2}-9\right].
}                                                     \tag{H93.13}
\]
Their first rates reproduce H92 and its longitudinal companion:
\[
\dot v_x(0,x)=\frac{54}{5}
\left(\kappa_gP-\frac{u_0^2}{e^2P}\right),\qquad
\dot v_\perp(0,x)=-\frac{108}{5}\kappa_gP.            \tag{H93.14}
\]
The fixed-entropy responses \(\mathcal P_x=1-5v_x\) and
\(\mathcal P_\perp=1-5v_\perp\) therefore have closed finite-time
forms. They are selected **metric-coordinate** susceptibilities, not
derived physical fluid pressures. Maxwell and coframe variations stay
independent as MG-7 requires.

**Proof.** Solve H86's
\(\sqrt a=7/6-1/(2\sqrt{9+5v})\) for each positive coframe factor.
At the initial reference \(a_v(0)=5/54\); combine its chain rule with
(H93.10). \(\square\)

## 5. Status and quantum gate

This closes H92's **specific classical finite-time development** target:
a smooth solution covers all x for a uniform short time, reproduces
H87's complete initial data and retains its null balance while its
thermo reference moves. It establishes neither global-time regularity,
physical pressure, uniqueness, native-to-Maxwell identification nor a
quantum-gravity theory. H89/H91's Gauss-compatible chiral reduction and
joint quantum ADM brackets, including H84's covariance obstruction,
are the next decisive gates. H90's co-moving observer can now be checked
on this known background, where \(N/\sqrt A=1\) in the displayed chart
even as both thermo metric coordinates evolve.
[Sources and verification](SOURCE_MAP.md).
