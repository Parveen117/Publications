# Einstein vacuum and Yang–Mills | What survives the observation?

**26 December 2026 · Research manuscripts for independent review**

If two observers agree on all three axes, can they still disagree about
whether time slices are deforming? If two gauge systems return the same early
correlations, must they have the same gap? Both questions have counterexamples.
The next question is which additional reading or regularity estimate rules
out the ambiguity.

[Sources and credit to Truth Mines](SOURCES.md) · [Python verifier](verify.py) · [Continuation controls](continuation.py) · [Exact certificate](certificate.json) · [Regression tests](test_verify.py)

## What changed after checking the earlier papers?

| Previous result | Extension here | What it requires |
| --- | --- | --- |
| H26 sees five shape rates. H27 uses volume to recover the full tangent. | [G1–G3](SHEAR.md) use vacuum evolution to bound the missing trace in the continuation average. | In a synchronous window, control the five calibrated scores over successive shells. A general ADM chart needs the stated lapse and shift bounds. |
| T4 transfers the YM93 gap for a volume-dependent time step. | [U1–U5](UNIFORM_GAP.md) give a direct gap of **16/125** with one step bound for all volumes. | The anisotropic Wilson action, $0<\varepsilon\le1/100$ and face coefficients of absolute value at most $1/100$. |
| S1 controls the plaquette spectrum along subsequences. | [J1–J3](JOINT_LIMIT.md) give one limiting law for the plaquette and convergence of bounded local multiplication words. | Local profiles agree eventually, the spatial boundary recedes and the vacuum in time is taken first. |
| YM77 fixes the relation of the physical clock to the spatial spacing. | [J4](JOINT_LIMIT.md) excludes a surviving bounded physical energy band if the small-coefficient bounds persist under that scaling. | The calibration and spatial refinement stated there. The large-coupling trajectory is unresolved. |

The five-score argument uses data over time. At one event a pure volume
change is still invisible to all five scores. The direct gap proof uses
one whole temporal history per spatial link. It removes the shrinking
step schedule for this conclusion without assuming the YM93 gap.

## Three starting results

1. **[Einstein vacuum continuation](EINSTEIN.md).** Nine fixed signed
   directional readings recover the norm of the slice-normal derivative
   at an event. The sharp error multiplier for this design is $9/\sqrt2$.
   A calibrated finite-link rule controls redshift bias and angular mismatch.
   A second route replaces the spatial supremum in the input by a vanishing
   mean square of the scaled readings and bounded averaged derivative control
   in spatial $L^p$ for $p>3$. A concentrating flat-space slicing shows why
   the same estimate fails at $p=3$. The continuation implication is
   [Truth Mines #993](https://github.com/tomato414941/truth-mines/pull/993).
2. **[Plaquette survival](SURVIVAL.md).** In the SU(2) vacuum transfer with
   $\beta_t=2/\varepsilon$, $\beta_s=\varepsilon\theta$ and fixed spatial
   spacing, a local observable retains positive finite-energy spectral weight
   as the time step tends to zero. Spatial volumes may grow arbitrarily.
   For $0\le\theta\le1/100$ the limiting half-trace measure puts more than
   $21/100$ in the interval $(2,4)$ in Hamiltonian units. At time $1/4$ the
   limiting difference between the correlations at $1/4$ and $1/2$ is at
   least $7/300$. This addresses a specific version of the non-collapse
   issue raised in [Truth Mines #1156](https://github.com/tomato414941/truth-mines/pull/1156).
3. **[Wilson transfer comparison](TRANSFER.md).** A shifted norm-resolvent
   error at most $4\varepsilon$ transfers the [YM93](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md)
   Hamiltonian gap to the anisotropic logarithmic transfer. For spatial side
   $N\ge4$, $0\le\theta\le1/100$ and
   $\varepsilon\le1/[4000(1+12N^3\theta)^2]$, the resulting gap is at least
   $8/125$. This step size is sufficient. The survival proof above is
   independent of this schedule and of the YM93 gap.

## Two checks against overinterpreting the results

- **[Finite moments](MOMENTS.md).** Two measures agree through order three
  and give different gaps. We give a sharp compatible edge theorem, including
  the unobserved stationary mass, and a noise-aware rejection test.
- **[Isotropic Wilson pressure](PRESSURE.md).** At $18\tanh\beta<1$ we
  prove an exponential finite-size pressure bound verifying the smallness
  premise in [Truth Mines #1247](https://github.com/tomato414941/truth-mines/pull/1247).
  [Truth Mines #1188](https://github.com/tomato414941/truth-mines/pull/1188)
  already gives a stronger direct spectral conclusion in this region.
  The large-$\beta$ pressure estimate remains open here.

## What was supplied

Einstein calculations use a chosen metric, foliation and observer frame.
The mesh and averaged criteria each have independent regularity hypotheses.
The Yang–Mills calculations use a fixed spatial lattice, specified Wilson
action and vacuum boundary in time. The survival statement alone
leaves uniqueness open. J2 proves it for the specified local words inside
the smaller coupling window. No generic censorship theorem,
isotropic weak-coupling gap, or construction of the full four-dimensional
continuum theory is asserted.

## Replay from the repository root

```sh
python3.12 -IB papers/einstein-wilson-observations/verify.py --check
python3.12 -IB papers/einstein-wilson-observations/test_verify.py
```

The Python 3.12 checks use only the standard library and require no network.
The default command recomputes the record and compares its canonical bytes.
`--emit` prints a candidate record without updating the stored one. Inspect any
differences before replacing it. Source digests detect changes relative to this
record and do not authenticate authorship.

| Record | Exact finite evidence |
| --- | --- |
| G | Five shape inversions, 32 error corners, 729 trace controls and 972 shell sequences |
| U | Message and spectral-tail constants, rational contraction and 834 clipped temporal rows |
| J | 504 boundary propagation controls, calibrated gap factor and rejection of an invalid step or coefficient |
| E | Nine inversions and deletion controls, 512 error corners, link and mesh budgets, Kasner normalization and critical scaling powers |
| S | Quaternion gradient and Laplacian identities on 36 fixtures, time factors, energy and contrast constants |
| T | 256 electric-mode bounds and 15 gap budgets, with a separate noncommuting matrix identity test |
| M | 16 indistinguishable prefixes, a mass-restoring compression, 128 noise corners and a strict threshold |
| P | 1,096 checks of the slab weights against periodic link incidence and rational total variation controls |

The written proofs handle arbitrary parameters and limits. Python checks
finite consequences and detects selected errors. No Lean build, simulation
of a continuum, or laboratory observation is included.
