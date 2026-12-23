# RC-2 · How much reversible memory can look like restoration?

[Guide](ORIGIN.md) · [Primitive derivation](RESTORATION.md) · [Exact checks](memory.py)

A pooled record can get smaller even though the full record is perfectly reversible. The number of consecutive comparisons that can be imitated exactly depends on the hidden dimension. Here we give a **sharp distance in measured return matrices** to an explanation with less reversible memory. The threshold allows different errors at different word lengths, including exact calibration at selected lengths.

## 1. Keep both channels

Let $W$ be the closed isometric comparison of RC-1. Put $M=(I+W)/2$, $Z=(I-W)/2$. On a visible and a complementary copy use

$$
\mathcal U=\begin{pmatrix}M&Z\\ Z&M\end{pmatrix}.
$$

In the sum and difference coordinates the action is $\mathrm{diag}(I,W)$. With initial record $(v,0)$ the outputs are $Mv,Zv$, with complementary squared size $\|Zv\|^2=v^\dagger Dv/4$. The full operation preserves norm. At length $k$ retaining both channels gives visible map $(I+W^k)/2$. Reusing only the visible output gives $M^k$. At length two their difference is $Z^2$, nonzero whenever $W\ne I$ because $Z$ is normal. At $W=-I$ the first visible output vanishes in both protocols. The second output is respectively the entire input or zero.

**What every lossless implementation must keep.** Suppose any linear isometric encoding has visible part $Mv$ in an orthogonal split and complementary part $Bv$. Then

$$
B^\dagger B=I-M^\dagger M=D/4 .
$$

Thus the full Gram matrix of the omitted distinctions is forced, regardless of the implementation. For any two inputs $v,w$, the squared separation in the complement is exactly $\|\Omega(v-w)\|^2/4$. Its minimum real dimension is $\mathrm{rank}(D)$ by factorization. Any two minimal choices differ by an orthogonal change of labels, since the correspondence between their output vectors preserves inner products. This is a statement about distinguishability under a specified split. It gives no bit count or entropy without an ensemble and a readout.

Compare [R17 §§1–3](https://github.com/Parveen117/Recognition-Physics-Derivations/blob/c1f05240fd314915ab173e2472c4ee55a83f5c8a/02-relational-response/CUT_HISTORY_MEMORY_R17.md). That source counts two primitive moves rather than the identity and a full return. Its distinction between a tagged record and an erased average applies here. The two-channel calculation is a test for this particular implementation. Other reversible carriers can hide the difference for longer.

## 2. Exact finite records

A single autonomous real orthogonal operation $U$ on $m$ dimensions is prepared and read by the same isometric inclusion $E$ of a $d$-dimensional record. The measured matrices are $C_k=E^\top U^k E$ on identical preparations for $k=0,\ldots,N$, with $C_0=I$. Here one counts total real dimensions, including the visible part. Intermediate readout does not reset $U$.

**Gram criterion.** Set $C_{-k}=C_k^\top$. A finite list is realizable precisely when

$$
G=(C_{j-i})_{i,j=0}^N\succeq0 .
$$

The minimal dimension is $\mathrm{rank}(G)$. Necessity follows by stacking the columns $U^i E$. Conversely factor a positive $G$ as the Gram of column blocks $E_i$ in that rank. Sending $E_i v$ to $E_{i+1}v$ for $i<N$ preserves every pairwise product, hence all linear relations. Complete this isometry between two equal-dimensional subspaces to an orthogonal map by matching orthonormal complements. This constructs the realization with $E=E_0$.

For $C_k=M^k$ the column innovations $E_j-E_{j-1}M$ are orthogonal to all earlier blocks and have Gram $I-M^\top M=D/4$. Existence follows by constructing the blocks recursively with fresh orthogonal innovations. Consequently

$$
\boxed{m_{\min}=d+N\,\mathrm{rank}(D).}
$$

This is the classical finite power-dilation dimension in this application. A finite register realizes the full-rank case by mixing the visible and last hidden slots with $\mathcal U$, writing the two outputs to the visible and first hidden slots respectively and shifting the other slots one place. For $N$ hidden copies there is no return through length $N$. At $N+1$ the first hidden contribution adds $Z^2$. No fixed finite reversible carrier can reproduce a nontrivial reset forever under this protocol.

## 3. Sharp noise boundary

Suppose the calibrated target is $M=\rho Q$, $Q$ real orthogonal, $0\le\rho<1$. This holds on an EMK rotation block, including $M=0$. Allow arbitrary matrix errors

$$
\|C_k-M^k\|_{\rm op}\le e\,b_k,\quad 1\le k\le N,
$$

where $b_0=0$, $b_k\ge0$ and at least one weight is positive. The norm is the largest singular value. Put $T_{ij}=\rho^{|i-j|}$ with diagonal one, $B_{ij}=b_{|i-j|}$, $S=\mathrm{diag}((-1)^j)$ and let $\mathrm{spr}$ denote spectral radius. Absolute value on a matrix inside the next box is entrywise.

**Theorem.** The smallest $e$ for which some admissible reversible realization has total dimension strictly below $(N+1)d$ is

$$
\boxed{e_*=\frac{1}{\mathrm{spr}(|T^{-1}| B)}.}
$$

At that boundary there is a realization in at most $Nd$ dimensions. The target is fixed and independently calibrated. The errors need neither commute with $Q$ nor be independent. This is a distance to a competing model centered on the ideal list, not a test of arbitrary reports without checking their own feasibility.

**Proof.** Conjugate $G$ by the block orthogonal change with diagonal blocks $Q^{-j}$. The ideal matrix becomes $T\otimes I$. The error blocks retain norms at most $e B_{ij}$. The inverse of $T$ is tridiagonal with end diagonals $1$, interior diagonals $1+\rho^2$ and off-diagonals $-\rho$, all divided by $1-\rho^2$, as direct multiplication verifies. In particular $T$ is positive definite by the innovation construction and $ST^{-1}S=|T^{-1}|$.

If the perturbed matrix is singular, take the norms $y_i$ of the blocks of a nonzero null vector. Moving the perturbation to the other side and applying the inverse gives $0\le y\le e|T^{-1}|B y$. A spectral radius below one for the right-side operator is impossible by iteration. This proves the lower bound. The denominator is positive since the nonnegative product dominates a positive multiple of $B$, which has a nonzero symmetric pair.

For attainment take **one common structured choice at each lag**

$$
C_k=\big[\rho^k-e_*(-1)^k b_k\big]Q^k,\qquad k>0 .
$$

The changed Gram becomes $(T-e_* S B S)\otimes I$. Since $T^{-1}SBS$ is similar to $|T^{-1}|B$, the nonnegative matrix spectral-radius eigenvalue makes this singular. Along the path increasing $e$ from zero the matrix stays positive definite until first singularity by continuity and the lower bound. The endpoint is positive semidefinite and loses at least $d$ ranks. The Gram criterion therefore realizes the endpoint by a **single orthogonal operation**. The argument respects the repeated lag structure and positivity, beyond an unrestricted entrywise perturbation. ∎

With $b_k=1$ for every positive lag, $B$ is the all-ones matrix minus identity. The threshold is the first positive root of $\det(T-eSBS)=0$. Since $T-e S B S=T+eI-e ss^\top$ with $s_j=(-1)^j$, exactly one eigenvalue can vanish there. The equation $e s^\top(T+eI)^{-1}s=1$ has a unique positive solution by strict monotonicity. Row sums of $|T^{-1}|B$ give

$$
\frac{1-\rho}{N(1+\rho)}\le e_*\le\frac{1-\rho}{N}.
$$

For the fully hidden first move, $\rho=0$, the sharp uniform radius is $1/N$.

## 4. A two-role decision

For RC-1's example $Q=(3I+4R)/5$, $W=Q^2$, $\rho=3/5$, $d=2$. Exact imitation through two applications needs six real dimensions. With both lags reported to common radius, the competing boundary solves $2(\rho+e)^2=1+\rho^2-e$. Thus

$$
e_*=\frac{\sqrt{417}-17}{20}.
$$

With the first lag exact, the second alone must move by $1-\rho^2=16/25$. In each case the smaller realization is a two-dimensional rotation tensor $Q$, with the rotation cosine $\rho+e_* b_1$ and the inclusion into the first slot. Its second reading has factor $2(\rho+e_* b_1)^2-1$. This realizes both optima in four dimensions. If the target and competitor each have the same report error budget, disjoint reports are guaranteed for errors strictly below $e_*/2$. At equality their matrix midpoint is a common report.

[The replay](memory.py) verifies both boundary witnesses, finite registers, a fixed-sector control, and rational enclosures of the first positive determinant roots for lengths one through eight. Dimension means linear carrier dimension, not bits, particles, or physical energy. The bound does not cover time-dependent operations, unknown calibration or nonlinear readouts.

**Classical comparisons.** [Levy and Shalit](https://arxiv.org/abs/1012.4514) develop finite dilation theory. [Hartman and Hladík](https://arxiv.org/abs/1806.09988) discuss regularity radii, including matrices with inverse sign structure. The contribution here is to impose the actual lag, operator-error, positive Gram and reversible-completion conditions together for this family. No priority assertion is made.
