# How much of the past can one cut recover?

**SQ-4 to SQ-6 · Proofs for arbitrary finite networks**

[Definitions and reduction](THEOREM.md) · [Replay guide](README.md) · [Classical comparisons](SOURCES.md)

There are three distinct questions. Is the current state on a cycle? Which starting state produced a known endpoint? Can a single reversible device reproduce the entire trajectory through a prescribed horizon? They have different costs.

## SQ-4 · An exact test for deciding recurrence

Keep the graph model of SQ-2, with $\phi(w)=Kw+\mathbf1$, $K=I+G$. At each step the observer reads the scalar cut $F$ and, optionally, the sensitivities $w_i$ on a fixed set $S$ of ports. Reading one sensitivity is a paired comparison, requiring the answer at the toggled input as well as the common reference answer. It is a diagnostic and does not change the update. Take $S$ empty for the original cut alone.

**Theorem.** These streams determine the exact depth for every start if and only if

$$
\boxed{0\ne z\in\ker K,\quad z|_S=0\quad\Longrightarrow\quad q(z)=1.}
$$

When this fails, two states of depths zero and one have identical observations for all future steps and even have the same full successor.

**Proof.** Write $R$ for the periodic set of $\phi$. If $z\in\ker K$ then $Gz=z$ and $z\cdot\mathbf1=z\cdot Gz=0$ by even counting of undirected edges. For any $u\in R$, write $u=Kv+\mathbf1$ to obtain $z\cdot u=0$. Consequently

$$
q(u+z)+q(u)=q(z)+u\cdot Gz=q(z).
$$

The distinct predecessors of a periodic port value consist of its unique periodic predecessor $u$ and alternatives $u+z$ for nonzero $z\in\ker K$. If one such $z$ vanishes on $S$ and has $q(z)=0$, choose **the same full successor** over $\phi(u)$. SQ-2 gives a unique lift of each predecessor to that successor. Their changes in $F$ are equal, so their original answers agree too. One is periodic, the other transient. No extension of the observation record can distinguish them.

Conversely take $m$ to be the stabilization depth and $P$ any common multiple of the cycle lengths of $\phi$ on $R$. Define the measured symbol

$$
B_j=(F(T^{j+1}x)+F(T^j x),\ w_j|_S),\qquad w_j=\phi^j(w_0).
$$

At every index $j\ge h$ after entry at depth $h$, $B_{j+P}=B_j$. For $h>0$, $w_{h-1+P}$ is the periodic predecessor of $w_h$ and $w_{h-1}$ differs from it by a nonzero kernel vector. The condition forces a mismatch at $h-1$. Hence

$$
h=1+\max\big(\{-1\}\cup\{j:0\le j<m,\ B_j\ne B_{j+P}\}\big).
$$

It suffices to collect $m+P+1$ common reference readings and the specified port probes at indices $0$ through $m+P-1$. This is a sufficiency bound, potentially expensive for a large period. No step counter is carried by the network. $\square$

**A small decision procedure.** Compute a basis for the constrained kernel by binary elimination. In dimension at most two, check all nonzero combinations. In higher dimension any three independent vectors suffice to find a witness. A quadratic restricted to three bits has even XOR over all eight settings, since each monomial occurs an even number of times. It vanishes at zero and cannot be one on all seven other settings. The implementation [returns a silent difference](network.py) using at most seven evaluations after elimination.

### When do two consecutive answers already suffice?

Assume both recurrent and transient states occur. Two answers decide membership in the periodic set exactly for a graph consisting of **one complete bipartite component with both parts odd**, plus any isolated vertices. The parity of $n$ only changes the interpretation of the answer difference.

**Proof.** At fixed $w$, one can complement $b_i,c_i$ together to complement $F$ without changing $w$. Thus only the difference between the two readings can classify. By SQ-2 the indicator of $R$ must be $q$ or $1+q$. The stable image is an affine subspace of codimension $d_m$. Its indicator has binary polynomial degree exactly $d_m$. After an invertible affine change of variables it is a product of $d_m$ independent coordinate tests, and affine substitutions in both directions preserve degree. Since the graph has an edge, $d_m=2$.

The quadratic part therefore comes from the product of two independent linear forms with coefficient vectors $u,v$. This gives $G=uv^\top+vu^\top$. Vertices of type $(u_i,v_i)=00$ are isolated. The nonzero types $10,01,11$ join exactly across distinct types. All three types cannot occur. Toggling one vertex of each type preserves both linear forms and hence membership in $R$, but changes $q$ at zero by three edges modulo two. There must be exactly two nonempty types.

For two parts, let $x,y$ be their respective sensitivity parities, and $r,s$ their sizes modulo two. The induced update is $(x+ry+r,y+sx+s)$ and $q=xy$. If either size is even, $K$ has trivial kernel. Indeed $Kz=0$ requires $z$ constant on each part with value the opposite part's parity and zero on isolates. If both sizes are odd the parity pair becomes $(x+y+1,x+y+1)$ and then $(1,1)$. Over $(1,1)$ the update fixes both active parts and toggles isolates. Exactly these states recur, and $xy=1$ detects them. $\square$

### What five squares can hide

Use the path $1$–$2$–$3$–$4$–$5$ with blocks printed as $abcd$. The following preparations have the same first answer and identical full successor.

| Input | $w$ | $F$ | Depth |
|---|---|---:|---:|
| `0010 0000 0000 0000 0010` | `10001` | 0 | 0 |
| `1100 1110 0000 1110 1100` | `01010` | 0 | 1 |

Both go to `1000 0011 0011 0011 1000`. Their sensitivities go to `00100`, which returns to `10001`. The difference `11011` has $q=0$. Port 3 misses the difference. Either end sees it. The map has only one nonzero kernel difference on the port space, so either end works for every start.

## SQ-5 · Recovering a starting state and placing the probes

Now supply the complete endpoint $T^t x$ and the horizon $t$. The task is to reconstruct $x$ with auxiliary binary sensitivities of the original trajectory. No scalar answer history is supplied in this task. Costs count retained sensitivity bits. The common reference and toggled answer must both be available when forming each bit.

**Theorem.** Exactly $d_t$ binary side readings are necessary and sufficient. They can be selected before seeing the trajectory. For $t>0$ the minimum number of distinct ports is $d_1$.

**Proof.** SQ-2 supplies the lower bound by inverse multiplicity. For $0\le j<t$ form

$$
W_j=K^j\ker K^{j+1}=\operatorname{im}K^j\cap\ker K.
$$

These spaces are nested decreasing and have dimensions $d_{j+1}-d_j$. Choose coordinate sets $S_j$ whose restrictions form bases of their duals. They can be nested by starting at the last space and extending backwards, since independent restrictions on the smaller space remain independent on the larger one. Read $w_j$ on $S_j$. This costs exactly $d_t$ bits. Two distinct starts with a common endpoint have distinct initial sensitivities by fibre bijectivity. For their difference $z$ let $j$ be the last index with $K^jz\ne0$. Then $K^jz$ lies in $W_j$ and the chosen readings separate the two starts. Binary elimination recovers the initial sensitivity, then SQ-2 inverts the remaining coordinates. Fewer than $d_1$ sites miss a nonzero element of $\ker K$ at the first step, after which the corresponding lifts can already have merged. $\square$

### Chains of arbitrary length

For a path of $n$ squares define $\nu_2(k)$ as the exponent of two in a positive integer $k$. Put

$$
H(k)=
\begin{cases}
0 & 3\nmid k,\\
2^{1+\nu_2(k)} & 3\mid k .
\end{cases}
\qquad
m=H(n+1),\qquad d_t=\min(t,m).
$$

With a single sensitivity history at port $i$ and the endpoint, the exact number of bits still ambiguous is $\min(d_t,H(i))$. With only the scalar stream, recurrence is decidable exactly when $m\le2$. If $m>2$, adding one port works precisely for $3\nmid i$.

**Proof.** The transfer of port differences is the classical finite rule 150 with zero exterior values. For the path adjacency $G$ write $Q_0=1$, $Q_1=s$ and $Q_j=sQ_{j-1}+Q_{j-2}$. Tridiagonal expansion gives $\det(sI-G)=Q_n(s)$. The first basis vector is cyclic because each successive power first reaches the next site with coefficient one. Thus the characteristic and minimal polynomials agree. In particular the zero part of $K$ has at most one Jordan block.

The recurrence gives, as a rational identity,

$$
Q_{k-1}(z+z^{-1})=\frac{z^k+z^{-k}}{z+z^{-1}}.
$$

At a primitive cube root in $\mathbb F_4$ the argument equals one and its derivative is nonzero. The numerator is $z^{-k}(z^k+1)^2$. Its vanishing order is zero unless $3\mid k$, in which case it is $2^{1+\nu_2(k)}$ by factoring out the power of two. This proves the depth and loss formulas.

By the same recurrence $e_i=Q_{i-1}(G)e_1$. On $\ker K^t$, $Q_{i-1}(I+K)$ is $K^{H(i)}$ times an invertible polynomial in $K$. For $z$ in this kernel the observations of its difference are $e_i^\top K^jz$ for $0\le j<t$ and vanish automatically for $j\ge t$. By symmetry and cyclicity they all vanish exactly when $Q_{i-1}(G)z=0$. The single block gives the stated ambiguity.

When $m>0$, the unique nonzero kernel vector is the repeating pattern `110` truncated at $n=3k-1$. It has $k$ edges with two active ends, so its $q$ is $k\bmod 2$. Apply SQ-4. $\square$

This distinguishes two demands even on eight squares. The cut stream decides recurrence. The sensitivity history at site 3 with the full endpoint still misses two bits after two steps.

## SQ-6 · A finite reversible machine has a different cost

Given **any** map $f:V\to V$ of a nonempty finite set, ask for one permutation $U$ of $V\times\{0,\ldots,L-1\}$ with

$$
\pi_V U^j(x,0)=f^j(x)\qquad(x\in V,\ 0\le j\le N).
$$

The label starts at zero. There is no reset or free external clock. The permutation may depend on the chosen horizon. Only the visible state has to be correct. This is a finite-horizon dilation problem.

**Theorem.** For each $y\in V$ define

$$
c_0(y)=1,\qquad c_{j+1}(y)=\max\left(1,\sum_{x:f(x)=y}c_j(x)\right).
$$

The minimum number of labels is $L_N=\max_y c_N(y)$. For an affine binary map whose linear part has $d_j$ lost bits at depth $j$, this becomes, for $N\ge1$,

$$
\boxed{L_N=1+(1-2^{-d_1})\sum_{j=1}^N 2^{d_j}.}
$$

**Lower bound.** Count distinct augmented states over each $y$ reached at any depth through $j$. Each initial pair $(y,0)$ counts once. All reached states at depths through $j<N$ over predecessors of $y$ must be sent to distinct states over $y$, because $U$ is injective. This proves the recurrence as a lower bound.

**Construction.** Choose one preferred parent for each point of $\operatorname{im} f$. Send each preferred parent with label zero to its child with label zero. From every nonpreferred parent with label zero start a chain of $N$ fresh labelled states projecting to its next $N$ iterates. The assigned arrows are injective. Every initial state either keeps following zero labels or joins a chain long enough for the remaining horizon. Complete the partial injection by any bijection between unused domain and range slots.

To count the slots used over $y$, keep all zero labels and truncate the fresh chains after $j$ steps. Passing to $j+1$, the outgoing images of all slots through $j$ account for exactly the slots over each $y$ in the image. They include its zero label via the preferred parent. A point outside the image uses just its initial slot. The count therefore attains the recurrence simultaneously at every site.

For an affine binary map, the depth-$j$ preimages of $y$ form a union of entire first-step fibres for $j\ge1$. In each fibre a fraction $1-2^{-d_1}$ is nonpreferred. There are either zero or $2^{d_j}$ depth-$j$ preimages, and $y\in\operatorname{im} f^N$ attains every maximum at once. Counting the fresh chain slots proves the formula. $\square$

**Independent counting check.** Write $A=V\setminus\operatorname{im} f$. A second expression is

$$
c_N(y)=\lvert f^{-N}(y)\rvert+
\sum_{j=0}^{N-1}\lvert A\cap f^{-j}(y)\rvert.
$$

Both sides have initial value one and satisfy the same recurrence by grouping preimages by their next-to-last state. The verifier compares both expressions and follows every prefix of the constructed permutations.

For the two-square product bridge, $d_1=1$ and $d_j=2$ for $j\ge2$. Thus $L_N=2N$ for $N\ge1$. At horizon eight, identifying the start from the final state takes four possible labels. Simulating every prefix with one permutation takes sixteen. These are label counts. The corresponding binary storage costs are two and four bits.

A finite permutation cannot realize all horizons of a noninjective map on all starts. Any initial augmented state would eventually return, contradicting a transient visible start. The unbounded cost concerns a **reversible implementation** of the stipulated update. It assigns no heat, entropy production or time direction to the original square.
