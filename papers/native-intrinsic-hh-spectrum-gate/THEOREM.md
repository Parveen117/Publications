# QG-H111 — Intrinsic metric tensors cannot cancel the whole H–H projective spectrum

8 December 2026. H110 showed that a matched projective Hamiltonian term has a nonzero H–H cross bracket even on a smooth classical constraint datum. One might try to repair it by adding another spatially covariant function of the intrinsic diagonal metric \(A,B\) alone. This packet gives a scoped, all-Fourier-mode obstruction to that route. At the flat marked frame, a homogeneous spatial tensor made solely from \(A,B\), their derivatives and translation-invariant window averages cannot have the mode-dependent response needed to cancel H110's \((1-m^2)\) pattern for every \(m\). This does not rule out metric-momentum/extrinsic terms, matter-dependent terms, or quantum corrections from the unmodified operators.

## 1. H111-T1: the entire constrained witness family

On H110's periodic selected ADM–Maxwell chart, fix \(P_*>0\) and choose for any integer \(m\ge2\)
\[
\gamma_m(x)=\gamma_0+\epsilon\cos(mx),\qquad
0<|\epsilon|,\quad \gamma_0+|\epsilon|<\kappa_gP_*.
\]
Set \(A=B=1,\ P=P_*,\ R=(2P_*-\gamma_m/\kappa_g)/4,\ u=0\), and
\(\pi^y=[2P_*(\kappa_gP_*-\gamma_m)/e^2]^{1/2}\).
As in H110, each is smooth, positive-metric and satisfies the reduced classical \(H_0=D_0=\mathrm{Gauss}=0\) constraints pointwise. H110.6 with \(N=1\), \(M=\cos(mx)\) gives
\[
\boxed{\mathcal E_{\gamma_m}(1,\cos mx)
=\frac{\pi\epsilon}{2}(1-m^2).}                    \tag{H111.1}
\]
The first examples are \(m=2:-3\pi\epsilon/2\) and \(m=3:-4\pi\epsilon\).

**Proof.** The derivative part of H110.6 is
\(-m^2\int\gamma_m\cos(mx)/2=-m^2\pi\epsilon/2\).
The normalized-length mean part is \(+\pi\epsilon/2\).
All classical constraints vanish by the same pointwise identities as H110.8. \(\square\)

## 2. H111-T2: no smooth intrinsic tensor repair for all modes

Consider an additional candidate Hamiltonian term \(a\int N A^{-1/2}W[A,B]dx\), with the following **explicit assumptions**:

1. \(W\) depends smoothly only on intrinsic \(A,B\), their spatial derivatives and/or translation-invariant window functionals; it has no matter, momentum, external x profile or lapse dependence.
2. It is a homogeneous spatial weight-two tensor under the admitted endpoint-preserving/circle x-diffeomorphisms, so its addition does not reintroduce H109's mixed \(D\)-\(H\) inhomogeneity.
3. \(W[1,1]=0\). Thus the already balanced flat datum is not shifted in value by this candidate.

Let \(L_A,L_B\) be its first variations at \(A=B=1\):
\[
\delta W=L_A[\delta A]+L_B[\delta B].                \tag{H111.2}
\]
At the flat frame, an infinitesimal x-diffeomorphism changes \(A\) by \(2f'\), changes the scalar \(B\) by zero, and must change the vanishing tensor \(W\) by zero. Hence
\[
L_A[2f']=0\quad\text{for every smooth periodic }f.  \tag{H111.3}
\]
Every smooth zero-mean function is \(2f'\) for some periodic \(f\). Translation equivariance at the flat frame then forces
\[
\boxed{L_A[z](x)=c\,\langle z\rangle}
                                                        \tag{H111.4}
\]
for one constant \(c\) independent of Fourier mode; \(L_B\) is a translation-equivariant linear operator and maps nonzero Fourier modes to zero-mean functions.

On H111's family, the normal metric rates are
\[
\delta_NA=N\gamma_m(x),\qquad
\delta_NB=N\beta_0,\qquad \beta_0=-2\kappa_gP_*.
\]
For \(N=1,M=\cos(mx)\), let
\(\mathcal E_W(N,M)=\int[M\,\delta_NW-N\,\delta_MW]dx\).
The \(L_B\) terms vanish in this antisymmetric pairing: \(L_B[1]\) is constant, while \(L_B[\cos mx]\) has zero mean. The \(L_A\) terms give
\[
\boxed{\mathcal E_W(1,\cos mx)
=-\pi c\epsilon,}                                  \tag{H111.5}
\]
independent of \(m\). Therefore the total cross term of
\[
\widehat H_{\rm trial}
=H_0-a\int N A^{-1/2}\mathfrak S[A]dx
+a\int N A^{-1/2}W[A,B]dx
\]
on these marked data is
\[
\boxed{
a\bigl(\mathcal E_{\gamma_m}-\mathcal E_W\bigr)
=a\pi\epsilon\left(\frac{1-m^2}{2}+c\right).}      \tag{H111.6}
\]
Canceling \(m=2\) requires \(c=3/2\); canceling \(m=3\) requires \(c=4\). No single smooth, homogeneous, intrinsic metric-only \(W\) satisfying the stated assumptions cancels all modes. This holds even if its intrinsic functional is nonlocal through translation-invariant averages.

**Proof.** Spatial covariance and \(W[1,1]=0\) give (H111.3); decomposition into mean plus zero-mean and translation covariance give (H111.4). On the witness, \(\delta B=N\beta_0\) with constant \(\beta_0\), so \(L_B\)'s constant/cosine pairing vanishes. The variation of the prefactor \(A^{-1/2}\) multiplies \(W[1,1]=0\), leaving only (H111.2). Apply (H111.4) to \(N\gamma_m\) and \(M\gamma_m\) to get (H111.5). The signs in (H111.6) follow from the negative projective and positive \(W\) additions. \(\square\)

## 3. The route left open

H111 says that simply exchanging one intrinsic spatial frame tensor for another cannot complete H109 across all Fourier observations. Terms involving ADM momenta or extrinsic geometry, matter correlations, an altered quantum representation or action-derived ordering effects evade the assumptions and must be tested explicitly. In exactly soluble \(1+1\) parametrized free-field theory the anomaly potential depends on embedding data, and its geometric interpretation involves a vacuum-state connection; that precedent is a useful design clue, **not** a derivation for four-dimensional Einstein–Maxwell gravity. H111 is a formal first-order canonical gate on one selected periodic reduction, not a proof that quantum gravity cannot exist. [Sources and verification](SOURCE_MAP.md).
