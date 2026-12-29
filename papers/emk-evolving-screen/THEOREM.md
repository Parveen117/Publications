# ES-1–4 · A fixed cut and a screen that can change

**Question.** Two preparations agree on the first record. Can a receiver use the same upstream cut to distinguish the target, and how far must the receiver move? We compare arbitrary targets first, then a calibrated device with a fixed number of channels. [ES-5–7](CURVATURE.md) test the curvature conjecture on the resulting minimizers.

## ES-1 · What reaches the screen?

Use the [CF-1 algebra](../coherence-first-thermodynamics/THEOREM.md). With $R^2=-I$, $K^2=I$, $KR=-RK$, $K^\dagger=K$ and $R^\dagger=-R$, put $L=RK$. Then $L^2=I$ and $KL=-LK$. A unit coefficient pair gives complementary idempotents

$$
B=sK+vL,\qquad B^2=I,\qquad C_\pm=(I\pm B)/2,\qquad s^2+v^2=1.
$$

Declare once which tagged outputs reach the receiver. Denote this fixed map, in coordinates on its image $W$, by $C:V\to W$. For example the positive output of $K=\operatorname{diag}(1,-1)$ on three copies, grouped by sign, is $C=[I_3\ \ 0]$. Keeping both tags instead would change the experiment. The subsequent screen consists of calibrated linear readings on $W$. A screen setting is itself a downstream aperture in EMK language. Throughout, “fixed cut” refers to $C$.

Assume a retained signal $w=Cx$ or exact re-preparation of the same $w$. A screen reading can be appended to memory, and a later screen can depend on the earlier transcript. The screen must have access to $w$ again. Feedback into the source, access to a discarded tag and independent side information about $x$ fall outside this protocol.

**Cut obstruction.** A target $Tx$ on a finite real linear carrier is recoverable by unrestricted screen rows exactly when $\ker C\subseteq\ker T$. Indeed $A(Cx)=Tx$ is then well defined on $W$. Conversely for $h\in\ker C$ with $Th\ne0$, the histories $x,x+h$ give the same signal. Starting from common receiver memory, induction gives identical choices, readings and memory at each step. This also holds for nonlinear processing and for any fixed common random seed. Recolouring only the stored output cannot separate any pair already identified by that output.

## ES-2 · The least change to the retained record

Write $T=AC$. At step $n$ let $E_n$ contain all rows already measured on this signal. The next requested target $A_n$ may be selected from the transcript. The unavoidable algebraic update is the least row space containing both requirements,

$$
\mathcal U_{n+1}=\mathcal U_n+\operatorname{row}(A_n),\qquad
\mathcal U_n=\operatorname{row}(E_n).
$$

Every sufficient enlarged record must contain those rows by the same kernel criterion. Its minimum number of additional scalar linear readings is

$$
d_n=\operatorname{rank}\begin{bmatrix} E_n\\ A_n\end{bmatrix}
-\operatorname{rank} E_n=\operatorname{rank}(A_n|_{\ker E_n}).
$$

This applies even on an adaptive branch for guaranteed exact recovery of a fixed linear target on an entire fibre. All points agreeing on that branch's acquired rows take the same branch. A finite catalogue of permitted rows might require more exposures. See [MR-02](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/893fdfad347d1560db506f841e1a47ae726a3250/theorum/morphic_recognition/02_path_blindness_minimal_memory_repair.md) and [CRC-1](../native-cut-record-completeness/THEOREM.md).

**Geometric representative.** Now supply a positive calibration on $W$ and use orthonormal coordinates. Let $P_n$ project onto $\mathcal U_n$ identified with its dual. The new directions are
$D_n=\operatorname{im}((I-P_n)A_n^\top)$. Writing $\Pi_D$ for orthogonal projection,

$$
P_{n+1}=P_n+\Pi_{D_n}.
$$

Read any basis of the rows of $A_n(I-P_n)$ and retain the earlier readings. This suffices because the part $A_nP_n w$ is known. Every orthogonal projector extending both requirements contains $P_{n+1}$, so its squared Frobenius displacement from $P_n$ is its rank increment, at least $d_n$, with equality only for $P_{n+1}$. This is the cumulative record. An idempotent of continuously varying entries has locally constant rank since its trace is an integer. Adding a missing direction is a discrete event.

For fixed requests $A,B$, both orders finish at the same span, so the **order difference of the final record projectors is zero** even when both increments are positive. Ordered acquisition logs can differ. This statement concerns the join operation. It does not identify matrix multiplication of two successive projections with a join.

## ES-3 · A receiver with the same number of channels

The record can grow while the physical screen has fixed rank $k$. Use two settings per repair. Let $P$ be the first rank-$k$ screen, $D\subseteq\ker P$ a prescribed residual subspace of dimension $d>0$, and $Q$ the next rank-$k$ screen. We seek $\Pi_D w$ for arbitrary $w$. This is a normalized residual target. Nonunit conversion back to $Aw$ also propagates input and decoder errors.

Use orthogonal readouts $y_0=Pw+e_0$, $y_1=Qw+e_1$, with $e_i$ in the corresponding image and $\|e_i\|\le\delta_i$. The two error balls are independently adversarial. Set the squared chordal cost of the second setting to

$$
J(P,Q)=\tfrac12\|Q-P\|_F^2=k-\operatorname{tr}(PQ)
=\operatorname{tr}((I-P)Q(I-P)).
$$

Only the two readouts are charged. Continuous path length, energy, switching between trials, error probability and the work of storing a record are different objectives.

**Exact gain requirement.** Suppose the first reading is exact. Require $\|Qv\|\ge b\|\Pi_D v\|$ for all $v\in\ker P$, where $0<b\le1$. Testing an orthonormal basis of $D$ gives $J\ge db^2$. Rank requires $d\le k$. For orthonormal $z_i$ spanning $D$, choose orthonormal partners $g_i\in\operatorname{im} P$ and keep the other $k-d$ rows. Replace each paired row by

$$
q_i=a g_i+b z_i,\qquad a=\sqrt{1-b^2}.
$$

These replacements attain the bound and reject all unrequested residuals. On each pair the new aperture is exactly

$$
q_i q_i^\top=\tfrac12\{I+(1-2b^2)K+2abL\}
$$

in the real representation $K=\operatorname{diag}(1,-1)$ and $L$ exchanging the two entries. The coefficients have unit norm. CF-1 admits the whole family. Without a nonzero gain or error constraint, any $b>0$ gives exact reconstruction in exact arithmetic. The cost has infimum zero, unattained for $d>0$.

## ES-4 · Sharp two-reading minimax law

Allow $Q$ to depend on the measured $y_0$. Assume $1\le d\le k$, $\delta_0\ge0$, $\delta_1>0$. Under the uniform budget $J\le d b^2$ for $0<b\le1$, the best achievable worst-case Euclidean error for $\Pi_D w$ is

$$
\boxed{\mathcal E(b)=\frac{\delta_1+\sqrt{1-b^2}\,\delta_0}{b}.}
$$

**Attainment.** Use the paired screen from ES-3, with fixed partners or partners computed from $y_0$. Decode each component by
$(q_i^\top y_1-a g_i^\top y_0)/b$.
The two orthonormal lists contract each error ball. The triangle inequality gives $\mathcal E(b)$ for the vector, with no factor $\sqrt d$.

**Lower bound, including adaptive screens and arbitrary decoders.** Fix a possible first record $p\in\operatorname{im}P$ and hence the selected $Q$. On $\ker P$ let $M=(I-P)Q(I-P)$. Its eigenvalues lie in $[0,1]$ and sum to at most $db^2$. At most $d-1$ exceed $b^2$. Therefore $D$ contains a unit vector $u$ orthogonal to those high modes. Write $u=\sum u_i v_i$ in an orthonormal eigenbasis of the remaining modes, with eigenvalues $s_i^2\le b^2$.

For $0<s_i<1$, set $a_i=\sqrt{1-s_i^2}$, $f_i=Qv_i/s_i$ and $g_i=Pf_i/a_i$. The $f_i$ are orthonormal since $v_i^\top Qv_j=s_j^2\,\delta_{ij}$. Their residual parts equal $s_i v_i$, hence the $g_i$ are orthonormal and $Qg_i=a_i f_i$. If $b<1$, put $e=\mathcal E(b)$ and choose

$$
h=-\sum_{0<s_i<1}u_i\min(\delta_0,e s_i/a_i)\,g_i .
$$

Then $\|h\|\le\delta_0$. In each mode the absolute projected amplitude of $eu+h$ is $|u_i|\max(0,e s_i-\delta_0 a_i)\le |u_i|\delta_1$. Zero modes are invisible. Hence $\|Q(eu+h)\|\le\delta_1$. When $b=1$ take $h=0$ and $e=\delta_1$ directly. The source pair $p\pm(eu+h)$ can give the identical transcript $(p,Qp)$ by admissible errors. Their residual targets are $2e$ apart. Every decoder misses at least one by at least $e$.

**Minimum movement at tolerance $\tau$.** For $\tau<\delta_1$ no finite tilt suffices. Otherwise monotonicity gives the unique smallest admissible gain and cost

$$
b_*=\frac{\tau\delta_1+\delta_0\sqrt{\tau^2+\delta_0^2-\delta_1^2}}
{\tau^2+\delta_0^2},\qquad J_*=d b_*^2.
$$

For $d>k$ even an error-free single additional setting misses a direction in $D$. For $d=0$ there is no residual to acquire. With both errors zero use ES-3. The upper bound and indistinguishable pair establish minimax optimality for a retained, unrestricted vector. Priors, more exposures, known cross-channel correlations or random success criteria can change this price.

**Exact test.** Take $\delta_0=\delta_1=1/100$ and $\tau=3/100$. Then $(a,b)=(4/5,3/5)$, $J_*=9d/25$. A cheaper pair $(12/13,5/13)$ admits opposite inputs $\pm(-1/100,5/100)$ in the paired coordinates with both readings consistent with zero. Their target half-gap is $1/20$, beyond tolerance. [Continue to a screen chosen by the first reading](CURVATURE.md).
