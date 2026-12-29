# When does a cut reveal that a previous state cannot return?

**SQ-1 to SQ-3 · Foundations of recognition · 25 December 2026**

[Guide and replay](README.md) · [Observers and the cost of reversing the rule](OBSERVERS.md) · [Prior work](SOURCES.md)

A distinction may be visible, lost to the observer, or lost even from the full state. We ask about the last two separately. A state $x$ is **recurrent** for a specified map $T$ if $T^j x=x$ for some integer $j>0$. Its **depth** is the least $h\ge 0$ for which $T^h x$ is recurrent. All initial states are allowed. The graph, rule and coordinate labels are known. An exponent counts compositions. There is no duration, external clock, probability or history register in the map.

A first cut supplies neither a successor nor an obligation to continue. We derive the consequences of one local response rule and test it against a reversible way to use the same comparisons.

## SQ-1 · The signed square and the choice to feed it back

For four independently settable binary roles let the ordinary integer answer be

$$
C(a,b,c,d)=ab-ac-bd+c+d-cd.
$$

In lexicographic order its table is `0111001001001110`. It is binary since conditioning on $(c,b)$ gives one of $d,a,1-a,1-d$ in order $00,01,10,11$. A mixed difference is the sum at corners $11,00$ minus the sum at $10,01$, with the other two roles held fixed. On $AB,BD,DC,CA$ the differences are $+1,-1,-1,-1$ in every context. The diagonals vanish.

Use each nonzero difference as a sign multiplier along its edge. Write $X$ for the signed exchanges $AB,CD$ and $Y$ for $AC,BD$ on four real coordinate vectors. Both square to the identity. The two routes to the opposite corner disagree in sign, since their product is the four-edge product $-1$. Thus

$$
XY=-YX,\qquad XYXY=-I,\qquad (XYXY)^2=I.
$$

A local frame change multiplies each edge sign by the signs at its two ends. Every factor occurs twice around the square. This is a finite, frame-independent return effect. Traversing the loop twice undoes it. It supplies no prohibition on revisiting a state.

### A separate response on the input settings

For **any** binary cut $F$ on $m$ bits, use addition in $\mathbb F_2$ from here on. For unit vector $e_i$ put

$$
s_i(x)=F(x)+F(x+e_i),\qquad T(x)=x+s(x).
$$

The first equation tests whether the $i$-th alternative would change the answer. The second flips each sensitive setting using the **same** input $x$ for every comparison. The vector $s$ is computed afresh. The truth table is fixed, even as the active comparisons change.

**Local selection.** Suppose a common deterministic toggle decision uses only the two binary answers of one comparison, is invariant under renaming answers and exchanging the two ends, stays put on equality, and acts in at least one case. The pairs form just two classes, equal and unequal. The only such decision is $s_i$. Doing nothing remains possible without the last condition. These hypotheses do not select simultaneous evaluation.

**Reversible control.** For each individual update $T_i(x)=x+e_i s_i(x)$, the two endpoint answers exchange on toggling $i$. Thus $s_i(x+e_i)=s_i(x)$ and $T_i^2=I$. Recomputing after each role makes any fixed sweep a permutation. The reverse sweep inverts it. Every finite state then recurs under repetition of that sweep.

The signed calculation used ordinary differences. The toggle discards their sign. In particular, the sign of the loop cannot be the sole cause of any merger below.

## SQ-2 · Coupled squares reduce to their own sensitivities

Take $n\ge1$ copies of $C$. Designate each $a_i$ as its contact role, called a port. Connect the ports by a simple undirected graph with binary adjacency matrix $G$, and set

$$
q(u)=\sum_{\{i,j\}\in E}u_i u_j,\qquad
F(x)=\sum_i C(a_i,b_i,c_i,d_i)+q(a).
$$

The sum is XOR. Squares describe the isolated building blocks. Coupling can change their ordinary signed differences in a fixed external context. We do not assume that every signed square survives in the composite truth table.

**Theorem.** Write $\mathbf1$ for the all-ones vector, $p=b+c$, $K=I+G$ and $w=p+Ga$. The port sensitivity is $w$. It has autonomous update and an exact visible consequence

$$
\boxed{w'=Kw+\mathbf1,\qquad F(Tx)+F(x)=(n\bmod 2)+q(w).}
$$

After $t$ updates the complete $4n$-bit map has $2^{4n-d_t}$ possible outputs and exactly $2^{d_t}$ inputs for each possible output, where

$$
d_t=\dim\ker K^t.
$$

The full state and its sensitivity $w$ have exactly the same depth.

**Proof.** Reducing $C$ modulo two gives $(a+d)(b+c)+c+d$. Read the sensitivities in order $a,b,c,d$ as

$$
(w,\ a+d,\ a+d+\mathbf1,\ p+\mathbf1).
$$

Hence $p'=p+\mathbf1$, $a'=a+w$ and $w'=Kw+\mathbf1$. For a binary quadratic function $F$, expansion gives $F(x+s)+F(x)=s(x)\cdot s+F_2(s)$, where $F_2$ is its homogeneous quadratic part. At $s=s(x)$ the self-dot contribution per square is $(Ga)_i$ and the internal quadratic contribution is $(Ga)_i+1$. The inter-square contribution is $q(w)$. This proves the identity.

Use coordinates $(w,a,d,b)$, with $p=w+Ga$ and $c=p+b$. Above each given $w$, the other three vectors are updated by

$$
a'=a+w,\quad d'=d+w+Ga+\mathbf1,\quad b'=b+a+d.
$$

These equations can be inverted in the displayed order given $w$ and the three outputs. Therefore every path of $w$ carries a bijection between its two endpoint fibres. Its full inverse multiplicity is precisely the number of starting $w$ values. The affine port map at depth $t$ has linear part $K^t$, proving the count. A periodic $w$ induces a permutation of a finite fibre after its period, so every state over it is periodic. The converse follows by projection. This proves equality of depths. $\square$

**Consequence.** The descending images stabilize at the first $m$ with $d_m=d_{m+1}$. The stable image is the disjoint union of cycles, since the restriction is a surjection of a finite set to itself. A point outside it cannot return by any positive iterate. Depth falls by one along each transient step. On a cycle every nondecreasing state score is constant. A comparison lost at a merger stays lost under every deterministic continuation using the merged state alone.

## SQ-3 · Two squares can report their own entry into recurrence

Allow **any** binary bridge $g(a_1,a_2)$ in place of $q(a)$. Its four answers uniquely specify

$$
g(u,v)=\gamma uv+\ell_1u+\ell_2 v+c_0,\quad
\gamma=g(0,0)+g(0,1)+g(1,0)+g(1,1).
$$

There are eight bridges of each type. For $\gamma=0$ the response is a permutation. Indeed $p'=p+\mathbf1$, $a'=a+p+\ell$ and the remaining updates are triangular given $p$. Each square has all its settings complemented after two updates and returns after four. For $\gamma=1$ translate $(a_i,d_i)$ by the same bit $z_i$, with $(z_1,z_2)=(\ell_2,\ell_1)$. This changes the isolated answer by a constant and absorbs both linear bridge terms in the product. Translation conjugates the updates and can only complement the entire answer stream. It suffices to study $g=uv$.

Now $K$ is the two-by-two all-ones matrix, with $K^2=0$. The port vectors $01,10$ flow to $00$, then to $11$, which stays fixed. Since $n$ is even, the answer changes precisely when $w_1 w_2=1$, exactly on the recurrent set. The four possible $w$ have 64 full lifts each.

| First three cut readings | Depth of initial state | Number of starts | Can the initial state return? |
|---|---:|---:|---|
| 010 or 101 | 0 | 64 | Yes |
| 001 or 110 | 1 | 64 | No |
| 000 or 111 | 2 | 128 | No |

Thus three readings suffice, and two cannot always decide the depth. Two readings decide recurrence. The image sizes are $256,128,64,64,\ldots$. On the stable set $a'=a+\mathbf1$, $p'=p+\mathbf1$ and $d''=d+\mathbf1$. The four successive increments of $b$ sum to zero since $a$ repeats every two and the two pairs of $d$ are complements. The period is exactly four.

For the product bridge, `1000 0000` and `0110 1110` both answer zero and both become `1101 1011`. The pair `0000 0000` and `1110 1110` give opposite old answers yet both become `0011 0011`. Observing longer cannot undo either merger.

An answer pair `00` or `11` can occur initially. After two updates neither can occur again on any path. This is a loss of an available **observable continuation** as well as a loss of full states. No list of previously visited states was supplied. Changing the sweep, resetting inputs or adding a register changes the question.

[Continue to the graph criterion, the path formula and reversible implementations.](OBSERVERS.md)
