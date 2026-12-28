# Source map for winding and inertia

The incoming project sources are on the [H258 revision](https://github.com/Parveen117/Publications/tree/0c945f3b50cf64b44e9826d635a087f5b907684b). All references below use paths in this repository unless marked external.

## Observation and calibration

[H273](H273.md) extends the H272 diagonal observer by finite uncertainty intervals. The H271 uniform bounds and witness records are reused from [Publications at 82ccdc7729fe351f6402de13449aab05a22b1ab1](https://github.com/Parveen117/Publications/tree/82ccdc7729fe351f6402de13449aab05a22b1ab1). The new proofs supply simultaneous error budgets, the weighted-average tidal remainder, variable-spacing reference stability and a near-degenerate uncertainty obstruction. [The reader](uncertain_observer.py) uses the unchanged integer interval primitives in `enclose.py`; [the new verifier](verify_uncertain_observer.py) checks old source pins without regenerating H271/H272 evidence. The physical link budgets and the underlying moment law remain supplied assumptions.

[H272](H272.md) uses [CRC-1](../native-cut-record-completeness/THEOREM.md) for factorization, [H267](H267.md) for shape distances, [H269](H269.md) for orientation, and the H270 and H271 records for tests. Frame links are supplied.

## Relations across three cuts

- [H267](H267.md) takes the parallel lift and probe from [H266](H266.md) and the moment flow from [H260](winding.tex). It derives the finite response inequality.
- [H268](H268.md) and [H269](H269.md) use the normalized first cut. [triangle.py](triangle.py) extends the [H260 Taylor series](enclose.py) with the normalized lift. The signed example requires an oriented comparison.
- [H270](H270.md) chooses general initial data in the real coherent sector at zero winding. [H271](H271.md) keeps zero winding and allows mixed moments. The mixed witnesses use the same interval solver with real inputs. The optional independent [numerical check](crosscheck_memory.py) uses SciPy.

## Mirror calculation

[H266](H266.md) uses [H259-T2 and H260](winding.tex) for the area clock, parallel lift, source balance and reduced probe. It changes the initial data for the independent vacuum comparison and drops the area clock for the full reflection test.

## Project dependencies

| Source | Use | Additional step in this note |
| --- | --- | --- |
| [H199](../native-mixed-cut-electrovac-feedback-lift/THEOREM.md) and [H254](../native-common-calibration-mixed-law/THEOREM.md), equations (1), (2), (7) | Marked metric, transverse potential, normalized stress, two null calibrations and mixed law | Restrict to a homogeneous marked Gram on a cylinder. Use the same normalization for the matter action per unit marked transverse area. |
| [H257](../native-euler-cut-inverse/THEOREM.md) | Rescaled complex fields, mixed product and reconstruction of strengths | Use regularity and periodicity to remove the local strength freedom in this sector. |
| [H258 manuscript](../native-generalized-euler-return/return.tex) and [Generalized Euler source comparison](../native-generalized-euler-return/SOURCE_MAP.md) | Unit initial preparation, periodic fields, shear balance, zero-turn solution and retained intensity | Recover the winding magnitude from circumference alone and derive proper-time, energy and probe consequences. The scalar Euler sign is unchanged for integer winding. |
| [H241](../native-duality-helical-einstein-maxwell-sector/THEOREM.md) | Related rigidity of a duality phase in a rotating spatial metric | H259 treats a spatially constant transverse Gram. It proves the reduction directly, without dividing by a spatial rotation number. |
| [H234](../native-helical-quantum-area-clock/THEOREM.md) | Comparison with the quantized coupled helical sector | H260 keeps the metric classical and reduces the Maxwell cosine sector at a fixed phase before quantization. Its Hamiltonian and constraint scope differ. |

## External comparison

The momentum contribution from a circle is standard Kaluza–Klein kinematics. See [Extra Dimensions, sections 3.1–3.2, equation (10)](https://www.physics.ucla.edu/~yasuda/Lecture%20Notes/Notes/qft/extra-dimensions.pdf#page=7) for a fixed-radius scalar example. Page 9 derives the reduced ray action and the common wave correction in this moving geometry. The circle is one of the spatial directions already present in the H258 metric.

## Checks on interpretation

1. **Classical inverse problem.** The trace criterion fixes the initial field strength and shear. Its converse constructs a solution within that family. It makes no uniqueness claim over arbitrary spacetimes.
2. **One quantized source.** The sine phase is fixed by preparation. The invariant graph gives a nondegenerate pair. The effective action unit incorporates the stress and cell normalization. Matching the physical value of Planck's constant needs a unit map.
3. **Semiclassical feedback.** The state sources the geometry through unsubtracted, symmetrically ordered quadratic moments. The lower bound follows from positivity. A classical distribution on the same mean metric also propagates those moments. A quantum interpretation needs independent information.
4. **Independent probe.** Fixed circle momentum is a separate preparation. The finite comparison holds at matched area and small positive area increment. It gives no identification of the source harmonic with a particle species.
5. **Verification.** The proofs, controls and assumptions are in [winding.tex](winding.tex) and [winding.pdf](winding.pdf). [Python replay and error controls](VERIFICATION.md) cover selected identities and finite predictions. No experimental observations or fits are included.

## Follow-up work

- [H264](H264.md) uses the local exchange projectors studied by [Mintert and Buchleitner](https://arxiv.org/abs/quant-ph/0605250) and the H263 packet. It gives a conditional sign ceiling and an integer count test. [H265](H265.md) changes the marked reduction by imposing global translations after quantizing both Maxwell amplitudes. The common-domain argument uses the theorem cited in H263. Its [radial code](neutral.py) changes the ladder, channel normalization and norm integral.

- [H263](H263.md) applies the Kisyński common-form theorem to the marked H262 model and its packet, then bounds two projectors. [Radial arithmetic](radial.py) and [Python checks](verify_evolution.py) verify the finite calculations. The domain argument and physical interpretation require separate review.

- [H261](H261.md) uses the same one-pair commutator at a different state preparation. It compares four field quadrature settings using an explicit positive-square test. See its section 4 for prior work on phase-space tests.
- [H262](H262.md) uses H260's marked pair and shape equation to choose a reduced action. The coupled shape quantization draws on [H234](../native-helical-quantum-area-clock/THEOREM.md) and [H245](../native-duality-winding-quantum-area-clock/THEOREM.md). Those chapters impose spatial constraints in other sectors. The new probability bound assumes a marked reference and regular area evolution.
