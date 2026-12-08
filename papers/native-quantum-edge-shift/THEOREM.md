# QG-H99 — Edge-shift algebra and the moving minimum

8 December 2026. H98 solved one integrated momentum relation by an
edge–matter energy graph, but represented its edge values as labels.
The finite Maxwell cell has an exact energy lattice. This packet
uses that lattice to supply a canonical **regulated edge shift**:
matter annihilation or creation must be accompanied by the
opposite edge-momentum transition. The dressed modes obey the
ordinary oscillator algebra before a geometric positivity cut.
A fixed incoming end plus strict positive outgoing momentum
forces a finite energy ceiling and an exact boundary commutator
defect. If the incoming reference is allowed to respond instead,
both end momenta stay positive on the initial slice without that
ceiling, but the common H93 finite-time patch is lost over an
unbounded energy superposition. The edge phase is a declared
regulator variable, not a derived ADM boundary coordinate.

## 1. H99-T1: an explicit edge phase and Dirac mode operators

Set \(k_0=2\pi/L\) in H95's periodic **matter** cell and
\(\delta=\hbar_*k_0/2\). On its active chiral Fock space
use standard oscillators \(a_n,a_n^\dagger\),
\([a_n,a_m^\dagger]=\delta_{nm}\), and define
\[
W=\sum_{n\ge1}nN_n,\quad N_n=a_n^\dagger a_n,\quad
H_a=\hbar_*k_0W=2\delta W.                            \tag{H99.1}
\]
This is H98's normal-ordered active energy; the
silent oscillator remains in its reference vacuum.
Let \(\mathcal H_e=\ell^2(\mathbb Z)\), with
\[
M|m\rangle=m|m\rangle,\qquad
S|m\rangle=|m+1\rangle,\quad
S^\dagger=S^{-1},\quad [M,S]=S.                       \tag{H99.2}
\]
Equivalently \(M=-i\partial_\phi\) and
\(S=e^{i\phi}\) on \(L^2(S^1)\). The periodic
\(\phi\) reflects the *chosen* energy lattice; no
periodic gravitational boundary geometry follows.
For fixed \(P_-=P_0>0\), declare
\[
P_+=P_0-\delta M,\qquad C=M-W,\qquad
V|\psi\rangle=\sum_{r\ge0}|r\rangle\otimes\Pi_r|\psi\rangle .
                                                            \tag{H99.3}
\]
Then \(CV=0\), and H98's integrated momentum
constraint \(-2(P_+-P_-)+D_m\) equals
\(\hbar_*k_0 C\) on the silent-vacuum sector.

The explicitly joint oscillator operators are
\[
\boxed{A_n=S^{-n}\otimes a_n,\qquad
A_n^\dagger=S^n\otimes a_n^\dagger.}                 \tag{H99.4}
\]
On the dense finite-edge/finite-particle domain,
\[
\boxed{
[C,A_n]=[C,A_n^\dagger]=0,\quad
[A_n,A_m^\dagger]=\delta_{nm}I,\quad
A_nV=Va_n,\quad A_n^\dagger V=Va_n^\dagger.}         \tag{H99.5}
\]
Thus a field expansion with \(a_n\) replaced by
\(A_n\) is a strong Dirac reading for this
**one** integrated constraint. It has H98's
coherent wave mean on \(V|\psi\rangle\), whereas
the bare matter field has zero graph mean.
Matter creation lowers \(P_+\) by \(\delta n\);
annihilation raises it by the same amount.

**Proof.** Since
\([W,a_n]=-na_n\) and \([M,S^{-n}]=-nS^{-n}\),
the two terms in \([M-W,A_n]\) cancel.
The adjoint calculation is identical.
Unitary edge shifts commute with matter modes;
their products cancel in the equal-mode CCR.
The map \(V\) matches \(m=W\) componentwise,
giving the two intertwining identities. \(\square\)

## 2. H99-T2: positive outgoing momentum changes the algebra

At fixed finite \(P_0\), require the H87/H93
outgoing endpoint to have **strictly**
positive momentum. On the physical graph this is
\[
0\le W\le M_{\max},\qquad
M_{\max}:=\max\{m\in\mathbb Z_{\ge0}:\delta m<P_0\}.
                                                            \tag{H99.6}
\]
Let \(Q\) project onto these graph states and
\(A_{n,+}=QA_nQ\). For an occupied mode \(n\le M_{\max}\),
the boundary-corrected commutator on the positive
graph is
\[
\boxed{
[A_{n,+},A_{n,+}^\dagger]
=I_Q-Q(N_n+1)\,
\mathbf1_{\{W+n>M_{\max}\}}Q.}                       \tag{H99.7}
\]
The defect is supported exactly where creation would
make \(P_+\le0\). In the one-mode \(n=1\) subspace,
\[
[A_{1,+},A_{1,+}^\dagger]
=I_Q-(M_{\max}+1)
|M_{\max}\rangle_{\rm phys}
\langle M_{\max}|_{\rm phys}.                        \tag{H99.8}
\]
The positive graph is finite dimensional for a
finite cell and finite \(P_0\); its oscillator
commutator could not equal \(I_Q\) everywhere
because the trace of a finite-dimensional
commutator vanishes. The exact term in (H99.7)
locates the necessary boundary change. It is
an algebraic consequence of this **sharp chosen
positivity cut**, not a prediction that nature
violates canonical commutators.

**Proof.** Annihilation lowers \(W\) and stays
inside \(Q\); creation raises it by \(n\) and is
removed when \(W+n>M_{\max}\).
Insert \(Q+(I-Q)\) between \(A_n,A_n^\dagger\)
and use \([A_n,A_n^\dagger]=I\).
The missing out-and-back transition has squared
amplitude \(N_n+1\), giving (H99.7).
For one \(n=1\) oscillator \(W=N_1\), only
the top state is missing, yielding (H99.8).
\(\square\)

## 3. H99-T3: let the incoming minimum move

There is a second exact **boundary** contract.
Fix the outgoing reference \(P_+=p_*>0\)
and let the incoming end respond to energy:
\[
\boxed{P_-=p_*+H_a/2,\qquad
P_+-P_-+H_a/2=0.}                                   \tag{H99.9}
\]
Both endpoint momenta are positive for every
active Fock energy, so the sharp ceiling
(H99.6) is unnecessary on the initial slice.
A graph isometry with incoming edge ket
\(|p_*+\delta r\rangle\) on each \(W=r\)
implements (H99.9); creation raises this
incoming end by \(\delta n\), and its
corresponding joint shift retains the full
oscillator CCR on the graph. This is a
literal *moving reference minimum* in the
regulated boundary ledger: the source
changes \(P_-\), while \(P_+\) is fixed.
The choice of which end serves as reference
is additional boundary data.

This removes **initial endpoint** negativity,
not the finite-time metric gate. If one
conditionally assigns an H93 classical
seed of intensity \(E\) to each energy
label, its uniform positive slab has
\(|t|<1/(4\kappa_gP_-)\), because
\(\sup|W'|=\sqrt2\kappa_gP_-\) in this
orientation. Since \(H_a\) is unbounded,
these individual **branchwise** bounds
shrink to zero over the full uncut
energy spectrum.
No common nonzero H93 interval follows
for the superposed quantum state. Positive
interior coframe, operator-valued lapse,
local stress algebra and quantum
Einstein evolution remain unresolved.

## 4. Status

H99 makes H98's relational wave operator
explicit as an edge-phase dressed oscillator,
and exposes the exact price of a fixed-end
positivity cut. It does **not** derive the
edge phase from H86's gravitational
symplectic boundary term or solve the
full local \(H,D,\mathrm{Gauss}\) constraints.
The classical H93 solutions are individually
valid on short slabs; superposing their
energy labels is not yet a quantum spacetime.
No prime-specific rotation law is inferred.
[Sources and verification](SOURCE_MAP.md).
