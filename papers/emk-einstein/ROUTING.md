# IF-11 · Can the response itself select the next pair?

[Guide](MUTUAL.md) · [Scheduling theorem](SCHEDULE.md) · [Reciprocal contact](RECIPROCAL.md) · [Python](routing.py)

**Intervention.** Prepare identical contrasts, momenta and a first pair in two trials. In one, perform the four passive contacts. In the other, also carry the reciprocal change of IF-10 into the drift. Use the same rule to pick the next pair. The following example distinguishes the schedules before a second winding is applied.

## 1. An autonomous rule with a retained sign

Keep a state $(q,p,\sigma)$ with $\sigma=+1$ for the alternating block starting at AB, and $-1$ for the block starting at BC. Each block has a marked beginning. Let $(q',p')$ be the IF-10 update with $F_\sigma$. At the output take $u'=a'-b'$ and $v'=c'-b'$.

**Additional selection principle.** Transport the phase bit using whichever of the two signed identifications of the output contrasts makes them agree more closely. Use the same positive internal pairing on both. A common scale of this pairing cancels. In formulae,

$$
\epsilon=\arg\min_{\eta\in\{-1,1\}}\|u'-\eta v'\|^2,\quad
\sigma'=\epsilon\sigma .
$$

The difference between the costs for minus and plus is $4u'^\top v'$. Consequently **keep the phase for positive overlap, switch for negative overlap**. At equality we keep the phase by convention and report the tie. The operation uses the two admitted relative signs of the primitive algebra, with no external clock. Shortest signed alignment and its use for scheduling are separate assumptions. Neither follows from the algebra of $K,R$.

The overlap is unchanged under common orthogonal relabeling and under exchanging the two sources. Exchange reverses the phase bit. The full update therefore respects source exchange. We can initialize from the larger mismatch of IF-7 away from a tie or retain a marked preparation. When the phase changes, the two adjacent blocks can repeat a pair across their boundary. This version deliberately guarantees two-way transmission within each marked block. The IF-7 stream with a sliding three-visit guarantee cannot switch.

**Inversion.** Given $q',p',\sigma'$, the same overlap recomputes $\epsilon$ and hence $\sigma=\epsilon\sigma'$. Remove the drift and invert the IF-10 contact with $F_\sigma^\top$. No growing log of chosen branches is needed. Forgetting the output phase on the full domain makes the map two-to-one, since both branch maps are individually onto and their input phase labels differ. Thus one retained bit is necessary and sufficient for this labelled protocol, in addition to the full continuous records and known calibration. On each open decision region the update of the continuous records preserves the alternating pairing. At a switch surface we claim a bijection with the tie convention, without asserting smoothness there.

## 2. Exact switching experiment

Use the initial triple $q_0=((1,1),(0,0),(1,0))$ and zero momenta. Its squared mismatch difference is $+1$, selecting $F_+$. The same four local gates in both runs give

$$
y=F_+q_0=((0,0),(1/2,1/2),(3/2,1/2)).
$$

The IF-10 reciprocal increment for $\gamma=1$ is
$k=((6,0),(-3,3),(-3,-3))/4$.

| Unit drift experiment | Output triple | Overlap | Next starting pair |
|---|---|---:|---|
| Gate transport only | $y$ | $-1/2$ | BC |
| Transport and reciprocal feedback | $y+k$ | $29/8$ | AB |
| Reverse the impulse sign only | $y-k$ | $-19/8$ | BC |

The initial phase, records, local transfer and decision procedure are common to all three experiments. To isolate the **later effect of the schedule itself**, hold the complete coupled output $y+k$ fixed and override just the next phase. Before the next drift, the third record for $F_+$ minus that for $F_-$ is $(21,-15)/16$. The next schedules are distinguishable on the same input.

At drift $1/10$ and unit calibration, repeating the autonomous step from the same preparation produces the four successive output tags $-,+,+,-$. The replay inverts all four steps from the final state with no saved intermediate tags.

## 3. Where is the threshold?

Vary the initial amplitude by $\rho>0$ and let $h$ be the common drift and $\gamma$ the coefficient of the determinant-squared comparison in IF-10. The gradient is cubic. From zero momenta the new triple is $\rho(y+\chi k)$, $\chi=h\gamma\rho^2$. Direct substitution gives

$$
u'^\top v'=\frac{\rho^2}{8}(9\chi^2+24\chi-4),\qquad
\|u'\|^2-\|v'\|^2=\frac{\rho^2}{8}(3\chi-2)(9\chi+2).
$$

Hence on the nonnegative branch the switch ends at

$$
\boxed{\chi_*=(2\sqrt5-4)/3.}
$$

The alternative rule of recomputing the larger mismatch at every step changes sign at $2/3$. At $\chi=1/5$ the two policies make opposite choices. Thus the schedule rule itself is testable. A negative coefficient has a second threshold at $(-4-2\sqrt5)/3$. For sufficiently large negative $\chi$ the tag agrees again with the large positive case. One bit does not determine a general signed gain.

An amplitude sweep with known $h>0$ and positive $\gamma$ determines $\gamma=\chi_*/(h\rho_*^2)$ at the transition. Bracketing that transition by two amplitudes gives an interval by monotonicity. Without an independent scale for either $h$ or the input amplitude, this experiment only constrains their combination with $\gamma$. The factor $\gamma$ here multiplies the shared scalar potential. The single unit-line receiver in IF-8 corresponds to $\gamma=1$ and $\lambda=1/2$.

## 4. Sharp readout error in the original three records

Suppose the terminal triple, in common units, has Euclidean error at most $e$. The two contrasts share the same B reading. Treating them as independently perturbed loses this structure. The exact distance from the reported triple to a tie is

$$
\boxed{d_*=\frac{|\|u'+v'\|-\|u'-v'\||}{2\sqrt2}.}
$$

Indeed use orthonormal role coordinates $z=(u'+v')/\sqrt6$, $w=(u'-v')/\sqrt2$, and the normalized common mode $(a'+b'+c')/\sqrt3$. The overlap is $(3\|z\|^2-\|w\|^2)/2$. Its zero set has $\|w\|=\sqrt3\|z\|$. Keeping the common mode fixed and projecting the nonnegative radii onto this ray is optimal by the reverse triangle inequality. Use parallel vectors for attainment, with arbitrary direction at zero. The resulting distance is $|\sqrt3\|z\|-\|w\||/2$. This proves the formula.

Strict orientation is certified for $e<d_*$. At equality a tie is attainable. Above it the other sign is attainable. The first two experiments have radii $(\sqrt5-1)/4$ and $(11-\sqrt5)/8$ respectively. Their contrast survives a common reporting error strictly below the smaller radius, assuming the same designated prior phase. This certifies a terminal decision, not uniform stability of arbitrarily many subsequent switches.
