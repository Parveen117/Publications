# IF-3 · Does a completed turn make a history irreversible?

[Overview](FEEDBACK.md) · [Exact decoder and checks](observations.py) · [Retained channels](MEMORY.md)

**A full turn can change the next relation while the measured angle stays unchanged.** This requires an interaction that can read the turn. Completion by itself is reversible. The memory needed to predict a particular interaction can be much smaller than the memory needed to recover history.

## 1. Angle, carry and reversal

In the [EMK algebra](../emk-ugd-algebra/README.md), $R^2=-I$ and $KR=R^{-1}K$. Retain an oriented phase index $q\in\{0,1,2,3\}$ and a signed sheet $k\in\mathbb Z$. The lifted angle is $k+q/4$ turns. The distinction between a forward quarter-turn, its reverse and a hold is an input. Each step has label $s\in\{-1,0,1\}$ and acts by $R^s$. Use Euclidean division, including on negative inputs,

$$
c=\left\lfloor\frac{q+s}{4}\right\rfloor,\qquad
(q',k')=(q+s-4c,k+c).
$$

Since $4k'+q'=4k+q+s$, the inverse uses $-s$. The projected phase update for a **known** step is also bijective. Four forward moves return the phase and increment $k$. Four reverse moves undo both. A signed sheet on an open path depends on the chosen phase seam. On a closed path its change is the integer winding. Successive sheets do not tell the ordering of every elementary step unless the corresponding phases are also kept.

An input history at a measuring device is a different object from the phase it displays. Discarding histories that lead to the same display is many-to-one. To claim that reversal is physically forbidden requires a restriction on the allowed moves, storage or environment. See [SR-2](../uncut-cut-measurement/PRE_ENTROPY_SEAM_RETURN.md) for the endpoint obstruction and [H258](../native-generalized-euler-return/README.md) for a different winding-sensitive probe with supplied field dynamics.

## 2. Exactly how many states must be kept?

Fix increasing integer observation indices $n_0,\ldots,n_m$, exact phases $q_i$ and initial sheet zero. Allow every word of length $g_i=n_i-n_{i-1}$ in each gap, including holds. Set $r_i=q_i-q_{i-1}$ without reducing it again. Then the possible sheet increments comprise the entire integer interval

$$
J_i=\left[\left\lceil\frac{-g_i-r_i}{4}\right\rceil,
           \left\lfloor\frac{g_i-r_i}{4}\right\rfloor\right]\cap\mathbb Z .
$$

Indeed a signed displacement $r_i+4j$ is realizable exactly when its absolute value is at most $g_i$. Use moves of one sign and fill the rest with holds. Let $m_i=|J_i|$. An empty interval rejects the reports. The number of ordered words producing increment $j$ is the Laurent coefficient

$$
h_i(j)=[z^{r_i+4j}](z^{-1}+1+z)^{g_i}.
$$

**Sharp side memory.** With the entire phase transcript available, the smallest number of additional labels for exact retrospective decoding is

| Requested result | Labels |
|---|---:|
| Final signed sheet | $1+\sum_i(m_i-1)$ |
| All gap increments | $\prod_i m_i$ |
| Full ordered word | $\prod_i\sum_{j\in J_i}h_i(j)$ |

The sum of consecutive integer intervals contains every integer between the summed endpoints. The Cartesian product enumerates independent gap choices. Multiplication of the word counts then gives the last row. Distinct requested outputs need distinct labels, and numbering them attains each lower bound. A fixed-length binary label for $N$ choices needs $\lceil\log_2 N\rceil$ bits. The net label updates by adding the new increment minus the new interval's lower endpoint. Each gap has at most $1+\lfloor g_i/2\rfloor$ increments because the displacements are four units apart. Taking the displacement $-g_i$ in each gap makes every maximum simultaneous. The worst final-sheet count is therefore $1+\sum_i\lfloor g_i/2\rfloor$.

The labels require access to the intervening moves when encoding. Sampling the endpoints after the intervening record has vanished cannot recreate them.

**Prime-index example.** At $7,11$ observe phases $0,0$. The compatible sheet increments $-1,0,1$ have counts $1,19,1$. Continue to $13$ with phase $2$. The second gap permits $-1,0$ with one word each. The full transcript requires respectively **4, 6 and 42** additional labels in the table. Any schedule with the same gaps gives the same result under these assumptions.

## 3. Which history can feed the next relation?

Consider an explicit extra rule. Every positive seam crossing conjugates the stored next reflection by $R$, and every negative crossing conjugates it by $R^{-1}$. Composition then forces

$$
K_{\rm next}=R^k K R^{-k}=(-1)^k K.
$$

For the $7,11$ experiment the next discrepancy from $K$ is zero or $4I$ in [RC-1](RESTORATION.md) units. Both occur for the same two readings. **One parity bit is necessary and sufficient** to predict the next reflection and to update it under further known crossings. A reverse crossing cancels the change. This example uses a marked seam. Moving it can change an open-path prediction unless the receiver calibration is changed with it. The net count on a closed loop is insensitive to the seam location. The rule must sense actual seam crossings. Ordinary multiplication of the four unmarked quarter-turns gives $R^4=I$ and cannot implement that sensitivity on its own.

There is a general reason for the bit count. Suppose an output $F(k)$ depends on the sheet and the future can add any signed integer $t$. Two current sheets have identical predictions for all future crossing lists precisely when their difference is a period of $F$ on $\mathbb Z$ since $k+t$ ranges over the integers. If the least positive period is $p$, the exact predictive memory is $k\bmod p$. With no positive period every sheet must be distinguished. This counts states for unrestricted past and future, with phase available. Thus a constant rule needs one state, the reflection rule needs two, and exact signed winding needs unbounded capacity.

Even the signed sheet may miss information required by an order-sensitive receiver. Over the same four steps $(1,-1,0,0)$ and $(-1,1,0,0)$ have the same zero winding and final angle. A register multiplied by $R^{q_j}$ after each elementary move starting from phase zero ends at $R$ and $R^{-1}$ respectively. This second receiver explicitly samples the intermediate phases.

**Entropy requires a statistical choice.** For independent equiprobable moves, conditional on the first two reports $0,0$ at $7,11$, each of the 21 compatible words has probability $1/21$. The uncertainty in bits decomposes exactly as

$$
\log_2 21=
\underbrace{\left(\log_2 21-\frac{19}{21}\log_2 19\right)}_{\text{signed sheet}}
+\underbrace{\frac{19}{21}\log_2 19}_{\text{order given sheet}}.
$$

This is the grouping of the 21 words by sheet. A deterministic forward-only preparation completes one winding with zero Shannon uncertainty. Conversely, an ensemble uniform over the 19 zero-winding words has $\log_2 19$ bits of history uncertainty. Neither the memory register nor signed winding alone specifies thermodynamic entropy.

## 4. Sharp threshold for a noisy angle between observations

Allow a continuous lifted angle $x_i$ in turns, independent bounded steps $|x_i-x_{i-1}|\le L_i$ and principal reports $y_i\in[0,1)$. The error model is $|x_i-y_i-k_i|\le e_i$ with $0\le e_i<1/4$ and integer sheets relative to those reports. Normalize $k_0=0$. This extension allows any step within each bound. It does not require that each step be a primitive quarter-turn.

Define left and right bounds by

$$
A_0=e_0,\quad A_i=\min(e_i,A_{i-1}+L_i),\qquad
C_m=e_m,\quad C_{i-1}=\min(e_{i-1},C_i+L_i).
$$

**Theorem.** Every feasible report has a unique list of integer sheets if and only if

$$
\boxed{A_{i-1}+L_i+C_i<1/2\qquad(1\le i\le m).}
$$

The same test is necessary and sufficient to guarantee just the last sheet for every report. The angles within the error intervals can remain uncertain.

**Proof.** Suppose two histories share a report. Write $h=(x-x')/2$ and $a=k-k'$. Then $|h_i-a_i/2|\le e_i$, and $h$ obeys the same step bounds. Since $e_i<1/4$, the closest half-integer to $h_i$ is $a_i/2$. Distance to the half-integer lattice changes by at most $L_i$ at each step, hence it is bounded by both $A_i$ and $C_i$. A change of $a$ requires a jump between distinct half-integers. The triangle inequality gives $1/2\le A_{i-1}+L_i+C_i$. Under strict inequalities all $a_i$ equal $a_0=0$.

Conversely, at a failing gap put $h_{i-1}=A_{i-1}$ and $h_i=1/2-C_i$. Their difference lies in $[0,L_i]$. Extend backward toward zero by subtracting each allowed step and stopping at zero. Extend forward toward $1/2$ by adding each allowed step and stopping at $1/2$. The recursions ensure $h_j\le e_j$ on the left and $1/2-h_j\le e_j$ on the right. The two histories $h$ and $-h$ share reports zero on the left and $1/2$ on the right. Their last sheets differ by one. This includes equality. ∎

**An exact control.** At indices $5,7,11,13$ supply $e=(0,1/6,1/6,0)$ and $L=(1/12,1/4,1/12)$. The middle pair alone gives $7/12$ and cannot guarantee a unique lift. Both outside readings lower the middle bound to $5/12$ and all gaps pass. At $L_2=1/3$ the two histories $\pm(0,1/12,5/12,1/2)$ share the same reports $(0,0,1/2,1/2)$. These bounds are explicit assumptions on the schedule. The [decoder](observations.py) also tests individual reports by expanding each possible lifted interval by the step bound and intersecting every overlapping shifted observation interval.

## 5. Which role do prime numbers play?

- [EMK-F2](../emk-ugd-algebra/PRIME_OBSERVATION_INDEX.md) uses a supplied lattice to characterize simple finite quotients. Our indices specify how many moves may go unobserved. Lattice index and elapsed step count are separate inputs.
- [POC-1](../native-prime-observation-closure/README.md) uses prime sampling in a specific analytic source. Its hypotheses tie different values together. The independent gap words here have no such analytic coupling.
- [HCM-3 §4](../native-heat-observer-memory/PRIME_CLOCK_MAP.md) uses coprime exponents $9,4$. Its phase extension recovers a common principal phase. The actual positive heat gains have zero phase. Recovering a principal phase leaves the integer sheets undetermined.

No prime-dependent arrow of time, physical clock, source of heat or gravitational coupling has been assumed or measured.
