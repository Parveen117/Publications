# IF-16 · What arrives before the stationary response?

[Guide](COLLECTIVE.md) · [IF-14 dynamics](INERTIA.md) · [IF-15 stationary test](ATTRACTION.md) · [Full recurrence checks](front.py)

Prepare a single disturbance at the root. How much reaches each new record in the earliest possible round? This experiment needs no stationary source, minimization or assumption of relaxation.

## 1. An independent test of the layer law

Use depth $N$ fixed at zero, a uniform inverse drift $m>0$, $y^{-1}=0$, $y^0=x e_o$, $x>0$ and no drive. Write $A_n(v)=y_v^n$ for the first amplitude at a free cell $v$ of depth $n<N$. With the matched link the only surviving inputs at that round are the preceding layer's first arrivals,

$$
A_{n+1}(v)=\frac{\kappa}{m}\sum_{u\to v}w_{uv}A_n(u),\qquad A_0(o)=x.
$$

Each parent has outgoing total one. Summing gives a first-arrival total $x(\kappa/m)^n$ at layer $n$. This concerns only first arrivals. It does not assert conservation of the signal summed over all depths at a common round.

**Equivalence.** On any such layered graph of widths $W_n$ with $W_0=1$, positive adjacent links, outward total one and every cell reachable, the following three tests agree on the free layers.

1. Every cell in a layer receives the same first amplitude.
2. Every cell at depth $n\ge1$ has inward total $W_{n-1}/W_n$.
3. A nonzero stationary drive at the root has a layer-constant solution.

For 1 and 2, insert the preceding constant amplitude into the recurrence. Uniform arrival is exactly uniform inward total, whose value follows by summing over the preceding layer. Induct from the root. For 2 and 3, a layer-constant solution must carry all the drive $Q$ on each cut, so its drop into layer $n$ is $Q/(\kappa W_{n-1})$. Each interior row then requires the ratio in 2. Conversely these drops solve every row by that ratio and summing back from the fixed layer solves the boundary condition.

In particular [IF-13](HISTORY_GRAPH.md) gives the following two predictions in the **same** indexing convention,

$$
\boxed{A_n(v)=\frac{x(\kappa/m)^n}{(n+1)^d}},\qquad
\boxed{F_{n+1}=-\frac{qQ}{\kappa(n+1)^d}} .
$$

Here $F_{n+1}$ compares positions across the next outward link, for $n+1<N$. These distinct experiments probe the same width. A measured first-arrival total ratio fixes $\kappa/m$ independently of the spatial power. The second seed in IF-13 preserves that total while breaking both pointwise tests. Equal shell averages are insufficient evidence.

## 2. Can the drift be selected independently?

Ask for every undriven **matched linear** mode to remain bounded at each finite grounded depth, and choose the largest drift $h=1/m$ compatible with that requirement for all depths. Then $m=\kappa$.

**Proof.** For an eigenvalue $\lambda$ of the grounded stiffness matrix the characteristic polynomial is $\xi^2-(2-\lambda/m)\xi+1$. All initial pairs give bounded powers exactly for $0<\lambda/m<4$. At an endpoint a repeated root admits linear growth. The fixed layer makes all eigenvalues positive. Each free weighted degree is strictly below two, since the inward total is below one. The bound $(a-b)^2\le2(a^2+b^2)$ on every link gives $\lambda_{\max}<4\kappa$. Thus $m\ge\kappa$ suffices.

For necessity take $y_v=(-1)^n$ at each free depth $n$, with zero on the boundary. Its Rayleigh quotient divided by $\kappa$ is

$$
\frac{4\sum_{r=1}^{N-1}r^d+N^d}{\sum_{r=1}^N r^d}
=4-\frac{3N^d}{\sum_{r=1}^N r^d}.
$$

This approaches four, since the upper half of the sum alone grows at least as $N^{d+1}/2^{d+1}$. Every $m<\kappa$ therefore has an unstable finite depth. For $d=2$ and $N=25$, the trial already gives $809/221>4(9/10)$.

This proves boundedness separately at each finite size. No depth-independent amplification bound or infinite-volume dynamics is inferred. The extremal choice is an extra criterion. It gives constant first-arrival total and the pure width law. Every $m>\kappa$ remains admissible under stability alone and adds exponential attenuation to the front. The stationary response is independent of $m$.

## 3. A nonlinear bound from the same contact

Drop the subtraction of the zero-marker control. Retain the odd reading $O(1,z)$, the two-count graph, $m=\kappa$ and $0<x\le1$. Take $\sigma=+$ when the first count increases along the outward link, and $-$ otherwise. The other mark cancels from the odd reading. With $c_\sigma=b_\sigma/\kappa$, [IF-12](CONTACTS.md) gives $c_+=1/3$, $c_-=1/12$. The link arriving at a still-zero child now contributes $w A(1-c_\sigma A^2)$ to its next signal. Define $a_n(v)=(n+1)^2 A_n(v)$. Then

$$
a_{n+1}(v)=\sum_{u\to v}\frac{w_{uv}}{\sum_{u'\to v} w_{u'v}}\,
a_n(u)\left(1-\frac{c_\sigma a_n(u)^2}{(n+1)^4}\right).
$$

The new normalized amplitude is a convex average. Induction keeps it in $(0,x]$ and bounds its decrease at each step by the worst factor with $c=1/3$, $a=x$. Therefore at **every** free cell,

$$
\boxed{\quad x(1-4x^2/9)
\ \le\ x\prod_{r=1}^n(1-x^2/(3r^4))
\ \le\ (n+1)^2 A_n(v)\ \le\ x.\quad}
$$

For the first inequality use $\prod(1-t_i)\ge1-\sum t_i$ for $0\le t_i\le1$ and $\sum_{r=2}^n r^{-4}\le\int_1^n s^{-4}ds\le1/3$ for $n\ge1$. The empty product at the root is one. This proves two-sided inverse-square decay with a uniform relative deficit at most $4x^2/9$. The full single unpaired reading $P(1,0)$ can be nonzero even at rest. The bound needs the odd comparison.

**Exact equality fails persistently.** At $x=1/2$ the first amplitudes for plus and minus are $11/96$ and $47/384$, separated by $1/128$. On the two extreme paths $(n,n,n)$ and $(n,0,0)$ there is a unique parent. The normalized minus-minus corner exceeds the plus-plus corner by $x^3/4$ at step one. At step $r\ge2$ the plus map $a\mapsto a-a^3/(3r^4)$ has derivative at least $1-r^{-4}$ on $[0,1]$, and the minus map is everywhere at least the plus map. The normalized gap is at least

$$
\frac{x^3}{4}\prod_{r=2}^n(1-r^{-4})\ \ge\ \frac{x^3}{6}.
$$

Thus the relative variation across the layer need not disappear at large depth. The bound concerns the earliest arrival only. Later nonlinear motion, stationary nonlinear response and moving sources require separate tests.
