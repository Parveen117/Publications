# EFE-12 · Recovering curvature when each observer can lose the zero

[Results](CONTINUATION.md) · [Deriving the scalar rule](SELECTION.md) · [Exact construction](compass.py) · [Determinants and error radii](extension.json)

At one event, keep three **individual** ambient spacelike sectional readings per orthonormal tetrad. Compare with recording only their sum. No dynamical equation is required for the reconstruction. All readings refer to one underlying tensor and known, co-registered frames.

| Stored observation per setting | Settings in the design | Exactly identifiable in 4D | Redundancy |
|---|---:|---|---|
| Three absolute readings | 7 | All 20 algebraic curvature components | Any one of 21 readings may be missing |
| Their sum only | 10 | All 10 components of $G$, with all 10 Weyl components invisible | Square inversion |
| Three readings with an arbitrary common offset within each setting | 10 | 19 curvature combinations, including Weyl and trace-free Ricci | Any one of 30 raw readings may be missing |
| Previous row plus one absolute spatial plane at the same event | 10 plus a scalar reference | All 20 | The absolute reference is essential |

A setting consists of an observer **and an oriented ordered triad**. One observer could change triads. These counts refer to the specified channels, without a prior on the unknown tensor. They are neither numbers of people nor a count of elementary detector samples. [EFE-11](SELECTION.md) explains how a signed scalar might be obtained from positive responses, or from surface geometry with its bending correction.

## 1. Reproducible frames

Use the [EFE-1](TRANSLATION.md) sign convention. On the ordered bivectors $(01,02,03,12,13,23)$ write $H_{ij,kl}=R(e_i,e_j,e_k,e_l)$. Pair symmetry makes $H$ symmetric. In zero-based matrix indices the one remaining algebraic Bianchi constraint reads $H_{05}-H_{14}+H_{23}=0$. The vector $h$ stores the upper triangle in row order omitting entry $(2,3)$. Recover it as $H_{14}-H_{05}$. For columns $x,y$ define $w_{ij}=x^iy^j-x^jy^i$. The measurement row $m(x,y)$ acts by

$$
m(x,y)h=w^\top H w .
$$

Take diagonal weights $w_i^2$, upper off-diagonal weights $2w_iw_j$ and make the one substitution. This is exactly the [EMK trace of the commutator](SELECTION.md). The program independently evaluates this trace in all thirty planes on a mixed test tensor using the original NP-1 implementation.

Column frames are $F_1=I$ followed by $F=\mathrm{diag}(1,R(a))B\mathrm{diag}(1,R(b))$ in the order below. $B$ is identity except in the 01 block, which is $\frac13\left(\begin{smallmatrix}5&4\\4&5\end{smallmatrix}\right)$. The rotation $R(q)$ sends an imaginary quaternion $v$ to $qv\bar q/|q|^2$, scalar component first, in the right-handed basis. The pairs were selected by a numerical search and then frozen. Every certificate uses exact rational arithmetic. There is no claim of optimal conditioning.

| Frame | $a$ | $b$ |
|---:|---|---|
| 2 | (2,2,0,0) | (2,−1,1,−1) |
| 3 | (1,2,2,0) | (0,0,−1,2) |
| 4 | (2,2,1,−1) | (1,1,−1,0) |
| 5 | (0,0,2,−2) | (0,−1,2,0) |
| 6 | (2,1,−1,2) | (0,1,1,−1) |
| 7 | (0,−1,0,2) | (0,−2,1,−2) |
| 8 | (1,2,2,1) | (2,−1,0,1) |
| 9 | (1,−1,2,−2) | (1,0,0,−1) |
| 10 | (2,1,−1,−1) | (0,2,−1,1) |

Form $M$ in frame order using the three column pairs $(1,2),(1,3),(2,3)$ in each. The first column of each frame is the unit future velocity. Let $U=I_{10}\otimes(1,1,1)^\top$ and let $J$ be the packed constant curvature tensor with bivector diagonal $(-1,-1,-1,1,1,1)$. Directly $MJ=\mathbf 1$ and $R(J)=12$ for scalar curvature $R$.

## 2. Three exact inversions

**Absolute.** Let $A$ consist of the first 21 rows of $M$. Its first 20 rows form a nonsingular square $A_0$. Define $L=[A_0^{-1}\ \ 0]$ and $c^\top=e_{\rm last}^\top-A_{\rm last}L$, up to nonzero scale. Then $LA=I$ and $c^\top A=0$. The certificate records the determinant and primitive integer $c$ with **every entry nonzero**. Given exact readings $y$, check $c^\top y=0$ and recover $h=Ly$. For a known omission at $i$, fill $y_i=-\sum_{j\ne i}c_j y_j/c_i$ first. A single nonzero additive fault on otherwise exact uncorrupted data is detected. Its location is undetermined because each possible location gives a consistent correction. Six settings yield at most 18 scalars and cannot recover 20 degrees of freedom.

**Sums.** With $n$ the first column of each frame, define $V$ with one row per observer and entries $(2-\delta_{ij})n^in^j$ for $0\le i\le j\le3$ in row order. By contraction $U^\top M h=V\,\mathrm{pack}(G)$ where this last packing uses the full upper triangle of the symmetric $4\times4$ matrix $G_{ij}$. The determinant is $49539595901075456/2197176384375$. Thus ten sums recover $G$. Ten are necessary since arbitrary symmetric $G$ are kinematically possible. Nine leave a nonzero ambiguity. This also supplies a purely timelike alternative to the null probes of EFE-4 for testing a **given** tensor equation with independently measured $T(n,n)$.

**Offsets.** Let $y=Mh+U b$ with ten unrestricted real zeros $b_j$. Differencing within each triple loses exactly $\mathbb R J$. Indeed it kills $J$ and a specified $19\times19$ minor is nonzero. For reconstruction choose the representative $h_0=h+h_{00}J$ with first stored entry zero, where $h_{00}=H_{00}$ denotes the first bivector entry. Form $A$ from $M$ with its first column dropped, then append $U$. The first 29 rows are nonsingular and every entry of the 30-row parity vector is nonzero. The same $L,c$ procedure recovers the 19 remaining entries of $h_0$ and ten adjusted zeros $b-h_{00}\mathbf1$. Its one-erasure guarantee applies to a **raw** reading. Nine offset settings admit at most 18 independent differences, too few for the quotient. Any further absolute plane with row $m$ and value $z$ returns the unique full tensor

$$
h=h_0+(z-mh_0)J .
$$

The dimension lower bounds also hold for deterministic adaptive frames since distinct tensors in the final measurement kernel reproduce the same transcript. Local realizability is proved in [EFE-11](SELECTION.md). Raw errors in tetrad orientation, changing offsets inside a triple, unknown gains and sampling at different events are outside the exact model.

**Certificate detail.** The two nonzero determinants, integer parity vectors and radii are in the compass record of [extension.json](extension.json). For each erasure the code checks the full matrix identity $L(I-e_ic^\top/c_i)A=I$. This proves recovery on every input, including sources and vacuum. The additional round trips are examples.

## 3. What is hidden physically?

As a vacuum control take the null covector $\ell=(1,0,0,-1)$ and
$H=(\ell\wedge dx)^2-(\ell\wedge dy)^2$ where the squares denote symmetric outer products and $dx,dy$ are the first two spatial covectors. Its Ricci tensor vanishes. All ten sums vanish, just as in flat spacetime. The first triple is $(0,1,-1)$, so even a shared offset preserves a distinction. The construction recovers all components of this algebraic plane wave. It does not determine a wave history from one event.

Under $h\mapsto h+\alpha J$ the curvature scalar changes by $12\alpha$, Ricci by $3\alpha g$ and $G$ by $-3\alpha g$. The Weyl part and $S_{ij}=\mathrm{Ric}_{ij}-(R/4)g_{ij}$ are fixed. In particular a shift $\Lambda\mapsto\Lambda+3\alpha$ preserves the full field residual at the event if $T$ is fixed. This is a degeneracy of the readout. It says nothing about whether a prescribed change is realizable over a whole spacetime with fixed metric data.

There is a stronger test if the independent matter tensor is measured on a patch. The relative data suffice **pointwise** to test

$$
S_{ij}=\kappa\big(T_{ij}-\tfrac14 T g_{ij}\big),\qquad T=g^{ij}T_{ij}.
$$

This equation is an additional dynamical hypothesis. On an actual smooth connected spacetime with constant $\kappa$ and conserved matter, contracted Bianchi gives $\partial_j(R+\kappa T)=0$. Thus $R+\kappa T=4\Lambda$ for a single constant and the full equation follows. One absolute sectional reference at one event fixes this constant given the other data there. The field equation and known matter trace can then supply $R$ elsewhere. Without conservation the derivative is $4\kappa\nabla^iT_{ij}$. Without consistency across events the missing scalar is arbitrary at each point. This argument identifies the missing calibration and supplies no value or microscopic explanation for the cosmological constant.

## 4. Sharp deterministic noise bounds

Either redundant matrix $A$ above has image $\ker c^\top$. Let raw errors satisfy $|e_i|\le\epsilon_i$. A report $y$ is consistent with **some** parameter vector exactly when

$$
|c^\top y|\le\sum_i |c_i|\epsilon_i .
$$

Necessity is the triangle inequality. Sufficiency follows by scaling the error vector $\epsilon_i\operatorname{sign}(c_i)$ to have the required dot product, using zero if the right side vanishes. The least uniform correction is $|c^\top y|/\|c\|_1$. A zero residual cannot exclude an error lying in the image.

For any desired linear functional $l^\top x$ of the solved coordinates put $a=L^\top l$. All exact weights are $a+t c$. The sharp minimax absolute radius over unrestricted parameters and bounded errors is

$$
r_l=\min_{t\in\mathbb R}\sum_i\epsilon_i|a_i+t c_i| .
$$

Choose a weighted median of $-a_i/c_i$ with weights $\epsilon_i|c_i|$. The resulting estimator attains this bound. To see that even a nonlinear rule cannot improve it, write $w=a+t c$, set $z_i=\epsilon_i\operatorname{sign}(w_i)$ when $w_i\ne0$ and fill the remaining coordinates inside their boxes so $c^\top z=0$. The median condition guarantees exactly that capacity. Thus $ALz=z$ and $l^\top Lz=w^\top z=r_l$. The two parameter vectors $\pm Lz$ with opposite errors produce the same zero report. At least one error is at least $r_l$. This proof uses marginal box constraints, with arbitrary correlations allowed. Known joint structure could shrink the feasible set.

For equal unit bounds the maximum coordinate radius in the absolute packing is approximately **6.43823**. In the second packing, including the ten adjusted zeros, it is **16.29221**. These constants refer to the displayed frames, units and coordinate choices. Multiply by the common scalar error budget. The program checks actual extremizers for every coordinate both with uniform errors and a heterogeneous example containing zero bounds. It does not use floating-point thresholds.

## 5. Can a single pair of constants fit the observations?

Use the ten **absolute sums** only. The independent matter measurements are contractions in the same frames. Suppose $(r_i,s_i)$ report density and curvature sum with absolute errors $(u_i,v_i)$ in fixed units. Take $k=\sigma t$ for sign $\sigma\in\{-1,1\}$ and $t\ge0$. The model $S=k\rho+\Lambda$ fits the box data exactly when

$$
\max_i(s_i-kr_i-v_i-tu_i)\ \le\ \Lambda\ \le\
\min_j(s_j-kr_j+v_j+tu_j).
$$

Each individual interval is the exact image of the two error intervals. Checking every lower end against every upper end gives

$$
s_i-v_i-s_j-v_j\le
t\,[\sigma(r_i-r_j)+u_i+u_j].
$$

Intersect the resulting half-lines on each sign separately. A zero multiplier with positive left side rejects that sign outright. Zero coupling may be inspected separately. This gives an exact interval for each sign and an exact conditional band for the intercept. The two parameters generally remain correlated.

For this ten-frame design the contractions determine two symmetric tensors without further pointwise constraints, because $V$ is invertible and arbitrary $G$ has an algebraic curvature realization. Thus the box test is sufficient as well as necessary for these **sum-only** reports at one event. Retaining individual planes adds constraints. Additional directions at the same event can be linearly dependent. Correlated calibration models, a specified matter class, conservation over a patch or dynamics can also impose more constraints.

**Synthetic rejection test.** In common units take $T=\mathrm{diag}(1,11/16,-7/16,-7/16)$ and $G=2T+g$. Form a zero-Weyl curvature tensor via the construction in EFE-11. Compute the thirty plane values and sum, independently contracting $T$. Use error $1/10$ on each sum and density. The first two pairs are $(1,1)$ and $(4,7)$. They admit only positive coupling with

$$
29/16\le\kappa\le31/14,\qquad
-13/10\le\Lambda\le-7/10\quad\text{at }\kappa=2 .
$$

All eight remaining pairs preserve this range. Changing only frame five from $(4,7)$ to $(4,8)$ makes the full set infeasible for **both** coupling signs. The extra sum separation of one at equal reported density would require $1\le(1+|\kappa|)/5$, already excluded by the first two pairs. The negative control is still admissible as two separate symmetric tensors since $V$ is invertible. It is the common field law that fails. These are manufactured inputs for testing the procedure, with no experimental inference.

[balance.py](balance.py) accepts rows in the order density, sum, density error, sum error. Use integers, rational strings or fractions. Its slope function returns bounds on the magnitude for one sign, and its band function returns the allowed cosmological term at a supplied signed coupling.

## Comparison

Classical [gravitational clock compasses](https://arxiv.org/abs/1805.10673) use different observables and apparatus. A count of sectional inputs cannot be compared directly with a count of clocks. The integration-constant argument is standard in [trace-free Einstein gravity](https://arxiv.org/abs/1008.1196). The construction here connects an explicit loss of the absolute zero to the surviving algebraic test, with a rational frame design, known erasures and box-error inverses. No hardware performance or historical priority is asserted.
