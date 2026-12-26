# Shortest paths on the unitary group with a prescribed winding

[Overview and replay](README.md) · [A. Distance](#a-distance) · [B. Two exact distances](#b-two-exact-distances) · [C. Sharp radius](#c-sharp-radius) · [D. Classification](#d-classification) · [References](#references)

**Abstract.** Let the cost of a velocity on $U(n)$ be invariant under changes of
orthonormal basis. We reduce the forward distance to a finite search with one
explicit candidate per determinant winding. We determine the minima for two
examples recorded by The Omega Institute, compute the largest safe spectral
radius for a trace-coupled family, and characterize the costs for which every
logarithm in the closed principal cube minimizes length. The last test only
compares opposite faces of that cube.

## Problem and scope

In §4.1 immediately after Proposition 4.3, [Larotonda, p. 7](https://arxiv.org/pdf/2610.31535v1#page=7)
asks whether $d_F(I,e^Z)=F(Z)$ for $\lVert Z\rVert_{\rm op}\le\pi$
under general adjoint invariance. [The Omega Institute's dossier](https://www.trureturing.org/research/larotonda-principal-log-distance/)
records a refutation, a formal two-dimensional witness and a separate
three-dimensional computation. A cheaper curve suffices for the refutation.
Determining the minimum requires a lower bound on **all** competing curves.

The group here is $U(n)$, with $1\le n<\infty$. A logarithm always means a
skew-Hermitian logarithm. Allow both signs of $\pi$ on the cut, including
mixed signs in a repeated eigenspace. The conclusions concern lengths,
allow ties and do not imply uniqueness. Larotonda's Proposition 4.3 and
the quotient-space theorem under its stated hypotheses are unaffected.
We make no priority claim.

**Recognition question.** [RT-03, §§2–4](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9fc2c2e1dd3600f430682b1e7c5db00dec936ecc/theorum/recognition_topology/03_principal_holonomy_blindness_and_lifted_memory.md)
identifies the scalar ambiguity $2\pi\mathbb Z$. We use the opposite sign in
the exponential, which leaves that kernel unchanged. In the language of
[EMK Cut Topology](../../EMK_CUT_TOPOLOGY.md), the endpoint is the visible
observation. The target here is the **least cost** conditional on a retained
lift of its determinant phase. At the identity, lifted angles $(0,0)$ and
$(2\pi,-2\pi)$ already show that the determinant lift cannot recover every
logarithm or path length. The proof below establishes why it suffices for
the conditional minimum. Matrix spectral theory, a supplied cost and convexity
enter as additional inputs.

## A. Distance

Let $F$ be finite and nonnegative on the real vector space $\mathfrak u(n)$,
vanishing only at zero, subadditive, homogeneous for nonnegative real scalars
and invariant under unitary conjugation. Reversal symmetry is optional.
For piecewise smooth paths $V$ from $I$ to $U$, put

$$
L_F(V)=\int_0^1 F(V(t)^*V'(t))\,dt,\qquad
d_F(I,U)=\inf_V L_F(V),\qquad f(x)=F(i\,\mathrm{diag}(x)).
$$

Sublinearity gives convexity. Bounding $F$ on the positive and negative
elements of a real basis gives $F(X)\le C\lVert X\rVert_{\rm op}$ for
some finite $C$ by norm equivalence. Applying subadditivity in both
orders proves continuity. The positive minimum on the operator unit
sphere permits normalization $F(X)\ge\lVert X\rVert_{\rm op}$ by positive
rescaling. We use this normalization for search bounds. Minimizers are
unchanged by rescaling. The spectral theorem gives permutation invariance
of $f$ and determines $F$ from $f$.

### A1. The lift formula

Fix an eigenangle list $\theta\in[-\pi,\pi]^n$ of $U$.
Write $T=\sum_j\theta_j$. A continuous real lift of $\arg\det V(t)$
starting at zero ends at $T-2\pi m$ for a unique integer $m$ relative to
this list. Denote the corresponding distance infimum by $d_m$. Then

$$
d_m=\min_{\sum_j k_j=m,\ k\in\mathbb Z^n} f(\theta-2\pi k),
\qquad
d_F(I,U)=\min_{k\in\mathbb Z^n} f(\theta-2\pi k).
$$

**Proof.** In a fixed eigenbasis of $U$, the diagonal path with entries
$\exp(it(\theta_j-2\pi k_j))$ has constant left velocity and realizes the
displayed cost and determinant lift. The minima exist since $f$ dominates
the maximum absolute coordinate. It remains to bound a general path below.

1. **Local logarithms.** At each time choose a point on the circle outside
   the spectrum. It stays outside on a neighborhood by continuity of the
   determinant of the shifted matrix. Cut the logarithm there. On the
   neighborhood $H=-i\log V$ is Hermitian and piecewise smooth. Indeed the
   scalar branch applied by a contour integral of the resolvent is smooth
   locally, and diagonalization identifies its eigenvalues as real angles
   after multiplication by $-i$. Compactness gives a finite partition
   subordinate to these neighborhoods, refined at smoothness breaks.
   Ordered eigenvalues of $H$ are Lipschitz on each closed piece by the
   Hermitian min-max formula, since changing $H$ by $E$ changes every unit
   Rayleigh quotient by at most $\lVert E\rVert_{\rm op}$. Match the lists
   across each join by permutation and integer turns, starting with zeros.
   This yields absolutely continuous real phases $\alpha_j$. Their sum
   lifts the determinant. The final list is $\theta-2\pi k$ up to permutation
   for some $k$ with $\sum k_j=m$.

2. **Repeated eigenvalues.** Work at an interior time $t$ where $H$ and
   all ordered eigenvalues are differentiable, hence almost everywhere.
   For an eigenvalue $\lambda$ of $H(t)$ let $P$ be its entire spectral
   projection. For a sequence $h\to0$ take orthonormal eigenbases at
   $t+h$ along a convergent subsequence, using compactness of $U(n)$.
   The columns in the cluster limit to a basis of the range of $P$.
   For any such column $v_h$ with ordered eigenvalue $\lambda_j(t+h)$,
   projection of its equation gives

$$
P\frac{H(t+h)-H(t)}{h}v_h
=\frac{\lambda_j(t+h)-\lambda}{h}Pv_h .
$$

   Passing to the limit identifies the cluster slopes with the eigenvalues
   of $PH'P$ on that range, including multiplicity. Fixed integer offsets
   and relabeling do not change the multiset of derivatives.

3. **Velocities and pinching.** Put $B=-iV^*V'$. Termwise differentiation
   of the absolutely convergent matrix exponential series, or integration
   of its differentiated series, gives

$$
B=\int_0^1 e^{-isH}H'e^{isH}\,ds,\qquad PBP=PH'P.
$$

   In the compression the two scalar exponential factors cancel. For the
   distinct spectral projections $P_a$, let $D_\epsilon=\sum_a\epsilon_aP_a$
   with independent signs $\epsilon_a=\pm1$. Averaging $D_\epsilon B D_\epsilon^*$
   kills the off-diagonal blocks and leaves $\sum_aP_aBP_a$.
   This pinched matrix has the phase derivatives as eigenvalues by step 2.
   Convexity and invariance yield $f(\alpha')\le F(iB)$ almost everywhere.
   Jensen's inequality on the interval of length one now gives

$$
 f(\theta-2\pi k)=f(\alpha(1))
 = f\left(\int_0^1\alpha'(t)\,dt\right)
 \le \int_0^1 f(\alpha'(t))\,dt\le L_F(V).
$$

The constructed exponential paths attain the bounds. No step reverses a
path. Changing a cut sign just relabels the integers for a fixed determinant
lift. This proves A1. $\square$

### A2. One candidate per sector

Sort $\theta_1\ge\cdots\ge\theta_n$. For each integer $m$, including negative
integers, take Euclidean division

$$
m=nq+r,\quad 0\le r<n,\qquad
b_m=q\mathbf1+\sum_{j=1}^{r}e_j,\qquad y_m=\theta-2\pi b_m.
$$

Here $e_j$ are coordinate vectors and $\mathbf1$ is the all-ones vector.
Then $d_m=f(y_m)$ and

$$
d_F(I,U)=\min_{m\in\mathbb Z,\ |T-2\pi m|\le n f(\theta)} f(y_m).
$$

**Proof.** If $k_i\ge k_j+2$, the lifted coordinate $x_j$ exceeds $x_i$
by at least $4\pi-2\pi=2\pi$. Replace $k_i,k_j$ by $k_i-1,k_j+1$.
The new vector is a convex combination of $x$ and its $i,j$ swap,
with weight $2\pi/(x_j-x_i)$ on the swap. Thus $f$ cannot increase.
The sum of squared counts decreases by $2(k_i-k_j-1)>0$.
Iteration leaves only $q$ and $q+1$, with exactly $r$ larger counts.
If a larger angle has the smaller count and a smaller angle the larger
count, exchanging those counts again moves $2\pi$ across a gap of at
least $2\pi$. The same convexity argument applies. Sorting the counts
by adjacent exchanges terminates, including harmless swaps at tied
angles. This gives $b_m$ and proves the sector claim. Finally
$|T-2\pi m|\le n\lVert y_m\rVert_\infty\le n f(y_m)$.
Sector zero costs $f(\theta)$, giving the finite bound. $\square$

## B. Two exact distances

For Hermitian $H$ use $F_c(iH)^2=\mathrm{tr}(H^2)+c(\mathrm{tr}H)^2$.
Take $c=4$ and measure angles in units of $\pi$. The [Omega experiment](https://github.com/the-omega-institute/trureturing-experiments/blob/3ff99ec15aa771875714ccb1a3a59ca8f0c482e1/docs/reports/larotonda-2026-ad-invariant-principal-log-distance/check.py)
subtracts one turn from the **first** coordinate in both rows.

| Input in original order | Principal | Omega competitor | Minimizing lift in original order | Minimum |
|---|---:|---:|---|---:|
| $(4/5,1/2)$ | $153/20$ | $73/20$ | $(-6/5,1/2)$ | $73/20$ |
| $(2/5,9/20,7/20)$ | $1249/200$ | $1089/200$ | $(2/5,-31/20,7/20)$ | $1049/200$ |

All three cost columns give **squared length divided by** $\pi^2$.
The respective distances are $\pi\sqrt{73/20}$ and $\pi\sqrt{1049/200}$.

**Proof.** Put $x=\theta/\pi$, $s=\sum_jx_j$, $a=\sum_jx_j^2$.
In each case $1<s<2$, so $|s-2m|\ge s$ for every integer $m\ne1$.
Each $|x_j-2k_j|\ge |x_j|$. Thus outside sector one neither the sum
of squares nor the trace penalty can improve. Within sector one, A2
selects the largest angle. Subtracting a turn from coordinate $j$ gives

$$
a+4(1-x_j)+4(s-2)^2,\qquad
(a,s)=(89/100,13/10)\ \text{or}\ (97/200,6/5).
$$

The principal value is $a+4s^2$. Substitution gives the table. The
second coordinate wins in dimension three by $4(9/20-2/5)=1/5$
in these units versus the exhibited competitor. A1 includes paths with
moving eigenvectors, completing the proof. $\square$

## C. Sharp radius

Define $R_F$ as the largest $0\le r\le\pi$ such that **every** supplied
angle list in $[-r,r]^n$ minimizes cost among its lifts. This is a
uniform spectral guarantee for a fixed cost, with ties included.

### C1. General variational form

Normalize as in A. Let $B=\max_{[-1,1]^n} f$. Convexity bounds every
value by the largest vertex value, and symmetry under permutations leaves
$n+1$ vertex types. Put

$$
S=\sup\left(\{2\}\cup
\{s\ge2:\ f(u-sb_m)<f(u)
\text{ for some sorted }u\in[-1,1]^n,\ m\in\mathbb Z\setminus\{0\}\}\right).
$$

Then $R_F=2\pi/S$. Only $|m|\le n(B+1)/2$ need be tested.

**Proof.** Write $\theta=ru$ for $0<r\le\pi$ and $s=2\pi/r$.
Homogeneity and A2 identify failures precisely with the strict
inequality above. A failure implies $\lVert u-sb_m\rVert_\infty<B$,
so $s\lVert b_m\rVert_\infty<B+1$. Since $b_m$ is a nonzero integer
vector, $S$ is finite and $|m|\le n\lVert b_m\rVert_\infty$ gives the
stated bound. A strict improvement persists at every smaller $s\ge2$
by convexity along the segment from $u$ to $u-sb_m$, and slightly above
the original $s$ by continuity. Consequently $S$ itself is safe and every
$s$ with $2\le s<S$ fails. This includes the empty-failure case $S=2$.
The zero vector is safe. $\square$

For a maximum of finitely many linear forms, choose one active form at
$u$ and impose that each shifted form is strictly below it. For each
sector and active form, strict feasibility is tested by maximizing the
common slack subject to the sorted cube and $2\le s\le\max(2,B+1)$.
Keep systems with positive feasible slack. In each retained system one
can maximize $s$ with the strict inequalities relaxed, since mixing any
relaxed point with a strictly feasible one approaches it from within.
This describes a finite linear programming procedure. C1 alone is a
variational formula for other costs.

**Scalar check on C1.** Take $f(x)=|x|+4\max(x,0)$. In normalized
cube units $s\ge2$ and $|u|\le1$, each nonzero shift has the opposite
sign to its integer $m$. For $u\ge0$ only $m=1$ can be the cheapest
improving shift, with $s-u<5u$ precisely when $s<6u$. For $u<0$
even the absolute value of a shifted coordinate is at least $|u|$.
Thus $S=6$ and $R_F=\pi/3$. The two costs agree at $\pi/3$ and
the positive principal angle loses immediately above it.

### C2. Closed form for a trace penalty or discount

For $c>-1/n$ let

$$
Q_c(x)=\sum_j x_j^2+c\left(\sum_jx_j\right)^2,\qquad
F_c(iH)^2=\mathrm{tr}(H^2)+c(\mathrm{tr}H)^2.
$$

Writing $H=H_0+(\mathrm{tr}H)I/n$ splits the square into the squared
Frobenius norm of the traceless part and $(1/n+c)(\mathrm{tr}H)^2$.
It is a positive quadratic form, hence its square root is a norm, and
both traces are invariant under conjugation. At $c=-1/n$ scalar matrices
have zero cost, so that endpoint is excluded. For $c<0$ the squared cost
is at least $(1+nc)\mathrm{tr}(H^2)$ by Cauchy–Schwarz. Dividing $F_c$
by $\sqrt{1+nc}$ then suffices for normalization. All numerical formulas
use the unscaled cost.

**Finite test.** A supplied $\theta$ in the principal cube minimizes
length exactly when, for each nonempty subset $J$ of size $p$,

$$
\left|\sum_{j\in J}\theta_j+cpT\right|\le\pi p(1+cp).
$$

**Proof.** By A2 one candidate per sector suffices. For $m>n$,
$y_m=y_{m-n}-2\pi\mathbf1$, so direct expansion gives

$$
Q_c(y_m)-Q_c(y_{m-n})
=4\pi(1+nc)\big[n\pi-T+2\pi(m-n)\big]>0
$$

because $T\le n\pi$. For $m<-n$ the difference from sector $m+n$
is $4\pi(1+nc)[n\pi+T-2\pi(m+n)]>0$. Thus only $-n\le m\le n$
are needed. Positive sectors subtract one turn from a subset, negative
ones add one turn to a subset, and zero gives the input. For a downward
shift on $J$ the cost difference is

$$
Q_c(\theta-2\pi\mathbf1_J)-Q_c(\theta)
=4\pi\left[\pi p(1+cp)-\sum_{j\in J}\theta_j-cpT\right].
$$

For an upward shift the last two signs reverse. Both differences must be
nonnegative for every subset, and these tests include each minimizing
candidate in the finite range. This proves the equivalence. $\square$

**Sharp radius.** For every such $n,c$,

$$
\boxed{R_{n,c}=\pi\,\frac{1+c}{1+c+(n-1)|c|}} .
$$

**Proof.** In the subset test the coefficients inside $J$ are $1+cp>0$
and outside are $cp$. The maximum absolute left side on the cube of
radius $r$ is exactly $rp[1+cp+(n-p)|c|]$, attained by matching signs.
Dividing the right side by the coefficient of $r$ and taking the minimum
over $p$ gives the threshold. For $c\ge0$ the denominator after cancelling
$p$ is $1+nc$, and the numerator $1+cp$ is nondecreasing. For $c<0$ the
derivative of $(1+cp)/(1-nc+2cp)$ in real $p\in[1,n]$ equals
$-c(1+nc)/(1-nc+2cp)^2>0$. In both cases $p=1$ suffices.

Take $\theta_1=r$ and all other angles equal to $r$ if $c\ge0$, or
$-r$ if $c<0$. A downward turn on the first coordinate ties at the
threshold and strictly improves for every larger $r\le\pi$. When $n=1$
or $c=0$ the whole principal cube is safe. At $c=4$ the fraction of $\pi$
is $5/(4n+1)$, giving $100^\circ$ for $U(2)$ and $900/13$ degrees for
$U(3)$. Beyond the threshold some inputs fail, while others can still
minimize. $\square$

## D. Classification

For the costs of A, the following three properties are equivalent.

1. Every supplied logarithm with operator norm at most $\pi$ minimizes.
2. Every supplied logarithm with operator norm strictly below $\pi$ minimizes.
3. The opposite-face identity holds

$$
\boxed{ f(1,u)=f(-1,u)\quad\text{for every }u\in[-1,1]^{n-1}. }
$$

**Proof.** Property 1 implies 2. Assume 2. For $0<t<1$, $t\pi(1,u)$
minimizes against $t\pi(1,u)-2\pi e_1$. Letting $t$ tend to one yields
$f(1,u)\le f(-1,u)$ by continuity and homogeneity. Starting with
$t\pi(-1,u)$ and adding a turn gives the reverse inequality. This
also shows a strict face gap forces failure inside the open cube.

Assume 3. In any lift $x$ choose a coordinate of largest magnitude
$a>\pi$, if present. The values of $f$ with this coordinate set to
$a$ and $-a$ agree by permutation, scaling and 3. A one-turn move
toward zero replaces the coordinate by a number in $[-a,a]$, so convexity
cannot increase its cost. The integer
$\sum_j\max(0,\lceil(|x_j|-\pi)/(2\pi)\rceil)$ drops by one at each move.
The final vector lies in the principal cube. Any remaining ambiguity
consists of permutations and flips at $\pm\pi$, which preserve $f$ by 3.
Hence the supplied principal vector beats or ties every lift. A1 proves
1. For $n=1$ the residual tuple is empty and the test is $f(1)=f(-1)$.
$\square$

### Checks on the boundary of the criterion

* **A familiar sufficient case.** Dependence on singular values alone
  implies 3. In C2 the squared face difference at $u$ is $4c\sum_j u_j$.
  For $n\ge2$ the entire cube is therefore safe exactly when $c=0$.
* **A directed cost that passes.** In dimension two put

$$
g(x,y)=\max\left\{|x|,|y|,\ |x|+y/2,\ |y|+x/2,\ 3(|x|+|y|)/4\right\}.
$$

  This is permutation invariant and convex as a maximum of convex
  functions, positively homogeneous and dominant over the maximum norm.
  It defines an admissible matrix cost by taking the supremum of $g$ of
  the two diagonal entries of $W^*HW$ over unitary $W$. That supremum
  is sublinear and invariant. In an eigenbasis the two diagonal entries
  in any other basis are a convex combination of the eigenvalue list
  and its swap, with weight given by a squared basis-entry modulus.
  Thus the supremum equals the eigenvalue formula and dominates the
  operator norm. At $(\pm1,t)$, the only sign-dependent term is bounded
  by $|t|+1/2\le3(1+|t|)/4$ for $|t|\le1$. The faces agree, yet
  $g(1,1/4)=9/8$ and $g(-1,-1/4)=1$. This distinguishes the criterion
  from full reversal or independent sign invariance.
* **No radius uniform over all directed costs.** For $a>0$ take
  $F(iH)=\lVert H\rVert_{\rm op}+a\max(0,\mathrm{tr}(H)/n)$.
  This is a normalized invariant gauge by subadditivity of the positive
  part. At a scalar input $t\mathbf1$, $0<t\le\pi$, the two costs
  before and after subtracting one turn everywhere are $(1+a)t$ and
  $2\pi-t$. Choose $a>2\pi/t-2$ to force failure at any prescribed $t$.
  This is compatible with the positive radius in C1 for each fixed cost.

## References

1. Gabriel Larotonda, [*Short curves in homogeneous spaces of the unitary group for unitarily invariant norms*](https://arxiv.org/abs/2610.31535v1), 2026, §4.1 after Proposition 4.3. The conjectural extension motivates A–D.
2. The Omega Institute, [*Larotonda principal-log distance conjecture*](https://www.trureturing.org/research/larotonda-principal-log-distance/), [preregistration](https://github.com/the-omega-institute/trureturing/issues/26384), [merged PR 27300](https://github.com/the-omega-institute/trureturing/pull/27300) and [Lean source at f67072a](https://github.com/the-omega-institute/trureturing/blob/f67072a5d2e3e133731ae901dc0739a556d3a620/D5/S3/QuadraticForms/LarotondaPrincipalLogDistanceRefutation.lean). Credit for the refutation belongs to the cited project. Its [exact experiment at 3ff99ec](https://github.com/the-omega-institute/trureturing-experiments/blob/3ff99ec15aa771875714ccb1a3a59ca8f0c482e1/docs/reports/larotonda-2026-ad-invariant-principal-log-distance/check.py) supplies both inputs, the two competitors, the trace family and examples of failure for either sign of nonzero coupling. That experiment makes no claim of global optimality.
3. Jorge Antezana, Gabriel Larotonda and Alejandro Varela, [*Optimal paths for symmetric actions in the unitary group*](https://arxiv.org/abs/1107.2439), Theorem 4.3. The stronger unitarily invariant case provides a control for D.
4. Recognition Kernel Framework, [RT-03 at 9fc2c2e](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9fc2c2e1dd3600f430682b1e7c5db00dec936ecc/theorum/recognition_topology/03_principal_holonomy_blindness_and_lifted_memory.md), and Publications, [EMK Cut Topology at decba76](https://github.com/Parveen117/Publications/blob/decba766cc50be5dad6ca5bc790c6ae215611dc9/EMK_CUT_TOPOLOGY.md). These motivate the choice of retained information. The matrix assertions are proved above.

The [Python certificate](certificate.json) tests finite consequences of
A–D. The proofs here are analytical arguments for review. No Lean
verification of A–D, independent peer review, experimental advantage or
extension to homogeneous quotients is claimed.
