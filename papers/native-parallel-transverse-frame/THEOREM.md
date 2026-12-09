# QG-H146 — Parallel transverse frame for the null-packet phase observer

9 December 2026. H143--H145 compare transverse Maxwell
field-strength vectors at separated source packets using the marked
two-polarization frame. In curved geometry, comparing directions at
distinct places also requires a frame-transport rule. The selected
H87/H137 metric has an exact answer: its oriented transverse
orthonormal frame is Levi-Civita parallel along every path in the
longitudinal \((t,x)\) base. A proper-length field-strength integral
in that transported frame produces the **same signed relational
phase graph** as H145, even when the transverse area changes. This
closes a comparison-frame gate within the warped reduced sector; it
does not provide a detector or a universal path-independent frame in
arbitrary spacetime.

## 1. Exact connection on the warped comparison sector

Work on H87's smooth positive, y/z-translation-invariant metric
with equal transverse scale:

\[
 ds^2=g_{\mu\nu}(t,x)dx^\mu dx^\nu
     +B(t,x)(dy^2+dz^2),
 \quad \mu,\nu\in\{t,x\},\quad B>0.            \tag{H146.1}
\]

This includes H87's arbitrary admitted \(N,\xi,A\) and H93/H137's
exact positive wave, where \(A=E\) and \(B=Q\). Let
\(e_y=B^{-1/2}\partial_y\),
\(e_z=B^{-1/2}\partial_z\), an oriented transverse
orthonormal frame. Its mixed Christoffel symbols along the base are

\[
 \Gamma^b_{\mu a}
   =\frac{\partial_\mu B}{2B}\delta^b_a,
 \qquad \Gamma^\nu_{\mu a}=0,
 \quad a,b\in\{y,z\}.                           \tag{H146.2}
\]

The derivative of \(B^{-1/2}\) cancels the first coefficient:

\[
 \boxed{\nabla_{\partial_\mu}e_y
   =\nabla_{\partial_\mu}e_z=0
   \quad(\mu=t,x).}                              \tag{H146.3}
\]

Thus along any path lying in the positive \((t,x)\) base, the same
two parallel vectors compare transverse directions at separated
source events. The induced transverse \(SO(2)\) connection and its
base-path holonomy vanish in this particular warped sector. No
claim is made for paths that leave the base, transverse-dependent
metric perturbations, or a generic curved spacetime with a
nontrivial polarization connection.

**Proof.** Because \(B\) depends only on the base and the metric
has no base/transverse cross terms, the Christoffel formula gives
(H146.2). In components,
\(\partial_\mu(B^{-1/2})
=-(\partial_\mu B)(2B)^{-1}B^{-1/2}\), which cancels
\(B^{-1/2}\Gamma^b_{\mu a}\); no base component is created.
\(\square\)

## 2. H146-T1: orthonormal field-strength event vectors

On an oriented spatial slice let
\(\hat x=A^{-1/2}\partial_x\), with proper length
\(d\ell=\sqrt A\,dx\). The transverse Maxwell field-strength
components seen in the parallel orthonormal frame obey

\[
 F(\hat x,e_a)d\ell
    =\frac{F_{xa}}{\sqrt{A B}}\sqrt A\,dx
    =\frac{u_a}{\sqrt B}dx,
 \quad a=y,z.                                       \tag{H146.4}
\]

Use H143/H145's source-energy scalar \(S\) and smooth packet
windows \(w_j\), and transport the common frame along the base
to compare the resulting components. Define

\[
 \boxed{\widetilde v_j^a
  =\int_{\mathbb R}w_j(S(x))
       F(\hat x,e_a)d\ell
  =\int_{\mathbb R}w_j(S(x))
       \frac{u_a(x)}{\sqrt{B(x)}}dx.}         \tag{H146.5}
\]

The components are Maxwell \(U(1)\) gauge invariant. Under H87's
admitted orientation-preserving x-relabelings, \(B\) and \(S\) are
scalars, while \(u_a dx\) is a longitudinal density, so each
\(\widetilde v_j\) is spatially invariant. Any common **passive**
oriented orthonormal frame change rotates all vectors together;
their dot and oriented wedge are unchanged. Because \(B>0\),
H145's separated null packets give
\(\widetilde v_j=\widetilde C_j n_j\), with
\(\widetilde C_j>0\) while the calibrated windows remain on their
positive rising flanks. Consequently

\[
 \boxed{\widetilde\chi_{jk}
  :=\frac{\widetilde v_j\cdot\widetilde v_k
    +\mathrm i\det(\widetilde v_j,\widetilde v_k)}
   {|\widetilde v_j||\widetilde v_k|}
  =\chi_{jk}=e^{\mathrm i(\theta_k-\theta_j)}.}
                                                        \tag{H146.6}
\]

At H137's initial flat slice \(B=1\), the new event vectors equal
H145's original vectors exactly. Later their individual magnitudes
can differ because \(B\) is moving, but the signed relation is the
same. H144's common null transport and the positivity of \(B\)
also make every phase edge locally invariant under each admitted
reduced classical lapse and x-shift on the prepared constrained
null packet sector. A factor \(B^{-1/2}\) only changes the positive
scalar packet amplitude; it does not rotate a packet direction.

## 3. H146-T2: exact finite graph against boundary area

On H137's displayed exact wave take
\(b_-=1-2\kappa_g P_0t\),
\(\Delta=(1-b_-)/(\kappa_gP_0)=2t\), and H143.8's
\(S_\Delta(a)\). By H135.6 the transverse area on the source ray
\(x=a+t\) is

\[
 B_\Delta(a)=1-\kappa_g\int_a^{a+\Delta}P(z)dz>0.
                                                        \tag{H146.7}
\]

Changing variable \(a=x-t\) in (H146.5) gives the finite relation

\[
 \boxed{\widetilde v_j(b_-)
  =\int_{\mathbb R}
       w_j(S_\Delta(a))
       \frac{\boldsymbol u_0(a)}{\sqrt{B_\Delta(a)}}da,
 \qquad \widetilde\chi_{jk}(b_-)
  =e^{\mathrm i(\theta_k-\theta_j)}.}        \tag{H146.8}
\]

The first expression tracks changing orthonormal signal
magnitudes; the second is a relational angle preserved on the
selected exact classical family. Elimination of the displayed
coordinate time uses the H93 foliation and its fixed boundary
normalization. The local reduced lapse/shift invariance in H146-T1
is a separate consequence of null transport, not of this algebraic
elimination.

## 4. Remaining gates

The warped H87/H137 metric supplies a canonical transverse
comparison along the longitudinal base. In a more general geometry,
comparing directions at distinct events requires a specified
transport path and connection; nontrivial holonomy can enter the
observable. The present scalar windows still rely on source
calibration, ordered ends and an oriented transverse sector. There
is no operational detector, native full lambda/compass metric map,
all-direction refoliation proof, quantum event-graph operator,
joint anomaly-free constraints or physical state construction.
[Source and review map](SOURCE_MAP.md).
