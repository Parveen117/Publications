# Replaying the H259–H273 prediction checks

17 December 2026 · Python 3.12 · H273: 8 new groups and 15 rejection controls

These are reproducible checks on specified equations. The JSON files record calculated predictions and input hashes. There are no laboratory observations in this directory.

## H273: joint uncertainty and a direct sign decision

Run only the new stage with `python3.12 scripts/replay_native_qg_exact.py --only H273`. Its eight groups cover unchanged source pins, exact outward elementary functions, the weighted-average and parameter bounds, 108 finite joint-error cases, area and midpoint propagation, H271 witness margins, eight small-spacing family controls, and strict boundaries. Fifteen rejection controls cover invalid inputs, unsupported sectors and unsafe arithmetic. All sign arithmetic uses rational bounds; the symbolic weight identities use SymPy 1.14.0. The supported runtime is Python 3.12.16.

The [new certificate](H273.json) includes the direct tidal intervals for both H271 witnesses with simultaneous errors. It also records a common noisy box containing opposite-sign histories. Run the [reader](uncertain_observer.py) on [the rational example](example_uncertain_observer.json) with `python3.12 -B papers/native-winding-inertia/uncertain_observer.py papers/native-winding-inertia/example_uncertain_observer.json`. A zero exit code means a conditional strict sign; exit code 2 means unresolved or rejected. Passing necessary consistency checks does not prove existence of a compatible history.

H273 reuses H271/H272 through their unchanged hashes. Their predecessor suites and ODE witnesses are not rerun or regenerated for this extension. The 69 groups and 78 rejection controls below belong to the recorded H259–H272 baseline, not to a new cumulative replay. The registry now contains 106 entries; use `--only H273` for this scoped change.

## Recorded H259–H272 baseline commands

```sh
python3.12 scripts/replay_native_qg_exact.py --only H259 H260 H261 H262 H263 H264 H265 H266 H267 H268 H269 H270 H271 H272
python3.12 papers/native-winding-inertia/crosscheck.py
```

The recorded baseline development run used Python 3.12.16, SymPy 1.14.0 and mpmath 1.3.0. The fourteen selected verifiers recompute their records, compare the exact bytes with the committed JSON and fail on any discrepancy. They also ran read-only under Python optimization. No Python `assert` statement is needed for failure. The additional high-precision cross-check is separate. For the current 106-entry registry, omit the selection flag and chapter IDs.

| Claim | Replay | What was checked |
| --- | --- | --- |
| [H259](H259.json) | [verify_inverse.py](verify_inverse.py) | Four groups, five rejections. Phase and strength algebra, derivatives of the original field equations, inverse relations, real first integral, triangle integral and outward arithmetic. Four enclosed trajectories. |
| [H260](H260.json) | [verify_exact.py](verify_exact.py) | Six groups, seven rejections. Stress, graph and bracket, covariance evolution, fourth derivative from the five real ODEs, comparison constants, particle and wave checks. Forty finite comparisons. |
| [H261](H261.json) | [verify_witness.py](verify_witness.py) | Four groups, five rejections. The matched moments, positive classical square, Gaussian Fourier derivatives, strict rational margin, error budget and synthetic decisions. |
| [H262](H262.json) | [verify_shape.py](verify_shape.py) | Four groups, three rejections. The shape variation, pair phases and charge, exact radial integrals and finite norm-to-probability bound. |
| [H263](H263.json) | [verify_evolution.py](verify_evolution.py) | Five groups, five rejections. Radial conjugation, time recursion, two integrated residual calculations, joint projector including leakage and conditional tail bound. |
| [H264](H264.json) | [verify_swap.py](verify_swap.py) | Five groups, five rejections. Product and mixture controls, two-copy projectors, phase drift and correlated-copy traps, the marked tail and exact count bounds. |
| [H265](H265.json) | [verify_neutral.py](verify_neutral.py) | Four groups, five rejections. Local source homogeneity, global circle charge, neutral pair ladder and full residual calculation by two time integrations. |
| [H266](H266.json) | [verify_mirror.py](verify_mirror.py) | Six groups, six rejections. Exchange, Gram rates, probe, finite window, vacuum curvature and proper-time reflection. |
| [H267](H267.json) | [verify_relation.py](verify_relation.py) | Six groups, six rejections. Parallel transport, distance variation, tent weights and finite continuation. |
| [H268](H268.json) | [verify_gap.py](verify_gap.py) | Six groups, eight rejections. Gap interval, synthetic controls and rounded-input discrimination. |
| [H269](H269.json) | [verify_side.py](verify_side.py) | Five groups, six rejections. Orientation, projection bounds and integer test. |
| [H270](H270.json) | [verify_memory.py](verify_memory.py) | Five groups, six rejections. Coherent inverse, opposite tidal signs and 282 rational pairs. |
| [H271](H271.json) | [verify_amount.py](verify_amount.py) | Four groups, five rejections. Contraction, midpoint weights and mixed-source interval witnesses. |
| [H272](H272.json) | [verify_observer.py](verify_observer.py) | Five groups, six rejections. Fifty frame pairs, coherent side, mixed sign margins and a reflected turn. |
| [H273](H273.json) | [verify_uncertain_observer.py](verify_uncertain_observer.py) | Eight new groups, fifteen rejections. Joint finite errors, direct tidal remainder, variable-data reference margins and near-degenerate controls. |

[certificate.py](certificate.py) binds the selected inputs to the results by SHA-256. The winding paper is bound by its LaTeX source. Hashes detect changes relative to the recorded version. They do not authenticate an author. Keep line endings as committed. Only a maintainer intentionally rebuilding a reviewed baseline should call a chapter verifier with `--write`. A mismatch warrants investigation before regeneration. In temporary copies, editing the JSON or the H262 manuscript triggered a mismatch. Changing the kinetic coefficient from $1/10$ to $1/9$ failed the radial norm calculation itself.

## Three kinds of evidence

**Symbolic checks.** The verifiers simplify residuals, compare rational inequalities and exercise rejection paths. The H260 calculation differentiates $\log a$ four times along the original moment flow and compares two initial states. It obtains $(1-E(1)^2)/192$ at fourth order for real initial $E$. An opposite sign and a doubled coefficient both fail. These programs do not mechanically prove every prose argument. Existence, regularity, all-area claims and model assumptions remain subject to review of the written arguments.

**Validated finite calculations.** [enclose.py](enclose.py) uses integer endpoints on a $10^{-60}$ grid. Every product, quotient and displayed decimal interval is rounded outward. It integrates the six real variables $(\operatorname{Re}p,\operatorname{Im}p,\operatorname{Re}E,\operatorname{Im}E,A,\log(a/a(1)))$ from (21), without inserting the predicted sign or coefficient. For H259 the initial data have $\Delta^2=0$ so the moment flow agrees with the single-field equations.

1. At each step of length $1/32$ enlarge each initial interval by $1/2$ on each side. Require initial data plus the interval of elapsed times times the right-hand side on this entire tube to lie strictly inside it. Smoothness at $r\ge1$ and the first-exit argument then enclose the trajectory. A failed tube is an error.
2. For $W(z)=F(z)/(r+z)$ use $W_k=(F_k-W_{k-1})/r$ for the local Taylor coefficients. At the initial box compute orders zero through 17. On the full tube and area slab enclose the normalized derivative of order 18 by the same recursion at arbitrary base points. Taylor's remainder then bounds each component. Evaluate by interval Horner steps. The printed 22-place decimals include the enclosure width.
3. For H259 the comparison threshold uses the positive series for $2\operatorname{atanh}(1/49)=\log(25/24)$ with a geometric tail bound. For H260 both ends of each interval are compared with the exact rational limits in equation (22). The 40 readings cover five windings $1,-1,2,-2,4$, four initial shear sources $0,4/5,12/13,9999/10000$ and two increments $1/(4|\nu|),1/(2|\nu|)$. They are 40 deterministic comparisons, including correlated endpoints. They are not independent experimental trials.

| Quantity | Outward interval |
| --- | --- |
| H259 three-area score at $\nu=0$ | $[-0.0081307044060122853727,-0.0081307044060122853726]$ |
| H259 score at $\nu=1$ or $-1$ | $[0.0087511527654932883407,0.0087511527654932883410]$ |
| H260 $D(1/2)$ at $\nu=1,\Delta^2=9/25$ | $[0.0000676602915464005810,0.0000676602915464005811]$ |

**Separate numerical cross-check.** [crosscheck.py](crosscheck.py) evolves the lift $C$, two columns of the Maxwell potential, shear and log circumference with mpmath at 55 decimal digits. It reconstructs the moments from the field rather than integrating their closed ODE. It checks $\det C=r$ and compares with the printed enclosures for windings $1,-2$ and initial $E=1,4/5,0$ at the outer window endpoint. All six matched. This solver is a consistency check. The rigorous truncation and rounding bounds belong to the integer interval calculation.

## Optional independent calculation of the exchange probabilities

[Run the Galerkin cross-check](crosscheck_exchange.py) with NumPy and SciPy (tested with 2.3.5 and 1.17.0). These are optional dependencies outside the exact runner.

```sh
python3.12 papers/native-winding-inertia/crosscheck_exchange.py
```

The script constructs an orthonormal radial basis separately for each angular harmonic by two passes of Gram–Schmidt with 100-point Gauss–Laguerre quadrature. It uses the kinetic energy form and integrates the projected Schrödinger equation with DOP853. The calculation shares the stated physical model but uses neither the trial weights nor the polynomial residual recurrence. It checks four different radial dimensions and occupation cutoffs in each sector. The last two estimates must agree to within $10^{-9}$.

| Model | Two excitations, one packet | Double minus, two copies |
| --- | ---: | ---: |
| Marked | 0.00702258774 | 0.00718218560 |
| Neutral | 0.01376819999 | 0.01411743472 |

The entries are approximate probabilities on a scale of zero to one. Agreement across cutoffs is a consistency check. The rigorous limits come from the residual calculations in H263 and H265.

## How a reading could disagree

The following are **synthetic examples** of [audit_readings.py](audit_readings.py). The script accepts decimal or rational arguments. It cannot establish that an apparatus satisfies the required preparation, clocks, independence or error budgets.

```sh
cd papers/native-winding-inertia
python3.12 audit_readings.py winding 0 0 0.00875 0.00005
python3.12 audit_readings.py compare 1 1/2 9/25 0 0.02351345 0 0.02344579 0.00000001
python3.12 audit_readings.py witness -- -0.36788 -0.36788 -0.40601 -0.40601 16384 1/240
```

- **winding** takes three log circumferences at exact marked areas 4, 5, 6 and an individual absolute error. It returns the score interval and the classes left by the necessary sign and lower-bound tests. An interval fully in the forbidden gap rejects the normalized H259 family under the stated controls.
- **compare** takes winding, area increment, $\Delta^2$, the two log readings for the second-moment preparation, the two for the single-field reference and the individual log error. The interval of possible differences is widened by four times that error. If it misses the analytic window, the joint model and preparation fail this test. For the stated example the necessary window is $[1/57600,1/6400]$. Agreement with this broad bound alone does not validate the full predicted curve.
- **witness** takes four mean cosines in the order of [H261](H261.md), the fixed count per setting and an independently established per-setting bias bound. A rejection is conditional on the projection and sampling assumptions. The supplied values are rounded examples.
- **H262** uses its own initial packet, shape Hamiltonian and fixed occupation basis. A sufficiently precise measured probability interval disjoint from $(1/500,1/64)$ at $r=11/10$ challenges that combination. [The calculation](H262.md) bounds evolution error only. It supplies no real apparatus or empirical error model.

- **H263** uses the same packet as H262. The new bounds for occupation two are 0.669%–0.739%. The joint test requires coherent shape and matter measurements. [Section 5](H263.md#5-three-settings-no-discarded-events) gives the fixed decision and bias budget. No trial may be discarded on the basis of its projection outcome.

- **H264–H265** compare exchange signs on two copies. [H264, section 5](H264.md#5-a-fixed-count-protocol-and-an-explicit-failure-budget) specifies 6,144 independent pairs and a maximum of two incorrectly labeled outcomes. The synthetic command below runs from the paper directory. Supply counts for ++, +−, −+, −− in that order, then the independent bound on relabelings. Do not use the rule for lost trials or unbounded drift. This is a separability test. Distinguishing the two [occupation and sign intervals](H265.md) needs its own precision analysis.

```sh
python3.12 swap_readout.py 6125 1 1 17 2
```

The certificates test distinct conditional predictions. They cannot turn a mismatch into an attribution to one particular physical cause.

## Additional checks for the retained record

From this directory the following commands are independent of the default registry.

```sh
python3.12 gap_readout.py example_triangle.json
python3.12 crosscheck_memory.py
python3.12 sweep_triangle.py --first 0 --last 24
```

The first command estimates the moment gap from rounded synthetic data using only standard Python. The second integrates the original coherent field and fits two mixed endpoint records with SciPy and NumPy. Floating-point results are diagnostic. The exact mixed witnesses in H271 use rational enclosures separately.

The last command is a longer optional interval stress test. It checks 25 integer windings, 41 initial source magnitudes and four spacings for each pair, giving 4,100 cases. Each output row gives winding, count, maximum raw interval width in units of 10⁻⁶⁰ and SHA-256 of the ordered integer endpoint rows. Use [the recorded rows](triangle_sweep.txt) for comparison. At zero winding with a fully coherent real source the turn bound saturates, since the signed slope is monotone along one geodesic and its acceleration magnitude is exactly half the response density. In the stationary case the turn vanishes and the response is one. The sweep checks containment at these equalities. For the other sampled cases it checks strict margins. The sampling grid does not prove a universal strict inequality.
