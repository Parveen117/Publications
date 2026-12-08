# QG-H95 — A coherent minimum-balance wave on the exact classical background

8 December 2026. H89 proves that the nonzero Maxwell balance readings
cannot all annihilate a vector in the unreduced canonical quantum
representation. H93/H94, on the other hand, give a nonzero **classical**
balanced wave on an exact evolving Einstein–Maxwell metric. Here the two
statements meet in a finite periodic Maxwell regulator: a chiral coherent
state has exactly the classical wave as its mean, positive energy above
the reference vacuum, zero **mean** balance, and the minimum possible
*unsubtracted* balance cost. This is a test-field/state statement with
the H93 geometry held classical, not a quantum solution of Einstein's
constraints.

## 1. H95-T1: the finite-mode construction

Choose a length \(L\) with H93's compact \(\alpha_0\) supported strictly
inside one x-cell. Impose periodic boundary conditions on the **Maxwell
regulator only** and choose the harmless constant/zero mode separately;
the H93 gravitational metric and its momentum tails are *not* asserted
to be periodic. On the selected H93 chart \(N=\sqrt A,\xi=0\), H94's
quadratic test-Maxwell Hamiltonian is time independent. For each
\(k=2\pi n/L>0\), use H89's normalized sine/cosine pair
\(f_s=\sqrt{2/L}\sin kx\), \(f_c=\sqrt{2/L}\cos kx\), with canonical
\([a_j,p_l]=i\hbar_*\delta_{jl}\). The two-oscillator mode Hamiltonian
and the right-moving \(\sigma=-1\) balance readings are
\[
H_n=\frac{e^2}{2}(p_s^2+p_c^2)
 +\frac{k^2}{2e^2}(a_s^2+a_c^2),\qquad
S_s=e^2p_s-ka_c,\quad S_c=e^2p_c+ka_s.             \tag{H95.1}
\]
The wave coefficients \(A_s,A_c\) of the periodic extension of
\(\alpha_0\) give the balanced classical displacement
\[
\bar a_s=A_s,\quad\bar a_c=A_c,\qquad
\bar p_s=kA_c/e^2,\quad\bar p_c=-kA_s/e^2.          \tag{H95.2}
\]
Let \(D_n(\bar a,\bar p)\) be the ordinary Weyl displacement,
\(|0_n\rangle\) the ground state of \(H_n\), and
\(|\bar a,\bar p\rangle_n=D_n|0_n\rangle\). Its Heisenberg mean
obeys \(\langle\alpha_n(t,x)\rangle
=\alpha_{0,n}(x-t)\) exactly. Because (H95.2) makes both
\(\bar S\)'s zero,
\[
D_n^\dagger S_jD_n=S_j,\quad
\langle S_s\rangle=\langle S_c\rangle=0,\quad
\langle:H_n:\rangle
=\frac{k^2}{e^2}(A_s^2+A_c^2)>0
\quad\text{for an occupied mode}.                   \tag{H95.3}
\]
The first equality means that this nontrivial chiral displacement
commutes with both off-balance readings, not that either reading
annihilates the state. The normal-ordering reference in (H95.3)
is the selected two-oscillator vacuum.

**Proof.** In the free canonical Hamiltonian,
\(\dot\alpha=e^2\pi\), \(\dot\pi=\alpha_{xx}/e^2\).
The initial displacement (H95.2) gives
\(\dot{\bar\alpha}=-\bar\alpha_x\), hence a rigid
right-moving mean. Weyl conjugation translates each linear reading
by its classical value; both translations vanish because (H95.2)
solves \(S_s=S_c=0\). The coherent-state energy is the classical
quadratic Hamiltonian of its mean, yielding (H95.3).
\(\square\)

## 2. H95-T2: minimum cost retains unavoidable fluctuations

The reference vacuum has
\(\operatorname{Var}_0(a_j)=\hbar_*e^2/(2k)\) and
\(\operatorname{Var}_0(p_j)=\hbar_*k/(2e^2)\).
Consequently in *every* balanced displacement (H95.2)
\[
\boxed{
\operatorname{Var}(S_s)=\operatorname{Var}(S_c)
=\hbar_*e^2k,\qquad
\Delta S_s\Delta S_c=\hbar_*e^2k.}                  \tag{H95.4}
\]
The pair saturates H89's uncertainty bound, while
\([S_s,S_c]=-2i\hbar_*e^2k\) and neither \(S_s\) nor \(S_c\)
has the state in its kernel. For H89's positive cost
\[
C_n=\frac{S_s^2+S_c^2}{2e^2},\qquad
\boxed{C_n|\bar a,\bar p\rangle_n
=\hbar_*k|\bar a,\bar p\rangle_n,\quad
\langle:C_n:\rangle=0.}                             \tag{H95.5}
\]
Thus a whole family with distinct positive wave energies shares
the exact *minimal* off-balance cost. The selected subtraction
\(:C_n:=C_n-\hbar_*k I\) is an ordering convention; it does not make
the individual noncommuting \(S_j\) identically zero, nor determine
cosmological vacuum energy.

**Proof.** The displayed \(H_n\) is two independent oscillators of
frequency \(k\) and mass \(1/e^2\); insert their ground-state
variances in (H95.1). Cross covariances between the independent
oscillators vanish, so each reading has variance
\(\hbar_*e^2k\). H89.7 gives
\(\inf\operatorname{spec} C_n=\hbar_*k\). Directly the
two-oscillator vacuum realizes that minimum, and (H95.3)
shows \(D_n\) commutes with \(C_n\); hence the displaced state is
also its exact ground eigenvector. \(\square\)

## 3. H95-T3: the smooth wave and the curved-frame scope

Set the zero-mode field strength and momentum to zero. For the
smooth compact seed, the Fourier coefficients decrease faster
than powers of \(k\). The mean occupation and excitation energy are
\[
\sum_{n\ge1}\langle:N_n:\rangle
=\sum_{n\ge1}\frac{k}{\hbar_*e^2}(A_s^2+A_c^2)<\infty,
\qquad
\sum_{n\ge1}\langle:H_n:\rangle
=\frac1{e^2}\int_0^L|\alpha_0'(x)|^2dx
=\mathcal I.                                        \tag{H95.6}
\]
The coherent product therefore defines a finite-excitation
Maxwell state in this regulator; its mean on the cell is H93's
\(\alpha_0(x-t)\) before the translated support meets the cell
boundary. The finite-\(n\) construction avoids any claim that
an infinite sum of *bare* costs has a finite vacuum value.
For the classical H93 metric held fixed, \(N/\sqrt A=1\)
exactly, so no time-dependent Maxwell frequency mixing occurs in
this restricted polarization and clock. The x-dependent coframe
still affects local stress and observer normalization.

With the explicitly chosen mode normal ordering, a coherent-state
quadratic field reading has its classical mean-field contribution.
This formal observation cannot replace a covariantly renormalized
\(\langle T_{\mu\nu}\rangle\) in curved spacetime: state-independent
vacuum terms, boundary conditions, regulator removal and metric
backreaction have not been solved. In particular the H93 metric is
only an **exact classical** solution sourced by its classical Maxwell
field; H95 does not promote it to a semiclassical or quantum
Einstein–Maxwell solution.

## 4. Interpretation and next gate

The dynamical-zero proposal gains a precise model in this admitted
sector: a nonempty wave can be a minimum-cost quantum **relation**
with zero mean off-balance reading and retained chiral motion.
This is a statement about a selected representation and ordinary
coherent states, not a novel universal vacuum principle or a proof
that Extra Ideas R29's native zero is Maxwell. To advance quantum
gravity one still needs a Gauss-compatible reduction or polarization,
the quantum gravitational state and common-domain ADM/Gauss algebra,
a covariant stress prescription, and H84's unresolved shift
covariance. [Sources and verification](SOURCE_MAP.md).
