# QG-H98 — Quantum edge balance and a dressed wave reading

8 December 2026. H96 showed that a fixed gravitational number
cannot cancel the energy fluctuations of H95's active quantum
wave. H87 supplies an actual *geometric* relation to test:
its integrated x-momentum constraint ties the two gravitational
momentum ends to the wave intensity. Here a selected finite-cell
quantization of that **one integrated constraint** turns the
outgoing end momentum into an operator correlated with Maxwell
energy. It exactly absorbs H96's variance and supports a
constraint-preserving *joint* field reading. An ordinary
matter-only field reading loses the wave mean after the edge
correlation. This is a concrete relational observable in a
symmetry-reduced boundary toy sector, not a physical solution
of the local Einstein–Maxwell constraints.

## 1. H98-T1: the integrated constraint and its quantum graph

For H87/H93's \(\sigma=-1\) flat initial data,
\[
d_g=-2P_x,\qquad d_m=-u_0^2/e^2,\qquad
P_-=P_0,\quad
\boxed{P_+-P_-=-\mathcal I/2,\quad
\mathcal I=\int_{\mathbb R}u_0^2/e^2\,dx.}          \tag{H98.1}
\]
Use H95's selected Maxwell periodic cell, strictly containing
the support of \(\alpha_0\), as a **matter regulator only**.
Its normal-ordered Hamiltonian has two commuting chiral
oscillator sectors. Restrict the silent current to its
Fock vacuum, while leaving the active sector \(\mathcal H_a\)
unrestricted. In this sector H91's integrated identity
\(H_m+D_m=C_{\rm silent}\), with the *same* chosen normal
ordering, has \(:C_{\rm silent}:=0\) strongly. Hence
\(\widehat D_m=-\widehat H_a\) for the integrated mode
and \(\widehat H_a\ge0\), with eigenprojections
\(\Pi_E\) for its discrete finite-cell energies \(E\).
This assertion does not set H97's **local** silent
Fourier operators to zero.

Fix \(P_0>0\) as a reference end parameter. Introduce a
selected edge Hilbert space with orthonormal kets
\(|p_E\rangle\), \(p_E=P_0-E/2\), one for each distinct
matter energy. Define the isometry
\[
V:\mathcal H_a\longrightarrow
\mathcal H_{\rm edge}\otimes\mathcal H_a,\qquad
\boxed{V|\psi\rangle=\sum_E
|p_E\rangle\otimes\Pi_E|\psi\rangle.}                \tag{H98.2}
\]
The edge operator satisfies
\(\widehat P_+|p_E\rangle=p_E|p_E\rangle\);
\(\widehat P_-=P_0 I\). Orthogonality of the \(\Pi_E\)
proves \(V^\dagger V=I\), and the *integrated*
quantum momentum constraint
\[
\boxed{
\widehat C_{\rm edge}
=\widehat P_+-P_0I+\tfrac12\widehat H_a,\qquad
\widehat C_{\rm edge}V|\psi\rangle=0
\quad(\psi\in\operatorname{Dom}H_a).}               \tag{H98.3}
\]
holds **strongly**. Equivalently,
\(-2(\widehat P_+-P_-)+\widehat D_m=0\)
on the graph. The edge kets and their inner product
are a declared representation of this one boundary relation;
their canonical conjugate and covariance have not been
derived from the full H86 phase space.

For H95's active coherent state, whose normal-ordered
energy has mean \(\mathcal I\) and variance
\(\mathcal V=\hbar_*\sum k_nE_n>0\), the graph has
\[
\boxed{
\langle P_+\rangle=P_0-\mathcal I/2,\quad
\operatorname{Var}P_+=\mathcal V/4,\quad
\operatorname{Cov}(P_+,H_a)=-\mathcal V/2.}          \tag{H98.4}
\]
Thus the **integrated momentum** balance now correlates
geometry and matter fluctuations exactly. H96's separate
Hamiltonian-constraint variance and H97's local return
have not thereby been solved.

**Proof.** Integrate H87.16 over x. H91.2 gives
\(H_m+D_m\) as the silent quadratic mode cost; subtract
the H95 vacuum floor consistently and restrict its
silent oscillator to the vacuum. Spectral calculus of
\(H_a\) gives (H98.2)–(H98.3). On the range of \(V\),
\(P_+=P_0-H_a/2\); its first two moments give (H98.4).
\(\square\)

## 2. H98-T2: the bare field loses its mean; the joint relation retains it

The coherent active state has a nonzero
\(\langle\alpha(t,x)\rangle=\alpha_0(x-t)\)
before regulator wraparound. In the graph state, however,
the **bare** operator \(I_{\rm edge}\otimes\alpha\)
has zero mean when the zero mode is fixed:
\[
\langle V\psi|
I_{\rm edge}\otimes\alpha(x)
|V\psi\rangle
=\sum_E\langle\psi|\Pi_E\alpha(x)\Pi_E|\psi\rangle
=0.                                                  \tag{H98.5}
\]
The last equality holds because the free field \(\alpha\)
is linear in creation/annihilation operators and changes
the active energy by one nonzero mode quantum. It is an
energy-off-diagonal reading; the orthogonal edge records
which energy branch was used.

For any bounded active-sector operator \(O\), define its
constraint-preserving *joint* reading on the physical
graph by
\[
\boxed{
\widetilde O=VOV^\dagger
=\sum_{E,E'}|p_E\rangle\langle p_{E'}|
\otimes\Pi_E O\Pi_{E'},\quad
V^\dagger\widetilde O V=O,\quad
[\widehat C_{\rm edge},\widetilde O]=0
\ \text{on the graph}.}                              \tag{H98.6}
\]
For the unbounded finite-mode field use its common
finite-particle domain. In particular the *dressed*
\(\widetilde\alpha(t,x)=V\alpha(t,x)V^\dagger\)
has the original nonzero coherent mean
\[
\langle V\psi|\widetilde\alpha(t,x)|V\psi\rangle
=\langle\psi|\alpha(t,x)|\psi\rangle
=\alpha_0(x-t)                                      \tag{H98.7}
\]
for the full smooth coherent profile before wraparound.
The field is read **relative to the correlated end
momentum transition**. Equations (H98.5)–(H98.7)
make the relation-first distinction operational inside
this one-constraint model; they do not define a local
gravitational detector or a full Dirac observable.

## 3. H98-T3: positivity and a conditional higher response

An exact coherent state with any occupied mode has an
unbounded Poisson photon-number tail. Therefore for every
finite \(P_0\) its graph has nonzero support at
\(E\ge2P_0\), where \(p_E\le0\). It cannot **as a whole**
belong to H87/H93's positive-\(P\) classical branch.
Let \(Q_+=\mathbf1_{[0,2P_0)}(H_a)\) and normalize
\(|\psi_+\rangle=Q_+|\psi\rangle/\|Q_+\psi\|\).
Then \(V|\psi_+\rangle\) solves (H98.3) and has
\(0<P_+\le P_0\). Its overlap fidelity with the
unprojected coherent state is
\(\|Q_+\psi\|^2\); the discarded tail is strictly
positive, so its mean field need not equal H93's
classical profile exactly. End positivity by itself
does not establish positive **interior** geometry.
Within the positive subspace a dressed field must also
be compressed to \(VQ_+\alpha Q_+V^\dagger\); the
unrestricted (H98.6) can leave that subspace.

Within this positive spectral subspace only, one may
*choose* H94's thermo-coordinate function of the edge
operator by functional calculus:
\[
f_t(P)=10-\frac9{[7-6\sqrt{1-2\kappa_gPt}]^2},
\qquad
\widehat{\mathcal P}_{\perp,+}(t)=f_t(\widehat P_+),
\quad\mathcal P_{\perp,-}(t)=f_t(P_0).               \tag{H98.8}
\]
For a uniform sufficiently short interval around \(t=0\),
this is regular on \(0<P_+\le P_0\). Put
\(\bar E=\langle H_a\rangle_{\psi_+}\) and
\(\mathcal V_+=\operatorname{Var}_{\psi_+}H_a\).
Its exact first two response jets obey
\[
\boxed{
\Delta\langle\dot{\mathcal P}_\perp(0)\rangle
=-54\kappa_g\bar E,\qquad
\Delta\langle\ddot{\mathcal P}_\perp(0)\rangle
=918\kappa_g^2\bar E(2P_0-\bar E/2)
-459\kappa_g^2\mathcal V_+.}                        \tag{H98.9}
\]
The last term is the quantum energy-variance correction
to this **selected coordinate-response prescription**.
It is not a quantum Einstein equation, a physical fluid
pressure prediction, or an assertion that the H93 classical
metric itself becomes operator-valued by substitution.

**Proof.** H94's exact \(f_t(P)\) has
\(f'_0(P)=108\kappa_gP\) and
\(f''_0(P)=-1836\kappa_g^2P^2\), where primes here
denote *time* derivatives. On the graph
\(P_+=P_0-H_a/2\); take its first two moments.
The spectral cutoff bounds \(P_+\) and makes (H98.8)
regular for small uniform \(|t|\). \(\square\)

## 4. H98-T4: why the edge solution does not extend locally for free

One might try to promote the **classical** local relation
\(P_x=-u^2/(2e^2)\) by defining every \(P(x)\) as a
primitive of the chiral quantum stress while retaining
unreduced ADM commutation relations
\([P(x),P(y)]=0\). That direct prescription fails in
the reduced active current sector. Its normal-ordered
local stress has the same one-current Virasoro return
as H97, with the spatial chirality reversed. If
\(P_x\) were proportional to that stress on a common
domain, then \([P_x(x),P_x(y)]\) would contain its
nonzero current/stress commutator; differentiating
\([P(x),P(y)]=0\) instead gives zero.

This is a no-go only for imposing the local stress
relation **and** unreduced commuting \(P\) brackets
on the same reduced sector without extra terms.
After genuine constraint reduction the Dirac
bracket of gravitational observables can change;
an operator-valued metric or mixed term may also
alter the algebra. The chosen edge graph resolves
one integrated momentum equation, not the local
\(D(x)\), \(H(x)\), Gauss/ADM closure, positive
interior coframe, H84 covariance or the derivation
of R29's native-to-Maxwell map.

The construction is therefore a controlled **partial
answer** to H96's request for correlated gravity–matter
response: a nonempty wave has a joint balanced record,
and its observable needs both ends of the relation.
[Sources and verification](SOURCE_MAP.md).
