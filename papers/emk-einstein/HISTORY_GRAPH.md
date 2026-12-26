# IF-13 · Distance and layer width from a record of choices

[Guide](COLLECTIVE.md) · [IF-12 link](CONTACTS.md) · [Exact counts and shortest paths](history_graph.py)

How far apart are two records before anyone has measured a force? We count the minimum number of allowed changes between their labels. A separate experiment with a small impulse will recover this distance. The decisions about what survives a cut must therefore be made before reading any terminal signal.

## 1. Which histories are being compared?

The two binary contact labels of IF-12 are the starting pair $\sigma$ and the quarter-turn orientation $\eta$. Consider a **population of preparations** in which both choices can be varied independently at each marked block. A single autonomous IF-11 run need not visit all these histories. We use a count of past settings to allocate future comparison channels, not the full state needed to predict a microscopic orbit.

For each label keep a register with one entry of each sign initially. After a visit append one entry of its observed sign. At depth $n$ let $i,j$ count the plus entries added in the respective registers. Make one cell for each distinguishable record at the chosen cut. To divide a fixed outgoing comparison budget, give every pair of register entries equal weight, and group together pairs suggesting the same two signs. For one register the resulting fractions are

$$
p_n(i,1)=\frac{i+1}{n+2},\qquad p_n(i,0)=\frac{n-i+1}{n+2}.
$$

The weight from $(n,i,j)$ to $(n+1,i+b,j+c)$ is $p_n(i,b)p_n(j,c)$. This weight multiplies the terminal link response from IF-12. The link is reciprocal once constructed. Depth is a stored history length. The index used later for signal propagation is separate.

These are the classical [Pólya urn weights](https://www.math.ucdavis.edu/~gravner/MAT235B/assignments/MAT235B_lec3.pdf) used here as deterministic shares. The assumptions of positive initial entries, reinforcement, product pooling and one fixed budget per resolved cell have content. Pooling all microscopic paths with their original multiplicities, or giving each newly formed layer one fixed **total** budget, would answer a different question.

**Minimal record for this allocation.** At fixed $n$ the two plus marginals recover $i,j$. Every pair of counts is attainable because both binary lists can be chosen independently. Equal counts give the same future weights and deterministic count update under every later setting. Distinct counts already differ at the next allocation. Thus the smallest number of distinguishable cells for this task is exactly $(n+1)^2$. This quotient deliberately forgets chronological order. For example, swapping the two visits $(+,+),(-,-)$ preserves the counts even if the full contacts fail to commute.

## 2. A metric without a fitted ruler

For $d$ retained independent binary registers use labels $x=(n,i_1,\ldots,i_d)$, $0\le i_a\le n$. An elementary forward change increases $n$ by one and adds a binary vector to the counts. Also permit its reverse along an existing link. Then for $y=(m,j_1,\ldots,j_d)$,

$$
\boxed{\operatorname{dist}(x,y)=
\max\left\{|m-n|,\ \max_a |2(j_a-i_a)-(m-n)|\right\}.}
$$

**Proof.** Every link changes each of $n,2i_a-n$ by magnitude one. This gives the lower bound $D$ on the right. These differences have common parity. Set $p=(D+m-n)/2$, $q=(D-m+n)/2$. Then $0\le q\le n$, $0\le p\le m$, since $D\le n+m$. Each coordinate satisfies $-q\le j_a-i_a\le p$. A common ancestor at depth $n-q=m-p$ can have counts $k_a=\max(0,i_a-q,j_a-p)$. Indeed $k_a\le\min(i_a,j_a,n-q)$. Independent binary completions reach the two endpoints in $q$ and $p$ steps. This attains $D$ even on any finite truncation containing both endpoints. The path construction proves the metric properties.

In particular the distance from the initial record to depth $n$ is $n$. A layer contains $(n+1)^d$ cells. For the two IF-12 settings the ball through $n$ has $(n+1)(n+2)(2n+3)/6$ cells. This cubic growth concerns information records in a rooted cone. There is no Euclidean angular symmetry, translation invariance of all roots or measured three-dimensional space in this construction.

## 3. Pointwise balance, beyond a count of channels

The sum of outgoing weights at each cell is one. At a cell of depth $n\ge1$ and count $k$ in one register, the incoming weights from its possible parents sum to

$$
\frac{k}{n+1}+\frac{n-k}{n+1}=\frac{n}{n+1}.
$$

An absent endpoint term is zero. Multiplication over the independent registers gives incoming total $(n/(n+1))^d$ at **every** cell. Thus the total link weight from depth $n-1$ to $n$ is $n^d$ and all cells at a fixed depth have equal inward and outward totals. This stronger property yields the pointwise stationary and first-arrival laws below. [U41](../uncut-cut-measurement/SHELL_CAPACITY_SELECTION.md) explains why counting crossings alone fails on a cubic grid.

**Selection within the product construction.** Even without the register formula, require a single binary count to stay uniform at successive depths under a nearest-count update. Denote the plus weight at $i$ by $p_i$. For child zero, $1-p_0=(n+1)/(n+2)$. For successive children, $1-p_i+p_{i-1}=(n+1)/(n+2)$. Hence $p_i=(i+1)/(n+2)$ uniquely. Uniform allocation is an alternative condition. Equal weights of the two independent seeded registers already give this result without first specifying an exponent.

**Controls.** With two entries of each sign initially, the number of cells and the total weight of every cut are unchanged. At depth two the incoming totals at $(0,0)$ and $(1,1)$ become $9/25$ and $16/25$. The same width no longer gives a radial field. Keeping only one binary count instead gives linear width. Adding an independent third count gives cubic width. Keeping every ordered preparation gives a four-branch tree. Thus exponent two follows from the selected two-count population, not from EMK parity and exchange alone.

[IF-14](INERTIA.md) gives the causal distance test and the inertia of a collected record. [IF-15](ATTRACTION.md) solves the pointwise source problem and tests the changed seed. [IF-16](FRONT.md) tests propagation beyond linear response.
