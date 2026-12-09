# QG-H160 — A centerless auxiliary double and its finite-domain state obstruction

10 December 2026. H139's two-polarization flat matter current space has a
nonzero cubic term in its mixed spatial–normal commutator. Here an
**independent auxiliary copy of the same current Fock space**, with its
Virasoro mode orientation reversed, cancels that term exactly on one
dense invariant domain. The construction shows that central cancellation
is algebraically possible after enlarging the representation. Its
auxiliary energy is unbounded below, and no nonzero finite-particle
vector satisfies all the resulting strong constraints. It is neither a
quantization of H86's metric variables nor a ghost system derived from
the reduced diffeomorphism gauge symmetry.

## 1. Two independent full-mode representations

Use H139.3–6 with the current zero modes fixed to zero. On the
positive-energy two-chirality, two-flavor matter Fock space let
\(M_n^\sigma\), \(\sigma=+,-\), denote the normal-ordered Virasoro
modes, \(M_0^\sigma\geq0\). Introduce a **second**, independent
isomorphic Fock space with modes \(Q_n^\sigma\), \(Q_0^\sigma\geq0\).
Operators in distinct factors and opposite chiralities commute. Each
copy obeys, on its finite-particle core,

\[
 [M_m^\sigma,M_n^\sigma]
 =(m-n)M_{m+n}^\sigma+K_m\delta_{m+n,0}I,
 \quad
 [Q_m^\sigma,Q_n^\sigma]
 =(m-n)Q_{m+n}^\sigma+K_m\delta_{m+n,0}I,
 \qquad K_m=\frac{m^3-m}{6}.                 \tag{H160.1}
\]

The full Hilbert space is \(\mathcal H_M\otimes\mathcal H_Q\).
\(\mathcal D=\mathcal D_M\odot\mathcal D_Q\) is the algebraic span of
finite-current-particle vectors, equivalently finite sums of joint
finite-energy vectors with the selected zero charges. It is dense and
invariant under every fixed Fourier mode in (H160.1), their products,
and adjoints. All identities below are identities on this same
\(\mathcal D\); a sharp Fourier cutoff is not substituted for the
full-mode Fock construction.

Define the auxiliary compensator and total chiral modes by

\[
 G_n^\sigma:=-Q_{-n}^\sigma,
 \qquad T_n^\sigma:=M_n^\sigma+G_n^\sigma
                    =M_n^\sigma-Q_{-n}^\sigma.       \tag{H160.2}
\]

This flips the orientation **inside the independent auxiliary
sector**. It is not a common unitary conjugation or scalar shift of
H139's fixed matter generators, so H150's no-go does not address it.

## 2. H160-T1: exact central cancellation on the common domain

For all integers \(m,n\) and each chirality,

\[
 \boxed{[G_m^\sigma,G_n^\sigma]
 =(m-n)G_{m+n}^\sigma-K_m\delta_{m+n,0}I,\qquad
 [T_m^\sigma,T_n^\sigma]
 =(m-n)T_{m+n}^\sigma.}                     \tag{H160.3}
\]

**Proof.** From (H160.1),

\[
 [Q_{-m}^\sigma,Q_{-n}^\sigma]
 =(n-m)Q_{-(m+n)}^\sigma-K_m\delta_{m+n,0}I.
\]

Replacing \(Q_{-(m+n)}^\sigma=-G_{m+n}^\sigma\) gives the first
identity in (H160.3). The cross-factor commutators vanish, and the
\(+K_m\) and \(-K_m\) terms cancel in the sum. \(\square\)

Now use exactly H139's shared spatial orientation:

\[
 \mathbb A_n=T_n^+,\quad
 \mathbb B_n=T_{-n}^-,\quad
 \mathbb H_n=\mathbb A_n+\mathbb B_n,\quad
 \mathbb D_n=\mathbb A_n-\mathbb B_n.        \tag{H160.4}
\]

The chiral copies commute, and reversing the minus label changes
\([\mathbb B_m,\mathbb B_n]\) to
\(-(m-n)\mathbb B_{m+n}\). Therefore

\[
 \boxed{[\mathbb D_m,\mathbb D_n]=(m-n)\mathbb D_{m+n},\quad
 [\mathbb H_m,\mathbb H_n]=(m-n)\mathbb D_{m+n},\quad
 [\mathbb D_m,\mathbb H_n]=(m-n)\mathbb H_{m+n}.}       \tag{H160.5}
\]

The matter mixed central term \((m^3-m)/3\) is opposed by the
auxiliary term \(-(m^3-m)/3\): at \(m=2\), \(+2-2=0\); at
\(m=3\), \(+8-8=0\). Equation (H160.5) proves cancellation for
**every** integer pair, not only those two checks. The adjoints also
match the real Fourier constraints:

\[
 (G_n^\sigma)^\dagger=G_{-n}^\sigma,
 \quad (\mathbb H_n)^\dagger=\mathbb H_{-n},
 \quad (\mathbb D_n)^\dagger=\mathbb D_{-n}
 \quad\text{on }\mathcal D.                         \tag{H160.6}
\]

The price is explicit: \(G_0^\sigma=-Q_0^\sigma\), so
\(T_0^\sigma=M_0^\sigma-Q_0^\sigma\). Keeping the matter factor in
its vacuum and taking auxiliary excitations to arbitrarily high
current energy sends \(T_0^\sigma\) to \(-\infty\). The total
normal zero mode is likewise unbounded below. This does not
contradict positivity of the tensor-product Hilbert *inner product*;
it means this is not a positive-energy Virasoro vacuum
representation in the new orientation.

## 3. H160-T2: the strong finite-particle kernel is zero

No nonzero \(\psi\in\mathcal D\) obeys
\(\mathbb H_n\psi=\mathbb D_n\psi=0\) for **every** integer \(n\).
More specifically, if the auxiliary \(+\) energy of \(\psi\) is
supported in \([0,E]\), then for every integer \(k>\max(E,1)\),

\[
 \boxed{\|T_{-k}^+\psi\|^2
 =\|M_{-k}^+\psi\|^2
 \geq\frac{k^3-k}{6}\|\psi\|^2.}             \tag{H160.7}
\]

**Proof.** \([Q_0^+,Q_k^+]=-kQ_k^+\). Since the auxiliary
\(Q_0^+\) spectrum is nonnegative, \(Q_k^+\psi=0\) when \(k>E\).
Consequently \(T_{-k}^+\psi=(M_{-k}^+-Q_k^+)\psi=M_{-k}^+\psi\).
The adjoint and (H160.1) give

\[
 \begin{aligned}
 \|M_{-k}^+\psi\|^2
 &=\|M_k^+\psi\|^2+
   2k\langle\psi,M_0^+\psi\rangle
   +\frac{k^3-k}{6}\|\psi\|^2 \\
 &\geq \frac{k^3-k}{6}\|\psi\|^2.
 \end{aligned}                                  \tag{H160.8}
\]

If both normal and spatial constraints annihilate \(\psi\), then
\(T_{-k}^+\psi=(\mathbb H_{-k}+\mathbb D_{-k})\psi/2=0\).
Equation (H160.7) forces \(\psi=0\). \(\square\)

This theorem concerns the algebraic finite-particle domain and
**strong all-mode** equations. It does not exclude a distributional
state in a rigged extension, a weak or half-algebra condition, a BRST
cohomology, or a different coupled operator representation. Such
spaces and maps must be defined before claiming a physical state.

## 4. H160-T3: an independent positive-energy vacuum sector cannot do this

Suppose an *independent* chiral compensator \(V_n\) commutes with the
matter modes, obeys a Virasoro relation with coefficient \(c_V\), and
is represented with \(V_n^\dagger=V_{-n}\) on a positive-definite
Hilbert space. If a nonzero normalized vacuum \(\Omega\) in the
common domain satisfies \(V_n\Omega=0\) for \(n>0\) and
\(V_0\Omega=0\), then \(c_V\geq0\). In particular, the required
\(c_V=-2\) cannot be supplied by such a sector.

Indeed, for \(n=2\),

\[
 \|V_{-2}\Omega\|^2
 =\langle\Omega|[V_2,V_{-2}]|\Omega\rangle
 =\langle\Omega|(4V_0+c_V I/2)|\Omega\rangle
 =c_V/2.                                           \tag{H160.9}
\]

Positivity forbids \(c_V=-2\). Our \(G_n=-Q_{-n}\) evades the
hypothesis precisely because \(G_n\Omega_Q\ne0\) for positive
\(n\ge2\), even though its underlying \(Q_n\) has a positive-energy
vacuum. An indefinite-metric ghost or a non-vacuum/cross-coupled
geometric sector is not ruled out by (H160.9).

## 5. Interpretation and remaining coupled gate

There is a known algebraic \(c=-2\) fermionic \((1,0)\) ghost system;
its existence is independent prior art. It is **not** the standard
\((2,-1)\) reparametrization \(bc\) ghost, whose chiral central charge
is \(-26\). Merely selecting a system with matching \(-2\) does not
derive its gauge origin or BRST operator for H86/H87's reduced ADM
constraints. If one *conditionally* imports the standard
two-dimensional reparametrization ghost and an independent chiral
geometric sector of charge \(c_g\), the bookkeeping is
\(2-26+c_g=0\), or \(c_g=24\) per chirality. This is a numerical
condition for that imported chiral model, not a conclusion about
four-dimensional gravitational degrees of freedom.

H154–H157 address a different **classical** periodic electric
normal-bracket trial through its tested perturbative orders. H160
does not quantize that trial or make H139's flat matter Fock regulator
and H113's constrained electric branch one common background. The
actual remaining test is to derive a gravitational and, if gauge
fixing requires it, ghost mode algebra **from one coupled action and
regulator**, including cross metric–matter commutators, Gauss,
normal–normal and spatial–spatial brackets on one domain, followed
by a nontrivial physical-state prescription. [Sources and checks](SOURCE_MAP.md).
