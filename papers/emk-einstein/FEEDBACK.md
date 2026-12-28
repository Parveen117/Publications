# How can one relation change the next?

**IF-1–6 · EMK interaction, winding memory and a test of gravitational paths**

[Previous derivation](ORIGIN.md) · [The path calculation](TIDES.md) · [Python verifier](verify_feedback.py) · [Exact record](feedback.json)

Start with two ordered operations on a signed pair. No event coordinates, material clock, gravity or probability enter the first calculation. The central question is what changes at the shared role when the first relation has left a mismatch.

## 1. An example before the general results

Let $R$ be the EMK quarter turn, $K$ parity and $X$ exchange. Put $a=0$ and $b=(1,0)^\top$. The two opposite returns $W=R$ and $W=-R$ have the same squared mismatch $D_W=2I$. If a comparison preserves the joint size, fixes agreement and acts faithfully by the marked quarter turn on the difference, [the updated record](INTERACTION.md) is

$$
b'=b+\frac{I-W}{2}(a-b).
$$

Thus $b'$ is either $(1,1)^\top/2$ or $(1,-1)^\top/2$. Now let the next relation be the unique reflection fixing the new line through $b'$. The previous comparison was $K$. It becomes **$X$ or $-X$**. A fresh probe gets opposite answers although the preceding mismatch strengths were identical. A fixed external parity would stay at $K$ in both preparations. This gives a direct discrimination experiment.

## 2. What survives a complete turn?

Use the dimensionless TVSP compass in [SE44](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/research/lambda_counting/SE44_TVSP_LINES_ANGLE_AND_NATIVE_JYA.md), in order $T\to V\to S\to P\to T$. Apply the same forward quarter-turn rule to three labelled records, with one interacting pair on each edge. Repeat the chosen schedule.

| Pairs on the four edges | Compass after one cycle | Joint record |
|---|---|---|
| AB, AB, AB, AB | T | Returns exactly |
| AB, AB, BC, BC | T | Returns after three cycles |
| AB, BC, AB, BC | T | Relative angle has cosine $-1/8$. No nonconstant record repeats |

For the alternating schedule, exact calibrated records give the entire signed winding count, including after reversals. The mathematical encoding uses increasing precision. The [noise threshold](WINDING.md) quantifies what a finite instrument can resolve. If only the principal direction is observed at prime indices $7,11$, a repeated reading permits 21 intervening histories with forward, backward and hold moves. The available steps in the gap account for this count.

Returning the compass to its initial direction is compatible with **memory and full reversibility at once**. With a specified statistical transition law the signed count can carry the entire forward/reverse log likelihood. With other laws it carries no such bias or misses bias in hidden channels. The [physical thermodynamic compass](../thermo-compass-foundations/THEOREM.md) requires additional calibration.

## 3. Does the path behave like gravity?

Purely positive network balance rules out a return of initially diverging paths. A different rule compares the previous and current reflection, $L_{j-1}$ and $L_j$, at a completed winding. Suppose a probe receives a reversible symmetric linear increment at fixed position, comparisons split consistently at that same position and rotating or reflecting the frame preserves the rule. [IF-6](TIDES.md) proves that the signed increment matrix must be

$$
H_j=\lambda(L_{j-1}-L_j),\qquad
z_{j+1}-2z_j+z_{j-1}=H_jz_j
$$

for unit drift. The matrix has zero trace. Its gain and sign remain open. With unit gain and the alternating source, the example produces a caustic between half and three quarters of the drift after the third turn. At this point neighboring paths meet in one projected direction while their complete records remain distinct.

A separate gravitational calculation realizes this path transfer in the narrow-pulse limit of vacuum plane waves. A finite-width bound preserves the caustic. This comparison uses a specified spacetime metric only after deriving the finite rule. It gives neither the origin of that metric nor an empirical law of gravity. The source drives a test probe without backreaction.

**How to reject the model.** Write each observed signed increment as $bK+dX$ in a common calibrated frame. Plot the partial sums of $(b,d)$ including the origin. They must lie on one circle if the line model and constant gain hold. Two successive identical nonzero increments already violate the rule. Even a perfect circle must still match the chosen compass orbit. This restriction separates the proposed mechanism from a general vacuum plane-wave fit.

## 4. Evidence and replay

| Note | What is tested | Exact checks |
|---|---|---:|
| [IF-1 · Interaction](INTERACTION.md) | The shared difference, next operator and order controls | 577 |
| [IF-2 · Winding](WINDING.md) | All 81 pair schedules, signed recovery, finite precision and pooling | 406 |
| [IF-3 · Observations](OBSERVATIONS.md) | Prime gaps, minimum memory and a sharp phase-unwrapping criterion | 280 |
| [IF-4 · Deflection](DEFLECTION.md) | Passive obstruction and the response cone of primitive comparisons | 81 |
| [IF-5 · Entropy](ENTROPY.md) | Reversal likelihood, hidden channel control and equilibrium calibration | 732 |
| [IF-6 · Tides](TIDES.md) | Signed law, actual orbit, inverse test, caustic, Ricci tensor and smooth-pulse bounds | 199 |

Run from the repository root using Python 3.12 and SymPy 1.14.0.

```sh
python3.12 -IB papers/emk-einstein/verify_feedback.py
```

The verifier recomputes all **2,275 checks** and compares their outputs and the digests of the fourteen source files with the stored record. It runs offline and also works with `-IOB`. Add `--write comparison.json` with an unused filename to emit a fresh record. Each check is an exact arithmetic or logical test. The general theorems rely on the written proofs. The examples are synthetic. The EFE and RC replays have their own independent records.
