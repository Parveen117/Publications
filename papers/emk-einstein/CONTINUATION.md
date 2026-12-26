# From EMK cuts to a test of the Einstein field equations

**EFE-8 through EFE-12 · 23 December 2026 · Research draft**

[Original EFE-1–7](README.md) · [Selection theorem](SELECTION.md) · [Curvature recovery](COMPASS.md) · [Matter tests](TARGET.md) · [Exact record](extension.json)

Can the energy seen by an observer be predicted from three spatial cuts? What gravity is lost if the observer forgets the absolute zero? These questions lead to two different results. The first constrains a possible field law. The second determines when that law can be tested.

## The main inference

A pair of nonnegative EMK responses gives a signed sectional curvature through polarization and the mixed transport coefficient, provided the connection descends to spacetime. For a spatial triad keep the three readings $K_{12},K_{13},K_{23}$. Their sum $S$ is the classical Einstein tensor evaluated twice on the observer. A rotation-invariant law using only these three diagonal readings must depend on their sum alone.

[**EFE-11**](SELECTION.md) asks for one such rule that transforms as a symmetric tensor for every metric two-jet. A single algebraic test with $S=x^2-y^2$ forces the response to be $aS-d$ without assuming linearity. Equating this to independently specified matter density for all observers gives, for $a\ne0$,

$$
G+\Lambda g=\kappa T,\qquad \kappa=1/a,\quad\Lambda=d/a .
$$

The converse is exact. For a rule valid only on physical states the paper proves an interval version and gives an example where a single shared calibration value fails. **The crucial open physical question is whether this restricted information really suffices for nature's matter response.** Four-dimensional metric geometry, descent, access to all observer directions in the theorem and a tensorial source are inputs. A dependence on additional fields or curvature derivatives could violate this law.

A tempting stronger identification fails. Imposing the same bounded positive seam coefficient as the negative of every spacelike sectional curvature would allow only constant sectional curvature on a connected region. The signed response retains the changing tidal field. The underlying tagged R12 experiment remains well defined on its own terms.

## What to keep in an experiment

[**EFE-12**](COMPASS.md) gives rational frames, explicit inversion, sharp box-error estimates and an independent density test. All figures below are mathematical design results.

| Record retained at one event | Outcome |
|---|---|
| Individual calibrated plane readings | Seven triads recover all 20 components, even if one reading is missing. |
| A separate unknown zero per triad | Ten triads recover 19 combinations. The lost direction is precisely the constant-sectional-curvature tensor. One absolute plane resolves it. |
| Calibrated sums only | Ten sums recover the Einstein tensor. A nonzero vacuum wave and flat spacetime can have identical sums. |

The ten relative records suffice to test the trace-free equation against independent matter. With stress conservation and consistent spacetime data the missing scale of curvature reduces to one integration constant on a connected patch. The calculation does not predict the observed value of $\Lambda$. The [two-parameter feasibility test](COMPASS.md#5-can-a-single-pair-of-constants-fit-the-observations) also permits either sign of the coupling and bounded errors in both measured quantities.

## Why geometry alone cannot select the matter law

| Question | Answer in the stated winding models |
|---|---|
| [EFE-8](TARGET.md) · What follows from using the tagged observation cost as the field kinetic metric? | With one fixed conversion it predicts a hyperbolic-cosine-squared coefficient. Interpreting the same quadratic shape as physical geometry fails a two-distance comparison, even with a free target scale. |
| [EFE-9A](INVERSE.md) · Could a different common coefficient fit two winding magnitudes? | The exact example demands second field derivatives of 55 and 1 at the same field value. The sharp minimum worst fourth-derivative error in the metric factor is $27/68$. An integrated test avoids differentiating four times. |
| [EFE-9B](WARP.md) · Could a longitudinal warp rescue the constant coefficient? | The required squared radial gradient would have negative sign. A constructed field-dependent coefficient can work locally. A bounded coefficient cannot sustain the full line in this model. |
| [EFE-10](INVERSE.md) · Would perfect stationary measurements identify the action? | An extra interaction and its first variation vanish on all equal-gradient backgrounds. A transverse scalar perturbation separates the models, with example speeds $1$ and $3/4$ in units where light speed is one. |

These are distinct hypotheses with different calibrations. The speed comparison concerns a scalar polarization on a fixed background. It makes no prediction of a changed speed of gravitational waves. All examples are synthetic.

## A test that could change the conclusion

1. Verify tangent descent, frame orientation and scale independently. Use signed paired readings and budget differential drift, finite loop size, frame errors and any surface bending.
2. Record the individual planes before summing. Check the parity condition and bound the errors in reconstructed geometry. Use an independent source measurement in the same frames.
3. With calibrated sums, constrain the coupling and intercept on two separated density values. Keep those constraints fixed and try to reject them with the remaining settings. A surviving fit leaves other laws possible. Incompatible data can also indicate a failed measurement model.
4. In a physical realization of the paired phases, keep field units and period fixed across windings, then excite both polarizations at the same background. Agreement of background geometries alone cannot decide between the actions.

No apparatus, astronomical dataset, new value of a constant, empirical departure from general relativity or historical priority is claimed. The [prior source map](SOURCES.md) and the fixed R12–R14 links in [EFE-8](TARGET.md) identify the earlier EMK work. The individual notes compare the results with classical geometric and field-theory methods.

## Reproduction

From the repository root use Python 3.12 with SymPy 1.14.0 installed.

```sh
python3.12 -IB papers/emk-einstein/verify.py
python3.12 -IB papers/emk-einstein/verify_extension.py
```

The first run checks the unmodified [original record](certificate.json) with 1,071 checks. The second rebuilds [754 further checks](extension.json) offline. It verifies the original input digests and binds the additional files to the new record. Use `--write` with a fresh filename to generate a separate record. A check may cover one value or a full matrix. Symbolic checks complement the written existence, interval and rigidity proofs.

| Module | Checks |
|---|---:|
| [target.py](target.py) | 58 |
| [inverse.py](inverse.py) | 55 |
| [warp.py](warp.py) | 41 |
| [selection.py](selection.py) | 101 |
| [compass.py](compass.py) | 472 |
| [balance.py](balance.py) | 27 |
