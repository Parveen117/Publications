# QG-H136 — Transverse-area memory and the signed-source obstruction

9 December 2026. H93's exact balanced Einstein–Maxwell wave has vanishing
Maxwell scalar invariants but nonzero stress and curvature. H135 reads its
positive energy against a changing end area. Here the **whole transverse-area
profile** is used: at one positive finite slice its spatial change is an exact
moving-window integral of the initial positive source intensity. With the
H93 chart, its interval and normalization supplied, that profile determines
the intensity uniquely, even though it does not determine the signed Maxwell
field. This is a classical observer theorem for H93's selected family. It
does not construct a native gravitational event law, a clock, a physical
detector, or a quantum-gravity theory.

## 1. Admitted source and area reading

Keep H93's noncompact x-line, fixed unit-period transverse torus, positive
\(e^2,\kappa_g\), and a nonconstant \(\alpha_0\in C_c^\infty(\mathbb R)\).
Write

\[
 u_0=\alpha_0',\quad f(x)=u_0(x)^2/e^2\geq0,\quad
 \mathcal I=\int_{\mathbb R}f(x)\,dx>0,\quad
 P(x)=P_0-\frac12\int_{-\infty}^x f(s)\,ds,
 \qquad P_0>\mathcal I/2.                         \tag{H136.1}
\]

The chiral relation \(e^2\pi+u=0\) is identically balanced, while its
complement \(s_+=-2u\) can be nonzero. Use H93's exact positive short-time
slab in its particular \(t,x\) gauge. On a fixed \(0<t<T\) within that slab,
the transverse torus area per unit marked coordinate cell is

\[
 B(t,x)=1-\kappa_g\int_{x-t}^{x+t}P(z)\,dz,
 \qquad b_\pm(t)=\lim_{x\to\pm\infty}B(t,x)
 =1-2\kappa_gP_\pm t,\quad
 P_-=P_0,\ P_+=P_0-\mathcal I/2.                 \tag{H136.2}
\]

The marked torus, boundary choice and foliation are part of the reading.
The parameter \(t\) is the admitted classical coordinate time, **not** a
primitive recognition step or lambda-tower depth.

## 2. H136-T1: exact area-window identity and positive end contrast

On every such finite positive slice,

\[
 \boxed{\partial_x B(t,x)=\frac{\kappa_g}{2}
            \int_{x-t}^{x+t} f(z)\,dz\geq0,\qquad
 b_+(t)-b_-(t)=\kappa_g t\,\mathcal I>0.}       \tag{H136.3}
\]

**Proof.** Differentiate (H136.2) with respect to \(x\):
\(B_x=-\kappa_g[P(x+t)-P(x-t)]\). Integrating
\(P'=-f/2\) over this interval gives the first equality. The compact
support of \(f\) makes \(B_x\) compactly supported. Integrating it over
the x-line, or subtracting the end values in (H136.2), gives the second.
\(\square\)

The first reading is positive where its window meets the active source,
despite the exact zero of the selected chiral defect. It is an integrated
area response of an **existing** Einstein–Maxwell solution, not an
additional gravitational field equation. H94's end response already
contains the same \(P_+-P_-\) information at first order; (H136.3)
exhibits its finite spatial distribution directly.

Eliminating the selected clock coordinate between the two end areas gives
the dimensionless identity

\[
 \boxed{\frac{b_+(t)-b_-(t)}{1-b_-(t)}
       =\frac{\mathcal I}{2P_0}\in(0,1),\qquad
 \frac{1-b_+(t)}{1-b_-(t)}=\frac{P_+}{P_0}.}  \tag{H136.4}
\]

It is constant for \(0<t<T\) in this family. It determines intensity
**relative to the end gravitational momentum** without reporting elapsed
seconds. It needs a marked pair of ends and the same H93 slicing; it is not
an arbitrary-refoliation Dirac observable or an absolute intensity
measurement without \(P_0\).

## 3. H136-T2: finite-profile inversion and its observational price

If \(t>0\), \(\kappa_g\), the aligned H93 x-chart and the complete smooth
area profile \(B(t,\cdot)\) are supplied, the map \(f\mapsto B_x(t,\cdot)\)
is injective on compactly supported source intensities. More precisely,

\[
 \boxed{ f(y)=\frac2{\kappa_g}
   \sum_{n\geq0}B_{xx}\bigl(t,y-(2n+1)t\bigr).} \tag{H136.5}
\]

At each fixed \(y\) this sum has only finitely many nonzero terms. To
derive it, differentiate (H136.3) once more to obtain
\(2B_{xx}(t,y-t)/\kappa_g=f(y)-f(y-2t)\), then iterate toward the
left of the compact source. This also proves uniqueness. If the marked
far-left area and \(P_0\) are known, \(t=(1-b_-)/(2\kappa_gP_0)\)
supplies the calibrated width for (H136.5). A single uncalibrated area
profile does not supply this inversion contract automatically.

H93.3 and H93.6 independently give the exact local Ricci component

\[
 \boxed{R_{UU}(t,x)=\frac{2\kappa_g}{B(t,x)}f(x-t).}
                                                        \tag{H136.6}
\]

Thus the same magnitude appears as a local curvature source and, after a
finite spatial averaging operation, as the monotone area profile. At
\(t=0\), (H136.6) reproduces H94.8. The inverse (H136.5) takes two
spatial derivatives of measured area; stability at finite resolution and
nonzero noise requires a separate analysis. Perfect-profile injectivity
must not be promoted to experimental reconstruction.

## 4. H136-T3: full exact geometry cannot recover signed Maxwell history

Choose nonzero \(\phi,\psi\in C_c^\infty(\mathbb R)\) with disjoint
supports, with generic non-reflected profiles if a marked orientation is
needed. Take the two admitted potentials

\[
 \alpha_0^{(1)}=\phi+\psi,\qquad
 \alpha_0^{(2)}=\phi-\psi,\qquad
 u_0^{(1)}=\phi'+\psi',\quad
 u_0^{(2)}=\phi'-\psi'.                         \tag{H136.7}
\]

Disjointness implies \((u_0^{(1)})^2=(u_0^{(2)})^2\) pointwise. For the
same \(P_0>\mathcal I/2\), both sources give the **same** \(P(x)\) and,
by H93.2–5, exactly the same full spacetime metric throughout the common
positive slab. Their Maxwell fields differ on the \(\psi'\) region;
\(F=d\mathcal A\) is invariant under \(U(1)\) gauge changes, so these two
fields are not related by such a gauge change in the marked chart. They
share \(f\), \(T_{UU}\), \(R_{UU}\), \(B\), \(A\), every metric-only
readout and H136.4, but have distinct signed chiral currents there.
The current \(s_+=-2u\) of H133 supplies a possible additional signed
matter channel in the declared chart.

Therefore even **complete exact geometry** on this family does not invert
the map to its full Maxwell source. This is an explicit selected-sector
observer obstruction. A gravitational readout can retain positive
activity while losing a signed history. The general stress/duality
ambiguity is known in classical Einstein–Maxwell theory; no priority
claim about that phenomenon follows from this example.

## 5. Native and physical boundary

H136 starts from H93's separately admitted Einstein–Maxwell action,
coframe, clock chart, x-label and transverse torus. It does not start
from a full lambda/compass operator carrier and does not establish a
native specialization identity \(\pi_0(\mathrm{Construct}_\lambda)
=\mathrm{Construct}_0(\pi_0)\). The next native task is to construct a
typed full source/event lift that retains \(s_+\), the complementary
history and transverse geometry, and prove its zero-reading commutes
with the H93 comparison map. A candidate physical observer then needs
calibrated area, boundary and signed matter channels, path equivalence
under individual gauge moves, and a noise criterion. The local quantum
H–H, D–H and Gauss operator algebra with a positive physical domain
remains unsolved. Conditional four-dimensional Einstein–Maxwell
recovery is an adapter target; dimension and time are not imposed as
native primitives here. [Sources and review boundary](SOURCE_MAP.md).
