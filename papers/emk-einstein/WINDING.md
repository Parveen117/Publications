# IF-2 · A four-step compass with an unbounded winding record

[Guide](FEEDBACK.md) · [Pair law](INTERACTION.md) · [Sampling](OBSERVATIONS.md) · [Entropy](ENTROPY.md) · [Exact decoder](winding.py)

**A periodic driver can have an aperiodic joint response.** Two interacting records alone undo their four identical quarter turns. Let a third record use the shared middle one. In a specified alternating schedule the exact final records then determine every signed winding, even though all compass endpoints coincide. No counter is appended. This is infinite precision in a bounded continuous record. A finite error budget limits recoverability.

## 1. Specify the compass and the participating pairs

Use the dimensionless [SE44 counting directions, §§1, 5–6](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9e6d0796297130aa14a4ef7ee2debbdc51c35c8d/research/lambda_counting/SE44_TVSP_LINES_ANGLE_AND_NATIVE_JYA.md). In the ordered $(T,V)$ basis, $R$ advances $T\to V\to S\to P\to T$ with $e_S=-e_T,e_P=-e_V$. The labels do not mean that entropy is negative temperature. For the distinct thermodynamic chart see [TC-1–2](../thermo-compass-foundations/THEOREM.md) and [H85](../native-moving-lambda-gravity-response/THEOREM.md). The maps below are pair interactions, separate from a thermodynamic constitutive law, the [HCM-2](../native-heat-observer-memory/PHASE_RECORD.md) phase adapter and UGD digit multiplication.

Let $A$ be the IF-1 quarter turn on roles 1 and 2, $B$ the same operation on roles 2 and 3. Mark the four forward compass edges by $A,B,A,B$ respectively. Backward traversal applies the inverse of that edge. A hold does nothing. The selected starting vertex is $T$. The edge labels are an interaction hypothesis. The compass alone does not select them.

Let $P_0$ replace the triple by its mean in all three slots and $P_r=I-P_0$. One complete positive turn acts by $F=BABA$. For any closed walk based at $T$ with signed winding $n$, the result is $F^n$. Delete holds and adjacent inverse edges. A reduced nonempty walk around a cycle can continue in only one direction. The result also applies to a known open endpoint by undoing a fixed final segment first. Changing the base relabels the return by conjugation.

## 2. Compute the remaining angle

Represent each two-role plane by a complex coordinate, so $R$ acts as $i$. For a pair let $E_{ij}=(e_i-e_j)(e_i-e_j)^\top/2$. The gate is $I+(i-1)E_{ij}$. On the two-complex-dimensional relative subspace both projections have trace one and their product has trace $1/4$. Thus $BA$ there has determinant $-1$ and trace $2+2(i-1)+(i-1)^2/4=3i/2$. Its square $F$ has determinant one and trace $-1/4$. Cayley–Hamilton and unitarity give

$$
\boxed{(F+F^{-1})/2=P_0-\tfrac18P_r},\qquad
\boxed{(I-F)^\dagger(I-F)=\tfrac94 P_r}.
$$

Thus the relative response angle has cosine $-1/8$. Reversing the calibrated quarter turn everywhere conjugates the matrices and preserves this number. It is a consequence of the overlap of two shared differences.

For $x=((1,0),(0,0),(0,0))$,

$$
Fx=((1/4,1/4),(0,1/4),(3/4,-1/2)).
$$

Although the compass returns, the first record defines $X$ in the line comparison of IF-1 where it formerly defined $K$. The second record now defines $-K$. Reverse winding from the same input gives $(4K-3X)/5$ at the second record. Inverting the actual entire sequence always restores the input.

## 3. Exact winding decoding

Define $c_0=1$, $c_1=-1/8$ and $c_{j+1}=-c_j/4-c_{j-1}$ with $c_{-j}=c_j$. For any calibrated nonconstant triple $x$, set $y=F^n x$. The matrix identity above implies

$$
(F^n+F^{-n})/2=P_0+c_nP_r,\qquad
\frac{\langle P_r x,P_r y\rangle}{\|P_r x\|^2}=c_n .
$$

**Denominator theorem.** For $j\ge1$ the reduced denominator of $c_j$ is exactly $2^{2j+1}$. Indeed the first two values are $-1/8,-31/32$. With $c_j=m_j/2^{2j+1}$ the next numerator is $-m_j-16m_{j-1}$ for $j\ge2$, which stays odd. Thus $c_j$ determines $|j|$ and $c_j\ne1$ for $j>0$. No nonconstant triple has a positive period. The same argument at $2j$ distinguishes the two oriented candidates $F^jx,F^{-j}x$. The [program](winding.py) reads the denominator and verifies the full vector, rejecting inconsistent exact inputs. A scalar cosine alone loses the sign. An uncalibrated initial triple can always absorb an unknown winding into its preparation.

**Sharp bounded error.** For an exact initial triple with $\|P_r x\|=1$ and an integer interval of allowed windings of span $N\ge1$, define

$$
r_N^2=\min_{1\le k\le N}(1-c_k)/2.
$$

An output report with Euclidean error at most $\epsilon$ uniquely identifies the winding whenever feasible for every such report exactly when $\epsilon<r_N$. Two candidate outputs separated by $k$ have squared distance $2(1-c_k)$. At the threshold their midpoint works for both. For general $x$ multiply the radius by $\|P_r x\|$. Examples are $r_4^2=63/1024$ and $r_{11}^2=154449/16777216$. The radius tends to zero by compactness of the unit sphere and the infinite distinct orbit. Using denominators of rounded observations is invalid.

## 4. All four-turn schedules on three roles

Use one forward quarter turn on any of the three unordered pairs at each compass edge. Each of the $3^4$ words has unit determinant on the relative complex plane. Its two eigenvalues are conjugate and its half-trace $c$ is real. The [exhaustive check](winding.py) gives the following classification, with repetition of the same marked cycle.

| Relative cosine | Schedules | Relative memory |
|---:|---:|---|
| $1$ | 3 | Exact reset on the full triple |
| $-1/2$ | 36 | Period three |
| $1/4$ | 24 | No positive period |
| $-1/8$ | 6 | No positive period |
| $-7/8$ | 12 | No positive period |

For $-1/2$, the polynomial $F^2+F+I=0$ on the relative plane proves period three. For $c=a/2^b$ with $a$ odd and $b\ge2$, the cosine recurrence $c_{j+1}=2c c_j-c_{j-1}$ gives denominator $2^{1+(b-1)j}$ for all $j>0$. At each step the first term has strictly larger denominator, so reduction cannot remove a factor of two. Thus **42 schedules** carry the signed count with calibrated oriented readout. This is enumeration, with no probability law on schedules.

## 5. A cut at each completed winding

Suppose the two opposite traversal outputs are combined by a symmetric mean and only this mean continues. The map is $C=(F+F^{-1})/2$. Squared relative size drops by a factor $1/64$ at every winding. The complementary half-difference has squared size $63/64$ of the input relative size. This is exactly the [RC-2](MEMORY.md) split applied to the pair $F,F^{-1}$. Keeping the two outputs for two turns before averaging gives $P_0-31P_r/32$, while two successive pools give $P_0+P_r/64$.

The map on a known common input is still invertible with inverse $P_0-8P_r$. That inverse amplifies relative errors and lies outside the passive operations. Independently forgetting which of two opposite histories occurred is many-to-one. A single forward traversal does not implement the averaging protocol. These distinctions are needed before interpreting a turn as an irreversible event.
