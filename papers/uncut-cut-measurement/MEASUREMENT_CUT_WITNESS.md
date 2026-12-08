# Observable footprint of a cut: an exact witness and a breakthrough gate

**Exploratory research note — 7 December 2026.** Written derivation only;
no new certificate, instrument calibration, experiment or priority claim.
This note takes the declared dephasing model QB-3 in
[QUANTUM_CLASSICAL_BRIDGE.md](QUANTUM_CLASSICAL_BRIDGE.md) as an input. It is
separate from the v0.4 manuscript and any paper release.

## In ordinary language

Suppose two paths have the same visible checkpoint. One path keeps the
unseen phase; the other physically erases it. A later detector can sometimes
tell those paths apart. The formula below says **which detector is blind**
and **how large a gap is possible**. Merely writing down a shorter record
does not itself erase the phase in the laboratory.

## CW-1 — Exact witness for one later detector outcome

Fix a finite-dimensional Hilbert-space representation and an orthogonal
site-basis pinching `D(rho)=sum_j P_j rho P_j`. This `D` is a specified
nonselective physical dephasing channel when actually applied. Let `U` be a
specified later unitary and `0 <= E <= I` a specified final detector effect.
The two proposed protocols on the same input density operator `rho` are:

- **Coherent:** apply `U`, then read outcome `E`.
- **Erased:** apply `D`, then the same `U` and `E`.

Their probability difference is

`delta_E(rho) = Tr[E U rho U†] - Tr[E U D(rho) U†] = Tr[rho A_E]`,

where the *detector-specific cut witness* is

`A_E = U† E U - D(U† E U)`.

**Result.** The protocols agree for **every** input state exactly when
`A_E=0`. If `A_E` is nonzero, the largest absolute gap over all normalized
input states is

`max_rho |delta_E(rho)| = ||A_E||_op`.

An eigenstate of `A_E` whose eigenvalue has largest absolute value attains
the bound. For a whole POVM `{E_y}`, the full outcome laws agree for every
input exactly when `A_(E_y)=0` for every outcome `y`. A zero value for one
detector does not imply that every possible detector is blind.

**Proof.** Pinching is self-adjoint in the trace pairing:
`Tr[X D(rho)]=Tr[D(X) rho]`. Move `U` across the trace to obtain the
displayed expression. `A_E` is Hermitian, with only off-diagonal blocks in
the chosen cut, so `Tr(rho A_E)` vanishes for all states iff `A_E=0`.
The expectation of a Hermitian operator on a density matrix lies between
its least and greatest eigenvalues; pure eigenstates attain both endpoints.
The maximum absolute expectation is its operator norm. Apply the same
argument to each POVM outcome. □

This is a **measurement-design tool**. Given a candidate continuation,
cut and detector, it answers whether the chosen readout can see the lost
phase and provides the ideal maximum signal. The maximizing state may be
physically inaccessible; preparation, detector noise and calibration have
to be supplied separately. The witness is a familiar quantum-coherence
construction, not a new law of quantum mechanics.

## CW-2 — Exact two-site value in this repository

QB-3 supplies one positive grounded graph and its Cayley step

`U = [[a,b],[b,a]], a=(-2+4i)/5, b=(2+i)/5`.

Take `D` in the two site basis and final effect `E_2=|2><2|`. Direct
conjugation gives

`U† E_2 U = [[1/5, 2i/5],[-2i/5,4/5]]`,

`A_(E_2) = [[0,2i/5],[-2i/5,0]]`.

Its eigenvalues are `+2/5` and `-2/5`, so the ideal largest probability
gap is **`2/5`**. The cut-time state `(1,-i)/sqrt(2)` attains the positive
gap. QB-3's already declared input `|1>` becomes `U|1>` at the cut and
gives a smaller, still exact gap **`8/25`**: site 2 after the next step has
weight `16/25` if coherent and `8/25` if dephased. These fractions follow
from the same `U` and effect, with only the intermediate physical channel
changed. An independently justified preparation of the optimizing state
has not been established.

The two numbers are **standard quantum interference predictions** under
the specified unitary, dephasing channel and detector. Observing this gap
would test that physical adapter and its control of dephasing. It would not
by itself distinguish a Recognition Kernel ontology from ordinary quantum
mechanics.

## CW-3 — Representation cut versus physical intervention

If a cut means only that an analyst stores the diagonal record `D(rho)`
while the laboratory system continues in `rho`, the later detector still
uses the coherent probability. Substituting `D(rho)` into the future
dynamics is justified only if a physical dephasing intervention occurred,
or if `A_E=0` makes this detector insensitive to the substitution.

This separates three statements that are easy to mix up:

| Statement | What is changed | Later probability in this model |
| --- | --- | --- |
| Coarse record only | Analyst's retained description | `Tr[E U rho U†]` |
| Physical unread dephasing | System state becomes `D(rho)` | `Tr[E U D(rho) U†]` |
| Selected instrument outcome | Conditional state and known outcome | Depends on the specified instrument branch |

QB-3 supplies the second row only as a *declared* intervention. Its finite
`16/25` versus `8/25` contrast must not be sold as evidence that every act
of recognition physically collapses a wavefunction.

## CW-4 — Gate for a paradigm-shift claim

Let a proposed native measurement model and a standard quantum model have
the same experimentally accessible preparations, control transitions,
instrument outcome probabilities and conditional state updates under a
declared adapter. Then every finite adaptive transcript has the same
probability in both models. This follows by induction: equal probabilities
give the same first outcome law, and equal conditional updates give the same
claim for every continuation branch. Different names for internal states
cannot produce an empirical discriminator under that contract.

This is an operational equivalence test, not a no-go for a deeper ontology.
A **theoretical** paradigm advance would need a genuinely independent
derivation of physical measurement rules from weaker native premises, with
the inserted assumptions and previous results compared explicitly. An
**empirical** advance would need a specified preparation, intervention and
detector for which the native theory fixes a prediction that differs from
standard quantum theory (or a competing physical model), before looking at
held-out data. Both routes require independent scrutiny.

**Current verdict:** CW-1 and CW-2 sharpen experiment design, and CW-3
prevents a conceptual category error. QB-2 still assumes a quadratic
detector rule rather than deriving laboratory frequencies from the uncut
primitive. QB-3's coherence gap is reproduced by standard quantum
mechanics. No new physical prediction or established paradigm shift has
emerged from these results alone.

## Source comparison and open obligations

The dephasing/coherence distinction and operational witnesses have prior
literature: Baumgratz, Cramer and Plenio,
[*Quantifying Coherence*](https://doi.org/10.1103/PhysRevLett.113.140401)
(2014); the primary study [*Subtleties of witnessing quantum coherence in
nonisolated systems*](https://doi.org/10.1103/PhysRevA.98.052328)
(2018) treats dephasing witnesses and shows why an unmodelled environment
can complicate inference; Spekkens,
[*Contextuality for preparations, transformations, and unsharp measurements*](https://doi.org/10.1103/PhysRevA.71.052108)
(2005) is a primary source for operational comparisons of preparations,
transformations and measurements. CW-1's operator-norm formula is an
elementary specialization, with no worldwide novelty claim.

The next physical gate is to predeclare the preparation, cut implementation,
detector effect, uncertainties and baseline on a platform, then reserve a
held-out setting. If native and standard models predict the same output,
that test can validate a shared adapter but cannot adjudicate between the
two explanations. A separate [safe adaptive measurement note](SAFE_ADAPTIVE_MEASUREMENT.md)
handles the choice of admissible probes under uncertainty; its exact
deterministic planner does not model noisy quantum outcomes.
