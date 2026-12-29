# Can the EMK seam be a path of free fall?

**EFE-13 through EFE-17 · 23 December 2026 · Research draft**

[Original translation](README.md) · [Field selection and inversion](CONTINUATION.md) · [New replay](paths.json)

Imagine releasing a probe tangent to the path along which two calibrated readings agree. Does the probe stay on that path? The answer depends on the two readings. A comparison of **opposite clock responses** gives a general local criterion. A comparison of **two transverse lengths** admits both freely falling and accelerated histories. The difference can be determined with an additional measurement across the seam.

## The path question

| What is compared? | What follows? | What can fail? |
|---|---|---|
| [Opposite clock rates](CLOCKS.md) at small proper distances | Vanishing first signed coefficient in three independent directions along a timelike path is exactly free fall. Second coefficients measure tidal curvature after rotation correction. | Equal readings even at several finite distances can hide acceleration in an exact vacuum solution. |
| [Two marked transverse lengths](SEAM.md) with one polarization in vacuum | An equality path orthogonal to the two symmetry directions is geodesic precisely when $W=(dZ/d\tau)/\sqrt t$ is constant. | The two lengths can stay equal as the path requires nonzero thrust. |
| [The same experiment with a second polarization](SEAM.md) | The signed gradient across the seam of the off-diagonal response supplies the missing term. | The same path, clock and entire on-path orbit metric allow accelerations $0,+3/10,-3/10$ at the reference event. |
| [A permanent geodesic seam](PERSISTENCE.md) in the expanding, spatially varying, polarized periodic vacuum | Such a path must stay at a fixed spatial coordinate where the signed contrast is odd under reflection. | Local moving solutions need not persist. The theorem requires a periodic metric and the whole future interval. |

In the middle rows $t$ measures orbit area, $Z(t)$ is the spatial graph in the marked areal coordinates and $\tau$ is proper time. Free fall means zero proper acceleration. Tidal gravity means relative acceleration of nearby free probes. Wave propagation has its own test, given here by the null characteristics $dZ/dt=\pm1$. A timelike equality path cannot itself be a wave characteristic.

### A prediction from the path

In the polarized vacuum model a regular analytic moving geodesic seam determines the local field up to one clock calibration and exchange of the marked axes. For $Z=t^2/4$ near $t=1$ and $d\tau/dt=1$ at that event, the predicted three fractional relative accelerations are $(-1/2,-1/2,+1)$ in the chosen units. The central probe reads **zero** proper acceleration. [The derivation](SEAM.md) obtains these rates from the neighboring symmetry paths and checks the transverse entries directly by the Riemann tensor. These are synthetic local data.

For arbitrary smooth metric geometry [the clock protocol](CLOCKS.md) also gives a rational design using five observer velocities with four directions each. Its twenty second-order readings reconstruct the full algebraic curvature. Four velocities leave at least two components invisible even if every spatial direction is available. This experiment uses a different input from the [seven spatial triads](COMPASS.md) of EFE-12.

## What else can be derived from the framework?

* **[EFE-13 · Signature](SIGNATURE.md).** Suppose every singular positive Hermitian response is null for a normalized quadratic interval, including mixed records. Then exactly two complex labels survive among $n\ge2$. The interval is $-4\det Q$ with one time sign and three space signs. At three labels the sharp minimum worst boundary discrepancy is $3/5$. An invertible spacetime coframe, transport and physical interpretation remain separate requirements.
* **[EFE-14 · Gravitational strength](COUPLING.md).** A common rescaling of the classical action hides the absolute coupling in the autonomous matter family. A calibrated pair of impulses and three boosted curvature contrasts recover it conditionally, even with different common zeros in the three triads. The procedure needs an independent momentum standard. It does not predict Newton's constant from dimensionless information.
* **[EFE-15 · Evolution](EVOLUTION.md).** On the polarized cylinder, two null Ricci laws imposed throughout force the complete vacuum equations whenever there is spatial variation. In the homogeneous case they leave a missing equation for the mean momentum. Two polarizations permit a separate failure. A pair of incoming null records determines a local polarized solution with a sharp bound on slope errors.
* **[EFE-17 · Richer observer data](SPECTRUM.md).** Even when all entries of the spatial curvature matrix are admitted, universal tensor compatibility forces an affine trace law. The paper gives uniform error bounds on a bounded input cube and a nonlinear rejection example. The quantifier over all kinematic inputs remains a strong assumption.

These are conditional results in different sectors. The response-cone hypothesis alone cannot supply the metric in the seam example. The vacuum calculation uses classical field equations. The result about tensor compatibility restricts admissible rules and cannot establish that nature obeys any of them. No astronomical data, detector performance or historical priority is claimed.

## How to challenge the hypothesis

1. Mark the two symmetry directions and fix their relative units. Determine the path from equality of the directional readings without tuning it to an accelerometer.
2. Measure proper time and the area coordinate independently. Check whether the path is timelike. In the polarized sector test the constancy of $W$ and the endpoint inequality of [EFE-16A](SEAM.md).
3. Retain the signed off-diagonal derivative across the seam when the second polarization is allowed. Predict the force required to stay on the path and compare with independent acceleration data.
4. Compare nearby free probes against the predicted tidal signs. Use rate differences at more than one spacing and bound the higher derivatives. Passing a finite equality test alone cannot certify free fall.

## Reproduce

Use Python 3.12 with SymPy 1.14.0 installed. From the repository root run all three offline records.

```sh
python3.12 -IB papers/emk-einstein/verify.py
python3.12 -IB papers/emk-einstein/verify_extension.py
python3.12 -IB papers/emk-einstein/verify_paths.py
```

The earlier [1,071](certificate.json) and [754](extension.json) checks and their texts are unchanged. The third replay adds [386 checks](paths.json) and checks the input digests of both earlier records. Use `--write` with a fresh path for a separate comparison file.

| Module | Checks | Main controls |
|---|---:|---|
| [signature.py](signature.py) | 60 | Boundary probes, signed phase and coframe |
| [coupling.py](coupling.py) | 39 | Independent impulses, curvature contrasts and noise corners |
| [evolution.py](evolution.py) | 64 | Two null laws, homogeneous gap and two-polarization failure |
| [seam.py](seam.py) | 71 | All coordinate Ricci entries, path force, inverse and two independent tidal calculations |
| [persistence.py](persistence.py) | 35 | Energy identities, exact Bessel solution and finite exclusion bound |
| [clocks.py](clocks.py) | 80 | Clock jets, recovery matrix and finite-spacing vacuum controls |
| [spectrum.py](spectrum.py) | 37 | Boost and angular tests, affine bounds and adverse spectral rule |

Counts refer to scalar or matrix predicates. Existence, uniqueness, convergence and statements over continuous families use the written proofs.
