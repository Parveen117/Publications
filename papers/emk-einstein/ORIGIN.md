# Does comparison itself produce a restoring tendency?

**RC-1–5 · A finite EMK derivation without spacetime**

Take two primitive operations, exchange the roles and reverse the sign of one role. Compare the two possible orders. Can the discrepancy already predict a restoring response, before deciding what a detector will see?

**It predicts a sign.** Repeating the same reversible comparison bends the sequence of records back toward its center in a precise algebraic sense. Yet the disagreement between routes stays exactly constant. For the primitive pair, even choosing new primitive moves adaptively cannot reduce it. There is no consequence that nature must erase the disagreement.

**It also predicts the distinctions that must survive elsewhere** if an implementation keeps the complete record while exposing only a symmetric average. Below, the same operator determines both predictions. Changing the relations themselves is a third, separate question.

## The derivation in one calculation

Use the [EMK two-role convention](../emk-ugd-algebra/README.md). Parity $K$ and exchange $X$ satisfy $K^2=X^2=I$ and $XK=-KX=R$. A positive bilinear comparison invariant under these two relabelings is unique up to scale. Use it to take adjoints. All primitive words are isometries.

Choose two isometric paths $U,V$ with common endpoints. Write $\Omega=U-V$ for the signed order or path defect, $W=V^\dagger U$ for the closed comparison and $v_j=W^jv$ for the record after $j$ repetitions. Then

$$
\boxed{D=\Omega^\dagger\Omega=2I-W-W^{-1}},\qquad
\boxed{\langle v_j,v_{j+1}-2v_j+v_{j-1}\rangle=-\|\Omega v_j\|^2.}
$$

Here **curvature** means path dependence. The index counts compositions. Neither an area nor a clock is required. The second identity follows from the first by multiplication. It coexists with $W^\dagger D W=D$. Even the maximally different orders $U=XK, V=KX$ produce periodic return, with $W=-I$ and $D=4I$.

Now add a readout that retains the mean of the two proposals, expressed at the source by reversing $V$. Its visible map is $M=(I+W)/2$. Any linear lossless realization with an orthogonal complementary output $B$ must satisfy

$$
\boxed{4 B^\dagger B=D},\qquad
\|Bv-Bw\|^2=\tfrac14\|\Omega(v-w)\|^2 .
$$

In particular a unit input in the primitive example can disappear entirely from the visible channel. Its full size then remains in the complement. The formula fixes a measure of **distinguishability** for this split. No distribution of inputs, entropy, heat or physical force has been inferred.

## What does “before the cut” mean here?

A route discrepancy exists **before selecting a measured component**. Its spectrum survives independent orthogonal relabelings at the endpoints. At the level of a literally undifferentiated ground, even the two roles, order, reversal and comparison used above would be unavailable. This construction assigns no quantity there. It follows the distinction in [pre-entropy seam return](../uncut-cut-measurement/PRE_ENTROPY_SEAM_RETURN.md). The [transport-to-geometry study](../uncut-cut-measurement/GRAVITY_BEFORE_CURVATURE.md) treats the extra problem of interpreting a transport geometrically.

## Five results and their assumptions

| Study | Input beyond the two roles | Conclusion | Checks |
|---|---|---|---:|
| [RC-1 · Restoring sign](RESTORATION.md) | A positive invariant comparison and identical repeated return | Exact recurrence, a test for isometry, and controls with growth or drift when that premise fails | 136 |
| [RC-2 · Retained memory](MEMORY.md) | One fixed orthogonal operation with the same preparation and readout | Minimum reversible dimension and a sharp noise threshold for a scaled rotation | 138 |
| [RC-3 · Connected relations](NETWORK.md) | A weighted graph, affine averaging and one pinned record | Minimum residual as a sum of first-return defects and the shortest universal detection horizon | 197 |
| [RC-4 · Recovering order](INVERSION.md) | A common base and the extended positive quaternion sector of QG-R1 | Four fixed probes from a noncommuting pair, or a sharp cube-root exponent without trusted anchors | 60 |
| [RC-5 · Changing the arrows](REPAIR.md) | Circular comparisons and a specified cost per arrow | Exact minimum correction for simultaneous agreement, including a discrete quarter-turn version | 170 |

The signed order defect and reversible recurrence have precedents in R28, R30, R35 and RTR-1, cited in RC-1. The orientation obstruction comes from [YM86 §2](../yang-mills-certified-benchmark/YM86_FINITE_ENERGY_RESPONSE.md). RC-4 supplies a matching global upper bound for those finite coordinates. The notes identify classical comparisons and give the general arguments in writing.

## Two discriminating tests

1. **Where did the distinction go?** Prepare the same input afresh for each run. Read after one comparison or after two, with no intermediate observation in the second run. For $W=-I$ the two-channel realization of RC-2 and a reset both give zero on the first run. The second run gives the entire original input for the retained realization and zero for reset. More hidden dimensions can delay the difference. For the calibrated $3/5$ example in RC-2, exact imitation through two comparisons takes six real dimensions. The distance to a smaller reversible explanation in the uniform operator error model is $(\sqrt{417}-17)/20$.
2. **Did the arrows change?** Recheck the original comparisons on fresh probes. For four two-arrow paths with turns $0,1/4,1/2,3/4$, the separate loop lower bound is $1/8$ turn per arrow. A single consistent correction needs $3/16$ turn in the continuous model, or $1/4$ using only quarter turns. RC-5 gives an error bound for testing a proposed fractional adjustment. The observed record alone cannot identify an adjustment law.

The open physical question is which continuation a system actually uses, under what calibration, and how it changes the next available relation. These finite results assume no spacetime, Einstein equation or gravitational interpretation. They neither derive nor exclude physical gravity. [The separate seam studies](PATHS.md) start with more structure.

## Exact replay

Run from the repository root with Python 3.12 and SymPy 1.14.0.

```sh
python3.12 -IB papers/emk-einstein/verify_origin.py
```

[The verifier](verify_origin.py) regenerates the [701 checks and file digests](origin.json) offline, using only the five new modules and their notes. It also runs with `-IOB`. To create a separate comparison record, append `--write new_record.json` with a fresh filename. The checks cover symbolic identities, exact examples, finite searches and counterexamples. They supply no experimental observations. The earlier EFE replays have separate manifests and are independent of this calculation.
