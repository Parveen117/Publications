# QG-H89 — The chiral balance has a nonzero quantum mode algebra

8 December 2026. H87's source-free Maxwell null balance is a stable
**classical** condition \(s_\sigma=e^2\pi-\sigma\alpha'=0\).
H88 supplies an exactly evolving Einstein–Maxwell example of it.
This packet examines a tempting quantum step: declaring every
balance reading an operator that annihilates the physical vacuum.
On a finite periodic regulator the nonzero mode readings are
second-class and obey a central canonical algebra. They cannot
all annihilate one nonzero vector in an unreduced canonical
representation. Correct classical reduction retains a genuine
chiral canonical pair per mode, which admits an ordinary oscillator
quantization. This is a scoped Maxwell-sector quantum gate inside
the admitted coupled chart, not an anomaly computation for the
full gravitational constraints.

## 1. H89-T1: classical stability does not mean first-class balance

On a periodic x-line of length \(L\), retain H87's independent
canonical pair \(\{\alpha(x),\pi(y)\}=\delta_L(x-y)\) and
\(e^2>0\). For either orientation \(\sigma=\pm1\), define
\[
s_\sigma(x)=e^2\pi(x)-\sigma\alpha'(x),\qquad
S_\sigma[f]=\int_0^L f(x)s_\sigma(x)\,dx.              \tag{H89.1}
\]
For smooth real periodic smearing functions,
\[
\boxed{\{S_\sigma[f],S_\sigma[g]\}
=\sigma e^2\int_0^L(f'g-fg')dx
=2\sigma e^2\int_0^L f'g\,dx.}                        \tag{H89.2}
\]
Equivalently,
\(\{s_\sigma(x),s_\sigma(y)\}
=-2\sigma e^2\partial_x\delta_L(x-y)\).
This bracket is independent of H86's metric coordinate \(A\):
moving the geometric reference does not remove the chiral
symplectic structure.

H87's coupled *classical* evolution still preserves the zero set:
\[
\dot s_\sigma
=\big[(\xi-\sigma N/\sqrt A)s_\sigma\big]',\quad
\{S_\sigma[f],H_{\rm tot}[N]+D_{\rm tot}[\xi]\}
=S_\sigma[(\sigma N/\sqrt A-\xi)f'].                  \tag{H89.3}
\]
Thus \(s_\sigma=0\) is invariant under the selected source-free
evolution, but the readings do not commute with one another.
The spatially constant smear is a separate zero-mode question:
the derivative form (H89.2) vanishes there and its holonomy/gauge
interpretation depends on the boundary contract. Every
nonzero Fourier pair below is unambiguously second-class.

**Proof.** Functional differentiation of (H89.1) gives
\(\delta S[f]/\delta\alpha=\sigma f'\) and
\(\delta S[f]/\delta\pi=e^2f\). Substitute into the canonical
bracket and integrate by parts. Smear H87.8 and integrate its
total x derivative once to get (H89.3). \(\square\)

## 2. H89-T2: a finite-mode no-go for literal quantum zero

For \(n\ge1\), set \(k=2\pi n/L\) and use the orthonormal real
readouts
\[
f_n(x)=\sqrt{2/L}\sin(kx),\qquad
g_n(x)=\sqrt{2/L}\cos(kx).                             \tag{H89.4}
\]
Write the projected Maxwell data
\(\alpha=a_s f_n+a_c g_n\),
\(\pi=p_s f_n+p_c g_n\), with
\(\{a_s,p_s\}=\{a_c,p_c\}=1\).
The exact balance readings are
\[
\boxed{S_s=e^2p_s+\sigma k a_c,\qquad
S_c=e^2p_c-\sigma k a_s,\qquad
\{S_s,S_c\}=2\sigma e^2 k.}                            \tag{H89.5}
\]
The \(2\times2\) constraint matrix has determinant
\(4e^4k^2>0\). The nonzero-mode balance is therefore
**second-class**, not an additional Maxwell gauge condition.

Take a chosen regular canonical quantization with
\([a_j,p_l]=i\hbar_*\,\delta_{jl}\), \(\hbar_*>0\).
Because (H89.5) is linear, there is no ordering ambiguity in
\[
\boxed{[\widehat S_s,\widehat S_c]
=2i\sigma\hbar_*e^2k\,I,\qquad
\Delta S_s\,\Delta S_c\ge\hbar_*e^2k.}               \tag{H89.6}
\]
On a common invariant domain, no nonzero vector can satisfy
both \(\widehat S_s\Psi=0\) and \(\widehat S_c\Psi=0\):
their commutator would give
\(2i\sigma\hbar_*e^2k\,\Psi=0\).
This is a no-go for the **literal simultaneous operator-kernel
prescription**, not for a quantum state with a null classical
expectation, a polarized condition or a Dirac-reduced theory.
\(\hbar_*\) is a chosen quantization scale, not a native derivation
of measured Planck's constant.

The un-subtracted positive balance cost of this one flat-\(A=1\)
mode pair has its own exact floor:
\[
\widehat C_n
=\frac{\widehat S_s^2+\widehat S_c^2}{2e^2}
=k(Q_s^2+P_s^2),\quad
Q_s=\frac{\widehat S_s}{\sqrt{2e^2k}},\quad
P_s=\frac{\sigma\widehat S_c}{\sqrt{2e^2k}},
                                                            \tag{H89.7}
\]
where \([Q_s,P_s]=i\hbar_*\); the standard regular oscillator
representation gives \(\inf\operatorname{spec} C_n
=\hbar_* k\). For a fixed **classical** inhomogeneous metric
\(0<A(x)\le A_{\max}\), the same one-mode quadratic-form argument
gives the weaker bound
\(\langle\int s_\sigma^2/(2e^2\sqrt A)\rangle
\ge\hbar_* k/\sqrt{A_{\max}}\).
It assumes this chosen mode projection and bare positive
symmetric square. Normal ordering can subtract its constant;
neither floor predicts a cosmological constant or a measured
vacuum energy.

**Proof.** Since \(f_n'=kg_n\), \(g_n'=-kf_n\),
the projected derivative has coefficients \((-ka_c,ka_s)\).
Canonical multiplication gives (H89.5). Replace Poisson
brackets by canonical commutators for linear expressions.
The Robertson inequality and the commutator-kernel argument
give (H89.6). The \(Q_s,P_s\) rescaling gives (H89.7),
whose oscillator spectrum is \(\hbar_*k(2m+1)\).
For \(A\le A_{\max}\), the positive quadratic-form weight
\(A^{-1/2}\ge A_{\max}^{-1/2}\) yields the final inequality.
\(\square\)

## 3. H89-T3: the exact balance still carries a chiral degree

Rather than imposing both second-class equations as unreduced
operator kernels, solve them **classically**:
\[
p_s=-\frac{\sigma k}{e^2}a_c,\qquad
p_c=\frac{\sigma k}{e^2}a_s.                          \tag{H89.8}
\]
The canonical one-form restricts to
\[
\Theta_{\rm red}
=\frac{\sigma k}{e^2}
  (-a_c\,da_s+a_s\,da_c),\qquad
\boxed{\{a_s,a_c\}_{D}
=-\frac{\sigma e^2}{2k}.}                             \tag{H89.9}
\]
The subscript \(D\) denotes the Dirac bracket after eliminating
the two nonzero-mode second-class equations. The reduced
two-dimensional phase space is nondegenerate: balance is
**not** absence of a degree of freedom.

For the fixed flat reference \(A=N=1,\xi=0\), the reduced
Maxwell Hamiltonian and its actual propagation are
\[
H_{\rm chiral}
=\frac{k^2}{e^2}(a_s^2+a_c^2),\quad
\dot a_s=-\sigma k a_c,\qquad
\dot a_c=\sigma k a_s.                                \tag{H89.10}
\]
These are the finite-mode form of H87's
\(\dot\alpha=\sigma\alpha'\) on \(s_\sigma=0\).
With \(Q=\sqrt{2k/e^2}\,a_s\),
\(P=-\sigma\sqrt{2k/e^2}\,a_c\),
\(\{Q,P\}_D=1\) and
\(H_{\rm chiral}=k(Q^2+P^2)/2\).
Its standard oscillator quantization has levels
\(\hbar_*k(m+1/2)\), subject to the chosen action scale and
vacuum subtraction. This is **different** from the unreduced
off-balance cost (H89.7). The classical zero condition retains
an oriented circulating response.

**Proof.** Insert (H89.8) in
\(p_sda_s+p_cda_c\), invert its two-form or directly invert
the matrix in (H89.5) to obtain (H89.9). Restrict H87.3 to
the balance sector and the normalized mode pair to get
(H89.10); its Dirac bracket gives the displayed rotation.
\(\square\)

## 4. Status and the real coupled quantum gate

The classical balance is stable under the admitted moving
Einstein–Maxwell evolution (H89.3), yet its nonzero modes
are second-class. A naive instruction “quantum vacuum =
all \(\widehat s_\sigma\) exactly zero” fails already in
one finite mode pair. Reduction or a specified polarization
retains chiral dynamics. The algebra is the familiar structural
feature of chiral-boson systems, now calculated with H87's
Maxwell normalization and H86's moving-frame covariance;
it is not a newly discovered universal uncertainty law.

An x-dependent lapse, shift or metric mixes a finite Fourier
band through (H89.3). H88's particular wave has \(A=N=1\)
in its chosen chart, but its nonperiodic Rosen patch is not
the finite periodic regulator (H89.4). No claim of a global
quantum state on that spacetime follows. To reach quantum
gravity, one must select a Gauss-compatible matter
polarization/reduction, couple it to a gravitation-domain
representation, retain H86's state-map compensator and
check regulated \(H\)-\(H\), \(D\)-\(H\), \(D\)-\(D\) and
Gauss commutators. H84's gravitational order-five
covariance problem remains untouched. [Sources and
focused checks](SOURCE_MAP.md).
