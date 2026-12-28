# Finite readings | The smallest compatible moving spectral edge

[Overview](README.md) · [Wilson survival](SURVIVAL.md) · [Sources](SOURCES.md)

Truth Mines [#1078](https://github.com/tomato414941/truth-mines/pull/1078)
uses exact positive lattice times. What can a **finite** prefix decide?
As in [IO-5](../invariants-of-incomplete-observation/IO5_NOISE.md), we retain
every positive measure consistent with the observations. Here the readings
are power moments on $[0,1]$. This is a relaxed inverse problem. Its extremizers
need not be attainable by a Wilson field.

## M1. A rejection certificate with a noise budget

For the spectral measure of a positive contraction in one channel let

$$
C_j=\int x^j\,d\nu,\quad d_j=C_j-C_{j+1}=\int x^j\,d\eta,\quad d\eta=(1-x)d\nu .
$$

The stationary atom at one cancels. Include the unprojected $C_0$ when
testing the full record. If the moving support lies in $[0,\rho]$ for
$0\le\rho<1$, then for every real polynomial $p$,

$$
S=\int (x-\rho)(1-x)p(x)^2\,d\nu\le0 .
$$

Let $h_j$ be the coefficients of the integrand polynomial. Then $S=\sum h_jC_j$.
If $|\widehat C_j-C_j|\le\delta_j$, the support hypothesis is impossible
whenever $\widehat S>\sum |h_j|\delta_j$. This follows by the triangle
inequality, attained for the linear functional by independently aligning
error signs. The box extremum need not be a feasible moment sequence.
A nonpositive score on one polynomial leaves other tests open.

## M2. Attainability with the original zero-time mass

Suppose the exact moments $C_0,\ldots,C_{2r+2}$ are feasible, $r\ge0$.
If $d_0=0$ the measure is supported at one, possibly with zero mass.
Otherwise the smallest possible supremum of the support below one is

$$
\lambda_r=\max_{\deg p\le r}
\frac{\int x p^2\,d\eta}{\int p^2\,d\eta}
=\max_v\frac{\sum_{i,j=0}^r v_iv_j d_{i+j+1}}{\sum_{i,j=0}^r v_i v_j d_{i+j}},
$$

with positive denominator. Thus finite observations set a **lower** bound on
the moving edge and an **upper** bound on the channel gap $-\log\lambda_r$
when $\lambda_r>0$. The claim allows a stationary atom of unknown size.

**Proof.** Every quotient is an average on the moving support. To attain the
bound choose any representing measure and compress multiplication by $x$
to polynomials of degree at most $r$ in $L^2(\eta)$, quotienting out the
zero-norm polynomials. Denote the compression by $A$. Its largest eigenvalue
is the displayed maximum. All eigenvalues lie in $[0,1)$ since $\eta$ has no
atom at one and the space is finite-dimensional.

Let $\eta_*$ be the spectral measure of $A$ at 1, the constant vector.
For $i\le r$, $A^i1=x^i$. Pair these vectors to get the moments up to
$2r$, and insert $A$ between two degree-$r$ vectors for degree $2r+1$.
Thus $\eta_*$ matches every required $d_j$. Divide its weights by $1-x$.
Their sum cannot exceed $C_0$, because

$$
\langle1,(I-A)^{-1}1\rangle
=\max_{\deg p\le r}\int(2p-(1-x)p^2)\,d\eta
\le\int_{[0,1)}d\nu\le C_0 .
$$

The equality follows by completing the square for the positive matrix $I-A$.
The inequality uses $2p-(1-x)p^2\le(1-x)^{-1}$ below one. Add the unused
mass at one. Now $C_0$ and all successive differences agree, which recovers
the entire record. The constructed edge is at most $\lambda_r$ and necessity
gives equality. This is a finite compression argument in the tradition of
[Hankel support bounds](https://arxiv.org/abs/1011.0138).

## M3. Matching histories and a distinguishing reading

| Measure | Nodes | Weights | Edge |
| --- | --- | --- | --- |
| A | $1/6,1/2,5/6$ | $1/8,6/8,1/8$ | $5/6$ |
| B | $1/3,2/3$ | $1/2,1/2$ | $2/3$ |

Both yield $(1,1/2,5/18,1/6)$ through $C_3$. The difference at $C_4$ is
$1/432$. For $\rho=3/4$ and $p=(x-1/6)(x-1/2)$ the scores through $C_6$
are $1/11664$ and $-19/93312$, and $\sum|h_j|=343/32$. A reported first
score excludes this cap for uniform $\delta<2/250047$. At equality the
strict rejection rule abstains.

For any integer $n\ge1$, place weights $\binom nj/2^{n-1}$ separately on
the even and odd indices at nodes $(j+1)/(n+2)$, $0\le j\le n$.
The binomial theorem gives mass one for each group. The order-$n$ difference
annihilates every polynomial of degree less than $n$ because one difference
reduces degree by at least one. Thus all readings before order $n$ coincide,
yet the largest nodes differ. These examples can be realized as diagonal
positive contractions with initial vector coordinates equal to square roots
of the weights.

## M4. Positive evidence from two times

For fixed $s>0$ take $x=e^{-sE}$, $0<\alpha<1/2$, $u=\alpha(1-\alpha)$,
and suppose the channel mass is at most $M$. If $C(s)-C(2s)\ge d>uM$,
then the open band in the transfer variable carries mass at least

$$
\nu((\alpha,1-\alpha))\ge\frac{d-uM}{1/4-u}.
$$

Indeed $x(1-x)$ is at most $u$ outside and $1/4$ inside. Equality is
possible with half the mass at $1/4$ and half at $1/2$ for $\alpha=1/4$
and $M=1$. Subtract both absolute error budgets from the observed contrast
before applying the strict test. A band witness allows other energies
arbitrarily close to zero. For a model-dependent lower contrast see [S1](SURVIVAL.md).
