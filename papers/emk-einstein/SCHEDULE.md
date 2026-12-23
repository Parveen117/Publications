# IF-7 · Which pair must act next?

[Research guide](MUTUAL.md) · [IF-1](INTERACTION.md) · [IF-2](WINDING.md) · [Exact census](schedule.py)

Two preparations agree on their three starting records and local rule. Their only difference is the order of the pair visits. Perturb A while keeping B and C fixed, then interchange A and C in a separate trial. Compare the final change at the other end. We want a schedule that leaves **both** interventions detectable whichever compass vertex was the starting point.

## 1. Locality does not order the contacts

Use one shared role B between A and C, with no direct AC contact. At each comparison allow exactly one of $U=AB$ and $V=BC$. Act on that pair by the IF-1 mean-preserving quarter turn. Use the same marked orientation throughout a forward turn. Positions and physical durations have no role. The three records are expressed in a common calibrated plane.

The primitive algebra admits $UUUU$, $UUVV$ and $UVUV$. The first is identity and the second is a product of swaps. The third has the IF-2 nonperiodic relative return. Each of the letters is invertible and preserves the same total squared size. A condition on what the sequence must transmit is essential.

## 2. Earliest possible two-way detection

Say an interval passes if a perturbation of A reaches C and a perturbation of C reaches A, each by the end of the interval on separate preparations. Require both end-to-end blocks to be injective on the two-dimensional plane. Internal contacts are held fixed in these intervention trials. A policy changing branch during a trial is a different experiment.

**Shortest-window theorem.** For a persistent stream with one visit per step, the shortest possible uniform detection window has length three. Requiring passage in every three-visit window forces alternation, up to the initial edge. Conversely either alternating stream passes.

**Proof.** A signal from A needs $U$ followed later by $V$. A signal from C needs the reverse subsequence. With fewer than three letters this is impossible. With three letters only $UVU$ and $VUV$ qualify. Put $Z=(I-R)/2$ for each transmission. In $UVU$ the two endpoint transfer blocks are both $Z^2$, since the final $U$ leaves C alone and the first $U$ leaves a perturbation of C alone. Thus both blocks equal $-R/2$ and preserve one quarter of the input squared size. Interchanging A and C proves the other case. Overlapping windows force the entire stream. ∎

**A compass version with a weaker time demand.** Repeat a single four-letter schedule cyclically. Require passage at the end of a full turn for every possible starting vertex. This gives the same two alternating words. If one letter is missing, one endpoint is isolated. If both occur in only two circular runs, a rotation puts all visits of one kind before the others and one direction fails. Four runs give strict alternation. To check sufficiency including possible cancellations, for $UVUV$ the two complex plane multipliers from A to C and C to A are $(3-2i)/4$ and $-i/2$ using $R=i$. Their squared gains are $13/16$ and $1/4$. Rotating the word interchanges these two gains. This proves a lower bound of $1/4$ for every phase. The proof uses the marked quarter turn.

| Chronological word | A to C squared gain | C to A squared gain | Minimum over both directions and all cyclic starts |
|---|---:|---:|---:|
| $UUUU$ | 0 | 0 | 0 |
| $UUVV$ | 1 | 0 | 0 |
| $UVVU$ | $1/2$ | $1/2$ | 0 |
| $UVUV$ | $13/16$ | $1/4$ | $1/4$ |

When the starting phase is fixed and the objective is instead to maximize the smaller gain at that start, $UVVU$ and $VUUV$ win among the sixteen words. The two questions have different answers. The [census](schedule.py) computes every block of every rotation without assuming the run argument. Allowing the third contact AC, simultaneous visits or an externally marked starting vertex changes the problem. IF-2 enumerates the larger three-contact family.

## 3. Can the starting edge be selected from the records?

Write $u=a-b$, $v=c-b$. Interchanging endpoints exchanges $u,v$ and must exchange the requested first edge. No deterministic rule using only these records can respect this symmetry on all inputs. For instance $u=v$ is fixed by the swap while neither edge is fixed. A single retained sign $\sigma$ suffices to mark an edge on the whole domain. We use $+1$ for $U$ and $-1$ for $V$.

There is a unique ordering off a tie **within a restricted score class**. Ask for a translation-invariant homogeneous quadratic scalar score, invariant under common primitive frame moves, odd under endpoint exchange, and positive when only A differs from B. Commuting with both $K$ and $R$ forces every coefficient block of the quadratic form to be scalar. The only terms left are $\|u\|^2,u^\top v,\|v\|^2$. Exchange removes the middle term and makes the other coefficients opposite. Thus the sign is exactly that of

$$
d=\|u\|^2-\|v\|^2.
$$

The orientation convention is to start with the larger mismatch. Requiring a negative score on the same calibration would start with the smaller one. At $d=0$ the score gives no preference. If each squared size has error at most $\eta$, reports distinguish the order whenever $|\widehat d|>2\eta$. Two independent intervals touching at equality can admit a tie.

Repeatedly erasing the old phase and choosing a new one by this score can lose information. Write $F_+=(VU)^2$ and $F_-=(UV)^2$ in operator order. For $y=((-2,-2),(0,0),(2,-1))$, the distinct inputs $F_+^\top y,F_-^\top y$ have scores $21/16,-21/8$. Each therefore maps to $y$ under its selected branch. Both branches individually invert. The untagged adaptive operation does not.

## 4. Two continuation contracts

- For a guarantee across **every sliding three-step window**, fix the initial branch, then alternate forever. The next interactions can change the records and responses. Switching the schedule at a later seam would violate that guarantee.
- For **marked four-step blocks**, alternation holds within each turn. A retained bit can change the starting branch of the next turn. [IF-11](ROUTING.md) derives an invertible decision rule from a specified agreement test and exhibits a change caused by mutual feedback. There is no blanket sliding-window guarantee at a switch.

The alternating result is a selection by a finite information requirement. It does not show that every possible physical system needs two-way detection at the shortest horizon. The phase, direction of rotation, choice of the shared role and edge set need a preparation or further structure.
