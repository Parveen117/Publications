# How fast does the next absolute recognition signal disappear?

**ARD-1–4 · 30 December 2026 · Layered Śūnya**

[Layered Śūnya](../README.md) · [Calculus collection](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/tree/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus) · [Finite arithmetic checks](verify.py) · [Certificate](CERTIFICATE.json)

A retained linear observer needs another direction at every finite depth of the IRH source. How large is the first reading for which that direction matters? For the squared absolute native response at label one, the monic defect $h_N$ and the first missed Chebyshev return $g_N$ obey

$$
\boxed{\lim_{N\to\infty}\frac{\log h_N}{N\log N}
=\lim_{N\to\infty}\frac{\log g_N}{N\log N}=-4.}
$$

The rank grows without bound even though a natural sum of the boundary turns is finite. The monic inverse becomes correspondingly sensitive to absolute measurement error. This is a logarithmic asymptotic on one specified channel. The leading constant does not encode the location of all zeta zeros.

## Exact inputs

* [SII-T1–4](../prime-gamma-flux/INTRINSIC_REFINEMENT.md) at [the source revision](https://github.com/Monty-Dabas/Publications/blob/51ee7f2a8872bec6b13e78c0d500b3acd4a878bf/papers/layered-shunya/prime-gamma-flux/INTRINSIC_REFINEMENT.md) gives the canonical modes, absolute weights and the count estimates used below. The external input is Hasanalizade, Shen and Wong, [Counting zeros of the Riemann zeta function, Corollary 1.2](https://arxiv.org/pdf/2107.06506), with multiplicities and natural logarithms. We use its weaker SII envelope $|\mathcal N(t)-t\log(t/(2\pi e))/(2\pi)|\le\log t+10$ and $\mathcal N(t)\le t\log t$ for $t\ge T=3\cdot10^{12}$. No zero locations are computed here.
* [IRH-1–6](https://github.com/Monty-Dabas/Publications/blob/c49cc18e168a3de17c3ca28e579a1fd946e0c630/papers/intrinsic-recognition-horizon/THEOREM.md) and [ORDC-2–3](https://github.com/Monty-Dabas/Publications/blob/f0a5716d78d15ab781eacee055ed09e8fb12a2a7/papers/observer-response-distinction/THEOREM.md) specify the positive response hierarchy. [SGC](../GENERATOR_CLOSURE.md) fixes the return convention. The spacing argument below uses additive intervals in place of the IRH-6 geometric bands.
* [URC-4](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus/00-recognition-residue/UNIVERSAL_RECOGNITION_CALCULUS.md) and [DEG-2–5](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus/04-emk-connection/DYNAMIC_RECOGNITION_GEOMETRY.md) supply the joint repair and inversion interpretation. The calculus and the [decoder](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/5c68d0486a47deceb52abfe1d1ad64af63433788/calculus/04-emk-connection/recognition_curvature.py) remain in the existing calculus folder. Commit pins identify dependencies independently of their review status.

Retain the full SII operator family and its positive pairing. For the result evaluate at $\eta=1$, $a=(121/2)^2$. With $\mu=(\gamma-i\delta)^2$, $\gamma>0$, $|\delta|\le1/2$, and multiplicity $\nu$, write

$$
x_\mu=|(1-\mu)/(1+\mu)|^2,\quad
w_\mu=\nu a|\mu|/|a+\mu|^3,\quad W=\sum w_\mu,\quad d_\mu=1-x_\mu .
$$

Here $0<W<\infty$, $0\le x_\mu<1$. Normalize by $W$, take $X$ to be multiplication by $x_\mu$ with seed $e=1$, and retain all aligned modes. Collisions of $x$ may be aggregated for this scalar problem by adding weights. For every $N\ge1$,

$$
h_N=\min_{p\ {\rm monic},\ \deg p=N}
\frac1W\sum_\mu w_\mu |p(x_\mu)|^2 .
$$

Indeed subtracting the orthogonal projection of $X^Ne$ onto $L_N=\operatorname{span}(e,\ldots,X^{N-1}e)$ minimizes over lower coefficients. Write $P_N$ for that projection onto $L_N$, $Y_N=P_N X|_{L_N}$, and $h_0=1$. The positive infinite support makes each $h_N$ strictly positive. No claim about the signed pairing is needed.

## ARD-1. A lower bound using linearly many intervals in a linear height range

For $N\ge1$ put $V=\max(T,128(N+1))$. Then

$$
\boxed{W h_N\ \ge\ \frac{a}{288 V^4}
\left[N!\left(\frac{24}{V^3}\right)^N\right]^2.}
$$

**Proof.** For $j=0,\ldots,N$ use $(V+128j,V+128j+64]\subset[V,2V]$. Each contains a zero. In fact the main counting term has derivative $\log(t/(2\pi))/(2\pi)\ge\log V/16$ there. This follows from $2\pi<8$ and $\sqrt V>8$. Its increase is at least $4\log V$, whereas the two endpoint errors sum to at most $2\log(2V)+20<4\log V$. Choose one zero per interval without a simplicity or critical-line requirement.

Let $z=\delta^2\in[0,1/4]$. The exact radial deficit and its uniform approximation are

$$
D=|1+\mu|^2=\gamma^4+(2+2z)\gamma^2+(1-z)^2,\qquad
d_\mu=\frac{4(\gamma^2-z)}{D},
$$

$$
0\le \frac4{\gamma^2}-d_\mu
 =\frac{4((2+3z)\gamma^2+(1-z)^2)}{\gamma^2 D}
 \le\frac{15}{\gamma^4}\quad(\gamma\ge1).
$$

For $j<k$ the selected heights are at least $64(k-j)$ apart. The derivative magnitude of $4/t^2$ is at least $1/V^3$ on the band. Using the one-sided error gives

$$
x_k-x_j\ \ge\ 64(k-j)/V^3-15/V^4\ \ge\ 48(k-j)/V^3.
$$

Thus these are distinct readings even if other modes collide. Also $|\mu|=\gamma^2+z\ge\gamma^2$ and $|a+\mu|\le2\gamma^2$ in these bands, so $w_j\ge a/(8\gamma^4)\ge a/(288V^4)$.

For any monic $p$ of degree $N$ its leading coefficient in the Lagrange interpolant is one. Hence

$$
1\le\max_j|p(x_j)|\,(V^3/48)^N
\sum_{j=0}^N\frac1{j!(N-j)!}
=\max_j|p(x_j)|\,(V^3/24)^N/N!.
$$

Use just the maximizing term in the positive norm and take the minimum. This proves the bound. Since $V=128(N+1)$ eventually and $\log N!=N\log N-N+O(\log N)$, it gives $\log h_N\ge-4N\log N-O(N)$.

## ARD-2. Matching upper exponent and the first missed return

Arrange the **distinct** positive deficits as $d_1>d_2>\cdots\to0$, with corresponding $x_j=1-d_j$. High modes satisfy $d_\mu\le4/\gamma^2$ and each bounded height interval has finite count. For all sufficiently large $j$, take $t=j/\log j\ge T$. The count bound gives $\mathcal N(t)\le t\log t<j$. All modes with $d_\mu>4/t^2$ have $\gamma<t$, so

$$
d_j\le4(\log j)^2/j^2 .
$$

Use the monic polynomial $\prod_{j=1}^N (x-x_j)$. It vanishes at the first $N$ points and its magnitude on the rest is at most $\prod_{j=1}^N d_j$. The weights sum to one after normalization. Therefore

$$
h_N\le \prod_{j=1}^N d_j^2,\qquad
\log h_N\le -4\log(N!)+4N\log\log N+O(N).
$$

Together with ARD-1 this proves the first limit. To verify the second directly, $Y_N^j e=X^j e$ for $j<N$ and $Y_N^N e=P_N X^N e$. Splitting powers between the two sides of the pairing shows matching through degree $2N-1$, with gap $h_N$ at $2N$. The leading coefficient of $T_{2N}(2x-1)$ is $2^{4N-1}$. Thus

$$
g_N=\langle e,T_{2N}(2X-I)e\rangle-
\langle e,T_{2N}(2Y_N-I)e\rangle=2^{4N-1}h_N.
$$

The log correction is only $O(N)$. A constant normalization such as $W$ also leaves the limit unchanged.

## ARD-3. Finite total boundary response despite infinite rank

Set $S=\sum_j d_j<\infty$ by ARD-2. In the orthonormal polynomial frame $f_n$ let $\alpha_n=\langle f_n,X f_n\rangle$, $r_n=1-\alpha_n$, and $\beta_n=h_n/h_{n-1}$ for $n\ge1$. Then

$$
\sum_{n\ge0}r_n=S,\qquad
\sum_{n\ge1}\sqrt{\beta_n}\le S-r_0/2,\qquad
\sum_{N\ge2}\|K_{2,N}\|_{\rm op}^{1/3}\le S-r_0/2 .
$$

**Proof.** The normalized indicators of the distinct $x$ fibres form an orthonormal basis of the closed cyclic subspace. Indeed $(1-(x-x_j)^2)^m$ converges in the normalized pairing to the indicator of $x_j$ by dominated convergence, and polynomials are constant on these fibres. Expanding $(I-X)$ in the indicator basis and summing nonnegative terms gives the first identity by Parseval. Positivity of the consecutive two-dimensional corners gives $\sqrt{\beta_n}\le\sqrt{r_{n-1}r_n}\le(r_{n-1}+r_n)/2$ by the monic recurrence. This proves the second assertion.

For $B=P_N X^2|_{L_N}$ and $K_{2,N}=[Y_N,B]$, the outgoing block of $X$ sends just the final basis vector to $\sqrt{\beta_N} f_N$. Hence $B-Y_N^2$ is $\beta_N$ times the last coordinate projection. Its commutator with $Y_N$ has norm $\beta_N\sqrt{\beta_{N-1}}$. With $u_n=\sqrt{\beta_n}$ the cube root is $(u_N^2u_{N-1})^{1/3}\le(2u_N+u_{N-1})/3$. Summation gives the last inequality. Also $\|[X,P_N]\|_{\rm op}=u_N$ by the same two-corner calculation. These are amplitudes. The rank increment is still one for every $N$.

## ARD-4. Sensitivity of the marked inverse

For $N\ge2$ DEG-3 gives two additional monic curvature entries $a_N=h_N$ and $b_N=h_N(\alpha_{N-2}+\alpha_{N-1}+\alpha_N)$. In particular

$$
\frac{b_N}{a_N}\longrightarrow3,\qquad
\sum_{N\ge2}\left(3-\frac{b_N}{a_N}\right)\le3S .
$$

Each summand equals $r_{N-2}+r_{N-1}+r_N$ by substitution and each $r_n$ occurs at most three times. Also

$$
\lim_{N\to\infty}\frac{\log |\partial\alpha_N/\partial b_N|}{N\log N}=4
$$

at fixed old bank and fixed $a_N$, because the derivative is $1/h_N$ on the open admission region. To bound an absolute diagonal error by $\varepsilon$ in that one-input perturbation, a feasible change in $b_N$ must have magnitude at most $\varepsilon h_N$. This describes that monic representation, with the other inputs exact. It gives neither a universal information cost nor a conditioning theorem for every basis. The product $\prod_{n=1}^N\beta_n=h_N$ fixes a geometric mean. It does not establish a pointwise $n^{-4}$ law for the individual $\beta_n$.

**Limits of the result.** The proof uses the counting envelope, the strip bound, the absolute weights and the declared native label. It leaves the signed pairing, phase-vanishing condition and RH open. All-depth assertions are written derivations. Run `python3.12 -IB verify.py --check` here for exact rational tests of the enclosures and finite controls. The replay neither evaluates actual $\xi$ moments nor independently verifies the published count.
