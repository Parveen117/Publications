# IF-5 · When does winding measure the arrow of a process?

[Guide](FEEDBACK.md) · [Calibrated angle](WINDING.md) · [Prime observations](OBSERVATIONS.md) · [Exact weights](entropy.py)

**A retained angle can be sufficient to measure statistical irreversibility under a definite condition.** Here the condition is that every visible edge carries a single forward/reverse likelihood ratio. The same recorded angle can coexist with zero bias or hide additional bias in unobserved channels.

## 1. An exact closed-path experiment

Take the dimensionless four-state TVSP cycle of IF-2. Add a time-homogeneous transition law. At site $j$ let the forward and backward probabilities be $p_j,q_j>0$, with an optional hold probability $1-p_j-q_j\ge0$. Start at $T$, fix a length $N$ and condition on returning to $T$ with positive probability. Write $\mathbb P$ for this conditional law and $\omega^*$ for the traversal in reverse order and direction. Define

$$
r=\prod_{j=0}^{3}\frac{p_j}{q_{j+1}},\qquad
\mathcal A=\log r,\qquad
\sigma(\omega)=\log\frac{\mathbb P(\omega)}{\mathbb P(\omega^*)}
$$

with indices modulo four and natural logarithms unless bits are indicated. This is an information measure for the specified experiment. No physical time reversal of a material system has been identified yet.

**Finite sufficiency theorem.** With the IF-2 alternating edge schedule and calibrated nonconstant initial record $x$, let $Y$ be the final complete triple. On this ensemble

$$
\boxed{Y=F^n x,\qquad \sigma=n\mathcal A,\qquad
\mathbb E[\exp(-\sigma)]=1.}
$$

The signed winding $n$ and $Y$ determine each other. Both retain the entire relative entropy of the path law against its reversal. The final compass direction or the single even cosine $c_n$ retains **zero** of this time-direction information.

**Proof.** At every vertex of a closed walk, incoming and outgoing counts agree. Hence the signed net traversal is the same on every edge, namely $n$. Holding probabilities and the conditioning constant cancel. Each edge contributes $(p_j/q_{j+1})^n$ to the ratio. Reversal permutes the path set, proving the exponential identity by summation. In particular the mean log ratio is nonnegative by Jensen's inequality. IF-2 proves the exact angle statement. Grouping path weights with the same $n$ gives $\Pr(n)/\Pr(-n)=r^n$. The log ratio is constant within these groups, so its expectation computed from the grouped law is identical to the full one. Reversal leaves $c_n$ unchanged for each path. Its two induced distributions coincide. This last assertion concerns the displayed statistic of the same forward and reversed paths.

More generally, merging positive-weight paths preserves relative entropy exactly when the likelihood ratio is constant within each observed group. Subtracting the grouped result leaves a weighted sum of relative entropies of the conditional laws in each group. Each summand is nonnegative, with equality only for equal conditional laws, by strict concavity of the logarithm. Thus for $\mathcal A\ne0$ an exact statistic must distinguish distinct admitted signed windings in this model. The finite error threshold in IF-2 guarantees this separation for intervals of winding counts when the full output is calibrated.

## 2. The same four steps under three different laws

- At observation indices $7,11$ with equal direction and equiprobable forward, backward and hold moves, 21 ordered histories survive. The three winding counts have multiplicities $(1,19,1)$. The total history uncertainty is $\log_2 21$ bits while $\sigma=0$ on every path.
- Set $p_j=2/3$, $q_j=1/3$. Now $r=16$. Conditional on returning after four steps, the probabilities for $n=(-1,0,1)$ are $(1,24,16)/41$. One forward winding gives a log ratio of $4$ bits and its reverse gives $-4$ bits. The mean is $60/41$ bits. The reverse has positive probability. Absolute prohibition of reversal would require changing the support of the model.
- Start with an unbiased cycle with no holds. Split the edge $T\leftrightarrow V$ into two hidden channels with forward weights $(3/8,1/8)$ and corresponding reverse weights $(1/8,3/8)$. Give them identical EMK maps. The visible edge is unbiased. A forward winding can now have ratio $3$ or $1/3$. Going out on channel one and back on channel two gives ratio $9$ with **zero winding** and identity transport. Even exact angle memory misses this hidden source of asymmetry.

For the calibrated response the distinction between identity and a completed winding is immediate. For an observer retaining only the ending direction all three windings coincide. Neither experiment makes the underlying IF-1 operation noninvertible.

## 3. Which entropy lies on the thermodynamic compass?

The [TF-2 equilibrium adapter](../uncut-cut-measurement/THERMODYNAMIC_FOUNDATION_BRIDGE.md) uses the physical state variables $(S,V)$ with $T=U_S$, $P=-U_V$. Returning to the same equilibrium state implies $\Delta S=\Delta U=0$ for that system. The entropy change of an environment is an additional question. The [LTB-1 controls](../emk-recognition-geometry/README.md) already distinguish a branch count, a response loop and entropy production. The [Onsager return study](../native-thermodynamic-curvature/ONSAGER_RETURN_CUT.md) specifies a separate kinetic readout.

For an explicit test, use TF-2's
$U=5S^2/4-3SV/2+7V^2/4-10V$ in its calibrated units. At $(1,1)$ the readings are $T=1,P=8$. A reservoir obeying this equation at $V=1$ receiving energy $Q$ with no work has entropy increment $u$ satisfying

$$
Q=u+5u^2/4 .
$$

One can run the same compass schedule isolated from this reservoir, or couple it to independently specified deposits $1/4$ or $3/5$. The entropy increments are respectively $0,1/5,2/5$. Nothing in the pair law specifies the coupling or energy conversion. To interpret a log ratio physically would require a specified reversal experiment, thermodynamic identification of transitions such as local detailed balance, and all relevant system and reservoir contributions.

## Comparison with established work

The likelihood argument is a finite closed-cycle application of familiar trajectory and network methods. See [Seifert, stochastic trajectory entropy](https://arxiv.org/abs/cond-mat/0503686), [Andrieux and Gaspard, cycle affinities](https://arxiv.org/abs/cond-mat/0512254), and [Roldán and Parrondo, trajectory asymmetry](https://arxiv.org/abs/1004.2831). Here the extra question is exactly which EMK outputs retain that likelihood under a specified interaction, and how the answer fails under a hidden split. No priority or experimental claim is made.
