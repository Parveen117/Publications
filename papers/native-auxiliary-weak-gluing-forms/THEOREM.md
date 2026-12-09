# QG-H169 — Positive algebraic gluing forms are possible but not selected

10 December 2026. H160's auxiliary Fock double cancels the selected
mixed central term, and H163 shows that even three strong constraints
have no nonzero normalizable Hilbert vector. H164 also shows that a
natural heat-damped diagonal path fails the constraints in Hilbert
norm. The formal diagonal
solution nevertheless lies in the dual of a finite-energy test
space. Here it is used to construct **explicit positive forms on
distributional solutions** which annihilate every H160 mode and
respect the selected compact polarization-rotation observable.
Different forms pass these same tests and agree on the vacuum. Thus
the constraints and that symmetry do not select a physical inner
product. No native geometric sector, group average over the
constraint group, or full refined-algebraic quantization is claimed.

## 1. Test topology, constraints and diagonal functionals

Let \(\mathcal H\) be H160's tensor product of the independent
two-current, two-chirality matter and auxiliary Fock spaces, all
current zero charges fixed to zero. Its algebraic finite-energy
core is

\[
 \Phi=\bigoplus_{E=0}^\infty{}^{\rm alg}\mathcal H_E,
 \qquad\dim\mathcal H_E<\infty,                  \tag{H169.1}
\]

graded by the sum of the four positive underlying Fock energies.
Give \(\Phi\) the locally convex direct-sum topology, equivalently
the strict inductive-limit topology of its finite-dimensional
cutoffs \(\Phi_{\le R}\). The H160 modes
\(T_n^\pm=M_n^\pm-Q_{-n}^\pm\) and
\(\mathbb H_n,\mathbb D_n\) map finite-energy subspaces into
finite-energy subspaces, hence act continuously on \(\Phi\).
Use the continuous linear dual \(\Phi'\) with the weak-* topology;
the Hilbert pairing is linear in the finite test ket.
Its elements can have infinite coefficient arrays. Every
functional below pairs with a vector in \(\Phi\) by a finite sum.

In each current occupation basis, H163's formal diagonal
\(\mathfrak I\) pairs matching matter and auxiliary basis vectors
in **both** chiralities. Its functional
\(F_{\mathrm{diag}}(\phi)=\langle\mathfrak I,\phi\rangle\)
is continuous on \(\Phi\) and
\(F_{\mathrm{diag}}(\mathbb H_n\phi)
=F_{\mathrm{diag}}(\mathbb D_n\phi)=0\) for every
\(n\in\mathbb Z\). The later symbol \(F_0\) denotes the zero
Fourier coefficient of the rotated family.

Let \(U_\theta\), \(\theta\in\mathbb R/2\pi\mathbb Z\), implement
the **same constant** \(SO(2)\) rotation of the two flavor labels
on both matter chiralities, leaving the auxiliary factor fixed.
Since the modes \(M_n^\pm\) sum their two quadratic flavors,

\[
 [U_\theta,\mathbb H_n]=[U_\theta,\mathbb D_n]=0,
 \qquad U_\theta|0\rangle=|0\rangle.          \tag{H169.2}
\]

Set \(\mathfrak I_\theta=U_\theta\mathfrak I\) in the dual and
\(F_\theta(\phi)=\langle\mathfrak I_\theta,\phi\rangle\).
For each fixed \(\phi\in\Phi\), \(F_\theta(\phi)\) is a finite
trigonometric polynomial. Every \(F_\theta\) is a continuous
constraint-annihilating functional, since (H169.2) transports the
formal diagonal solution.

## 2. H169-T1: a family of positive, rotation-covariant forms

Write the Fourier functionals

\[
 F_k(\phi):=\int_0^{2\pi}
 \frac{d\theta}{2\pi}e^{-ik\theta}F_\theta(\phi),
 \qquad k\in\mathbb Z.                         \tag{H169.3}
\]

For each finite-energy \(\phi\), only finitely many \(F_k(\phi)\)
are nonzero. Choose any finite positive weights
\(0<w_k<\infty\) with \(w_0=1\). Define an antilinear map
\(\eta_w:\Phi\to\Phi'\) by

\[
 \boxed{\eta_w(\phi)[\psi]
 =\sum_{k\in\mathbb Z}w_k
       \overline{F_k(\phi)}F_k(\psi).}          \tag{H169.4}
\]

The sum has finite support for each input \(\phi\), so its output
is a continuous functional of \(\psi\). It is positive and
Hermitian:

\[
 \eta_w(\phi)[\phi]=\sum_k w_k|F_k(\phi)|^2\ge0,
 \qquad
 \eta_w(\phi)[\psi]
 =\overline{\eta_w(\psi)[\phi]}.              \tag{H169.5}
\]

For **all** integers \(n\) and both slots,

\[
 \eta_w(\phi)[\mathbb H_n\psi]
 =\eta_w(\phi)[\mathbb D_n\psi]=0,
 \qquad
 \eta_w(\mathbb H_n\phi)[\psi]
 =\eta_w(\mathbb D_n\phi)[\psi]=0.           \tag{H169.6}
\]

This follows because each \(F_\theta\), hence every Fourier
component \(F_k\), annihilates the modes on \(\Phi\). In
particular \(\eta_w(\phi)\) is an algebraic-dual solution, not a
vector in H163's kinematical Hilbert space.

The normalized full Fock vacuum \(\Omega\) has
\(F_\theta(\Omega)=1\), so

\[
 \eta_w(\Omega)[\Omega]=w_0=1.           \tag{H169.7}
\]

The quotient \(\Phi/\ker\eta_w\), completed in (H169.4), is a
nonzero positive Hilbert space, concretely the closure of
\(\phi\mapsto(\sqrt{w_k}F_k(\phi))_{k\in\mathbb Z}\) in
\(\ell^2(\mathbb Z)\). It is a **selected auxiliary-model weak
completion**. Its topology and norm are new input, not a limit of
H160's Fock norm.

The flavor rotation acts on these Fourier components by

\[
 F_\theta(U_\alpha\phi)=F_{\theta-\alpha}(\phi),
 \qquad F_k(U_\alpha\phi)=e^{-ik\alpha}F_k(\phi).
                                                        \tag{H169.8}
\]

Consequently \(U_\alpha\) descends to a unitary on the quotient
for every \(w\), and the form has the selected observable
intertwining identity

\[
 \eta_w(U_\alpha\phi)[\psi]
 =\eta_w(\phi)[U_\alpha^\dagger\psi].      \tag{H169.9}
\]

## 3. H169-T2: positivity and vacuum normalization do not fix the norm

Let \(e_y=J_{-1}^{+,y}|0\rangle\) and
\(e_z=J_{-1}^{+,z}|0\rangle\) be normalized level-one plus
matter/auxiliary vectors, with all other factors in their vacua.
Fix the rotation convention
\(U_\theta e_y=\cos\theta\,e_y+\sin\theta\,e_z\), and take

\[
 \phi_1=e_y^{(M)}\otimes e_y^{(Q)}
       +i e_z^{(M)}\otimes e_y^{(Q)}
 \quad(\text{minus sectors in their vacua}).        \tag{H169.10}
\]

Directly from the diagonal pairing,
\(F_\theta(\phi_1)=\cos\theta+i\sin\theta=e^{i\theta}\).
Thus \(F_1(\phi_1)=1\), every other Fourier component vanishes,
and

\[
 \boxed{\eta_w(\phi_1)[\phi_1]=w_1,
 \qquad\eta_w(\Omega)[\Omega]=1.}          \tag{H169.11}
\]

Two sequences with \(w_0=1\) and different \(w_1>0\) therefore
give distinct positive forms on the same test states, satisfying
all the same constraint and rotation checks and the same vacuum
normalization. For instance \(w_k=1\) for all \(k\) versus
\(w_{\pm1}=2\) and \(w_k=1\) otherwise distinguish the norm of
\(\phi_1\)'s **squared** norm by a factor of two (its norm by
\(\sqrt2\)). This is an exact finite-level
witness to **nonselection**, not a claim that the resulting abstract
Hilbert spaces are inequivalent under every possible isomorphism.

## 4. H169-T3: an exact full-commutant obstruction

The chosen diagonal orbit rotates both matter chiralities together.
Let \(\phi_+\) be (H169.10), and let \(\phi_-\) be the identical
level-one construction in the minus chirality, with all other
factors in their vacua. Both have
\(F_\theta(\phi_\pm)=e^{i\theta}\). Hence
\(\chi=\phi_+-\phi_-\) has \(F_k(\chi)=0\) for every \(k\)
and is null in every form (H169.4).

Now rotate the two flavors **only in the matter plus chirality**
by \(V_\alpha\), leaving the other three factors fixed. It is
unitary on the original Fock space and commutes with every
\(\mathbb H_n,\mathbb D_n\), because their current quadratic sums
are separately flavor invariant. But

\[
 F_\theta(V_\alpha\chi)
 =(e^{-i\alpha}-1)e^{i\theta},\qquad
 \eta_w(V_\alpha\chi)[V_\alpha\chi]
 =w_1|e^{-i\alpha}-1|^2>0
 \quad(\alpha\not\equiv0\pmod{2\pi}).            \tag{H169.12}
\]

Thus the null space of (H169.4) is not preserved by this
**full-commutant observable**. The forms do not descend that
observable and do not satisfy a full refined-algebraic
quantization intertwining condition, despite passing all the
declared H/D and joint-rotation tests. One could enlarge the
averaging family, but that would be another input to audit, not
a physical selection by these constraints. \(\square\)

## 5. Scope of the word “rigging”

Equation (H169.4) has the stated positivity, symmetry, constraint
annihilation, topology, and selected \(SO(2)\) observable covariance.
H169-T3 shows that it **fails** covariance under one explicit
observable in the full constraint commutant. It was not obtained by
a convergent average over a gauge
group, a path-integral measure, or BRST cohomology. The
two-dimensional Virasoro-type mode algebra here is an auxiliary
flat-regulator construction; H86/H87's metric variables, Gauss law,
field-dependent structure functions, and coupled physical
observables remain separate. Thus these forms demonstrate the
mathematical availability and nonuniqueness of weak completions;
they do not select a physical inner product for quantum gravity.
[Sources and checks](SOURCE_MAP.md).
