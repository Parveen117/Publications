# QG-H163 — No normalizable strong state for the centerless auxiliary double

10 December 2026. H160 added an independent, reverse-oriented current
Fock copy to H139's two-flavor matter representation. Its total
\(H\)–\(D\) mode algebra has no central term on a common dense core,
yet H160 proved that the strong all-mode kernel is empty **on the
finite-particle core**. Here the result is extended to the completed
Hilbert space on the natural common closed-operator domain. In fact,
three chiral modes \(0,2,-2\) already have zero joint Hilbert kernel.
A diagonal entangled expression does solve the equations as a formal
algebraic-dual functional, but it has infinite Hilbert norm. Thus
central cancellation and normalizable strong physical states remain
logically separate gates in this explicit auxiliary model.

## 1. Operators and domain

Retain precisely H160's independent zero-charge two-current Fock
spaces \(\mathcal F_M^\sigma,\mathcal F_Q^\sigma\) for each chirality
\(\sigma=+,-\). For one plus chirality write \(\mathcal F\) for
either isomorphic positive-energy space and \(L_n\) for its
\(c=2\) Virasoro modes. Its energy grading is

\[
 \mathcal F=\bigoplus_{E=0}^\infty\mathcal F_E,
 \quad L_0|_{\mathcal F_E}=E I,
 \quad d_E:=\dim\mathcal F_E<\infty,
 \quad L_n\mathcal F_E\subset\mathcal F_{E-n}.         \tag{H163.1}
\]

Here \(\mathcal F_{E<0}=0\). \(d_E\) counts partitions of \(E\)
with two current colors, and in particular \(d_E\ge1\) for every
\(E\). The algebraic finite-energy space
\(\mathcal D_\mathrm{fin}=\bigoplus_E^{\rm alg}\mathcal F_E\)
is invariant under all \(L_n\). On the tensor core
\(\mathcal D_\mathrm{fin}\odot\mathcal D_\mathrm{fin}\), define

\[
 S_n=L_n\otimes I-I\otimes L_{-n},
 \qquad n\in\mathbb Z.                               \tag{H163.2}
\]

The auxiliary operator in (H163.2) is H160's
\(G_n=-Q_{-n}\). Since \(S_n^\dagger\) extends \(S_{-n}\) on the
dense core, each \(S_n\) is closable. Write \(\overline S_n\) for
its closure, and declare the common strong domain for the finite
gate to be

\[
 \mathcal C_{0,\pm2}:=
 \bigcap_{n\in\{0,2,-2\}}\operatorname{Dom}(\overline S_n).
                                                        \tag{H163.3}
\]

The full H160 Hilbert space is the plus tensor pair above together
with the spectator minus tensor pair. Its \(\mathbb H_n,\mathbb D_n\)
are defined on a common graph domain of the constituent
\(T_n^+=S_n\otimes I_\mathrm{spectator}\) and
\(T_{-n}^-\). Their algebraic identity
\(T_n^+=(\mathbb H_n+\mathbb D_n)/2\) then holds on that declared
domain. The theorem does not silently infer it from intersections
of unrelated operator closures.

## 2. H163-T1: the three-mode Hilbert kernel vanishes

On the natural common domain (H163.3),

\[
 \boxed{\ker\overline S_0\cap
        \ker\overline S_2\cap
        \ker\overline S_{-2}=\{0\}.}                 \tag{H163.4}
\]

Consequently there is no nonzero normalizable vector on H160's
declared common graph domain strongly annihilated by
\(\mathbb H_n,\mathbb D_n\) for \(n=0,2,-2\), and hence none
annihilated by **all** their modes.

**Proof.** Choose the normalized two-current occupation basis
\(e_{E,j}\), \(1\le j\le d_E\), on each factor. With fixed zero
charges, \(J_{-r}=\sqrt r\,a_r^\dagger\) and
\(J_r=\sqrt r\,a_r\), \(r>0\); consequently every \(L_n\) has
real matrix entries in this basis and
\(L_{-n}^{\mathsf T}=L_n\). A vector
\(\psi\in\mathcal F\otimes\mathcal F\) corresponds to a
Hilbert–Schmidt matrix/operator \(K\), with entries its tensor
coefficients, and

\[
 \|K\|_{\rm HS}^2=\|\psi\|^2,\qquad
 S_n\psi=0\quad\Longrightarrow\quad
 L_nK=KL_n\quad\text{entrywise}.                \tag{H163.5}
\]

For a vector in the domain of \(\overline S_n\), the implication
still follows by taking each finite-energy matrix coefficient of
an approximating core sequence. The source and target level spaces
in each such coefficient are finite dimensional and \(L_n\) shifts
energy by exactly \(n\), so these coefficients pass to the graph
limit without an unbounded infinite sum.

Assume \(\psi\) lies in the three kernels and is nonzero. The
\(n=0\) equation makes \(K=\bigoplus_{E\ge0}K_E\) block diagonal,
with \(\sum_E\|K_E\|_{\rm HS}^2<\infty\). The \(n=\pm2\)
equations give \([L_{\pm2},K]=0\) on the finite-energy core.
Taking adjoints of both equations gives the same commutation for
\(K^\dagger\); block diagonality ensures it and \(K\) preserve the
core. Thus the positive trace-class operator

\[
 A:=K^\dagger K\ne0
 \quad\text{commutes with }L_0,L_2,L_{-2}
 \text{ on }\mathcal D_\mathrm{fin}.             \tag{H163.6}
\]

As a nonzero positive compact operator, \(A\) has an eigenvalue
\(\lambda>0\) with finite-dimensional eigenspace \(W\). Since
\(A\) is block diagonal, the spectral projection onto each
\(\mathcal F_E\) maps \(W\) into \(W\). Orthogonality and finite
dimension imply \(W\) has support in only finitely many levels;
therefore \(W\subset\mathcal D_\mathrm{fin}\). Equation (H163.6)
makes \(W\) invariant under \(L_0,L_2,L_{-2}\).

The trace of a commutator of endomorphisms on finite-dimensional
\(W\) must vanish. But H139.4 at \(m=2,n=-2\) gives

\[
 0=\operatorname{tr}_W[L_2,L_{-2}]
  =4\operatorname{tr}_W L_0+\dim W>0,             \tag{H163.7}
\]

because \(L_0\ge0\) and \(c=2\) supplies the positive unit
central term. Contradiction. This proof does **not** assume the
two-current Fock representation is irreducible under Virasoro;
its finite-dimensional spectral eigenspace argument covers any
reducible multiplicities. \(\square\)

For the full plus/minus tensor space, expand a proposed vector in
an orthonormal basis of the spectator minus sector. Each partial
coefficient obeys the plus three-mode equations by the graph
closure and bounded partial inner product. At least one coefficient
of a nonzero vector would contradict (H163.4).

## 3. H163-T2: a formal diagonal solution and its norm

In the algebraic anti-dual of the finite-energy tensor core,
consider the diagonal expression

\[
 \boxed{\lvert\mathfrak I\rangle
 :=\sum_{E=0}^{\infty}\sum_{j=1}^{d_E}
       e_{E,j}^{(M)}\otimes e_{E,j}^{(Q)}.}       \tag{H163.8}
\]

It pairs with each finite-energy test vector by a finite sum.
Its coefficient matrix is the identity, so for **every** integer
\(n\), \(L_nI-IL_n=0\). Equivalently
\(S_n\lvert\mathfrak I\rangle=0\) in finite-energy matrix
elements, or in the algebraic-dual action defined by the adjoint
on test vectors. However,

\[
 \boxed{\|\mathfrak I\|^2
 =\sum_{E=0}^\infty d_E=\infty.}               \tag{H163.9}
\]

Thus it is a distributional, Ishibashi-like gluing solution, **not**
a Hilbert vector. Its analogue for both chiralities is the formal
tensor product of the two diagonal sums, solving H160's
\(\mathbb H_n\) and \(\mathbb D_n\) in the same algebraic-dual
sense, again with infinite norm. This is a representation-theoretic
analogy, not a constructed physical boundary or gravitational state.

For an explicit finite-norm regularization at one chirality, put
\(0<q<1\) and

\[
 |\mathfrak I_q\rangle
 =\sum_{E,j}q^E e_{E,j}^{(M)}\otimes e_{E,j}^{(Q)},
 \quad
 \|\mathfrak I_q\|^2
 =\sum_E d_Eq^{2E}
 =\prod_{r=1}^{\infty}(1-q^{2r})^{-2}<\infty.
                                                        \tag{H163.10}
\]

For fixed finite-energy basis indices \(i,j\), testing against
\(S_{-n}(e_i\otimes e_j)\) gives the weak \(S_n\) coefficient
\((q^{E_j}-q^{E_i})(L_n)_{ij}\), which tends to zero as
\(q\uparrow1\). Simultaneously the norm diverges; the normalized
\(|\mathfrak I_q\rangle/\|\mathfrak I_q\|\) converges weakly to
zero in Hilbert space. Entrywise convergence of the unnormalized
constraint equations must not be described as a normalizable
physical-state limit.

## 4. Exact boundary of the result

H163 strengthens H160's finite-particle strong-kernel theorem to
normalizable vectors in a specified common graph domain, and
locates an explicit algebraic-dual solution beyond that domain.
The diagonal gluing construction and its infinite norm have
boundary-CFT prior art; no general novelty claim attaches to that
mechanism. The native geometry and its metric–matter cross
commutators have still not been quantized here. The result says
nothing about BRST cohomology, a weak constraint prescription,
distributional physical inner products, or the H113/H154–H158
classical electric branch. The next coupled gate is to derive a
geometry/ghost sector and its physical inner product from one
action and regulator, then repeat all constraint and state tests
on the *same* domain. [Sources and checks](SOURCE_MAP.md).
