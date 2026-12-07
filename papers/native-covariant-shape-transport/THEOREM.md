# QG-H42 — Shape-fiber transport is a dynamical datum

8 December 2026. H40–H41 use one fixed SU(2) link Hilbert space for every spatial-shape coordinate and its ordinary derivative \(\partial_t\). This is a well-defined selected model. A different choice of how link states are transported between nearby shapes changes the geometry kinetic operator and can change its ground energy. H42 writes that connection explicitly, gives a transport-covariant version of H41's overlap bound, and exhibits an exact zero-energy control for the same family of matter fibers. It identifies a missing choice in a physical gravity interpretation; it does not derive that choice from Einstein dynamics.

## 1. H42-T1: connection-covariant shape form

Keep H40's finite interval \([0,T]\), matter Hilbert space \(\mathcal K=L^2(SU(2)^{E_\Lambda})\), positive fiber operators \(K_t=K_{C_t}\), and positive selected coefficient \(\alpha\). Let \(A_t\) be a continuously differentiable bounded anti-self-adjoint operator on \(\mathcal K\), uniformly bounded on the interval. Define \(\nabla_t=\partial_t+A_t\) and

\[
 \mathfrak h_A[\Psi]
  =\alpha\int_0^T\|\nabla_t\Psi_t\|^2dt
   +\int_0^T\langle\Psi_t,K_t\Psi_t\rangle dt.
                                                        \tag{H42.1}
\]

The common H40 form domain remains valid. The bounded connection changes the first-order terms but preserves closedness and compact resolvent at each fixed finite lattice; the natural endpoint condition is covariant Neumann \(\nabla_t\Psi=0\). Take a strongly differentiable unitary frame change \(U_t\) with bounded derivative that preserves the common electric form domain (or transport that domain along with the frame), and let

\[
 \Psi'_t=U_t\Psi_t,\qquad K'_t=U_tK_tU_t^*,\qquad
 A'_t=U_tA_tU_t^*-\dot U_tU_t^*.
                                                        \tag{H42.2}
\]

Then \(\nabla'_t\Psi'_t=U_t\nabla_t\Psi_t\); the two forms, spectra and endpoint conditions are unitarily equivalent. This is covariance under a **joint change of frame and connection**. Replacing \(A=0\) by another connection while keeping \(K_t\) fixed is a different selected Hamiltonian, not a gauge transformation of H40.

Let \(W_0=I\), \(\dot W_t=-A_tW_t\). In the parallel frame \(\Phi_t=W_t^*\Psi_t\), (H42.1) becomes H40's ordinary-derivative form with \(\widetilde K_t=W_t^*K_tW_t\). Put

\[
 \widetilde P_t=W_t^*P_tW_t,\qquad
 \lambda_T^A=1-\left\|\frac1T\int_0^T\widetilde P_tdt\right\|.
                                                        \tag{H42.3}
\]

Under (H42.2), the transformed parallel map is \(W_t^{\rm new}=U_tW_tU_0^*\), so the averaged projections are conjugated by the constant \(U_0\); \(\lambda_T^A\) is frame invariant. If every fiber has gap at least \(\delta>0\), H41's vector-valued Poincaré proof in this parallel frame gives

\[
 \boxed{\inf\sigma(\mathsf H_A)\geq
 \frac{\lambda_T^A}
 {2/\delta+(2+\lambda_T^A)T^2/(\alpha\pi^2)}.}
                                                        \tag{H42.4}
\]

The phase-independent double-overlap estimate H41.5 applies to \(\widetilde h_t=W_t^*h_t\). For \(A=0\), \(W_t=I\) and (H42.4) is exactly H41. A physical claim from this bound requires a physically fixed shape-fiber transport, not merely a smooth choice of vector representatives.

## 2. H42-T2: a zero-energy transport control

H40's unique matter vacuum \(h_t\) is real, strictly positive and normalized. At each fixed finite lattice it varies differentiably with \(t\), and \(\langle h_t,\dot h_t\rangle=0\). Define the bounded rank-two anti-self-adjoint connection

\[
 A_t^{\rm vac}=|h_t\rangle\langle\dot h_t|
                    -|\dot h_t\rangle\langle h_t|.
                                                        \tag{H42.5}
\]

It obeys \((\partial_t+A_t^{\rm vac})h_t=0\). Hence

\[
 \Psi_t=T^{-1/2}h_t,
 \qquad \mathfrak h_{A^{\rm vac}}[\Psi]=0,
 \qquad \inf\sigma(\mathsf H_{A^{\rm vac}})=0.
                                                        \tag{H42.6}
\]

The zero mode is unique: any zero-form state is parallel under \(\nabla\) and belongs to the one-dimensional kernel of \(K_t\) almost everywhere. In its parallel frame the matter vacuum is a common ray, \(\lambda_T^{A^{\rm vac}}=0\). For the **same** \(K_t\) in the fixed-link frame with \(A=0\), H40–H41 give a strictly positive joint ground energy whenever \(\theta>0\) is in their response window. The difference comes from the kinetic connection. It is not a contradiction or a claim that a change of notation erases H40's energy.

The vector \(T^{-1/2}h_t\) is nonproduct in H40's fixed tensor identification when \(h_t\) changes with \(t\), but product in the parallel frame. Thus a shape-dependent frame change need not preserve an entanglement measure based on a **fixed** shape\(\otimes\)link factorization. A physical entanglement witness must name the accessible shape and link observables and their comparison transport. H40's result is exact for its declared fixed-link identification.

## 3. H42-T3: covariant Born–Huang form

For a normalized vacuum section \(h_t\), set \(a_t=\langle h_t,\nabla_th_t\rangle\in i\mathbb R\), \(P_t=|h_t\rangle\langle h_t|\), and \(g_t^A=\|(I-P_t)\nabla_th_t\|^2\). The restriction of (H42.1) to \(\Psi_t=f(t)h_t\) is exactly

\[
 \mathfrak h_A[fh]
 =\alpha\int_0^T\left(
   |f'+a_tf|^2+g_t^A|f|^2\right)dt.
                                                        \tag{H42.7}
\]

Here \(g_t^A\) is unchanged by (H42.2) and a phase change of \(h_t\); on an interval its diagonal \(a_t\) can be removed by a phase choice. For H40's \(A=0\), \(g_t^0=\|\dot h_t\|^2\), the familiar Born–Huang term in H40.6. For (H42.5), \(g_t^{A^{\rm vac}}=0\). This is a variational vacuum-bundle identity and does not assert an exact adiabatic elimination.

## 4. Physical boundary and sources

H40's common graph and external rod frame give a useful canonical **chosen** identification, but H24's classical rod dressing and H25's information metric do not derive a matter-fiber connection or its kinetic coupling. H42 shows why that datum matters before interpreting a positive energy or factorization as intrinsic quantum gravity. It does not posit a universal zero-energy transport: (H42.5) is deliberately constructed from the vacuum and requires that state as input. No local metric momentum, gravitational constraints, continuum limit or detector implementation follows.

- [H40](../native-continuous-shape-ym-coupling/THEOREM.md): selected ordinary derivative and positive-energy/nonproduct ground.
- [H41](../native-shape-vacuum-overlap-bound/THEOREM.md): projection/Poincaré energy lower bound.
- [H38](../native-full-tensor-ym-metric-link/THEOREM.md): fixed-volume SU(2) vacuum and fiber gaps.
- [Berry (1984)](https://doi.org/10.1098/rspa.1984.0023): foundational geometric-phase/parameter-transport context; H42's interval transport identities are proved directly.
- [Born–Huang comparison](https://arxiv.org/abs/2608.08668): known vacuum quantum-metric correction; connection choice here is explicit.

Review the sign in (H42.2), parallel-frame identity, natural covariant Neumann boundary, rank-two sign in (H42.5), frame dependence of tensor factorization, and distinction between a gauge change of all data and an actual change of connection with \(K_t\) fixed. Finite-grid controls are analogues, not a proof of the untruncated SU(2) assertions.
