# IF-15 · When is the mixed response attractive and inverse-square?

[Guide](COLLECTIVE.md) · [Graph](HISTORY_GRAPH.md) · [Stationary and sign tests](attraction.py)

Hold the graph fixed in four preparations. Supply both sources, only the first, only the second, then neither. What change of stationary cost survives removal of each source's own contribution? Define distance beforehand by [first arrival](INERTIA.md).

## 1. The stationary field from one root

Use one calibrated matched link per unit weight as in [IF-12](CONTACTS.md). Fix the depth $N$ layer at signal zero and retain all its links. Supply a steady signed drive $Q$ at the initial record $o$. The reference accepts the balancing impulse. Write $K$ for the free principal block of the full stiffness matrix. With any free drive $b$, stationarity means $Ky=b$. Completing the square gives

$$
\mathcal E(b)=\min_y\left\{\tfrac12 y^\top K y-b^\top y\right\}
=-\tfrac12 b^\top G b,\qquad G=K^{-1}.
$$

Every vertex connects to the fixed layer, so $K$ is positive definite. This cost integrates the measured link and drive responses. Stationary preparation is required. The undamped dynamics need not settle there. With all terminals free a solitary nonzero source cannot be stationary, since the sum of all link impulses is zero.

**Pointwise solution.** For the $d$-register construction of IF-13 the signal at every cell of depth $k$ is

$$
\psi_k=QG_{vo}=\frac{Q}{\kappa}\sum_{n=k+1}^N\frac{1}{n^d},\qquad v\text{ at depth }k<N,\qquad \psi_N=0.
$$

Indeed, write $\delta_n=\psi_{n-1}-\psi_n$. At the root $\kappa\delta_1=Q$. At every interior cell at depth $n$ the entire row equation is
$\delta_{n+1}=(n/(n+1))^d\delta_n$, by the inward and outward totals. Hence $\delta_n=Q/(\kappa n^d)$. This verifies all rows and the ground condition, so uniqueness proves the result without assuming radial symmetry of the solution. Each fixed cell absorbs $Q/(N+1)^d$. For a unit positive emitter, $Q_0/\kappa=1/36$.

**Converse within the design.** Retain nearest-count links, positive weights and unit outgoing totals with the same cell sets. For $Q\ne0$, any layer-constant stationary field has nonzero drops, because each cut carries total $Q$. Each interior row then forces its incoming total to be the same ratio $\delta_{n+1}/\delta_n$. Averaging over that layer fixes the ratio to $(n/(n+1))^d$. This is necessary on every free interior layer and sufficient by substitution. If required on every truncation, it also fixes the one-register transitions in the independent product model by IF-13. Total width alone cannot pass this test.

## 2. Two actual sources, both allowed to contribute

Let the second drive $q$ be applied at $v$. Both responses change by the same transfer coefficient $G_{ov}=G_{vo}$ when the other drive is varied. This holds for finite $q$ on the same fixed graph. The mixed cost is

$$
U(v)=\mathcal E(Qe_o+qe_v)-\mathcal E(Qe_o)-\mathcal E(qe_v)+\mathcal E(0)
=-qQ G_{vo}=-q\psi_k.
$$

For an outward link from $u$ at depth $n-1$ to $v$ at depth $n$, define the signed response as the **negative change of mixed cost per unit hop**, with outward positive. For $1\le n<N$,

$$
\boxed{F_n=U(u)-U(v)=-\frac{qQ}{\kappa n^d}.}
$$

The index $n$ is the independently measured distance of the outer endpoint. The first comparison permits coincident sources at the root. The last drop to ground is a reference measurement. A free probe there would change the boundary problem. Distance follows from operation counts, even if all amplitudes are rescaled.

* Like signs lower the mixed cost inward. Opposite signs lower it outward. Zero drive gives no interaction. Both signs are available from the same IF-12 contact. A path that follows decreasing mixed cost would move inward for like signs, but such routing is an additional dynamics.
* For two retained binary registers and identical positive unit copies $Q=N_AQ_0$, $q=N_BQ_0$, the result is $F_n=-N_A N_B/(1536 n^2)$. Doubling the distance divides the response by four. Doubling the number of emitters doubles it. Doubling the marker amplitude multiplies the drive by eight. The finite potential is a sum of reciprocal squares, not exactly $1/n$.
* For a group with a fixed emitter $Q_0$ **per** co-moving record of common inertia $m$, [IF-14](INERTIA.md) gives $M_A=N_A m$, $M_B=N_B m$. Then $F_n=-M_A M_B/(1536 m^2 n^2)$. This conversion assumes a fixed ratio of drive to inertia and unchanged contacts when attaching a source. An unmarked passenger changes $M_B$ without changing $q$. No law here converts $F_n$ into acceleration of the probe's location. The coefficient has no SI calibration.

## 3. Exact ways to break an overgeneralization

The following values come from inverting the full grounded matrix with $N=3$, without combining any cells. Let $a=(1,0,0)$, $b=(2,0,0)$ and $c=(2,1,1)$.

| Preparation | First reading | Second reading | Observation |
|---|---:|---:|---|
| Root, unit seed | $G_{ob}=32/243$ | $G_{oc}=32/243$ | The two cells look identical from the root |
| Source at $a$, unit seed | $G_{ab}=8008672/20636289$ | $G_{ac}=32/243$ | Both are one hop from $a$. There is no universal pair law |
| Root, two initial entries per sign | $G_{ob}=12136/106239$ | $G_{oc}=161024/956151$ | Same distance, widths and cut totals, unequal response |

There is also a sign trap. The uncorrected cost contains $-q^2 G_{vv}/2$, which changes with location. With $q=-4Q$ the mixed cost is higher at $a$ than $b$, yet the total cost is lower at $a$ because $G_{oa}-2G_{aa}<G_{ob}-2G_{bb}$. Thus interpreting raw cost as attraction can even reverse the conclusion. The four preparations are operationally consequential. Retaining one or three independent choices produces $1/n$ or $1/n^3$ in the same calculation. [U36–38](../uncut-cut-measurement/SOURCE_RESPONSE_AND_GRAVITY_TESTS.md) and [U39–41](../uncut-cut-measurement/SHELL_CAPACITY_SELECTION.md) give the earlier capacity and nonuniqueness tests.

## 4. Let either source choose a next link

Can the earlier [IF-11 signed comparison](ROUTING.md) read the direction locally? Try two candidate positions $i,j$ for a moving source $q$ with a fixed source $Q$ at $s$. Record the other source's field $\psi$ by subtracting the trial with only the moving source in its present position. This removes its own response by linearity. Put two collinear contrasts $q e_1$ and $(\psi_i-\psi_j)e_1$ into the IF-11 comparison, with the same calibration. Associate plus agreement with position $i$, minus with $j$. Subtract the plus cost from the minus cost to get

$$
\|q e_1+(\psi_i-\psi_j)e_1\|^2-\|q e_1-(\psi_i-\psi_j)e_1\|^2
=4q(\psi_i-\psi_j)=4[U_s(j)-U_s(i)].
$$

Thus a positive overlap prefers $i$, a negative one prefers $j$, and zero carries no directional information. Swapping the labels swaps the decision off ties. The additional rule here is to connect the comparison to position selection. No distance or attraction sign is entered into that decision. Interpreting the alternate agreement as the preferred position would reverse its effect.

For the probe in the root field, compare each neighbor with the present position. At an interior depth, equal signs favor every inward neighbor and disfavor every outward one. At an equal-depth tie among parents the rule does not pick a particular path. For a fixed root, repeatedly allowing one strictly favored hop and preparing the stationary field again reaches the root from depth $k$ after $k$ changes. This is a conditional routing result, with no derived speed or inertia of the routing operation.

**Reverse the experiment.** Hold the probe at $v\ne o$ and test moving the original source from $o$ to each first neighbor $j$. Divide each improvement by $qQ\ne0$. The numbers $g_j=G_{jv}-G_{ov}$ have weighted sum zero by the source-free root row for column $v$. For the example in §3 they are

| Probe | $(1,0,0)$ | $(1,0,1)$ | $(1,1,0)$ | $(1,1,1)$ |
|---|---:|---:|---:|---:|
| $b$ | $195968/764307$ | $-128/1563$ | $-128/1563$ | $-70784/764307$ |
| $c$ | $0$ | $0$ | $0$ | $0$ |

For like signs, both sources separately favor the shared neighbor $a$ in the corner example. In the central example the probe still favors $a$ over $c$ by $8qQ/27$, but the root sees a tie on **every** link.

**All-depth obstruction.** This tie persists for any probe with all counts equal to half its positive even depth, at any larger grounded depth. Independently complementing a register, $i_\ell\mapsto n-i_\ell$ on layer $n$, preserves every weight, the root, the probe and the ground. These transformations act transitively on the first layer. Uniqueness forces all its values to coincide. The root equation then equates that common value with the root value. Hence a reciprocal transfer matrix need not generate two nonzero opposing position changes. Repeating the same one-hop trial gives no way to break the symmetry.


## 5. Sensitivity to imperfect link weights

Let every positive link weight change by at most a relative $\epsilon<1$, retaining the same graph, drives and fixed layer across the four preparations. For $l=e_u-e_v$,

$$
|\widetilde F-F|\le |qQ|\,\frac{\epsilon}{1-\epsilon}
\sqrt{G_{oo}\,l^\top G l}.
$$

Indeed $(1-\epsilon)K\preceq\widetilde K\preceq(1+\epsilon)K$ by summing the link squares. The eigenvalues of $K^{1/2}(\widetilde G-G)K^{1/2}$ therefore lie between $-\epsilon/(1+\epsilon)$ and $\epsilon/(1-\epsilon)$. Apply the norm bound to $K^{-1/2}e_o$ and $K^{-1/2}l$. A smaller bound than $|F|$ protects its sign. If each cost reading also has additive error at most $\rho$, add $8\rho$ for two four-preparation differences. Distant weak signals can become unresolved.

[IF-16](FRONT.md) asks whether the same power survives in a first-arrival experiment and what happens if the cubic term is retained.
