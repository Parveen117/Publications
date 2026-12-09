# QG-H191 — exact global shift and a finite-site local-closure obstruction

10 December 2026. H190 diagnosed a two-site *forward* regulator:
even a constant shift failed to preserve its constant-lapse
Hamiltonian. Here an antisymmetric derivative repairs that global
failure at three or more sites. It also exposes a separate,
stronger limit: with the declared pointwise local densities, no
nonzero finite skew derivative reproduces the continuum's
normal–normal bracket as a diagonal local shift. Both conclusions
hold exactly before a continuum limit and under Weyl quantization.
They concern this free Maxwell subsector and these densities, not
all discretizations or coupled quantum gravity.

## 1. Regulator and global transport

Let \(n\geq3\), \(a,p\in\mathbb R^n\) with
\(\{a_i,p_j\}=\delta_{ij}\). Choose a **nonzero real matrix**
\(K\) satisfying \(K^T=-K\) and \(K\mathbf1=0\). Put
\(y=Ka\), and for external smearings \(N,\xi\) define

\[
 H_i=\frac12(p_i^2+y_i^2),\qquad
 D_i=p_i y_i,\qquad
 H[N]=\sum_iN_iH_i,\quad D[\xi]=\sum_i\xi_iD_i.
                                                        \tag{H191.1}
\]

This is the flat-metric Maxwell kinetic/gradient **subtest** of
H170/H190. The skew derivative, pointwise product and unit weights
are declared regulator choices. The full transverse gravitational
Hamiltonian and Gauss constraint are absent.

For \(H_0=H[\mathbf1]\) and \(D_0=D[\mathbf1]=p^TKa\),

\[
 \boxed{\{D_0,H_0\}=0,\qquad
 (a(s),p(s))=(e^{sK}a(0),e^{sK}p(0)).}             \tag{H191.2}
\]

The flow is a complete continuous orthogonal transport on the
finite mode space. Since \(K\) commutes with \(e^{sK}\), both
\(\lVert p\rVert^2\) and \(\lVert Ka\rVert^2\) are invariant.
For a three-site periodic centered stencil,

\[
 K=\frac12\begin{pmatrix}
 0&1&-1\\-1&0&1\\1&-1&0
 \end{pmatrix},                                      \tag{H191.3}
\]

the generator is nonzero, unlike the periodic centered stencil on
two sites in H190. It rotates interpolated modes continuously; it
does not move one discrete site into another for arbitrary \(s\).
Thus H191.2 gives a **restricted global symmetry**, not a
finite-site representation of all spatial diffeomorphisms.

## 2. H191-T1: no diagonal local normal–normal bracket

For distinct sites, direct canonical differentiation yields

\[
 \boxed{\{H_i,H_j\}
 =K_{ij}(p_i y_j+p_j y_i).}                       \tag{H191.4}
\]

If \(K_{ij}\ne0\), rows \(i,j\) of \(K\) are linearly
independent: row \(i\) has a zero at column \(i\), while row
\(j\) has entry \(-K_{ij}\) there. Consequently the map
\(a\mapsto(y_i,y_j)\) is onto \(\mathbb R^2\). Choose
\(a\) with \(y_i=0,y_j=1\), and set \(p=e_i\).
At that ordinary phase-space point **every** \(D_k=0\), while
\(\{H_i,H_j\}=K_{ij}\ne0\). Therefore:

\[
 \boxed{\{H_i,H_j\}\ne \sum_k\xi_k(a,p)D_k}
                                                        \tag{H191.5}
\]

for any finite coefficients \(\xi_k\) defined at this point,
including coefficients depending on the fields. In particular no
smearing-only choice of the continuum-type local shift makes
\(\{H[N],H[M]\}=D[\xi(N,M)]\) for all \(N,M,a,p\).
The test isolates **normal–normal closure into the chosen local
shift densities**. It does not exclude different shift densities,
non-pointwise products, an enlarged nonlocal algebra, closure with
additional constraints, or special solution subspaces.

In H191.3 take \(i=1,j=2\), \(a=(0,2,2)\), and
\(p=(1,0,0)\). Then \(Ka=(0,1,-1)\), all \(D_k=0\), and
\(\{H_1,H_2\}=1/2\). Global symmetry H191.2 and local
failure H191.5 therefore occur in the **same nontrivial
regulator**. The obstruction is not merely H190's defective
forward shift.

## 3. H191-T2: exact quantum statement on one domain

On \(\mathscr H=L^2(\mathbb R^n,da)\), use
\(\mathscr D=\mathcal S(\mathbb R^n)\),
\(\widehat p_i=-i\hbar\partial_{a_i}\), and Weyl order all
quadratics. The global shift is
\(\widehat D_0=-i\hbar(Ka)\cdot\nabla_a\);
\(\operatorname{tr}K=0\), so

\[
 \big(e^{-is\widehat D_0/\hbar}\psi\big)(a)
       =\psi(e^{-sK}a)
                                                        \tag{H191.6}
\]

is unitary, preserves Schwartz, and commutes with
\(\widehat H_0\). The complete orthogonal flow gives a
self-adjoint generator with Schwartz as a core. Because every
displayed density is quadratic, its Weyl commutator is *exactly*
\(i\hbar\) times the Weyl quantization of its Poisson bracket:
all higher Moyal terms vanish. Hence

\[
 [\widehat D_0,\widehat H_0]=0,\qquad
 [\widehat H_i,\widehat H_j]
  =i\hbar K_{ij}\,
       \operatorname{Weyl}(p_i y_j+p_j y_i).
                                                        \tag{H191.7}
\]

These equalities hold on the common invariant domain
\(\mathscr D\); for \(K_{ij}\ne0\) the latter is a nonzero
operator. There is no Weyl-ordering anomaly in this
quadratic subtest. H191.5 is a classical obstruction, and the
quantum commutator preserves its diagnostic. We do **not**
infer a no-go for all operator-valued structure functions or all
quantization maps.

## 4. H191-T3: exact quadratic envelope, distinct from local constraints

The failure of the *diagonal local* shift does not prevent a
larger kinematic algebra from closing. Write
\(z=(a_1,\ldots,a_n,p_1,\ldots,p_n)\).
Every homogeneous quadratic \(Q_S=z^TSz/2\), \(S=S^T\),
belongs to a real vector space of dimension \(n(2n+1)\).
Its canonical Poisson bracket remains quadratic; the associated
linear Hamiltonian flows identify this space with the Lie algebra
\(\mathfrak{sp}(2n,\mathbb R)\). All H191.1 densities and
their iterated brackets lie inside it. Weyl quantization gives
its exact Lie-algebra commutator on \(\mathscr D\), without
an ordering central term.

This closure adds generators. At three sites let
\(B_{23}=\{H_2,H_3\}\). Directly,

\[
 \boxed{\{H_1,B_{23}\}
 =\frac14\big[y_1(y_3-y_2)+p_1(p_3-p_2)\big].}
                                                        \tag{H191.8}
\]

The coefficient of \(p_1p_3\) is nonzero, while every
\(H_i,D_i,B_{ij}=\{H_i,H_j\}\) has zero mixed second
derivative with respect to \(p_1,p_3\). Thus the nested
bracket lies outside their **constant-coefficient linear span**.
The full 21-dimensional quadratic space is an exact algebraic
envelope at three sites; we do not claim that the displayed
densities generate every element of it. New mixed-momentum
operators are not automatically local shift constraints or
gauge symmetries. This finite closure is not a solution of the
continuum Dirac algebra.

## 5. Gate and next construction

The skew centered regulator passes the global constant-shift
symmetry gate and fails the local normal–normal diagonal-shift
gate. The next substantive construction must change at least one
of the declared local ingredients, then check the complete
\(H\)–\(H\), \(D\)–\(H\), \(D\)–\(D\), and Gauss relations
on a shared coupled gravity/matter domain. The enlarged
quadratic algebra is not automatically the hypersurface
deformation constraint system. Neither a physical Dirac state nor
a new source/action law is established here.

[Sources, scope and exact verifier](SOURCE_MAP.md).
