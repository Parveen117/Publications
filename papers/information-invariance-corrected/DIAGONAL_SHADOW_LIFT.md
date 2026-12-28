# DSL-1 — The diagonal lift of a one-cut shadow

9 December 2026. Research continuation of [CC3](NATIVE_EVENT_CUT_BRIDGE.md)
and the preserved [Information Invariance v5](paper/information_invariance_v5.tex).
The proposed intuition is that a one-axis reading can be the projection of a
balanced two-channel state. This note identifies exactly when a factor of
\(\sqrt2\) follows, what a derivative along the diagonal means, and what the
one-axis reading still cannot determine. All results are conditional statements
on a supplied finite Hilbert/Euclidean adapter. They do not impose a universal
rescaling on physical quantities.

## 1. Typed active pair and the graph condition

Use CC3's event-indexed bridge \(C_a=Q\pi(a)V_0\), with a supplied admissible
event independent of the unknown prepared state. Its polar partial isometry,
after the stated isometric identification, is \(U:E\mathcal H\to F\mathcal H\),
with \(U^\dagger U=E\), \(UU^\dagger=F\), and \(E\le P\), \(F\le Q\). Work on
the paired active carrier \(K=E\mathcal H\oplus F\mathcal H\), with the two
orthogonal channels calibrated in the **same norm and units**. The event
specifies \(U\), but does not force a prepared state to follow it.

Define the unnormalized graph lift and its normalized isometry by
\[
L_U\xi=\xi+U\xi,\qquad \widehat L_U\xi=\frac{\xi+U\xi}{\sqrt2},
\qquad \xi\in E\mathcal H.
\tag{DSL.1}
\]
Its image \(\Gamma(U)\) is a \(45^\circ\) graph only **relative to this
orthogonal equal-scale channel metric**. In a Euclidean display with
\(e_x=\xi/\|\xi\|\) and \(e_y=Ue_x\), it lies along
\(d=(e_x+e_y)/\sqrt2\). The x-axis reading of a vector \(\psi\in K\)
is its amplitude shadow \(p=E\psi\); the complementary component is
\(F\psi\). This is not a claim that the paper's thermodynamic information,
target-repair bit count, physical energy or gravitational curvature is a
Euclidean vector norm.

## 2. DSL-T1: exact shadow lift and retained residual

**Theorem.** On \(\Gamma(U)\), the x projection has the inverse \(L_U\):
\[
E L_U\xi=\xi,\qquad \|L_U\xi\|=\sqrt2\,\|\xi\|,
\qquad \widehat L_U^\dagger\widehat L_U=I_E.
\tag{DSL.2}
\]
For arbitrary \(\psi\in K\), define its mismatch from this event graph
as \(r_U(\psi)=F\psi-U(E\psi)\). Then the exact identity is
\[
\psi=L_U(E\psi)+r_U(\psi),\quad
\|\psi\|^2=2\|E\psi\|^2+
2\operatorname{Re}\langle U(E\psi),r_U(\psi)\rangle+
\|r_U(\psi)\|^2,
\tag{DSL.3}
\]
and consequently
\[
\big|\|\psi\|-\sqrt2\|E\psi\|\big|\leq\|r_U(\psi)\|.
\tag{DSL.4}
\]
Thus the \(\sqrt2\) correction is exact for a graph state and has a
controlled error if a mismatch bound is independently available.

**Proof.** \(E\perp F\) and \(U\) is an isometry on \(E\), so
\(\|\xi+U\xi\|^2=2\|\xi\|^2\). Equation (DSL.3) follows by adding and
subtracting \(UE\psi\) in the \(F\) component. The reverse triangle
inequality gives (DSL.4). \(\square\)

**A source-native specialization already exists.** In
[extra-ideas R36.3 at 9b1eaed](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md),
the derived involution \(H_c\) gives \(P=(I+H_c)/2\). Its derived
quarter turn \(J\) is a pairing isometry from the plus cut to the minus
cut. For a sixteen-role source coefficient \(u\), R36 constructs two
**signed** readings in the plus-cut image and an exact inverse:
\[
a=Pu,\qquad b=-PJu,\qquad u=a+Jb,
\qquad \|u\|^2=\|a\|^2+\|b\|^2.
\tag{DSL.N1}
\]
The source condition \(b=a\) therefore gives the lawful balanced
subsector \(u=a+Ja\) and \(\|u\|=\sqrt2\|a\|\). Here \(J\) plays the
paired-channel isometry; R36 does **not** assert that every prepared
\(u\) satisfies \(b=a\). For instance \(u=a-Ja\) has the same first
reading and the same norm but the opposite signed complementary
reading. R36's full observer retains \(b\) precisely to distinguish
these source states. This is a direct native precedent for the
conditional shadow correction, not an identification of R36's \(J\)
with CC3's N21 polar \(U\); that cross-source adapter is still open.

An equal-norm statement \(\|E\psi\|=\|F\psi\|\) already makes the **total
norm** \(\sqrt2\|E\psi\|\), but does **not** imply \(r_U=0\) or recover
the full vector. The stronger graph relation fixes the complementary
component relative to this particular \(U\).

## 3. DSL-T2: amplitude, intensity and information are different types

For a nonzero graph vector let \(A=\|E\psi\|\) denote its x-channel
amplitude magnitude and \(I_x=A^2\) its squared intensity. Then
\[
\|\psi\|=\sqrt2 A=\sqrt{2I_x},\qquad
\|\psi\|^2=2I_x.
\tag{DSL.5}
\]
If the physical state is normalized as \(\widehat L_U\xi\) for
\(\|\xi\|=1\), the probabilities of the two first-cut outcomes are
\(1/2,1/2\): a probability is doubled when the two disjoint channel
weights are summed, while its **amplitude norm** has a \(\sqrt2\)
relation. A general observable \(A_{\rm phys}\) has expectation
\(\langle\psi,A_{\rm phys}\psi\rangle\), which can include different
channel coefficients and off-diagonal interference. Equation (DSL.5)
does not prescribe a \(\sqrt2\) multiplier for that expectation.

If the symbol \(x\) is itself a measured **squared intensity**
\(x=I_x\geq0\), the proposed diagonal magnitude is
\[
R(x)=\sqrt{2x},\qquad R(x)^2=2x,\qquad
\frac{dR}{dx}=\frac1{\sqrt{2x}}\quad(x>0).
\tag{DSL.6}
\]
This is one defensible way the phrases “diagonal \(\sqrt2\)” and
“root \(x\)” can meet: the square root changes **intensity to
amplitude**, whereas \(\sqrt2\) counts the equal orthogonal channels.
The derivative is singular in this intensity coordinate at \(x=0\);
that fact alone does not establish a physical singularity or a minimum
nonzero curvature.

## 4. DSL-T3: diagonal differentiation and its parameter

Choose an orthonormal paired unit direction \(e_x\in E\),
\(e_y=Ue_x\in F\), and local coordinates \(z=x e_x+y e_y\).
For any scalar \(C^1\) readout \(f(x,y)\), define the unit diagonal
\(d=(e_x+e_y)/\sqrt2\) and its arc-length coordinate
\(\ell=\sqrt2 t\) on the path \(z(t)=t(e_x+e_y)\). Then
\[
D_df=\frac{\partial_x f+\partial_y f}{\sqrt2},\qquad
\frac{d}{dt}f(t,t)=\partial_x f+\partial_y f
=\sqrt2\,D_df(t,t),\qquad
\frac{d}{d\ell}f(t,t)=D_df(t,t).
\tag{DSL.7}
\]
The factor depends on whether one differentiates per unit **x
coordinate** \(t\) or per unit **diagonal distance** \(\ell\).
It is not an extra force, a universal rescaling of every derivative,
or a derivative along a physical time axis.

The normalized diagonal finite difference needs no limit:
\[
\Delta_d^{(h)}f(z)=
\frac{f(z+h(e_x+e_y))-f(z)}{\sqrt2 h}
=\frac1{\sqrt2}\,
\frac{f(z+h(e_x+e_y))-f(z)}h.
\tag{DSL.8}
\]
An ordered native implementation would additionally have to declare
two source transitions \(T_x,T_y\). Algebraically, writing
\(\Delta_x=T_x-I\), \(\Delta_y=T_y-I\) gives the **exact** identity
\[
T_yT_x-I=\Delta_x+\Delta_y+\Delta_y\Delta_x,
\qquad T_yT_x-T_xT_y=[T_y,T_x].
\tag{DSL.8a}
\]
An ordered diagonal step may therefore carry a mixed residue and a
path-order difference. Dividing by a diagonal length \(\sqrt2 h\)
does not remove them. A physical response curvature can be assigned
only after the transitions and observation map have been derived;
neither term is automatically the paper's \(d\omega\).

The smooth derivative in (DSL.7) is the classical specialization
when it exists. If \(f\) is \(C^2\),
\[
D_d^2 f=\tfrac12(\partial_{xx}f+2\partial_{xy}f+
\partial_{yy}f).
\tag{DSL.9}
\]
The mixed term can test a coupling in a **declared response model**;
by itself it is not thermodynamic, commutator or spacetime curvature.

Separately, setting \(u=\sqrt t\) for \(t>0\) gives
\(t=u^2\) and
\[
\frac{d}{du}f(u^2,u^2)=2u(\partial_xf+\partial_yf),
\qquad
\frac{d}{d\ell}f=\frac{\partial_xf+\partial_yf}{\sqrt2},
\quad\ell=\sqrt2 u^2.
\tag{DSL.10}
\]
The \(\sqrt t\) reparameterization and the unit diagonal are
different operations. Equation (DSL.6) is the separate case in which
the symbol \(x\) denotes intensity rather than a path coordinate.

## 5. DSL-T4: a moving bridge changes the derivative

Even when the x projection stays fixed, a relative phase can move.
For fixed unit \(\xi\in E\), fixed \(U:E\to F\), and differentiable
\(\theta(s)\), the **unnormalized** path
\[
\psi(s)=\xi+e^{i\theta(s)}U\xi,
\qquad E\psi(s)=\xi,
\qquad \|\dot\psi(s)\|=|\dot\theta(s)|\,\|\xi\|.
\tag{DSL.11}
\]
The shadow derivative vanishes; the full state still changes when
\(\dot\theta\ne0\). After division by \(\sqrt2\), its Hilbert
derivative norm is \(|\dot\theta|\|\xi\|/\sqrt2\).

More generally, on **fixed** matched supports let \(U(s):E\to F\)
be differentiable and unitary between them, and \(\xi(s)\in E\).
Writing \(K(s)=U(s)^\dagger\dot U(s)\) (skew-Hermitian) and
\(\psi(s)=\xi(s)+U(s)\xi(s)\), one has
\[
\|\dot\psi\|^2=
\|\dot\xi\|^2+
\|\dot\xi+K\xi\|^2.
\tag{DSL.12}
\]
The condition \(K\xi=0\) on the prepared direction is sufficient
for this to simplify to \(\|\dot\psi\|=\sqrt2\|\dot\xi\|\).
The same numerical equality can occur accidentally for other paths,
but it is not a universal derivative law when \(K\xi\ne0\).
When supports move, one additionally needs a declared transport or
connection identifying the successive spaces before taking this
derivative. The path label \(s\) is not automatically clock time.

## 6. Exact negative controls and observer status

1. **Phase blindness.** The normalized states
   \(\psi_\theta=(\xi+e^{i\theta}U\xi)/\sqrt2\) have equal x
   intensity \(1/2\), equal total norm, and equal first-cut
   pinching, but different relative phases. Their \(X_U,Y_U\)
   readings vary as \(\cos\theta,\sin\theta\). Thus the
   \(\sqrt2\) norm identity is not full-information recovery;
   CC3's second settings or a retained phase record are needed.
2. **Unbalanced channel.** \(\psi_\lambda=\xi+\lambda U\xi\)
   has \(\|\psi_\lambda\|/\|E\psi_\lambda\|
   =\sqrt{1+|\lambda|^2}\), so the factor is \(\sqrt2\)
   exactly at \(|\lambda|=1\). A first-cut x reading alone
   cannot determine \(\lambda\).
3. **Different physical observable.** Even for a balanced normalized
   state and an effect diagonal in the cut, the expectation of
   \(A_{\rm phys}=aE+bF\) is \((a+b)/2\), whereas the x-channel
   contribution is \(a/2\). No universal \(\sqrt2\) multiplier
   maps these for arbitrary \(a,b\).
4. **Metric/frame dependence.** If the paired plot axes are rescaled
   independently, the line formerly drawn at \(45^\circ\) changes
   its plotted angle. Under a common unitary observer transport,
   transport \(E,F,U,\psi\) together; (DSL.2)–(DSL.4) retain
   their form. A Lorentzian spacetime \(45^\circ\) null direction
   has zero Lorentzian norm, not the Euclidean \(\sqrt2\) length.
   A position-momentum plot also needs declared units and a
   measurement protocol; its axes are not automatically two
   simultaneously sharp observables.

These controls turn “start every quantity at \(45^\circ\)” into a
testable **balanced-source condition**, rather than a convention that
silently changes all recorded quantities. A source can be balanced
in norm yet phase-incomplete; an event bridge must be available and
the complementary reading still has to pass its physical gate.

There are already several **different typed** factors of \(\sqrt2\)
in the programme. [R18.3](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/CUT_TRANSPORT_METRIC_R18.md)
proves \(W^\dagger W=2I\) for a selected finite transport, fixing
its norm-preserving amplitude normalization at \(1/\sqrt2\).
[R36.1](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md)
derives a **phase-probe** metric \(\gamma(q,q)=\tfrac12(q_x^2+q_y^2)\)
and a distinct dual count length
\(\mathscr L(d)^2=2(d_x^2+d_y^2)\). For a coordinate pair
\(d=(x,x)\), its Euclidean display length is \(\sqrt2|x|\), but
the R36 **dual count length** is \(2|x|\); \((1,1)\) is already a
\(\gamma\)-unit phase direction, while \((1,1)/\sqrt2\) is a
Euclidean-unit direction. [R38](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_UNIVERSAL_SIGNAL_CONE_R38.md)
uses the dual count length to convert a component speed \(1/\sqrt2\)
to one dual-length unit per block in its own model. These numbers
cannot be multiplied into a second “correction” without a map between
their carriers and units. The present graph theorem selects the
R36.3 paired-reading norm as its native precedent.

## 7. Native-carrier and empirical obligations

This note is a conditional Hilbert/Euclidean adapter, not a full
lambda/compass construction. A native version would declare typed
paired source channels, a retained history, a pairing/scale that
makes them comparable, an event-selected bridge and transport,
then prove compatibility with a zero-reading
\(\pi_0(\mathrm{Lift}_\lambda z)
=\mathrm{Lift}_0(\pi_0z)\) on a specified domain. It would also
derive when a preparation actually lies on the balanced graph
and how the residual \(r_U\) can be measured. A physical application
needs a calibrated map from the source pair to a specified observable,
with units, detector, moving-frame transformation and a prediction
that can fail against the ordinary two-component model.

In particular, this construction does not assign a universal
\(\sqrt2\) correction to mass, energy, position, momentum,
\(\hbar\), information curvature or gravity. Those require their
own typed maps and evidence.

## 8. Lineage and distinction from prior diagonal constructions

- [CC3](NATIVE_EVENT_CUT_BRIDGE.md) supplies the event-indexed polar
  support, complementary \(X_U/Y_U\) settings, rank-two cancellation
  and first-cut-alone no-go. The new graph condition tests which
  preparations actually justify the diagonal norm.
- [R36.3](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/NATIVE_CURVATURE_OBSERVER_R36.md)
  already gives a signed, complete native two-reading observer and
  pairing isometry. Its \(b=a\) sector is the direct balanced-source
  case; R36.1's dual count metric and R18.3's transport amplitude
  normalization have their own targets.
- [IRT-1](../native-invariant-ratio-transport/THEOREM.md) already
  distinguishes a \(45^\circ\) line on equally scaled log axes
  from an independently rescaled plot; it does not make all
  physical quantities diagonally balanced.
- [REC-1](../native-relational-event-clock/THEOREM.md) has an
  equal normalized ratio in a selected homogeneous sector;
  its clock/angle claims remain conditional on calibration.
- [EMK recognition geometry](../emk-recognition-geometry/README.md)
  uses \(u=(x+y)/\sqrt2\), \(v=(y-x)/\sqrt2\) and a diagonal seam.
  This geometric coordinate formula alone does not prove a
  prepared state lies on \(\Gamma(U)\).
- [NJC-1](../native-jacobian-cut-certification/THEOREM.md)
  distinguishes its intrinsic projector from the chosen \(\pi/4\)
  coordinate; opposite eigenspaces require a comparison map.

The standard Pythagorean, chain-rule and directional-derivative
identities above are given a typed role at the CC3 event bridge.
The proposed physical “shadow correction” remains a hypothesis
until its source and apparatus gates are closed.
