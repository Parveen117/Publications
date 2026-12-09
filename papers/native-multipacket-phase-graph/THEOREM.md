# QG-H145 — A multi-packet relational phase graph hidden from the exact metric

9 December 2026. H137 supplied two separated Maxwell packets with
one exact geometry and a freely varying relative polarization. H143
selected their signed relation with smooth source-energy windows;
H144 showed its local weak invariance under each admitted reduced
classical constraint deformation on the constrained null sector.
This packet extends those results to any finite number \(m\ge2\)
of ordered disjoint packets. Their **complete exact geometry** is
independent of all packet angles. Pairwise signed phases form a
consistent relational graph, and a spanning tree of \(m-1\) edges
reconstructs all relative angles. The two-flavor quantum mixed
central coefficient does not multiply by the number of packets.

## 1. Admitted finite packet family and identical exact metrics

Use H142.1's normalized nonnegative smooth single bump \(h\).
Choose centers \(c_1<\cdots<c_m\) with disjoint closed supports
\([c_j-1,c_j+1]\), amplitudes \(a_j>0\), and angles
\(\theta_j\in\mathbb R/2\pi\mathbb Z\). Set

\[
 \phi_j(x)=a_j h(x-c_j),\quad
 n_j=(\cos\theta_j,\sin\theta_j)^T,\quad
 \boxed{\boldsymbol\alpha_0(x)
      =\sum_{j=1}^{m}\phi_j(x)n_j,
 \quad\boldsymbol u_0(x)=\sum_{j=1}^{m}\phi_j'(x)n_j.}
                                                        \tag{H145.1}
\]

Since the supports of the derivatives are disjoint,

\[
 \boxed{f_0(x)=\frac{|\boldsymbol u_0(x)|^2}{e^2}
       =\frac1{e^2}\sum_{j=1}^{m}\phi_j'(x)^2}
                                                        \tag{H145.2}
\]

is independent of the complete angle list. Select one
\(P_0>\tfrac12\int f_0\), common gauge/gravity couplings and the
same H137/H93 boundary normalization. H137's exact construction
depends on the two-component Maxwell input only through \(f_0\);
therefore **the entire exact Einstein--Maxwell metric and curvature
agree for every angle tuple** on a common positive short-time slab.
The Maxwell two-form changes on any packet whose angle changes.
This is a classical angle family, not a collection of distinct
quantum states or an assertion that arbitrary global rotations are
isometries of the marked torus.

## 2. H145-T1: a smooth relational phase graph

On the initial flat slice put

\[
 K_j=\frac1{e^2}\int\phi_j'^2dx>0,
 \quad T=\sum_{j=1}^{m}K_j,
 \quad p_j^- =\frac{\sum_{k<j}K_k}{T},
 \quad p_j^+ =\frac{\sum_{k<j}K_k+K_j/2}{T}.
                                                        \tag{H145.3}
\]

The cumulative Maxwell energy \(S\) of H143.1 rises across the
leading flank of packet \(j\) from \(p_j^-\) to \(p_j^+\);
\(h'^2\) is even. Choose one nonzero nonnegative
\(w_j\in C_c^\infty((p_j^-,p_j^+))\) with a strict interior margin.
These \(m\) **fixed** smooth calibration functions depend on the
chosen amplitudes and support ordering, but not on the angles.
Define gauge-field event vectors

\[
 \boxed{v_j[A,F]=\int_{\mathbb R}w_j(S(x))
      (F_{xy},F_{xz})^T dx.}                 \tag{H145.4}
\]

H143.3's differentiation formula applies to every \(j\). The
vectors are Maxwell \(U(1)\) gauge invariant and invariant under
the admitted longitudinal spatial relabelings. On a sufficiently
short positive slab of the exact solution, the cumulative-energy
thresholds remain within the separated leading flanks, so
\(v_j(t)=C_j(t)n_j\) with \(C_j(t)>0\). Define on every ordered
pair of nonzero vectors

\[
 \boxed{\chi_{jk}
   =\frac{v_j\cdot v_k+\mathrm i\,\det(v_j,v_k)}
      {|v_j||v_k|}
   =\exp\bigl(\mathrm i(\theta_k-\theta_j)\bigr).}
                                                        \tag{H145.5}
\]

The dot and determinant use the same oriented transverse comparison
frame. Their combination is unchanged by a **common passive proper
orthonormal frame change**. The \(m\)-vertex relation graph obeys

\[
 \boxed{\chi_{jk}\chi_{k\ell}=\chi_{j\ell},
 \quad\chi_{jk}\chi_{kj}=1,
 \quad\chi_{jk}\chi_{k\ell}\chi_{\ell j}=1.}
                                                        \tag{H145.6}
\]

These are exact cycle-consistency identities on this two-component
real classical family. Given a connected graph of measured pair
phases, multiplication along a spanning tree reconstructs every
\(\exp(\mathrm i(\theta_j-\theta_1))\); \(m-1\) tree edges
suffice. A disconnected graph leaves an independent relative angle
between its components unrecorded, so connectivity is necessary
**for reconstruction from pair-edge readings alone**. The common
frame angle is deliberately absent from these relational records.

## 3. H145-T2: local reduced-constraint invariance of every edge

On H137's null-balance constrained datum, the two Maxwell components
obey H144.2's **same** scalar transport under every admitted smooth
reduced lapse \(N\) and x-shift \(\xi\):
\(\dot{\boldsymbol u}=\partial_x[(\xi-N/\sqrt A)
\boldsymbol u]\). Its orientation-preserving flow pushes forward
every separated packet density, preserving its fixed direction
\(n_j\). The strict window margins ensure that for a sufficiently
short local path each \(w_j(S)\) still samples its own positive
leading flank. Thus \(v_j=C_jn_j\), \(C_j>0\), although each
amplitude and the cumulative-energy distribution may change. All
amplitudes cancel from (H145.5), yielding on this prepared sector
\(\mathcal S_m\):

\[
 \boxed{\{\chi_{jk},H_{\rm tot}[N]\}|_{\mathcal S_m}=0,
 \qquad \{\chi_{jk},D_{\rm tot}[\xi]\}|_{\mathcal S_m}=0
 \quad\text{for every }j,k.}               \tag{H145.7}
\]

The classical coupled constraints of H137.4 extend pointwise:
replace one vector norm by the sum (H145.2) in \(P,R\) and the
matter energy/flux. The transverse null stress remains isotropic
because the wave still has only a null \(UU\) stress component.
The proof is confined to this constrained, longitudinally reduced
two-polarization sector and local packet-window preserving paths.
It does not prove a universal full-spacetime Dirac observable.

## 4. H145-T3: what the positive matrix loses

The H141 classical matrix on the same wave is a weighted sum of
rank-one packet projectors. For the exact H93 foliation let

\[
 K_j(t)=\frac1{e^2}\int_{\mathbb R}
      \frac{\phi_j'(x-t)^2}{\sqrt{A(t,x)}}dx>0,
 \qquad \mathsf M(t)=\sum_{j=1}^{m}K_j(t)n_jn_j^T.
                                                        \tag{H145.8}
\]

The weights \(K_j(t)\) and the metric are independent of the
angles. Cauchy--Binet for the two-by-\(m\) matrix with columns
\(\sqrt{K_j}n_j\) gives

\[
 \boxed{\operatorname{tr}\mathsf M=\sum_jK_j,
 \quad\det\mathsf M
 =\sum_{1\le j<k\le m}K_jK_k
       \sin^2(\theta_k-\theta_j).}          \tag{H145.9}
\]

For \(m=2\) this is H141.7. It shows exactly how the positive
matrix compresses the pair phases: even its determinant aggregates
**squared** oriented wedges and cannot recover the signed cycle
graph. Each individual \(K_j\) has H141/H135's finite graph against
the selected boundary area, while \(\chi_{jk}\) is constant along
the locally admitted null-balance reduced gauge orbit.

## 5. Quantum and native scope

Increasing \(m\) changes the number of localized **packets**, not
the number of transverse Maxwell **flavors**. H139's chosen flat
periodic two-flavor matter regulator still has two chiral species
and mixed central coefficient \((n^3-n)/3\) for Fourier mode \(n\);
it does not become \(m\) times larger just because (H145.1)
contains \(m\) spatial packets. This graph has a clear classical
relation law and an observer consistency check, but no physical
quantum graph operator has been constructed. Native lambda/compass
event lifts, all-direction refoliation, operational event selection,
packet interactions, a common-domain joint anomaly cancellation
and physical states remain open. [Source and review map](SOURCE_MAP.md).
