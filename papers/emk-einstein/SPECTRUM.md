# EFE-17 · Does a richer spatial measurement change the field law?

[Three cuts](SELECTION.md) · [Curvature reconstruction](COMPASS.md) · [Exact checks](spectrum.py)

**Result.** Let the observer see the entire symmetric curvature matrix $B_n$ on spatial bivectors. Rotational invariance alone now permits arbitrary functions of its three eigenvalues. Requiring a tensorial density for every kinematically possible curvature still forces the response to be affine in the trace. The test needs only two nonzero boost magnitudes. A bounded response can be tested with five fixed velocities per input.

## 1. Information and quantifiers

Use the Lorentz metric, Levi-Civita connection and curvature sign of [EFE-11](SELECTION.md). In a spatial triad perpendicular to unit future $n$, the matrix entries on planes $(12,13,23)$ are

$$
(B_n)_{ij,kl}=R(e_i,e_j,e_k,e_l)
=\tau(E_i[F_{kl},E_j]).
$$

Spatial rotations induce all proper rotations on bivectors. Diagonalization and signed permutations therefore give a symmetric function $f(x,y,z)$ of the eigenvalues. Off-diagonal observations matter. A zero matrix and a matrix having only the symmetric entries $B_{12,13}=B_{13,12}=1$ have identical diagonals and different $\mathrm{tr}(B^2)$.

The rule uses **only** $B_n$. For every algebraic curvature tensor assume there is one symmetric tensor $T$ at that event such that

$$
|f(\mathrm{eig}\,B_n)-T(n,n)|\le\epsilon
$$

for the specified observer tests. The tensor may depend on the input curvature. It must stay fixed when comparing observers for that input. For an error bound on the cube $[-L,L]^3$, $L>0$, require the estimate only at readings inside that cube. The temporal entries of the test curvature remain unrestricted. By the metric construction in EFE-11 each algebraic test is kinematically realizable.

## 2. A finite test on every input

Take diagonal curvature in bivector order $01,02,03,12,13,23$, with entries

$$
\left(w,\frac{u-3x}{2},\frac{v-3y}{2},x,y,z\right).
$$

Use rest and the four observers $n_\pm(h)=\sqrt{1+h}\,e_0\pm\sqrt h\,e_1$ at $h=1,2$. Boost $e_1$ along with $e_0$, leaving $e_2,e_3$ fixed. The spatial block stays diagonal with entries

$$
\left(x+\tfrac h2(u-x),\,y+\tfrac h2(v-y),\,z\right).
$$

Both signs read the same spectrum. Their average tensor contraction is $T_{00}+h(T_{00}+T_{11})$. Thus on every segment joining $P=(x,y,z)$ and $Q=(u,v,z)$,

$$
\left|f((P+Q)/2)-\tfrac12(f(P)+f(Q))\right|\le 2\epsilon .
$$

Symmetry permits fixing any coordinate. This is a five-velocity test for each member of an infinite family of input tensors.

**Bounded version.** Suppose $f$ is bounded on the cube. On a segment, subtract the line between endpoint values, giving a residual $d(t)$ with $d(0)=d(1)=0$. For $t\le1/2$ use the midpoint of $0,2t$. Otherwise use $2t-1,1$. Thus $\sup|d|\le 2\epsilon+\sup|d|/2$, giving interpolation error at most $4\epsilon$.

## 3. Removing boundedness with an angular test

Keep the same two boost magnitudes. In addition, for each $r\in[0,1]$ test the following family at $h=1$. Take spatial block $zI$, zero mixed block and temporal block $\mathrm{diag}(x-2z,v-2z,u-2z)$. Boost along

$$
m=a e_2+b e_3,\qquad a=\pm\sqrt{1-r},\qquad b=\pm\sqrt r .
$$

In the spatial frame $(e_1,e_0+\sqrt2 m,-b e_2+a e_3)$ the eigenvalues are $x,z,(1-r)u+rv$. The four independent sign choices give the same spectrum. The average of $nn^\top$ for $n=\sqrt2 e_0+m$ is $\mathrm{diag}(2,0,1-r,r)$, the weighted mean of the corresponding averages at $r=0,1$. Thus

$$
|f(x,z,(1-r)u+rv)-(1-r)f(x,z,u)-rf(x,z,v)|\le2\epsilon .
$$

This uses at most eight distinct velocities per interpolation, with the intermediate angle varying over the tests. A common tensor for those velocities suffices. No regularity of the response is assumed.

## 4. Stability and exact selection

Let $A_j$ denote the common value at corners with $j$ positive coordinates. The diagonals of a square face have the same midpoint. Comparing their endpoint averages by §2 gives

$$
|A_0-2A_1+A_2|,\quad |A_1-2A_2+A_3|\ \le 8\epsilon .
$$

Interpolate $A_0,A_3$ by $\ell(s)=a s+b$ at $s=-3L,3L$. The two interior errors $A_j-\ell((2j-3)L)$ are obtained by applying $-\tfrac13\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$ to these signed second differences. Each is at most $8\epsilon$ in magnitude. Interpolate along the three coordinate axes successively. The corner weights are nonnegative and sum to one, and the affine trace law interpolates exactly. Consequently

$$
\sup_{[-L,L]^3}|f(x,y,z)-\ell(x+y+z)|
\le
\begin{cases}
20\epsilon & \text{bounded rule, five fixed velocities},\\
14\epsilon & \text{with angular tests}.
\end{cases}
$$

These are sufficient constants. At zero error the affine laws agree on overlapping centered cubes of different sizes. The result therefore holds globally when the hypotheses hold at every scale.

For actual matter impose exact agreement with its independently determined tensor for **all** observers. Since $\mathrm{tr}(B_n)=G(n,n)$, polarization on the timelike cone gives $T=aG-bg$. For $a\ne0$ this is Einstein's equation with $\kappa=1/a$ and $\Lambda=-b/a$. Conversely that equation supplies the same response. A constant rule imposes only $T=-b g$. The finite tests select the universal scalar rule. Alone they do not determine all ten components of an actual stress tensor.

## 5. What the test rejects

For $P=(-1,1,0)$ and $Q=(1,-1,0)$ the trace stays zero throughout §2. The rotational invariant $\mathrm{tr}(B^2)$ reads $2,0,2$. The midpoint inequality demands $\epsilon\ge1$, achieved on this ray by $T=-g$. Thus this single-ray error threshold is sharp. Restricting all physical events to constant sectional curvature would instead give observer-independent $B_n=K I$ at each event, allowing any spectral rule with $T=-f(K,K,K)g$ there. Universal kinematic compatibility is an additional postulate. Other fields, derivatives and temporal curvature readings remain outside the premise.
