# QG-H190 — A two-site constraint-algebra obstruction with a spin operator

10 December 2026. H178 supplies centerless finite-cell transverse
kinematics, H180 solves a homogeneous quantum constraint, and H170
shows that spatial derivatives and transverse shear are needed for
the selected spin loop. A first spatial regulator should put its
normal and shift constraints and a spin reading on one domain.
This note tests the simplest **periodic two-site forward-difference
regulator** in H170's Maxwell subsector. Its normal–normal bracket
closes accidentally, but its constant-shift/constant-lapse bracket
fails already classically and gives an exact nonzero quantum
commutator on one Schwartz core. A leading transverse spin operator
is independently well-defined on that same core. The obstruction
belongs to this naive regulator; it is not a no-go for every lattice
or the coupled continuum Einstein–Maxwell theory.

## 1. Declared finite regulator and common quantum domain

Take two marked sites \(i=1,2\), unit spacing, periodic forward
difference \(\Delta a_1=a_2-a_1=d\),
\(\Delta a_2=a_1-a_2=-d\). Freeze the metric only in the
Maxwell bracket subtest to \(A=G=I\), and set \(e^2=1\).
For independent transverse Maxwell coordinate/momentum pairs
\(\{a_i,p_j\}=\delta_{ij}\), specialize H87/H170's densities to

\[
 H_1=\tfrac12(p_1^2+d^2),\quad
 H_2=\tfrac12(p_2^2+d^2),\quad
 D_1=p_1d,\quad D_2=-p_2d,\qquad
 H[N]=N_1H_1+N_2H_2,\quad D[\xi]=\xi_1D_1+\xi_2D_2.
                                                        \tag{H190.1}
\]

Here \(D[1]=d(p_1-p_2)\) is the **chosen naive forward-shift
generator**, not an actual continuous translation of a two-site
circle. Smearings \(N_i,\xi_i\) are real external labels.

For a separate tangent control of H170's transverse shape, put
\(K=\operatorname{diag}(1,-1)\),
\(L=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\), and at
each site expand near the flat vacuum

\[
 G_i=I+\varepsilon(q_{K i}K+q_{L i}L)+O(\varepsilon^2),
 \qquad P_i^{\rm tf}=\tfrac\varepsilon2
                 (p_{K i}K+p_{L i}L)+O(\varepsilon^2).
                                                        \tag{H190.2}
\]

The coefficient of \(\varepsilon^2\) in H170's canonical one-form
is \(\sum_i(p_{K i}dq_{K i}+p_{L i}dq_{L i})\), so these are
canonical **tangent** pairs. Around the zero-momentum flat
background, H174/H187's signed curvature has the first nonzero
two-site coefficient

\[
 \boxed{f^{(2)}_1
   =\kappa\,[p_{K1}(q_{L2}-q_{L1})
                 -p_{L1}(q_{K2}-q_{K1})].}           \tag{H190.3}
\]

It is quadratic in independent shape variations; the strictly
linearized spin is zero. This tangent approximation is not a
global positive-SPD metric Hilbert space.

Quantize on
\[
 \mathscr H=L^2(\mathbb R^4_{q_K,q_L}
                         \times\mathbb R^2_{a_1,a_2},d^6q),
 \qquad \mathscr D=\mathcal S(\mathbb R^6),
 \qquad \widehat p=-i\hbar\partial_q.             \tag{H190.4}
\]

Use Weyl ordering for every quadratic polynomial. All the
displayed operators and their commutators map the common dense
Schwartz space \(\mathscr D\) into itself. In H190.3 the conjugate
shape momentum always multiplies a **different** shape component,
so each product is already symmetric:
\[
 \widehat f^{(2)}_1
 =\kappa[(q_{L2}-q_{L1})\widehat p_{K1}
           -(q_{K2}-q_{K1})\widehat p_{L1}].       \tag{H190.5}
\]

Its linear, divergence-free vector field generates a complete
measure-preserving rotation of \((q_{K1},q_{L1})\) around the fixed
site-2 shape. Thus it has a self-adjoint closure with Schwartz as
an invariant core. It is nonzero, for example on a product Gaussian
its image contains
\(i\hbar\kappa(q_{L2}q_{K1}-q_{K2}q_{L1})\psi\).
This is a kinematic **leading spin** representation, not a
holonomy/Dirac operator for the nonlinear coupled theory.

## 2. H190-T1: normal–normal closure and shift failure

Put \(C=N_1M_2-M_1N_2\). A direct canonical calculation gives

\[
 \boxed{\{H[N],H[M]\}=C\,d(p_1+p_2)=D[(C,-C)].}
                                                        \tag{H190.6}
\]

Indeed the forward-difference lattice version of the continuum
shift \(\xi_i=N_i\Delta M_i-M_i\Delta N_i\) is
\((\xi_1,\xi_2)=(C,-C)\). The equality is an accident of
two-site periodicity and does **not** establish a constraint
algebra. For constant lapse and the naive constant shift,

\[
 \boxed{\{D[1],H[1]\}
   =-(p_1-p_2)^2+4d^2\ne0.}                     \tag{H190.7}
\]

The continuum H170/H87 relation would have
\(\{D[1],H[1]\}=H[\partial_x1]=0\). Already the finite
forward shift is not a symmetry of this finite Hamiltonian.
The two-site pointwise function algebra has no nonzero
derivations: for its idempotents \(e_i^2=e_i\), Leibniz requires
\(\delta e_i=2e_i\delta e_i\), hence \(\delta e_i=0\).
The forward difference is nonzero and fails Leibniz, e.g.
\((\Delta a^2)_1-2a_1(\Delta a)_1=d^2\). This structural
failure explains why a continuum-type shift need not preserve
the finite Hamiltonian.

A second two-site control is the periodic centered difference:
\(\Delta_{\rm cen}a_i=(a_{i+1}-a_{i-1})/2=0\) because the two
neighbors coincide modulo two. More generally, a real
two-by-two derivative matrix that is skew-adjoint in the uniform
counting measure and annihilates constants must vanish: it has
the form \(\left(\begin{smallmatrix}0&r\\-r&0\end{smallmatrix}\right)\),
whose row sums force \(r=0\). A nonzero skew-adjoint periodic
derivative requires more than two sites or a different
state/inner-product construction. This does not alter the
explicit forward-difference obstruction above.

Weyl quantization of quadratic polynomials has an **exact**
commutator equal to \(i\hbar\) times their Poisson bracket on
\(\mathscr D\), because all higher Moyal derivatives vanish.
For H190.1, the precise operator statements are

\[
 \boxed{[\widehat H[N],\widehat H[M]]
   =i\hbar C\,\widehat d(\widehat p_1+\widehat p_2),
 \quad
 [\widehat D[1],\widehat H[1]]
   =i\hbar[-(\widehat p_1-\widehat p_2)^2
                       +4\widehat d^2]\ne0.}     \tag{H190.8}
\]

Here \(\widehat D[1]=\tfrac12[\widehat d
 (\widehat p_1-\widehat p_2)
 +(\widehat p_1-\widehat p_2)\widehat d]\);
\(\widehat d\) commutes with \(\widehat p_1+\widehat p_2\).
For a Gaussian in \(a_1,a_2\), the right-hand residual has
value \(-2\hbar^2\psi(0,0)\) at \(a_1=a_2=0\), so it is a
nonzero operator on the common core. There is no ordering
central term to tune away: the obstruction is already in
H190.7's classical finite difference.

## 3. Exact boundary of the test

The Maxwell algebra subtest freezes \(A,G\) and omits the
gravitational/matter cross terms; it is a **diagnostic subtest of
this chosen regulator**, not a representation of full H170
dynamics. H190.5
shows only that the leading shape spin can coexist as an
operator on the chosen finite tangent core. It does not
repair H190.8, supply a positive-metric full-cone spin
operator, impose H170's exact constraints, or produce a
physical state. More sophisticated difference, interpolation,
noncommutative or continuum-limit constructions may have
different algebras. A next coupled test must specify full
sitewise \(A,G,P\), Maxwell ordering, a spatial transport
map and a common graph domain, then verify \(H\)–\(H\),
\(D\)–\(H\), \(D\)–\(D\) and Gauss relations **together**.
[Sources and exact checks](SOURCE_MAP.md).
