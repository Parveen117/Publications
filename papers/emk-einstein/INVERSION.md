# RC-4 · Which loop relations can a scalar restoring response recover?

[Native loop convention](../native-relative-curvature/THEOREM.md) · [Existing three-loop result](../yang-mills-certified-benchmark/YM86_FINITE_ENERGY_RESPONSE.md) · [Exact checks](inversion.py)

**Result.** The measured discrepancy of exchanging two comparison words is exactly four times the determinant of a readout matrix for a third word. With fixed anchors this gives a sharp bounded-error inverse. With **no** trusted anchors we prove a global cube-root stability bound, matching the obstruction of YM86 even through changes of rank.

## 1. What is available before choosing a particular readout?

Work on the positive unit-transport sector of QG-R1 at one common base. The added central quarter-turn $\iota$ gives the ordered imaginary basis $(R,J,RJ)$ with $J=\iota K$. A word $U=(a,x)$ has $a^2+x^\top x=1$, $x\in\mathbb R^3$. Multiplication and the only scalar response used here are

$$
(a,x)(b,y)=(ab-x^\top y,\,ay+bx+x\times y),\qquad
D(U)=\mathrm{sc}[(1-U)^\dagger(1-U)]=2-2a .
$$

This is the squared chord defect, defined even at $-1$. The Cayley quotient of QG-R1 has a different domain. The three coefficient directions carry no spatial interpretation. The words, their order and their common base are retained. Simultaneous unit conjugation acts by a common proper rotation on their imaginary parts, leaving every scalar response unchanged. A word-specific frame change without common-base transport would invalidate the test.

For $m$ words $U_i=(a_i,x_i)$ write $X=[x_1\ \cdots\ x_m]$, $G=X^\top X$ and $h_{ijk}=\det[x_i,x_j,x_k]$ for $i<j<k$. With $D_{ij}=D(U_iU_j)$ and similarly for other lists,

$$
a_i=1-D_i/2,\qquad G_{ij}=a_i a_j-1+D_{ij}/2,\qquad
h_{ijk}=(D_{ijk}-D_{jik})/4 .
$$

The diagonal is $1-a_i^2$. This is [YM86 §2](../yang-mills-certified-benchmark/YM86_FINITE_ENERGY_RESPONSE.md) on each triple. One ordered triple suffices with exact singles and pairs. Both orders are useful for noisy reports. An exact realization requires $G\succeq0$ of rank at most three with the stated diagonal. Factor $G=X^\top X$. If the rank is below three, all volumes vanish and the unused directions permit a proper rotation between any two factors. Otherwise one nonzero volume fixes the common orientation. All other reported volumes must agree with that same choice. These tests are sufficient by the multiplication law. Squared volumes alone can miss a reflection.

## 2. Four probes from a noncommuting pair

Fix unit anchors $A=(a,x)$ and $B=(b,y)$. Three scalar readings $D(A),D(B),D(AB)$ specify this pair up to common conjugation. For example choose $x$ on the first axis and put $y$ in the first two axes with the prescribed inner product and positive second component if independent. Form $M$ with rows the four coefficient vectors of $1,A,B,AB$ and put $H=MM^\top$. For any further word $V$ let $p$ list $D(V),D(AV),D(BV),D(ABV)$. Then

$$
\mathbf1-p/2=M\overline V,\qquad
\boxed{\det M=|x\times y|^2=\tfrac14 D(ABA^{-1}B^{-1}).}
$$

Here $\overline V$ is the coefficient column with the imaginary signs reversed. Expanding along the first row leaves the determinant of $x,y,ay+bx+x\times y$. The unit right factor $A^{-1}B^{-1}$ takes $AB-BA$ to the commutator word minus one. The difference itself is $(0,2x\times y)$.

Thus a **nonzero** return discrepancy provides a complete reference. Invert $M$ and check that the answer has norm one. Three fixed probes cannot guarantee this for every unknown unit word with that reference. Any scalar word probe using the unknown once, possibly inverted, is affine in its coefficients. Three linear parts leave a common kernel and its opposite unit vectors indistinguishable. If the anchors commute, every product made only from them lies in a subspace of dimension at most two. This obstructs the fixed-frame linear inverse. Orbit recovery with degenerate data remains governed by §1.

### Sharp uncertainty with exact anchors

Suppose each entry of $p$ has absolute error at most $\epsilon$. The largest distance between two unknown unit words compatible with a **common** report, in the fixed calibration, is

$$
\boxed{\min(2,\epsilon L)},\qquad
L^2=\max_{s\in\{-1,1\}^4}s^\top H^{-1}s .
$$

Indeed $M$ sends their conjugate difference into the box of radius $\epsilon$. The maximum inverse squared norm on the unit box occurs at a vertex by convexity. Conversely shorten a maximizing chord to length two if needed. Every vector of length at most two is a chord of the unit sphere by choosing a perpendicular midpoint of the required norm. The two noiseless reports' midpoint works. Averaging the sixteen quadratic values gives $\mathrm{tr}(H^{-1})\ge4$ since $\mathrm{tr}(H)=4$. Thus $L\ge2$, with equality precisely for orthogonal pure imaginary anchors, when $H=I$.

Take $A=(3+4R)/5$, $B=J$. Then $D(ABA^{-1}B^{-1})=64/25$, $\det M=16/25$, $L^2=10$. The words $\pm RJ$ give identical first three readings of two and last readings $18/5,2/5$ respectively. At $\epsilon=1/5$ the compatible diameter squared is $2/5$. The program exhibits an attaining rational pair.

## 3. A global bound without dividing by any small area

For two admissible families $(a,X),(b,Y)$ let

$$
d^2=\|a-b\|_2^2+\min_{O\in SO(3)}\|X-OY\|_F^2 .
$$

Write $\Delta G=X^\top X-Y^\top Y$ and $\Delta h=h(X)-h(Y)$. With $\|\cdot\|_*$ the sum of singular values,

$$
\boxed{d^2\le\|a-b\|_2^2+\|\Delta G\|_*+
4^{2/3}\|\Delta h\|_2^{2/3}.}
$$

**Proof.** First allow arbitrary orthogonal alignment. Expanding the squared error gives $\|X\|_F^2+\|Y\|_F^2-2\|XY^\top\|_*$ by singular value decomposition. Put $P=(X^\top X)^{1/2}$, $Q=(Y^\top Y)^{1/2}$. Polar decomposition preserves the nonzero singular values of $PQ$ in $XY^\top$, so the alignment cost is at most $\mathrm{tr}[(P-Q)^2]$. In an eigenbasis of $P-Q$ with eigenvalues $u_i$,

$$
\|\Delta G\|_*\ge\mathrm{tr}[\mathrm{sign}(P-Q)(P^2-Q^2)]
=\sum_i |u_i|(P_{ii}+Q_{ii})\ge\sum_i u_i^2 .
$$

The first inequality follows by expanding in an eigenbasis of $\Delta G$ since the sign operator is a contraction.

Restricting to proper rotations costs zero unless $\det(XY^\top)<0$, in which case it adds $4\sigma_{\min}(XY^\top)$. In singular coordinates a required reflection loses at least twice the smallest singular value in the trace maximum, since an improper orthogonal matrix in three dimensions has trace at most one. Reversing the least direction attains this. A zero singular value permits either sign at no cost. Finally, when the determinant is negative, Cauchy–Binet gives

$$
\sigma_{\min}^3\le-\det(XY^\top)=-h(X)^\top h(Y)
\le\|\Delta h\|_2^2/4 .
$$

Combining the two estimates proves the result. ∎

**Raw errors.** With errors at most $\epsilon$ on every single, pair and both indicated triple orders, common-report candidates satisfy $|\Delta a_i|\le\epsilon$, $|\Delta G_{ij}|\le3\epsilon$ and $|\Delta h_{ijk}|\le\epsilon$. Since $\mathrm{rank}(\Delta G)\le6$, the root mean squared orbit distance satisfies

$$
d^2/m\le\epsilon^2+3\sqrt6\,\epsilon+(8/3)^{1/3}\epsilon^{2/3}.
$$

This bound allows correlated errors and uncertain anchors. It needs the stated family of reports and bounds ambiguity among feasible candidates. Inconsistent reports can have no candidate.

**Direct comparison with the seven YM86 coordinates.** For three words let $\delta$ be the largest difference between corresponding exact entries of $(a_1,a_2,a_3,G_{12},G_{13},G_{23},h_{123})$. Each diagonal of $\Delta G$ has size at most $2\delta$. Thus $\|\Delta G\|_*\le\sqrt{3}\|\Delta G\|_F\le3\sqrt6\,\delta$. In exactly these coordinates the result gives

$$
d^2\le3\delta^2+3\sqrt6\,\delta+4^{2/3}\delta^{2/3}.
$$

If only the raw order $ijk$ is available, use $h_{ijk}=a_i a_j a_k-a_k G_{ij}-a_i G_{jk}-a_j G_{ik}-1+D_{ijk}/2$. The common-report bounds above give $|\Delta h_{ijk}|\le(3+3\cdot4+1)\epsilon=16\epsilon$. This larger constant preserves the exponent.

**Sharp exponent.** The YM86 mirror family $X=tI_3$, $Y=t\,\mathrm{diag}(1,1,-1)$ has equal scalar parts $\sqrt{1-t^2}$, equal Gram matrices, $\|\Delta h\|=2t^3$ and $d=2t$. It saturates the orientation term. The raw triple differences are $4t^3$ in magnitude. Hence a larger uniform exponent than $1/3$ is impossible for this protocol.

## Scope

The order relation can be retained without a chosen external axis or intermediate report. Reversing order exposes information erased by individual scalar readings. This requires available comparisons, an admissible composition and calibrated scalar access. It establishes no observable of a literally undifferentiated ground, physical damping or metric curvature. [H271](../native-winding-inertia/H271.md) and [H273](../native-winding-inertia/H273.md) use intermediate data for a different marked flow. For classical context see [Goldman's trace coordinates](https://arxiv.org/abs/0901.1404) and the [constrained orthogonal Procrustes calculation](https://www.nist.gov/publications/purely-algebraic-justification-kabsch-umeyama-algorithm). The [program](inversion.py) checks identities, finite extrema and counterexamples. Global estimates use the written proof.
