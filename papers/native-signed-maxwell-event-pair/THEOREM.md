# QG-H142 — A signed Maxwell event-pair adapter on the exact active wave

9 December 2026. H137's two separated null Maxwell packets have one exact
Einstein metric for all relative polarization angles. H141's positive
spatial polarization matrix distinguishes some of them but its determinant
identifies opposite angles. H138 retained an abstract ordered dot/wedge
record without selecting physical Maxwell events. Here a **restricted,
explicit continuum-to-zero-record adapter** uses two rising source events
on H137's exact wave. It reconstructs the signed relative angle using
gauge-invariant field-strength integrals, survives longitudinal spatial
relabeling, and is constant along that chosen exact evolution. The
construction is packet- and foliation-dependent; it does not construct a
universal detector or quantum observable.

## 1. An admitted two-bump source and its moving event selection

Let \(e^2,\kappa_g>0\), \(a,b>0\), and choose the normalized smooth bump

\[
 h(s)=\begin{cases}
 \exp\bigl(1-(1-s^2)^{-1}\bigr),&|s|<1,\\
 0,&|s|\ge1.
 \end{cases}                                             \tag{H142.1}
\]

It rises strictly from zero to \(h(0)=1\) on \((-1,0)\) and falls
strictly on \((0,1)\). Set
\(\phi(x)=a h(x+2)\), \(\psi(x)=b h(x-2)\), and take H137.5's
\(\boldsymbol\alpha_0^{(\theta)}=(\phi+\cos\theta\,\psi,
\sin\theta\,\psi)\). Choose H137's positive \(P_0>\mathcal I/2\)
and its uniform short-time exact development. On its displayed
\(t\)-slicing, \(\boldsymbol u=\boldsymbol F_{x\perp}
=\boldsymbol u_0(x-t)\) and \(A(t,x)>0\).

The scalar intensity \(q=|\boldsymbol u|^2/A\) has **four ordered
positivity components**: the two rising/falling flanks of each bump.
Select the first and third components, denoted \(I_A(t)\) and
\(I_B(t)\). Their endpoints are zeros of the norm of the field
strength, rather than externally fixed coordinate points. In this
example \(I_A(t)=(t-3,t-2)\) and \(I_B(t)=(t+1,t+2)\). Because H137's
metric and \(|\boldsymbol u|^2\) are independent of \(\theta\), these
two windows are selected identically for all angles.

Under an orientation-preserving longitudinal spatial diffeomorphism
preserving the two ordered ends, \(u_a dx=F_{xa}dx\) is a one-form in
the longitudinal argument, \(A=g_{xx}\) transforms quadratically,
and \(q\) is a scalar. The ordered positivity components therefore
map to the corresponding components. This is a spatial covariance
statement on the admitted chart, not a refoliation statement.

## 2. H142-T1: a gauge-invariant signed event-pair record

Define two real transverse vectors by **finite field-strength
integrals** over the selected components:

\[
 v_A^a(t)=\int_{I_A(t)}F_{xa}(t,x)\,dx,
 \qquad v_B^a(t)=\int_{I_B(t)}F_{xa}(t,x)\,dx,
 \quad a=y,z.                                           \tag{H142.2}
\]

They are invariant under Maxwell \(U(1)\) gauge transformations because
\(F\), not a potential at one endpoint, is integrated. The scalar
event selection and one-form integrals make them invariant under the
admitted x-relabelings. Directly integrating the rising flanks of
(H142.1) gives **at every time on the positive slab**

\[
 \boxed{v_A=a(1,0)^T,\quad
 v_B=b(\cos\theta,\sin\theta)^T.}             \tag{H142.3}
\]

The selected finite real record is

\[
 \begin{split}
 N_A&=v_A\cdot v_A=a^2,
 &N_B&=v_B\cdot v_B=b^2,\\
 D&=v_A\cdot v_B=ab\cos\theta,
 &W&=\epsilon_{ab}v_A^a v_B^b=ab\sin\theta.
 \end{split}                                          \tag{H142.4}
\]

The fixed orientation of the transverse comparison frame fixes the
sign of \(W\). Under a **common passive proper orthonormal frame
change** \(R\in SO(2)\), all four readings are unchanged; under a
reflection, \(W\) changes sign along with the orientation. A general
continuous rotation need not be a global isometry of H137's marked
square torus, and none is assumed here.

For arbitrary real nonzero event vectors in this two-dimensional
frame, the Lagrange identity gives

\[
 D^2+W^2=N_A N_B,
 \qquad
 \boxed{\chi:=\frac{D+\mathrm i W}{\sqrt{N_A N_B}}
       =\cos\theta+\mathrm i\sin\theta.}       \tag{H142.5}
\]

Consequently the pair \((D,W)\), once both nonzero packet amplitudes
are selected, distinguishes \(\theta\) from \(-\theta\) generically
and reconstructs the relative angle modulo \(2\pi\). All of H137's
metric readings, H136's calibrated area profile, and H141's matrix
determinant remain identical for that sign pair. This is a precise
matter-sensitive reading that the geometric shadow loses.

**Proof.** On the H137 solution
\(\boldsymbol u(t,x)=\boldsymbol u_0(x-t)\); since \(A>0\), the four
positivity intervals of \(q\) are exactly the translated rising and
falling flanks of the two compact bumps. On the first interval,
\(\int a h'(x-t+2)dx=a[h(0)-h(-1)]=a\). On the third,
\(\int b h'(x-t-2)dx=b\). The transverse directions are those in
H137.5. Taking Euclidean dot and oriented determinant proves
(H142.3)--(H142.5). The stated covariance follows from the tensor
transformation of \(F_{xa}dx\) and \(q\). \(\square\)

## 3. H142-T2: exact limited bridge to the native event cut

Use H138.3's zero-chart polynomial record \(Z_0(v_A,v_B)) on this
**specific** selected pair. Then the continuum adapter
\(\mathcal E(F,g)=(v_A,v_B)\) satisfies

\[
 \boxed{Z_0\mathcal E(F_\theta,g_\theta)
 =(a^2,b^2,ab\cos\theta,ab\sin\theta).}     \tag{H142.6}
\]

H138's projection \(P\) to its first two intensity slots is constant
over \(\theta\), while its complementary dot/wedge slots vary. H137's
entire gravitational metric is also constant over \(\theta\); this
checks the **same-metric adapter control** in H138.5 with actual field
integrals. It does not identify H138's formal free-residue variables
with the continuum Maxwell field, construct a positive Hilbert space,
or derive the metric from the abstract cut.

Along the exact selected evolution H135's left boundary area is
\(b_-(t)=1-2\kappa_gP_0t\). Eliminating this display label gives the
finite relation

\[
 \boxed{\chi(b_-)=\exp(\mathrm i\theta)}
 \quad\text{for the positive H137 slab}.       \tag{H142.7}
\]

The two source-event readings are conserved along this **chosen
right-moving null-wave family** while the metric area changes. This
uses the exact solution and comoving support events, without taking a
derivative limit as the definition of the record. It does not prove
\(\{\chi,H[N]\}=0\) for arbitrary lapse or arbitrary off-family
data; the discrete positivity-component selection can change under
perturbations, so no globally smooth phase-space functional or
quantum operator is supplied.

## 4. What remains for full quantum gravity

This adapter closes the narrowly specified physical-source/event
selection left open by H138 **for this H137 family**. The continuum
metric is supplied independently by the classical Einstein--Maxwell
equations. Full native lambda/compass dynamics, generic event
selection, arbitrary refoliation, a detector for the two nonlocal
field-strength integrals, and an anomaly-free local quantum
constraint representation on a common positive domain remain open.
H139's doubled mixed central term and H140's failed one-term repair
are independent quantum gates. [Source and review map](SOURCE_MAP.md).
