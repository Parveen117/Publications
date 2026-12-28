# QG-H160 — Sources, replay and claim boundary

## Framework dependencies

- [H139](../native-two-polarization-mixed-quantum-return/THEOREM.md),
  especially H139.3–6: two current polarizations, \(c=2\) in each
  independent chirality, finite-particle common Fock domain, and
  mixed matter coefficient \((m^3-m)/3\). H160 retains that *entire*
  matter factor and adds a separately declared isomorphic factor.
- [H150](../native-holonomy-quantum-constraint-gate/THEOREM.md),
  H150.1–5: scalar re-zeroing and common unitary conjugation cannot
  cancel the fixed matter central term. The auxiliary tensor factor
  of H160 is an explicitly different representation, consistent with
  that theorem.
- [H140](../native-two-flavor-projective-cross-gate/THEOREM.md) and
  local H154–H157: classical projective and normal-bracket trials.
  Their periodic electric witness is not H139's flat Fock quantum
  spacetime, and no matching of their couplings is inferred here.

Public source snapshot for the three source theorems:
`Parveen117/Publications@206316d8aeca329120c0589eff91f5a3502bfe68`,
inspected 10 December 2026.

## Independent literature context

- Horst G. Kausch, “Curiosities at c=-2” (1995),
  [arXiv:hep-th/9510149](https://arxiv.org/abs/hep-th/9510149),
  studies the \((\xi,\eta)\) ghost system at \(c=-2\).
- Horst G. Kausch, “Symplectic Fermions” (2000),
  [arXiv:hep-th/0003029](https://arxiv.org/abs/hep-th/0003029),
  §2 explicitly has weights \((0,1)\), \(c=-2\), and cautions that its
  standard stress-tensor adjoint cannot act on a positive-definite
  state inner product.
- A standard spin-2 reparametrization ghost has \(c=-26\), rather than
  \(-2\); see Dijkgraaf's
  [Les Houches lectures](https://arxiv.org/abs/hep-th/9703136),
  §6.4 and §8.3. Section 8.6 also gives a distinct \(c=2\)
  scalar plus \(c=-2\) ghost topological-string example.
  This is a comparison to *two-dimensional* gauge-fixed
  reparametrizations, not a derived ghost for the reduced ADM system.
- The positive-energy Hilbert and Virasoro adjoint conventions agree
  with [arXiv:1903.07508](https://arxiv.org/abs/1903.07508), §2;
  H160.9 directly proves the needed vacuum norm statement, so it
  does not invoke a classification theorem.

## Checks

1. Reverse both labels and sign in an independent \(c=2\) Virasoro
   pair; preserve \(G_n^\dagger=G_{-n}\) and obtain \(c=-2\).
2. Use one plus and one oppositely labeled minus chirality to derive
   all three equations H160.5. Check matter versus auxiliary mixed
   cubic coefficients at \(m=2,3\).
3. On any \(\psi\in\mathcal D\), choose integer \(k\) above its
   auxiliary plus-energy support; apply the positive matter norm
   identity H160.8. This proves only the finite-domain strong
   all-mode statement.
4. [verify_modes.py](verify_modes.py) independently replays the
   orientation algebra for integer pairs \(-7\leq m,n\leq7\),
   adjoints, mode-2/3 coefficients, and large-mode bound constants.
   The all-mode proof is algebraic, not inferred from this finite
   replay.

## Boundary

Closed: explicit algebraic central cancellation on a dense invariant
tensor finite-particle domain; opposite auxiliary energy; no strong
all-mode state *inside that domain*; positive-metric vacuum
compensator no-go under H160-T3's hypotheses. Open: native geometric
operator content, gauge-derived ghost/BRST construction, metric–matter
cross commutators, Gauss and off-frame constraints, nontrivial weak or
distributional physical states, and a common H113/H139 regulator.
