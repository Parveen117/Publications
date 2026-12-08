# OMP-1 — An exact gate between observer records and global coherence

**Research note, 9 December 2026.** This is a finite, idealized operational
adapter. It is written *after* a quantum representation has been declared:
the Hilbert spaces, probabilities, tensor split and detector effects are
inputs. It neither makes Hilbert space primitive in the native framework nor
derives its physical selection.

## 1. The physical question and what is supplied

A measurement account must address three different tasks: a stable pointer
basis, one experienced or otherwise physically specified outcome with its
frequency law, and consistency between observers who have different access
to records. A reduced density matrix answers an observer's statistics but,
by itself, does not say which outcome actually occurred. We isolate the
exact loss and possible recovery of one distinction before proposing a
native event law.

Let `|L>`, `|R>` be orthonormal, correlated system-plus-pointer branch
states in a *declared* two-dimensional subspace. A second observer or
environmental record has normalized states `|f_L>`, `|f_R>`. The ideal
premeasurement and record-copying interaction prepares

```text
|Psi> = alpha |L>|f_L> + beta |R>|f_R>,
|alpha|^2 + |beta|^2 = 1,
gamma = <f_R|f_L>.
```

The conditional factorization, pointer basis, record copying and normalized
quantum probability rule are assumptions of this adapter. A native relation
or a semantic label "cut" does not supply them automatically. Write
`p_L=|alpha|^2`, `p_R=|beta|^2`, and
`c=alpha beta* gamma`. Tracing the second record gives

```text
rho_LR = [[p_L, c], [c*, p_R]];  |c|^2 <= p_L p_R.          (1)
```

The first observer's pointer algebra is diagonal in `L,R`; its statistics
are the same for `rho_LR` and `D(rho_LR)=diag(p_L,p_R)`.
Here `D` is an *actual channel only if physically performed*; writing the
diagonal is otherwise an observer's coarse description.

## 2. Two-setting faithful observer extension

For a calibrated joint measurement on the system-plus-pointer sector define
`|+_theta>=(|L>+exp(i theta)|R>)/sqrt(2)`,
`E_theta=|+_theta><+_theta|` and
`q_theta=Tr(E_theta rho_LR)`. The effect `E_theta` is not assumed accessible
to a macroscopic observer merely because it exists mathematically.

**OMP-T1 (exact two-quadrature completion).** On the declared branch sector,

```text
q_theta = 1/2 + Re(exp(i theta)c),                           (2)
c = (q_0 - 1/2) + i(1/2 - q_(pi/2)).                       (3)
```

Pointer populations plus these two phase readings determine the entire
`2x2` density operator (1). One fixed phase setting cannot determine
an arbitrary complex `c`: it supplies one real functional of two real
unknowns, and a small imaginary perturbation within the positivity disk
leaves `q_0` unchanged. Two independent phase settings are minimal **within
this declared family of balanced projective effects**; this is a familiar
qubit tomography fact, not a new universal measurement theorem.

*Proof.* The matrix of `E_theta` has diagonal entries `1/2` and
off-diagonals `exp(-i theta)/2`, `exp(i theta)/2`. Taking its trace against
(1) gives (2), then `theta=0,pi/2` gives (3). At fixed `p_L,p_R>0`,
positivity permits `c=+i epsilon` and `c=-i epsilon` for sufficiently
small `epsilon`. They have equal pointer and `q_0` readings but distinct
`q_(pi/2)`. No single real reading can be injective on an open disk. □

The maximum and minimum of (2) as the calibrated phase varies differ by
`V=2|c|`. It is a conditional interference contrast for these effects,
not evidence that phase-sensitive access is physically available.
After fitting `c` with the two declared settings, a **held-out 45-degree
phase setting** has the parameter-free prediction
`q_(pi/4)=1/2+[(q_0-1/2)+(q_(pi/2)-1/2)]/sqrt(2)`.
This is an independently checkable adapter prediction. The 45-degree
setting is an ordinary calibrated phase in this model; no native universal
observer angle is inferred from it.

## 3. Persistent-record interference gate

Assume `f_L,f_R` are *pure* normalized states and their discrimination
is separately calibrated with **equal prior probabilities**. Its optimal
two-state trace-distance contrast is
`D_F=sqrt(1-|gamma|^2)` (the elementary two-pure-state Helstrom formula).

**OMP-T2 (record overlap budget).** Under these assumptions,

```text
V = 2 sqrt(p_L p_R) |gamma|,
V^2 + D_F^2 = 1 - (p_L-p_R)^2 |gamma|^2 <= 1.           (4)
```

For balanced branches `p_L=p_R=1/2`, equality holds:
`V^2+D_F^2=1`. If the second records are orthogonal,
`gamma=0`, then `rho_LR=D(rho_LR)`. No measurement acting only on
the first system-plus-pointer sector can distinguish the coherent global
state from the correspondingly dephased mixture. If `gamma=1`, the
second record states agree up to phase and the balanced sector permits
`V=1`. The pure *total* state still has a cross term when `gamma=0`;
a joint coherent operation including the second record can in principle
distinguish it from a globally dephased mixture. Accessibility and the
reversibility of the record are additional physical questions.

*Proof.* Taking the partial trace over the second record gives (1).
Maximizing and minimizing (2) gives `V=2|c|`. For two pure record
states, the nonzero eigenvalues of their projector difference are
`+sqrt(1-|gamma|^2)` and `-sqrt(1-|gamma|^2)`, giving `D_F`.
Insert `|c|^2=p_Lp_R|gamma|^2` and
`4p_Lp_R=1-(p_L-p_R)^2`. If `gamma=0`, the reduced matrices are
identical, hence all local POVM probabilities agree. A global coherent
effect can still see the nonzero off-diagonal term
`alpha beta* |L,f_L><R,f_R|` when both amplitudes are nonzero. □

Equation (4) is the standard which-way/interference complementarity in
this special record model, adapted here to an explicit observer-access
ledger. It is not a derived collapse mechanism or an original inequality.

## 4. Balanced-zero event-selection obstruction

The native framework treats zero or balance as a relation with active
channels, not an empty state. That choice makes the event-selection
question sharper. Let `X` be a set of admissible native relations and
`tau:X->X` a relabelling involution that exchanges two possible event
labels `L,R`. Suppose a balanced relation `x_0` is fixed by this
involution: `tau(x_0)=x_0`. The fixed-point condition refers to the
*complete input actually supplied to a proposed selector*, not merely
to equal pointer populations; an unobserved source bias could break it.

**OMP-T3 (no deterministic label-free selection at a symmetric balance).**
There is no total deterministic map `s:X->{L,R}` satisfying
`s(tau x)=tau s(x)` at `x_0`, where `tau` swaps `L` and `R`.
If an equivariant probability kernel `K_x` is used instead, its
distribution at `x_0` must give `K_(x_0)(L)=K_(x_0)(R)=1/2`.
That equal distribution alone does not produce or identify an individual
realized event.

*Proof.* Equivariance and `tau x_0=x_0` imply
`s(x_0)=s(tau x_0)=tau s(x_0)`. Neither `L` nor `R` is fixed
by `tau`, a contradiction. For a kernel, invariance gives
`K_(x_0)(L)=K_(x_0)(R)`; normalization fixes both to `1/2`. □

This elementary symmetry fact does **not** rule out a physical
single-outcome theory. It says what extra structure it must expose:
a source that breaks the balanced symmetry in the *complete* relation,
a stochastic event variable with a declared frequency law, or an account
in which the requested single global label is not the physical target.
It cannot derive the Born weights for unequal branches. Nor may a
balanced native relation simply be identified with a particular
quantum state without an adapter.

## 5. Exact controls and the unresolved measurement problem

For balanced amplitudes take `|f_L>=|0>` and
`|f_R>=(3|0>+4|1>)/5`. Then `gamma=3/5`,
`c=3/10`, `q_0=4/5`, `q_(pi/2)=1/2`,
`V=3/5`, and `D_F=4/5`. A relative quarter-turn changes
`c` to `3i/10`: `q_0=1/2`, `q_(pi/2)=1/5`.
Opposite quarter-turns are invisible at `theta=0` but are separated by
the second setting. An orthogonal second record gives `c=0` and both
phase readings `1/2`. The independent exact arithmetic controls are
in [verify_exact.py](verify_exact.py); they check signs and a deliberately
blind single-setting pair, not the universal proof.

The distinction `rho_LR` versus `D(rho_LR)` is target-relative in the
sense of Physics from Cuts: a pointer cut is sufficient for its own
populations and incomplete for future interference questions. The
Information Invariance PDF has a structurally related, but physically
different, warning: a coarse null reading need not identify its microscopic
source. Neither document derives the dynamics of a physical event.

**Still open:**

1. Derive a stable physical pointer basis, apparatus coupling, observer
   access algebra and event condition from native relational laws.
2. Use OMP-T3 to locate any symmetry-breaking source or explicit random
   event law. Specify whether there is a unique outcome, additional
   physical variables or a relational/branch account. Derive experimental
   frequencies instead of assuming (1)'s Born rule.
3. Prove compatibility for nested observers with an explicit history and
   conditioning rule. Never use a friend's conditioned state and Wigner's
   unconditioned state as though they were the same information state.
4. Supply a controlled platform, phase references, record erasure/access
   bounds and held-out predictions that could discriminate a native law
   from ordinary quantum mechanics. Matching (2)–(4) alone does not.

This begins an observer measurement programme; the physical
single-outcome problem remains unresolved.
