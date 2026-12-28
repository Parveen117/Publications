# QG-H150 — A two-mode quantum obstruction and a bounded repair target

9 December 2026. H149 supplies an exact classical vacuum spacetime
with nontrivial transverse holonomy. H139, on a **different flat
periodic matter Fock regulator**, has a central term in the mixed
quantum constraint bracket. This chapter asks precisely whether
moving the zero of the matter modes or applying one common unitary
frame change can remove that term. Two exact modes give a negative
answer. H113 then supplies a bounded, first-order **classical**
geometry-momentum repair target beyond H140's failed one-term
candidate. The three settings are not silently identified with a
single quantum spacetime.

## 1. Typed flat quantum matter domain

Use exactly H139's full two-flavor positive-energy Fock current
representation, finite-particle common invariant domain
\(\mathcal D\), and Fourier/mode normalization. Its matter
generators \(\mathsf D_n,\mathsf H_n\) obey, on \(\mathcal D\),

\[
 [\mathsf D_m,\mathsf H_n]
 =(m-n)\mathsf H_{m+n}
 +C_m\delta_{m+n,0}I,\qquad
 C_m=\frac{m^3-m}{3}.                          \tag{H150.1}
\]

The full-mode identity holds on the declared Fock domain, not at
a sharp finite Fourier truncation. A classical balanced Maxwell
packet may set one polarization's classical current to zero while
its independent Fock vacuum fluctuations still contribute to
\(C_m\) (H139 §3).

## 2. H150-T1: scalar zero shifts cannot remove the cocycle

Allow arbitrary complex scalar sequences \(h_n,d_n\) and set
\(\mathsf H'_n=\mathsf H_n+h_nI\) and
\(\mathsf D'_n=\mathsf D_n+d_nI\). Their commutator has the
**exact** defect relative to the same centerless mixed bracket:

\[
 \boxed{[\mathsf D'_m,\mathsf H'_n]
 -(m-n)\mathsf H'_{m+n}
 =\left[C_m\delta_{m+n,0}-(m-n)h_{m+n}\right]I.}
                                                   \tag{H150.2}
\]

**Proof.** Scalars commute with every operator; substitute
\(\mathsf H_{m+n}=\mathsf H'_{m+n}-h_{m+n}I\) into H150.1.
The \(d_n\) shifts do not appear. \(\square\)

At \(n=-m\), setting the central defect to zero requires
\(h_0=C_m/(2m)=(m^2-1)/6\). The first two decisive modes demand

\[
 m=2:\ h_0=\frac12,\qquad
 m=3:\ h_0=\frac43.                         \tag{H150.3}
\]

They are incompatible. If \(h_0=1/2\) cancels the mode-2 defect,
the mode-3 defect is still
\(C_3-6h_0=8-3=5\) times \(I\). Hence no scalar
re-zeroing of these **fixed matter generators** makes every
mixed bracket centerless. The two-mode witness says the cubic
term in H150.1 is not a scalar coboundary in this mode basis.
It neither excludes operator-valued corrections nor claims
the full gravitational generator must have this same central
term.

There is an independent strong-state consequence: if
\(\psi\in\mathcal D\) obeys
\(\mathsf D_2\psi=\mathsf H_{-2}\psi
=\mathsf H_0\psi=0\), then

\[
 0=[\mathsf D_2,\mathsf H_{-2}]\psi
 =(4\mathsf H_0+2I)\psi=2\psi,
 \quad\text{so }\psi=0.                       \tag{H150.4}
\]

The assertion is about all **bare matter** constraints strongly
annihilating one vector on this domain; half-algebra/weak
constraint prescriptions and joint gravity–matter states are
separate questions.

## 3. H150-T2: common unitary frame changes preserve the return

For an arbitrary fixed unitary \(U\) on the Fock Hilbert space,
put \(\mathcal D_U=U\mathcal D\) and
\(\mathsf H_n^U=U\mathsf H_nU^{-1}\),
\(\mathsf D_n^U=U\mathsf D_nU^{-1}\) on this transported domain.
Conjugating H150.1 gives

\[
 [\mathsf D_m^U,\mathsf H_n^U]
 =(m-n)\mathsf H_{m+n}^U
 +C_m\delta_{m+n,0}I.                     \tag{H150.5}
\]

The identity operator and its coefficient are unchanged. The
classical H149 loop \(\zeta=e^{3i/10}\) can be inserted as an
**external scalar label** or a common unitary phase on this
separate Fock representation; neither operation alters H150.5.
This is a type check, not a quantization of H149's nonperiodic
vacuum chart. An *added* operator-valued geometry–matter term
with new brackets, or an altered representation, is
outside this proposition and must be constructed and tested.

There is a slightly stronger **passive holonomy** version. Let
\(Z\) be a bounded unitary in the commutant of all H139 matter
modes, and let every \(f_n(Z),g_n(Z)\) be a bounded function of
that one \(Z\), preserving the common domain. These functions
commute with each other and with the matter modes. Replacing
\(\mathsf H_n\mapsto\mathsf H_n+f_n(Z)\) and
\(\mathsf D_n\mapsto\mathsf D_n+g_n(Z)\) gives exactly H150.2
with \(h_{m+n}I\) replaced by \(f_{m+n}(Z)\). Mode 2 forces
\(f_0(Z)=I/2\); mode 3 forces \(f_0(Z)=4I/3\) on any nonzero
common domain. This is impossible. Merely making a
**commuting spectator** holonomy operator-valued therefore does
not repair the cocycle; genuine new cross brackets or a changed
representation remain outside the test.

## 4. H150-T3: an explicit first-order classical repair target

H140 tested only \(H_0-a\int NA^{-1/2}\mathfrak S[A]\) and
found an unavoidable H–H cross functional on an admitted
constrained periodic electric datum. H113.2–7 already contains a
**more structured** branch trial. In the common marked normalization
assumed by H140, put \(a_2=2a_1\ne0\), choose H113's fixed
\(\gamma_0\ne0\), and \(b=-2/(3\gamma_0)\). Extend H113's
classical Einstein–Maxwell constraints to two polarizations,
with the second *classical* pair zero on the selected smooth
periodic electric family. Define

\[
 \begin{split}
 H_{\rm trial}^{(2)}[N]=H_0^{(2)}[N]
  &-a_2\int NA^{-1/2}\mathfrak S[A]\,dx\\
  &+a_2b\int NA^{-1/2}W_1[A,\Gamma]\,dx\\
  &+a_2\int NA^{-1/2}T_3[A,\Gamma]\,dx,\\
 T_3&=\frac{A}{24\gamma_0}
       \left(\frac{\Gamma}{A}-\gamma_0\right)^3,
 \qquad \Gamma=\{A,H_0^{(2)}[1]\}.
 \end{split}                                    \tag{H150.6}
\]

The initial data and perturbation are exactly H113.1 and H113.8,
including positivity for sufficiently small \(|a_2|\); the
second classical pair is zero there. For **every smooth periodic**
smearing pair \(N,M\), H113's exact functionals give

\[
 \boxed{\mathcal E_S-b\mathcal E_1-\mathcal E_3=0,}
                                                   \tag{H150.7}
\]

so the order-\(a_2\) classical H–H cross residual of this
declared branch trial is zero. The adjusted first electric momentum
restores the corrected constraints pointwise; its effect on this
bracket is \(O(a_2^2)\). Because \(W_1,T_3\) transform as
homogeneous spatial tensors on this branch, they introduce no
extra inhomogeneous response to H109's **kinematic** projective
mixed matching at \(a_2\). This is a consistent bounded
candidate after H140's one-term failure, **not** a cancellation
of H150.1 in a common quantum representation.

The fixed \(\gamma_0\) must remain a declared branch label;
replacing it by a variable average would add variation terms.
Away from the periodic constrained electric family,
at \(O(a_2^2)\), and in the full quantum geometry–matter
operator domain, the D–H, H–H, D–D and Gauss gates are open.
H149's local vacuum loop is neither H113's periodic electric
datum nor H139's flat current Fock chart. [Source map](SOURCE_MAP.md).
