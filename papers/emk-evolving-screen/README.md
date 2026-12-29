# ES-1–42 · Can a different screen reveal what the same cut hides?

**24 December 2026 · Mathematical research draft**

A detector receives three coordinates through a fixed cut and displays two. Suppose two inputs agree on the displayed pair and differ in the third coordinate. The receiver can exploit an independently accessible third signal. It cannot recover that signal by processing a saved two-coordinate image alone.

The main result separates **how far a screen has to move** from **how a family of screens turns**. In the model below three equally economical receivers have different curvature. A constraint that preserves the first measured vector can force a nonzero integrated curvature when the required sensitivity varies. The screen can generate this effect even with a flat source.

| Question | Result | Proof |
|---|---|---|
| What survives the cut? | A target must be constant on the fibres of the upstream cut. | [ES-1](THEOREM.md) |
| How much new memory is needed? | The rank of the target on the remaining blind directions. Fixed requests commute at the level of cumulative spans. | [ES-2](THEOREM.md) |
| What if the screen cannot grow? | Paired EMK apertures attain the sharp worst-case error at a fixed squared chordal cost, even against adaptive competitors. | [ES-3–4](THEOREM.md) |
| How can a reading choose the next setting? | Preserve its direction and couple the orthogonal port to the missing component. | [ES-5](CURVATURE.md) |
| Is minimum change itself curvature? | No. The ordered response depends on how tilt and direction vary together. Boundary winding and unequal boundary costs give a sharp flux bound. | [ES-6–7](CURVATURE.md) |

## ES-37–42 · Do the records themselves follow geodesics?

[Metric, paths and two connections](RELATION_METRIC.md) start with equal-weight EMK records modulo translation, scale and common phase. Requiring every available quarter-turn of a connected graph to preserve a smooth Riemannian metric fixes the metric up to scale. A free law depending only on position and velocity, covariant under these contacts and invariant under reversal of its parameter, then follows geodesics. An actively repeated contact selects a moving geodesic only at contrast share $1/2$ on the normalized space.

[Relative acceleration and finite controls](RELATIVE_ACCELERATION.md) distinguish a marker rotation, curvature of the relation space and the acceleration imposed by a drive. Two four-role preparations agree on both initial shares and the signed component $C$. Their sectional curvatures are $7/4$ and $4$. Keeping the **sum** of the same two opposite-turn readings distinguishes them. For a second matched pair the free paths meet while a common drive preserves their separation exactly.

| What changes? | What the test shows |
|---|---|
| Marker transport alone | Its curvature density can be positive, zero or negative at a fixed preparation with unchanged metric curvature. |
| Retain the size $\sqrt M$ | Three-role angular sectional curvature becomes $3/M$ and radial planes have value zero. |
| Keep the full centered vectors and their common phase | The original vector metric is flat. |

These are geometric and dynamical comparisons in a space of records. The parameter has no calibration to physical time. An empirical tidal force remains open.

[Exact path and inverse code](geodesic.py) · [Verifier](verify_geodesic.py) · [270 checks in 42 groups](geodesic.json)

```bash
cd papers/emk-evolving-screen
python3.12 -IB verify_geodesic.py
python3.12 -IOB verify_geodesic.py
```

Seven suites total 2,004 checks using Python 3.12 and SymPy 1.14.0, including related identities and synthetic controls. The all-rank symmetry argument and geometric proofs are in the notes.

## ES-31–36 · Does orientation return with the records?

Start with three two-coordinate records and turn the difference at AB by a quarter-turn, keeping the pair mean fixed. Compare the squared gap at BC on opposite turns. Their signed difference measures a component of screen curvature. The square recovers the earlier [IF-10 reciprocal potential](https://github.com/Parveen117/Publications/blob/3c23403224ba785e866fcfd3a74cbdc359d353ff/papers/emk-einstein/RECIPROCAL.md) at its stated calibration.

[Collective screen evolution](COLLECTIVE_SCREEN.md) gives the update and inverse in three scalar coordinates with one constraint. Two mirror preparations have identical pair lengths. The next normalized BC readings are $15/16$ and $3/16$. The missing sign distinguishes them.

[The four-contact return](RETURN_WINDING.md) separates source return, transported orientation and smooth curvature. Repeat the same AB contact four times. The original records return exactly. For every continuous local rule that respects incoming phase and leaves a stationary screen alone on the specified domain, some preparation returns the carried axis reversed. Over the full sphere of centered three-role rays, smooth phase transport has integrated connection curvature $2\pi$. These are results about a chosen space of comparisons. They supply no spacetime metric or law of gravitation.

[Exact operations](orientation.py) · [Verifier](verify_orientation.py) · [267 checks in 45 groups](orientation.json)

```bash
cd papers/emk-evolving-screen
python3.12 -IB verify_orientation.py
python3.12 -IOB verify_orientation.py
```

The ES-1–36 suites total 1,734 checks with Python 3.12 and SymPy 1.14.0, including dependent identities and synthetic controls. The general arguments are in the notes. The examples include complete source return, reversal, orthogonal jumps, a sparse-contact failure and signed-gap uncertainty.

## ES-25–30 · What is the minimum structure needed to follow a turn?

Suppose three real input coordinates can turn inside a larger signal space. One fixed continuous receiver produces three real numbers. The decoder knows the angle. Somewhere during a half-turn, two opposite inputs produce **exactly the same reading**. Four appropriately chosen real readings suffice at every angle. The input subspace can be arbitrary within the active EMK blocks.

[Odd and even screens](PARITY.md) derive the sharp two-setting leakage bound for the normalized anticommuting pair, characterize equality and test the effect of repeated projections. A screen that intervenes can reduce the discarded signal while changing the motion.

[The extra channel](EXTRA_CHANNEL.md) proves the nonlinear collision for every odd input dimension $k$, constructs a fixed $k+1$ row receiver and bounds its worst noise amplification by $\sqrt2$. The construction can change all rows. A finite menu has an exact error law in terms of its largest gap.

A moving receiver with only $k$ outputs must distinguish orientations even when the geometric subspace returns. For inputs in the unit ball, bounded output noise $\varepsilon>0$ and required worst error $\tau<1$ with $\tau>0$, the smallest possible normalized return change is $\varepsilon/\tau$ when feasible. A signed angle supplied before measurement can provide the distinction. The mathematics leaves its physical origin open.

The range of possible inputs matters. If a scalar input is known to be exactly $+1$ or $-1$, a signed moving receiver of gain $1/50$ followed by a sign decision is exact under noise $1/100$. The full unit interval also contains small inputs whose signs are ambiguous at that gain. Its best worst error is $1/2$ under the same return constraint.

[Receiver design](parity.py) · [Verifier](verify_parity.py) · [234 checks across 33 groups](parity.json)

```bash
cd papers/emk-evolving-screen
python3.12 -IB verify_parity.py
python3.12 -IOB verify_parity.py
```

The ES-1–30 suites total 1,467 checks including related identities and synthetic controls. The general proofs are in the notes. The tests use Python 3.12 and SymPy 1.14.0.

## ES-19–24 · Is a small residual safe to ignore?

[Order, error and repeated flow](RESIDUE.md) use eight signed settings to measure what is lost by dropping the three-way interaction. The smallest possible uniform discrepancy of the reduced model is exactly the absolute value of that contrast. Separate instrumental bounds give three decisions for a chosen tolerance. An omitted effect may be acceptable for one step and unacceptable after repetition.

For a repeatable EMK loop with coefficient $201/10100$, a single reading departs from one by less than two percent. The same initial input yields a reading strictly between $7.2$ and $7.3$ after 100 loops. The controls allow arbitrarily small nonzero coefficients. A required gain and a fixed horizon set a conditional minimum.

[Finite screen and two-source test](TWO_SOURCES.md) derive the exact step response $\chi=h^2r^2/(r^2+h^2)^2$. A finite probe can make an inverse-square coefficient appear 36 percent smaller. Two steps fit a common gain and radius. A third tests the fit. Newtonian interaction follows with a calibrated Euclidean distance, inertial masses, clock and signed radial coupling. An anisotropic control keeps the inverse-square scaling and full sphere flux but gives nonzero closed-path work.

[Analysis code](residue.py) · [Synthetic readings](synthetic_loop.json) · [Verifier](verify_residue.py) · [160 checks across 25 groups](residue.json)

```bash
cd papers/emk-evolving-screen
python3.12 -IB residue.py synthetic_loop.json --loops 2
python3.12 -IB verify_residue.py
python3.12 -IOB verify_residue.py
```

Use exact integers or quoted rational numbers. Each sample specifies order and two control signs, a reading and its absolute error bound. The positive gain range, residual contrast drift bound and omission tolerance must be justified independently. The optional loop forecast uses the nonnegative coefficient interval for one fixed ES-21 loop without reset. Without that option the code tests the single contrast alone. The synthetic example gives a positive sign, unresolved single-reading acceptance and an excessive two-loop departure at tolerance $1/4$.

The additional verifier uses SymPy 1.14.0. The ES-1–24 suites total 1,233 checks including related identities and synthetic controls. The equations and extremal proofs are in the two notes. No measured gravitational anomaly, physical minimum length, free energy or laboratory validation is claimed.

## ES-13–18 · Which quantities can be derived before setting a target?

[Continuation and accuracy](AUTONOMY.md) start from the primitive quarter-turn and a visible cut. Any representation that carries the action and the same visible distinction must separate the complementary branch. For a unit-normalized turn the intrinsic hidden-to-visible gain and the sharp prediction ambiguity follow from the branch order defect. A choice of acceptable error or hardware scale remains additional data.

[Autonomous comparison](SELF_RESPONSE.md) first keeps the earlier receiver access. A smooth screen driven solely by the visible ray has zero local two-form away from the origin. We then allow the full current signal to form a quarter-turned reference **before compression**. This extra interaction gives a closed screen evolution with no preset gain, tolerance or noise. A control with an unturned reference has the same signed curvature and zero projected signal.

| At input $(3,4,12)$ | Exact result |
|---|---|
| Displayed pair and recovered third coordinate | $(5,60/13)$ gives $12$ |
| Frozen and fully responding sensitivities | $5/13$ and $(5/13)^3$ |
| Distance to unbounded inversion in the output plane | $5/(13\sqrt{2})$ |
| Curvature over one four-step cycle at fixed laboratory axes | $(12,3,-12,-3)/2197$ |

[Model](autonomous.py) · [Verifier](verify_autonomous.py) · [390 checks in 28 groups](autonomous.json)

```bash
python3.12 -IB papers/emk-evolving-screen/verify_autonomous.py
python3.12 -IOB papers/emk-evolving-screen/verify_autonomous.py
```

The packet uses Python 3.12 and SymPy 1.14.0. The tests check exact algebra, differentiated projectors, matrix transport, inverse bounds, finite controls and a four-turn orbit. The general necessity and nonuniqueness statements are proved in the text. The ES-1–18 suites total 1,073 checks, including related identities and synthetic witnesses. This is a conditional law for receiver geometry. Neither the reference interaction nor a physical gravity law is selected by the primitive algebra.

## ES-8–12 · Can the screen start with no stored past?

[ES-8–10](PRESENT.md) replace the earlier two-exposure protocol by one current signal. No old reading is supplied. A quarter-turn sends the previous first coordinate into the present third coordinate. Two preparations now display $(2,4)$ yet their next first readings are $-1$ and $+1$. A predictor restricted to the visible pair needs one scalar delay. A receiver that can use the current third channel can read the missing distinction directly.

At gain $3/5$ and terminal error radius $1/100$, the best guaranteed absolute error is $1/60$. Attaining it forces the screen plane to contain the present visible vector. A noiseless oblique control recovers the scalar without that property. The first result uses a bounded-noise objective and exact instantaneous steering. It concerns the geometry of the aperture. The output alone need not retain the vector's azimuth.

[ES-11–12](WINDING.md) derive winding even under a weaker finite-error condition. A smooth family of independently calibrated screens has integrated order response $2\pi/5$ between gains $3/5$ and $4/5$ under the stated hypotheses. The derivation uses current settings only. An observed rotation would require an extra transport experiment.

[Current receiver](present.py) · [Exact verifier](verify_present.py) · [378 checks in 31 groups](present.json)

```bash
python3.12 -IB papers/emk-evolving-screen/verify_present.py
python3.12 -IOB papers/emk-evolving-screen/verify_present.py
```

The additional replay uses the same Python and SymPy versions as ES-1–7. It checks symbolic identities, noise-disk witnesses, different current histories, static projector comparisons and negative controls. The universal ambiguity formula, interval argument and winding obstruction are written proofs. No material implementation or temporal irreversibility is inferred. The original ES-1–7 proof files and certificate are unchanged.

## ES-1–7 · One exact two-exposure experiment

Let each reading have Euclidean error at most $1/100$. Require the hidden coordinate to be accurate to $3/100$. The cheapest second setting has squared chordal cost $9/25$. For a first record $(3,4)$ retain the unit row $(3/5,4/5,0)$ and take the new row $(-16/25,12/25,3/5)$. On the input $(3,4,2)$ this row reads $6/5$. Divide by $3/5$ to recover $2$. The first record determines the two rows before the third component is measured.

A second experiment carries an oriented marker while the direction of the first record makes one positive turn. At that same cost the fixed, following and reflected rules predict returns of $0^\circ$, $+72^\circ$ and $-72^\circ$ respectively in the selected transport. Only the following rule preserves all first vectors. This comparison holds the upstream cut, the target and error budgets fixed. It measures the receiving protocol.

## Exact replay of ES-1–7

In Python 3.12 with SymPy 1.14.0 installed, run from the repository root.

```bash
python3.12 -IB papers/emk-evolving-screen/verify.py
python3.12 -IOB papers/emk-evolving-screen/verify.py
```

The [verifier](verify.py) compares 305 checks in 28 groups and UTF-8 source hashes with [certificate.json](certificate.json). The [implementation](screen.py) includes a cut-loss witness, a minimal record extension, an exact noise-to-tilt calculation and a screen selected from the measured vector. No external data, repository checkout of other projects or network access is needed for the replay. The optional `--write PATH` creates a separate new reference and refuses overwrite.

Counts include related identities and control cases. Each matrix equality counts once. The checks cover algebra, exact ambiguity pairs, arbitrary-parameter identities, several ranks, sign reversal and deliberately mismatched signals. The general minimax lower bound, the conditional winding implication and the smooth-transport argument are written proofs. No laboratory performance, gravitational dynamics, autonomous physical selection law or priority claim follows.

## What is inherited and what is supplied?

- [Cut topology](../../EMK_CUT_TOPOLOGY.md), [CF-1](../coherence-first-thermodynamics/THEOREM.md) and [recognition residue](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/RECOGNITION_RESIDUE_CALCULUS.md) give the distinction, tagged complement and typed record. The geometric calculation additionally chooses a finite real representation with a positive calibration.
- [MR-02](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/893fdfad347d1560db506f841e1a47ae726a3250/theorum/morphic_recognition/02_path_blindness_minimal_memory_repair.md) and [CRC-1](../native-cut-record-completeness/THEOREM.md) supply the kernel and minimum linear record criteria. [NTO-12](../native-thermodynamic-curvature/lambda-constitutive/THEOREM.md) separates receiver choice from the equilibrium source. [R11](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/27bd4a3ea14b915f7ca283bdc90647232c9b226b/02-relational-response/SPECTRAL_CURVATURE_OBSERVER_R11.md) supplies the hidden-loop example. Local sources were read at [Publications decba766](https://github.com/Parveen117/Publications/tree/decba766cc50be5dad6ca5bc790c6ae215611dc9).
- The squared chordal metric is classical. See [Conway, Hardin and Sloane, equation 5.4](https://arxiv.org/pdf/math/0208004#page=20). In three dimensions the plane perpendicular to a unit normal is the sphere's tangent plane. The marker calculation agrees with [classical latitude transport, Example 18.10](https://math.ucla.edu/~sucharit/120A-notes.html). A conventional orthogonal receiver with the same rows gives identical results.
- The development here joins a two-reading bounded-error contract to an explicit receiver selected by a measured vector and compares its curvature with equally optimal alternatives. The error model, geometric cost, preservation rule and marker transport are declared inputs. The fixed cut by itself selects none of them.
