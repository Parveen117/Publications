# Which relation acts next, and what does each source receive?

**IF-7–11 · Schedule, signed coupling and mutual feedback from EMK comparisons**

[Earlier one-way model](FEEDBACK.md) · [Python replay](verify_mutual.py) · [Exact record](mutual.json)

Take two sources A and C sharing a role B. Prepare the same three records and the same first four pair visits twice. In one trial just transport the records. In the other let each source and the shared role carry a change in the received response into their next state. Compare the first pair chosen on the following turn.

**In the worked example the choice changes from BC to AB.** The decision threshold, error margin and inverse update can all be obtained without a metric on events, a clock, an action for gravity or a field equation. What changes at B is part of the explanation. Holding B fixed by hand would remove one of the three derived responses.

## What is determined?

| Question | What selects the answer | Result and limit |
|---|---|---|
| Which pair acts? | One contact at a time on AB or BC, and both directions detectable at the earliest possible horizon from every start | Strict alternation up to the first pair. Without the information requirement, other schedules work. |
| Which pair goes first? | An exchange-odd quadratic mismatch score, positive if only A differs from B | The larger squared mismatch goes first. An exactly symmetric input still needs a mark or an unresolved choice. |
| What is the gain? | One lossless, equal-weight contact, zero leakage on agreement, and the direct change at the receiver | $\lambda=+1/2$. The sender records the opposite change. Unequal weights and changes of units alter the gain. |
| Can the first source feel the second? | Retain the IF-6 linear reading and preserve the joint alternating pairing with a zero-input control | A unique return impulse changes the next source line when the source can move. |
| Can both receive the same rule? | Transverse responses, one scalar comparison, unit calibration | Their weights must scale as the squared size of the opposite contrast. A constant normalized projection in both directions fails. |
| Can a completed turn select another pair? | Allow a decision at each marked boundary using the better of two signed matches | The current triple and one phase bit suffice for a reversible update. A change at the seam relaxes the sliding-window requirement. |

These are conditional selection results. The counterexamples use the same primitive algebra. In particular it does not determine an absolute sign independent of the output convention, a universal constant, or the initial phase of a symmetric preparation.

## The central calculation

Set $u=a-b$, $v=c-b$. The primitive quarter turn gives $d=(Ru)^\top v=\det[u,v]$. For a unit source the received fraction is the part perpendicular to its line. Requiring the same rule in both directions from one differentiable comparison forces the dimensionless scalar

$$
\phi=\frac12 d^2,\qquad
G=\nabla_{a,b,c}\phi=(-dRv,\ dR(v-u),\ dRu).
$$

The middle response cancels the two endpoint responses. If the first contrast is held at squared size $r$, its effective signed line coefficient is $r/2$. When the size varies, a separate scalar term also changes. This is a concrete way for a record of **how much** mismatch is present to affect the next operation.

For an alternating four-contact block $F_\sigma$ and joint momentum record $p$, the selected continuation is

$$
q^*=F_\sigma q,\qquad p^*=F_\sigma p+G(q^*)-F_\sigma G(q),\qquad
q'=q^*+hp^* .
$$

Here $q=(a,b,c)$ and $h$ is an internal drift calibration. The two opposite signs for $\sigma$ label the first pair. Compare the final contrasts $u',v'$ using $\|u'-v'\|^2$ and $\|u'+v'\|^2$. If the second is smaller, switch the first pair of the next block. Otherwise keep it. On a tie the tie convention must be retained.

For $q=((1,1),0,(1,0))$, $p=0$, $h=1$, the first pair is AB.

| Preparation after the same first block | Final overlap $u'^\top v'$ | Next start |
|---|---:|---|
| No return impulse | $-1/2$ | BC |
| Coupled | $29/8$ | AB |
| Opposite impulse convention | $-19/8$ | BC |

The update preserves total internal momentum and angular momentum on both branches. It does not preserve kinetic size in general. An observation schedule is still a model choice. The [exact switch experiment](ROUTING.md) gives a way to distinguish two such choices on the same input.

## Two different extensions of IF-6

**Keep the linear test response.** [IF-9](RECOIL.md) adds the missing reaction to the earlier source. Rotating the second input from $(1,0)$ to $(0,1)$ changes the next source parity reading from $-8/17$ to $8/17$. Keeping the source immobile suppresses both changes. In that held-source comparison, the first path meeting moves from drift three to drift six when the gain magnitude changes from one to one half. Reversing the sign alone leaves the meeting time unchanged. A marked measurement resolves it.

**Give both sources the same status.** [IF-10](RECIPROCAL.md) treats both relative records as active and obtains the determinant-squared rule above. [IF-11](ROUTING.md) closes the scheduling loop. The IF-6 constant-gain path calculation does not apply unchanged to these moving records. No gravitational interpretation is used to obtain or select either model.

## Proofs and exact replay

| Development | Checks |
|---|---:|
| [IF-7 · Schedule and first-edge ambiguity](SCHEDULE.md) | 82 |
| [IF-8 · Calibration, sign and path test](GAIN.md) | 67 |
| [IF-9 · Response of the original source](RECOIL.md) | 128 |
| [IF-10 · Two moving sources](RECIPROCAL.md) | 100 |
| [IF-11 · Closed reversible scheduling](ROUTING.md) | 100 |

Run from the repository root with Python 3.12 and SymPy 1.14.0.

```sh
python3.12 -IB papers/emk-einstein/verify_mutual.py
```

The [477 checks](mutual.json) run offline. The comparison file includes digests of the twelve source files. Optimized mode `-IOB` retains the checks. Add `--write other.json` to create a separate fresh comparison file. The earlier IF, RC and EFE studies have independent manifests. The general results have written proofs. The numerical examples use exact synthetic inputs. No experimental data, physical coupling strength, privileged physical direction or law of nature has been inferred.
