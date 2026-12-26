# Sources, dependencies and attribution

Reviewed 26 December 2026. The names E, S, T, M, P, G, U and J refer only to sections
of this manuscript. These are proposed written arguments and finite checks.
There is no claim of literature-wide priority, external endorsement or a Lean
formalization of the new steps.

## Truth Mines

**tomato414941, [Truth Mines](https://github.com/tomato414941/truth-mines)**,
Lean 4 repository, MIT, [citation metadata](https://github.com/tomato414941/truth-mines/blob/a2e7b749ea590a1f813c03576afb7a5c2077b354/CITATION.cff).
The proof and verification code here were written for Publications. No Lean
source was copied or rebuilt. The repository's prior-art lists establish
discoverability. They give no evidence of endorsement of this manuscript.

| Source | Dependency and distinction |
| --- | --- |
| [#993](https://github.com/tomato414941/truth-mines/pull/993) · [pinned statement](https://github.com/tomato414941/truth-mines/blob/7504cf5f5d12de253f828d1f1511073719a47cdf/TruthMines/VacuumShrinkingEndContinuation/Main.lean) · [definitions](https://github.com/tomato414941/truth-mines/blob/7504cf5f5d12de253f828d1f1511073719a47cdf/TruthMines/VacuumShrinkingEndContinuation/Defs.lean) | E0 imports the continuation implication. E1–E5 concern ways to verify the deformation hypothesis, including a failure case. |
| [#1078](https://github.com/tomato414941/truth-mines/pull/1078) · [#1064](https://github.com/tomato414941/truth-mines/pull/1064) | Exact ordered-time recovery and the supported logarithmic generator motivate the finite-prefix question in M1–M4. |
| [#1156](https://github.com/tomato414941/truth-mines/pull/1156) · [#1484](https://github.com/tomato414941/truth-mines/pull/1484) | Limiting time data and finite-spatial-volume vacuum constructions motivate S and T. S uses a different anisotropic scaling and an explicit local channel. |
| [#1247](https://github.com/tomato414941/truth-mines/pull/1247) · [criterion](https://github.com/tomato414941/truth-mines/blob/6486c63b75a802d232115d0734c098c5aef347d0/TruthMines/ThermalPressure/Gap.lean) · [thermal estimate](https://github.com/tomato414941/truth-mines/blob/6486c63b75a802d232115d0734c098c5aef347d0/TruthMines/ThermalPressure/Theorem.lean) | P2 verifies the pressure premise in one region. The implication from pressure to a selected plaquette spectrum is theirs. |
| [#1188](https://github.com/tomato414941/truth-mines/pull/1188) · [#1286](https://github.com/tomato414941/truth-mines/pull/1286) | The fixed-spacing strong-coupling result already controls the full physical spectrum there. P1 distinguishes a leading free-energy estimate from pressure differences. |

## Existing Publications work

Base revision [98495cfd](https://github.com/Parveen117/Publications/tree/98495cfdfe4a508147ff12f257c6c4927e33e346).
The [gravity direction](../../QUANTUM_GRAVITY_DIRECTION.md) asks which
comparison separates histories. [H270](../native-winding-inertia/H270.md)
and [H273](../native-winding-inertia/H273.md) motivate the signed and
uncertain reconstruction tests. [IO-5](../invariants-of-incomplete-observation/IO5_NOISE.md)
motivates retaining every compatible spectrum.
[YM93](https://github.com/Parveen117/Publications/blob/98495cfdfe4a508147ff12f257c6c4927e33e346/papers/yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md)
fixes the metric and Hamiltonian conventions and supplies the finite-volume
inequality in T4. S2 restates its single-link argument. S3–S6 work directly
with the transfer vacuum. See also [YM77](../yang-mills-certified-benchmark/YM77_PHYSICAL_SMEARING_AND_CONTINUUM_SURVIVAL.md)
for the separate issue of spatial smearing and continuum survival and the
[reading map](../yang-mills-certified-benchmark/RESEARCH_READING_MAP.md)
for which results use which mathematical spaces. These papers have their
own evidence. This replay checks the new finite record only.

## Earlier results revisited for this continuation

The [first PR revision](https://github.com/Parveen117/Publications/tree/53b2cfb39ec74c054af950b56a35858c8f688ed6/papers/einstein-wilson-observations)
records the original comparison, local moment and deformation results.
The following source paths are unchanged from the base revision above.

| Earlier proof | Use and remaining distinction |
| --- | --- |
| [H26, T3](../native-local-shape-tomography/THEOREM.md) and [H27, T2](../native-two-channel-metric-reconstruction/THEOREM.md) | Frozen angular scores measure shape. G2 replaces a separate time-resolved trace by an averaged estimate with explicit vacuum and chart hypotheses. |
| [YM62, T2–T3](../yang-mills-certified-benchmark/YM62_GAUGE_LATTICE_GAP.md) | The link incidence count and path coupling motivate U. The earlier heat-kernel bridge estimate is replaced by a direct Wilson column calculation. |
| [YM65, T6](../yang-mills-certified-benchmark/YM65_SPATIAL_RESPONSE_LOCALITY.md) and [YM66, T3–T4](../yang-mills-certified-benchmark/YM66_LOCAL_VACUUM_LIMIT.md) | Spatial separation and deleting distant faces motivate J. The earlier local algebra is broader. The present proof treats bounded multiplication histories and a joint Wilson step limit. |
| [YM77, equations 1–3](../yang-mills-certified-benchmark/YM77_PHYSICAL_SMEARING_AND_CONTINUUM_SURVIVAL.md) and [YM84](../yang-mills-certified-benchmark/YM84_GAUGE_RESOLVED_CONTINUUM_SCALING.md) | The clock calibration and distinction between full and physical sectors are essential to interpreting the new bounds. The spatial refinement obstruction is conditional on the stated scaling. |

## Classical and external context

- A. Heinesen, [Multipole decomposition of the general luminosity distance Hubble law](https://arxiv.org/abs/2010.06534), for the nine first-order degrees of freedom. E1 specifies a finite directional design and its exact worst-case error.
- J. Lasserre, [Bounding the support of a measure from its marginal moments](https://arxiv.org/abs/1011.0138), for Hankel support bounds. M2 tracks the original mass after eliminating a stationary atom.
- M. Creutz, [Gauge fixing, the transfer matrix, and confinement on a lattice](https://doi.org/10.1103/PhysRevD.15.1128), Phys. Rev. D 15 (1977), 1128. The passage to Hamiltonian time is classical. T2–T4 give the particular constants used here.
- NIST Digital Library of Mathematical Functions, [Section 10.29](https://dlmf.nist.gov/10.29) and [Section 10.32](https://dlmf.nist.gov/10.32), for the modified Bessel recurrences and integral representations.
- J. Luk, [Singularities in general relativity](https://web.stanford.edu/~jluk/ICMcorrected.pdf#page=17), Section 4.4, for the distinct trapped-surface problem.
- A. Jaffe and E. Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), for the separate continuum existence and mass-gap target.
