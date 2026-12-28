# IF-14 · First arrival and the inertia of a group

[Guide](COLLECTIVE.md) · [Count metric](HISTORY_GRAPH.md) · [Exact trials](inertia.py)

Two groups can give the same response to every static comparison. How much more can we learn by imposing a change of increment and measuring the impulse needed to hold it?

## 1. Recovering distance from a local disturbance

Take the [matched contacts](CONTACTS.md) on any finite connected graph with positive weights. Use $K=\kappa L_w$ where $(L_w y)_i=\sum_j w_{ij}(y_i-y_j)$. Give each terminal a positive drift per unit impulse $h_i$. Write $M=\operatorname{diag}(1/h_i)$, $m_i=M_{ii}$. With drive $f^k$ and index $k$ counting simultaneous rounds of comparisons,

$$
p^{k+1}=p^k-Ky^k+f^k,\qquad y^{k+1}=y^k+M^{-1}p^{k+1}.
$$

Eliminating momentum gives exactly

$$
M(y^{k+1}-2y^k+y^{k-1})=-Ky^k+f^k.
$$

The two differences are changes per operation. The individual inverse drift is an **input**. Momentum retention is essential. Resetting momentum before every round gives a first difference instead. The collective response below is derived for the retained branch.

Start with $y^{-1}=0$, $y^0=e_j$ and zero subsequent drive. For any $i$, let $D$ be the shortest number of reciprocal links from $j$ to $i$. Then

$$
y_i^k=0\quad(0\le k<D),\qquad
y_i^D=\sum_{\text{shortest paths }j\to i}
\prod_{u\to v\text{ on path}}\frac{\kappa w_{uv}}{m_v}>0.
$$

Indeed the recurrence can extend support by at most one link. At the first possible round all terms staying at the receiving cell vanish. The previous layer contributes positively, giving the formula by induction, including the empty path at $j$. Fixed cells must be removed as relays. On the free IF-13 graph this recovers its exact metric for every pair, independently of strengths, drift and the later stationary reading. The operational test presumes resolved, synchronized rounds and exact detection. A threshold can miss a weak front.

## 2. Exact resistance to changing an increment

Split free cells into a nonempty observed set $B$ and a nonempty hidden set $I$, with block order $B,I$. For this experiment no external ground is attached. Set

$$
K=\begin{pmatrix}A&C\\ C^\top&D\end{pmatrix},\qquad
H=-D^{-1}C^\top,\qquad S=A+CH.
$$

The link energy with observed values held at zero is strictly positive on every nonzero hidden vector by connectivity. Thus $D$ is invertible. For a static observed value $z$, the hidden extension is $Hz$, and the observed force required to hold it is $Sz$. This is the usual [Kron reduction of a network](https://arxiv.org/abs/1102.2950).

Now prescribe **any** observed history $z^k$ of constant second difference $a$. Prepare the two starting hidden records on the following trajectory,

$$
y_B^k=z^k,\qquad y_I^k=Hz^k-D^{-1}M_IHa.
$$

Then the hidden force is identically zero. The required observed force is

$$
\boxed{f_B^k=Sz^k+M_{\rm eff}a,\qquad M_{\rm eff}=M_B+H^\top M_I H.}
$$

**Proof.** The hidden second difference equals $Ha$. Adding $M_IHa$ to the hidden link term $C^\top z^k+Dy_I^k$ gives zero. The second term of the observed link force is $-CD^{-1}M_IHa=H^\top M_IHa$. This proves the identity at every round without a limit or a fitted mass. Subtract a static trial at the **same current** $z^k$ to isolate $M_{\rm eff}a$. Independent imposed $a$ recover every column.

The extra inertia in a direction $a$ is $\sum_{i\in I} m_i (Ha)_i^2$. It is nonnegative and can couple different observed terminals. Since $K\mathbf 1=0$, we have $H\mathbf1_B=\mathbf1_I$ and $S\mathbf1_B=0$. For a common imposed change of increment the total inferred inertia is exactly

$$
\mathbf1_B^\top M_{\rm eff}\mathbf1_B=\sum_i m_i.
$$

For a free group the same sum follows by adding all terminal equations. Link impulses cancel and the mass-weighted mean has second difference $\sum_i f_i^k/\sum_i m_i$. An impulsive start on a single cell instead responds initially with its own $h_i$. Arbitrary hidden starting data can excite internal modes. A constant matrix is not an exact replacement for every driven history.

## 3. Distinguishing experiments

* Two observed unit terminals joined through a hidden terminal of inertia four by two links of stiffness one give $S=\tfrac12\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$ and $M_{\rm eff}=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$. The common mode sees eigenvalue three, the opposite mode one. The hidden terminal stays still in the opposite mode.
* Attach an unmarked hidden terminal of inertia $m$ to a single observed unit terminal by any positive link. Its static value follows the observed value, so the extra static force vanishes even inside a larger network. The isolated pair's common inertia becomes $1+m$. The emitter at the observed terminal is unchanged. This defeats an automatic identification of source strength with inertia.

These statements concern scalar records and applied terminal impulses. Deriving a law of motion for the **location** of a source on the count graph requires another step. [IF-15](ATTRACTION.md) calculates the signed work associated with changing that location.
