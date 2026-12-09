# QG-H147 — Relational phase cycles as a conditional holonomy reading

9 December 2026. H145's multi-packet signed phases obey a unit
triangle product because its separated source vectors are compared
in one common frame. H146 established why that comparison is
geometrically legitimate along the longitudinal base of the
selected warped Einstein--Maxwell metric: its transverse
orthonormal frame is parallel there. This packet states the
**general oriented two-plane transport law**. With a specified
metric-compatible SO(2) connection and paths between events, an
edge phase compares one vector with the parallel-transported other.
Its triangle product is exactly the connection holonomy. In a
smooth two-dimensional base, the same reading is the exponential
of integrated connection curvature. This is a conditional geometric
identity and a precise next observer gate, not a new Einstein
equation, a universal information-curvature law or a solution of
quantum gravity.

## 1. Typed event vectors and transport

Let an oriented rank-two Euclidean plane bundle be specified over
the event region. At each selected event \(i\), let \(v_i\ne0\)
be a real transverse source vector, and set
\(z_i=(v_i^1+\mathrm i v_i^2)/|v_i|\) in an arbitrary **local
oriented orthonormal frame**. For an oriented path from event
\(j\) to event \(i\), choose metric-compatible oriented parallel
transport \(P_{i\leftarrow j}\in SO(2)\). On complex components
write its unit action as \(u_{ij}\in U(1)\). Define

\[
 \boxed{\chi_{ij}
   =\frac{v_i\cdot P_{i\leftarrow j}v_j
      +\mathrm i\det(v_i,P_{i\leftarrow j}v_j)}
     {|v_i||v_j|}
   =\overline{z_i}\,u_{ij}z_j.}             \tag{H147.1}
\]

The second equality is the two-dimensional identity
\(v\cdot w+\mathrm i\det(v,w)
=\overline{(v^1+\mathrm i v^2)}(w^1+\mathrm i w^2)\).
Hence \(|\chi_{ij}|=1\). At different events a **naive** dot/wedge
of raw local coordinate components has no frame-invariant meaning;
the selected transport supplies the comparison.

## 2. H147-T1: frame covariance and exact triangle holonomy

Make independent passive local frame rotations by angles
\(\omega_i\). The vector components and the transport components
change as

\[
 z_i\mapsto e^{-\mathrm i\omega_i}z_i,
 \quad u_{ij}\mapsto
 e^{-\mathrm i\omega_i}u_{ij}e^{\mathrm i\omega_j}.
                                                        \tag{H147.2}
\]

Substitution in (H147.1) proves \(\chi_{ij}\) is invariant under
**independent** local SO(2) frame choices at the two endpoints.
For three event vectors and a chosen oriented triangle of paths,
their phases obey the exact finite identity

\[
 \boxed{\chi_{ij}\chi_{jk}\chi_{ki}
   =u_{ij}u_{jk}u_{ki}
   =:\operatorname{Hol}_{ijk}\in U(1).}    \tag{H147.3}
\]

**Proof.** Multiply
\((\overline z_i u_{ij}z_j)
(\overline z_j u_{jk}z_k)
(\overline z_k u_{ki}z_i)\).
Every \(z_r\overline z_r=1\); SO(2) rotations commute, leaving
the ordered transport around the loop. The endpoint frame factors
in (H147.2) cancel around the cycle. \(\square\)

The graph cycle tests the **specified connection and paths**;
it is independent of the three packet directions after completing
the loop. In H146's parallel transverse frame along the warped
\((t,x)\) base, all base-path transports have \(u_{ij}=1\) in
that frame. Thus (H147.3) reduces exactly to H145.6's unit
cycle. A nonunit cycle in a more general connection is a possible
holonomy reading, not automatically failed packet algebra.

## 3. H147-T2: curvature relation on an admitted smooth base

If the oriented plane bundle and its SO(2) connection are smooth
over a contractible two-dimensional patch containing a spanning
surface for the triangle, choose a single oriented frame
and a real connection one-form \(a\) with the convention
\(u_{ij}=\exp(\mathrm i\int_{j\to i}a)\).
For the oriented loop \(\partial\Sigma\) formed by the three
chosen paths, Stokes' theorem gives

\[
 \boxed{\chi_{ij}\chi_{jk}\chi_{ki}
  =\exp\left(\mathrm i\oint_{\partial\Sigma}a\right)
  =\exp\left(\mathrm i\int_{\Sigma}da\right).}
                                                        \tag{H147.4}
\]

This measures the **SO(2) connection curvature modulo \(2\pi\)**
through a finite relational phase loop. The bundle and connection
must be supplied independently: the equation alone neither
identifies \(da\) with the full Riemann tensor nor derives gravity
from information. If the selected transverse two-plane is not
preserved by Levi-Civita transport along the paths, one needs an
explicitly chosen projection/connection before (H147.1) is typed.

A simple algebraic control uses a plane connection
\(a=\kappa x\,dy\). On a rectangle of oriented area \(\mathcal A\),
\(da=\kappa dx\wedge dy\) and the loop product is
\(e^{\mathrm i\kappa\mathcal A}\). This is a **connection example**,
not a claimed solution of Einstein's equations. Reversing loop
orientation conjugates the phase. On H146's actual warped base,
the transverse SO(2) connection in its parallel frame is zero,
so the corresponding curvature and loop product are zero and one,
respectively.

## 4. A rotating-frame negative control

Even for a flat transverse connection, choose different rotated
local frames at events \(i,j\) by \(\omega_i,\omega_j\).
In H146's original parallel frame \(u_{ij}=1\); after the local
rotations it becomes
\(u'_{ij}=e^{-\mathrm i\omega_i}e^{\mathrm i\omega_j}\).
The naive untransported product \(\overline{z'_i}z'_j\) acquires
the spurious factor \(e^{\mathrm i(\omega_i-\omega_j)}\), while

\[
 \boxed{\overline{z'_i}u'_{ij}z'_j
       =\overline z_i z_j.}                \tag{H147.5}
\]

This is why an operational extension beyond H146 must record
frame transport as part of the event relation. A changing local
polarization frame by itself is not physical connection curvature.

## 5. Quantum-gravity boundary

H147 gives an exact **classical/kinematic** route from signed
event phases to a specified SO(2) holonomy. H138's formal
two-event cut can encode dot/wedge information, and H145 supplies
source-selected classical vectors in the null-wave sector. Neither
constructs a full native lambda/compass bundle connection or proves
that its holonomy equals spacetime Levi-Civita curvature. No
apparatus, path-independent generalization, joint quantum
constraint representation, common physical Hilbert space or
quantum phase operator is supplied. The nonzero quantum mixed
constraint target of H139 and the one-term repair obstruction of
H140 remain independent gates. [Source and review map](SOURCE_MAP.md).
