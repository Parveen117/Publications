# IO-5 extension | Counting visible rotation strengths with bounded error

**Technical addendum · 23 December 2026 · exact theory and synthetic checks**

[Original theorems](THEOREM.md) · [Example](io5_example.json) · [Certificate](io5_certificate.json) · [Replay](verify_io5_noise.py)

For the five reported readings $(1/2,5/6,1/2,1/2,1/2)$, every compatible positive mixture needs **at least three visible strengths** if each absolute error is strictly below

$$
u_*=\frac{\sqrt{201}-14}{30}=0.00591489595859\ldots .
$$

At equality a two-strength mixture explains all five readings. This is the exact distance from this record to the two-or-fewer class with unknown common gain, or with unit gain and silent mass allowed. The example has $t=1$. The lower bound holds for any common $t>0$. The collision uses $t=1$.

**What changes in IO-5.** Any finite threshold $r$ now has a bounded-error test. A sine Gram representation separates a common blank from errors attached to individual echoes. A sign condition reduces an entire box of errors to one matrix test. In the general case there are cheaper sufficient bounds and an exact vertex test for robust positive definiteness. Compatibility remains a separate question.

This addendum leaves [IO-1 through IO-6](https://github.com/Parveen117/Publications/blob/d5824c0e93a4274ed9e8839d4343a29a062fdc4a/papers/invariants-of-incomplete-observation/THEOREM.md) and the [original comparison](https://github.com/Parveen117/Publications/blob/d5824c0e93a4274ed9e8839d4343a29a062fdc4a/papers/invariants-of-incomplete-observation/PRIOR_ART.md) unchanged. Base revision [Publications PR #344](https://github.com/Parveen117/Publications/pull/344), head `d5824c0e93a4274ed9e8839d4343a29a062fdc4a`.

## 1. Measurement contract and meaning of a pass

Use IO-1's positive normalized mixture. In each trial the same component traverses the entire word $H^n$, with fixed weights across trials. Write

$$
x=tK=\sin^2 v,\quad 0\le K\le1,\quad 0<t\le1,\quad
F_n=g\,\mathbb E\sin^2(nv),\quad g>0,\quad F_0=0,\quad F_{-n}=F_n .
$$

The number $s$ counts distinct positive strengths in the support. An atom at zero contributes nothing. A known common positive scale can be divided out if the error bounds are divided by the same scale. With unknown gain a fixed scale is absorbed into $g$.

For integer $r\ge1$ use $N=2r-1$ blank-subtracted echoes. The observed vector is $y$. The unknown ideal vector belongs to

$$
\mathcal U(y)=\left\{y+\sum_{\ell=1}^{m}u_\ell d_\ell:\ |u_\ell|\le1\right\}.
$$

The columns $d_\ell$ carry their own units and bounds. A box has columns $e_n$ times the $n$th coordinate vector. A shared blank has **one** column $b\mathbf 1$. Repeated occurrences of one echo share one error. Set the index-zero value to zero exactly in every map. The blank is already represented among the columns. This set allows adversarial errors without any probability assumption.

A pass means every compatible ideal record has $s\ge r$. Establish existence separately, for example by supplying an explicit positive mixture inside the set. A failed sufficient test gives no upper bound. A contradictory observation model should be rejected. Passing at $r$ and failing at $r+1$ does not establish exact rank.

## 2. IO-5A | Three linear Gram maps at arbitrary finite rank

Index rows and columns from zero through $r-1$. For any real record $f$ define

$$
S_k=4^{1-k}\sum_{j=1}^k(-1)^{j+1}{2k\choose k-j} f_j,\qquad
B_{ij}=S_{i+j+1}.
$$

$$
C_k=f_{k+1}-2f_k+f_{|k-1|},\qquad
G_{ij}=(C_{i+j}+C_{|i-j|})/2,\qquad
J_{ij}=f_{i+j+1}-f_{|i-j|}.
$$

**Theorem.** For every real record, $G=2PBP^\top$ and $J=RBR^\top$ for invertible triangular matrices $P,R$. For a compatible ideal record all three matrices are positive semidefinite with rank $\min(r,s)$. Hence robust strict positive definiteness of any one on $\mathcal U(y)$ certifies $s\ge r$.

**Proof.** On a single strength the identity $\sin^2 a-\sin^2 b=\sin(a+b)\sin(a-b)$ gives

$$
J_{ij}=g\,\mathbb E[\sin((2i+1)v)\sin((2j+1)v)] .
$$

The fourth-kind Chebyshev polynomial $q_i(x)=W_i(1-2x)=\sin((2i+1)v)/\sin v$ has $q_0=1$, $q_1=3-4x$ and $q_{i+1}=2(1-2x)q_i-q_{i-1}$. Use the polynomial value at zero. Its leading coefficient is $(-4)^i$. Thus $J$ is a Gram matrix in the $x$-weighted law with basis $q_i$. The rows of $R$ are these coefficients in ascending order. The rows of $P$ are those of $T_i(1-2x)$. Cosine addition gives $C_k=2g\,\mathbb E[x\cos(2kv)]$, proving the second Gram identity with its factor of two. IO-3 gives $S_k=g\,\mathbb E x^k$.

All identities are linear in the data. Single-atom echo vectors for $N$ distinct positive $x$ span the record space because the transform to powers $x,\dots,x^N$ is triangular and invertible and the evaluation matrix is a scaled Vandermonde. Thus the congruences hold even for nonphysical error corners. A polynomial of degree below $r$ cannot vanish on $r$ distinct positive points unless it is zero. With fewer points the product of their linear factors supplies a null vector. This proves the rank statement. In the IO-6 completion, invertible congruence instead excludes approximation by a fixed alphabet with fewer than $r$ positive labels and zero. No additional native measure assumption is required. ∎

**Calibration.** With exactly known $g$ use $S_0=g$ and $B^0_{ij}=S_{i+j}$ at $N=2r-2$. Perturbations use $\Delta S_0=0$. The general matrix tests below apply to $B^0$. Its rank counts **all** support, so a positive-strength claim at the same threshold requires exclusion of a populated zero. Otherwise use the shifted test. An uncertain zeroth moment would require an additional direction including its correlations.

## 3. IO-5B | Structured bounds and the general exact matrix test

For a chosen map $A$, put $M=A(y)$ and let $D_\ell$ be its change along $d_\ell$. Absolute values of matrices below are entrywise. The norm is maximum absolute row sum. Take a strict positive definite center $M$ for the inverse tests.

1. **Separated bound.** Set $E=\sum_\ell |D_\ell|$. Require $\|M^{-1}\|_\infty\|E\|_\infty<1$.
2. **Multiply before taking absolute values.** Require $\|\sum_\ell |M^{-1}D_\ell|\|_\infty<1$. This is at least as permissive by the triangle inequality and submultiplicativity.
3. **Comparison bound.** Form $L$ with diagonal $M_{ii}-E_{ii}$ and off-diagonal $-|M_{ij}|-E_{ij}$. Require $L\succ0$.
4. **Vertices.** Require $M+\sum_\ell \sigma_\ell D_\ell\succ0$ at all $\sigma_\ell=\pm1$. This is necessary and sufficient for strict positive definiteness throughout the specified error set. It can cost $2^m$ matrix tests. Use bisection with rational scales for certified brackets when the columns share a variable scale.

**Proof.** The first two tests bound $\|M^{-1}\Delta M\|_\infty$ strictly below one over the entire set. A null vector would satisfy $z=-M^{-1}\Delta M z$, a contradiction. Eigenvalues stay positive on each segment from the center by symmetry and continuity. For the third test, $z^\top(M+\Delta M)z\ge |z|^\top L |z|$. For the last test each matrix is a convex combination of the corner matrices and every corner belongs to the set. These proofs concern the full matrix uncertainty set. A failed vertex could be outside the physical model. ∎

**A useful distinction.** The exact vertex decision is unchanged by the congruences in §2. The separated products can change greatly. For a general rank and unit echo radii the Hankel row factor is the largest row sum of the matrix with entries

$$
h_{i+j+1},\qquad h_k=4^{1-k}\sum_{j=1}^k {2k\choose k-j}
=2-2{2k\choose k}/4^k.
$$

The coarse cosine and sine row factors are $4r$ and $2r-1$. For unequal bounds, form each column before taking absolute values. A common blank illustrates the benefit. Its shift on $J$ is exactly a scalar multiple of the identity, so a blank-only radius $b$ passes precisely when $J(y)-bI\succ0$.

## 4. IO-5C | When one corner gives the exact matrix answer

Allow per-echo bounds $e_n\ge0$, $e_0=0$, plus common blank radius $b\ge0$. Define $D=\operatorname{diag}((-1)^i)$ and

$$
W=DJ(y)D,\qquad E_{ij}=e_{i+j+1}+e_{|i-j|}+b\,\mathbf 1_{i=j}.
$$

**Theorem.** If $W_{ij}\le0$ for every $i\ne j$, strict positive definiteness over the entire box is equivalent to **one** condition, $W-E\succ0$. It costs one symmetric factorization after assembling the data. Without the sign condition the comparison test in §3 remains sufficient.

**Proof.** Every perturbation of $W$ has entrywise absolute value bounded by $E$. Because the nominal off-diagonals are nonpositive, the comparison lower bound on each quadratic form is $|z|^\top(W-E)|z|$. Conversely take the echo changes $\delta f_n=(-1)^n e_n-b$ for $n\ge1$, keeping $f_0=0$. The indices $i+j+1$ and $|i-j|$ have opposite parity. Hence $D\Delta J D=-E$ simultaneously in every entry. This one admissible corner proves necessity. ∎

This shortcut uses the parity of the echo indices. Additional arbitrary correlated directions can break simultaneous attainment. The vertex test remains valid in that case.

## 5. IO-5D | Exact three-strength example and its first ambiguity

With $K=(1/4,1/2,3/4)$, equal probabilities and $g=t=1$, the three values of $\cos(2v)$ are $1/2,0,-1/2$. The echo recurrence gives $y=(1/2,5/6,1/2,1/2,1/2)$. Direct substitution yields

$$
B=\begin{pmatrix}1/2&7/24&3/16\\7/24&3/16&49/384\\3/16&49/384&23/256\end{pmatrix},
\qquad G=\begin{pmatrix}1&-1/6&-2/3\\-1/6&1/6&1/12\\-2/3&1/12&1/2\end{pmatrix}.
$$

| Test on the same five echoes | Determinant | Inverse norm | Row factor per unit error | Strict sufficient radius |
|---|---:|---:|---:|---:|
| Shifted Hankel | 1/294912 | 6240 | 555/128 | 4/108225 ≈ 0.0000369600 |
| Cosine, coarse | 1/144 | 38 | 12 | 1/456 ≈ 0.0021929825 |
| Cosine, exact row envelope | 1/144 | 38 | 21/2 | 1/399 ≈ 0.0025062657 |
| Sine | 1/72 | 42 | 5 | 1/210 ≈ 0.0047619048 |

For transparency, the two inverses and entrywise envelopes per unit independent error are

$$
B^{-1}=\begin{pmatrix}166&-672&608\\-672&2880&-2688\\608&-2688&2560\end{pmatrix},
\quad E_B=\begin{pmatrix}1&5/4&11/8\\5/4&11/8&93/64\\11/8&93/64&193/128\end{pmatrix},
$$

$$
G^{-1}=\begin{pmatrix}11&4&14\\4&8&4\\14&4&20\end{pmatrix},
\quad E_G=\begin{pmatrix}2&3&4\\3&3&7/2\\4&7/2&3\end{pmatrix}.
$$

The two preliminary numbers therefore agree with the separated inverse bounds. The coarse cosine estimate allows $4\epsilon$ in every entry. Collecting identical echo coefficients first gives absolute row sums $9,19/2,21/2$ for unit errors. Multiplying by the inverse first gives product factors **2346, 298, 210** for $B,G,J$ respectively. The replay checks these maxima directly on all 32 sign choices. The approximately 59.33-fold difference between the first two sufficient radii measures the looseness of the bounds. Exact vertex tests agree in all three bases.

### Exact lower side

For $e_n=u$ and $b=0$, §4 reduces the entire problem to

$$
W-E=\begin{pmatrix}
1/2-u&-1/3-2u&-1/3-2u\\
-1/3-2u&1/2-u&-2u\\
-1/3-2u&-2u&1/2-u
\end{pmatrix}.
$$

The antisymmetric last-coordinate direction has eigenvalue $1/2+u$. On its orthogonal complement the two-by-two block has first diagonal $1/2-u$ and determinant $(1-168u-180u^2)/36$. For nonnegative $u$ the first loss of strict positivity occurs at the positive root $u_*=(\sqrt{201}-14)/30$. In particular $0.00591489595859<u_*<0.00591489595860$. This proof covers the continuum of errors.

For independent radius $u$ plus a shared blank $b$, subtract $bI$ from the displayed matrix. The same decomposition gives the exact strict conditions

$$
1/2-u-b>0,\qquad (1/2-u-b)(1/2-3u-b)>2(1/3+2u)^2 .
$$

At $u=0$ this gives $b<1/2-\sqrt{2}/3\approx0.02859548$. These mixed-budget limits concern robust matrix positivity. Physical sharpness below is established for the uniform box with $b=0$.

### Matching physical upper side

Put $u=u_*$, $h=1-2u$, $d=(13+\sqrt{201})/128$ and choose

$$
K_\pm=(1\pm\sqrt{1-4d})/2,\qquad p_\pm=1/2,\qquad t=1,\qquad g=h.
$$

Since $0<d<1/4$, these are distinct positive strengths, approximately $0.30589643$ and $0.69410357$. They are complementary. Their odd echoes average to $h/2$. Their second and fourth echoes are $4hd$ and $16hd(1-4d)$. Substitution using $180u^2+168u=1$ gives

$$
F'=y+u(-1,1,-1,1,-1).
$$

Thus the lower-rank model actually exists at the first singular corner. For known unit gain, assign weights $h/2,h/2$ to the two strengths and mass $2u$ to zero. The same record results. The construction does not establish a sharp upper side when gain is fixed and zero mass is forbidden. Any larger closed box contains this same counterexample in the stated classes.

**Planning versus interpreting data.** The radius $u_*$ is centered on the given report. If $y$ is instead the planned noiseless target and the eventual report can move by $\eta$, testing another radius $\eta$ around that report can reach $2\eta$ from the target. Thus $\eta<u_*/2\approx0.002957448$ guarantees separation from the two-strength class in advance. At equality the midpoint $(y+F')/2$ is compatible with both. This planning limit assumes the same error budget for both hypotheses and only these five readings.

### Classical prefix prediction

Fit a two-node Prony recurrence to the first four tilted moments. The first two rows of $B$ give $S_{k+2}=-(19/80)S_k+(21/20)S_{k+1}$ for $k=1,2$. The polynomial $z^2-(21/20)z+19/80$ changes sign between $0$, $S_2/S_1=7/12$ and $1$. This gives two interior nodes and positive tilted weights with that mean. Dividing the tilted masses by their nodes gives gain $56/57$. The fit predicts $S_5=229/2560$ and **$F_5=2/5$**, versus the observed $1/2$. The residual $1/10$ holds the first four echoes fixed. Letting all five move explains the much smaller joint distance $u_*$. No sampling or hardware advantage follows from either representation.

## 6. Failure modes and experimental controls

No strictly positive noise floor can resolve all mixtures at a given depth. Mix an $(r-1)$-strength law with a new positive strength of arbitrarily small mass $\lambda$ for $r\ge2$. Every echo changes by at most $g\lambda$ because each ideal defect lies in $[0,1]$. A midpoint is then ambiguous at error $g\lambda/2$. This even applies to other scalar words whose component responses stay in $[0,1]$. IO-4's sharp noiseless depth remains a necessary worst-case depth. Its sufficiency under noise requires a margin.

**Proposed optical protocol.** Use a matched coherent reference and average the balanced dark-port probability $\|(I-H^n)e\|^2/4$ over two orthonormal polarizations. The result is $(2-\operatorname{Re}\operatorname{Tr}H^n)/4$. Record both ports, the incident reference, commanded word, time, polarization, component, raw counts, exposures and blank identifiers. Preserve raw data. For every trial repeat the entire loop on the same selected component. Randomize the order of pass counts within balanced batches.

| Control | Observable and action |
|---|---|
| Identity and blocked-arm runs | Estimate dark signal, background and blank variation. Model the reused subtraction once. Use separate columns for separate blanks and interpolation weights. |
| Fixed intensity and phase reference | Check visibility, relative phase and gain before and after each batch. A fixed common gain is harmless. Bound pass-dependent changes or withhold inference. |
| Inverses, loss and coherence | Test each forward/inverse pair and identity words of matched depth. Check total port counts and polarization dependence. Reject clipping, unresolved loss or uncontrolled re-sampling. |
| Negative controls | Use commuting axes, one positive strength, and a two-strength mixture. A claimed third strength on any such controlled record triggers a calibration review. Include the explicit boundary pair as a synthetic control. |
| Positive and held-out controls | Use the equal three-strength law, interleave depths 1–5, and hold out the fifth echo for the prefix fit. With independently calibrated angles, repeat at another nonblind setting using its own predicted record and bounds. |
| Matched analysis | Freeze the echo vector, error columns and rank target once. Apply all three transforms to the same trials. A disagreement of exact vertex decisions indicates an implementation or input error. |

**How to budget an error.** Suppose $y_n=(1+a_n)F_n+\xi_n-\beta$, with $|a_n|\le\rho_n<1$, $|\xi_n|\le s_n$ and $|\beta|\le b$. Then $F_n\le(|y_n|+s_n+b)/(1-\rho_n)$. A valid outer set uses the shared blank $b$ and individual radii $e_n=s_n+\rho_n(|y_n|+s_n+b)/(1-\rho_n)$. This avoids assuming that the reported signal equals the unknown ideal signal. A common calibrated drift waveform with bounded amplitude may instead be supplied as one column when its effect is additive and known. Bound any nonlinear remainder separately.

If every actual unitary block differs from its ideal by operator norm at most $\delta$, telescoping $4n$ unitary factors gives word error at most $4n\delta$. The trace-defect error is at most $2n\delta$ since $|\operatorname{Tr}A|\le2\|A\|_2$ here. Add $g_{\max}\min(1,2n\delta)$ in signal units when that calibration is justified. This estimate does not cover nonunitary loss. For a bounded phase error of the reference alone, the dark-port probability changes by at most half the phase error in radians, using $|e^{i\phi}-1|\le|\phi|$.

For independent bounded shots in $[0,1]$, a fixed plan of $L$ means (including independent blanks) and total failure probability $\alpha$ permits Hoeffding radii $\sqrt{\log(2L/\alpha)/(2N_n)}$ at $N_n$ shots each. Convert to signal units and round bounds outward before rational entry. This is a simultaneous confidence statement via a union bound. Systematics and correlations between shots require separate evidence. No shot counts, optical performance or laboratory validation are claimed here.

**Synthetic control results.** A one-strength $K=1/2$ record at unit gain and setting has $J$ of rank one. Adding $0.001$ to all nonzero-index echoes adds $0.001I$, spuriously yielding a positive definite rank-three matrix. Allowing that shared offset restores the correct abstention. On the main fixture, independent $0.004$ plus shared $0.005$ passes. Treating $0.009$ as independent on every reading loses the certificate. The original IO-5 record $(16,54,91)$ passes at $1/25$ and remains unresolved at $1/20$.

## 7. Reproduction and interpretation

From the directory containing the four supporting files, with Python 3.12 and its standard library, run

```sh
python3.12 -IB verify_io5_noise.py
python3.12 -IB io5_noise.py io5_example.json
```

The verifier rebuilds the JSON certificate and checks the source hashes. The expected run reports 1,107 checks. It checks congruences on every data column through rank eight, direct moments at two settings, support and silent controls, drift, all 32 sign corners on each side of the root in all three bases, and the exact algebraic collision in $\mathbb Q(\sqrt{201})$. The example uses radius $1/200$ and an explicit feasible law. The finite runs illustrate the written proofs.

Input numbers are integers or quoted rational strings. Supply the rank threshold, report vector and per-echo radii. The optional blank is shared. The JSON fields are `r`, `y`, `radii`, `blank`, `extra`, `enumerate_vertices`, `witness` and `known_gain`. Extra vectors each multiply one coefficient in $[-1,1]$. Zero columns are removed. Witness coefficients follow nonzero individual columns in index order, then the nonzero blank, then nonzero extra columns. A witness gives one compatible model with its own gain and setting. Use the known-gain option only for the unshifted all-support test. Select vertex enumeration explicitly for small problems.

* **at_least_r** includes a checked feasibility witness for the specified uncertainty set. **at_least_r_conditional** requires independent compatibility evidence.
* **inconsistent** means that a necessary inequality fails throughout the set. The screening checks nonnegative echoes, the known gain ceiling if applicable, and nonnegative successive differences $S_k-S_{k+1}$ and their iterates, which integrate $x^k(1-x)^j$ times $g$. These checks are incomplete.
* **unresolved** gives no count. A nonpositive vertex alone is not an alternative optical model. The explicit two-strength construction in §5 is what closes that gap for the reference example.

## 8. Classical context and claim boundary

The sine quotient in §2 is the classical fourth-kind identity [NIST DLMF 18.5.4](https://dlmf.nist.gov/18.5#E4). The use of a positive Gram matrix, interval bounds and vertex tests draws on established methods. Compare [Hladík on symmetric linear parametric interval matrices](https://arxiv.org/abs/1704.05782), [Rohn on interval matrix positivity](https://doi.org/10.1137/S0895479891219216), [Wu and Yang on moment estimation and quadrature](https://arxiv.org/abs/1807.07237) and [Hoeffding bounds in CMU lecture 6](https://www.stat.cmu.edu/~larry/%3Dstat700/Lecture6.pdf). For a related source-counting question, [Liu and Ammari, §3.1](https://doi.org/10.1017/fms.2024.72) study separation requirements under bounded Fourier observation error. Here the locations are unrestricted within the echo model. We fix a particular five-coordinate report and find its distance in maximum absolute error to a lower-support record, allowing the specified gain ambiguity. The two thresholds answer different questions.

These sources provide background. The parity argument, matched echo calculations and explicit competing mixture are derived above. Priority has not been established.

The three bases use the same $2r-1$ echoes. At $r=3$ the deepest word has 20 rotation blocks. The results concern the measurement model and a conditional rank lower bound. They establish neither a new physical law nor a universal numerical advantage over classical methods.
