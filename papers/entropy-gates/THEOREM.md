# From thermodynamic response to a robust Boolean decision

**Recognition Entropy Gates v5 · finite model and proof**

An entropic gate here is a model of a response followed by a decision with a
rejection rule. The response coordinates are real, normalized and already
whitened. The norm, interaction coordinate and voltage or thermal readout
interface must be supplied. The mathematical claims below are conditional on
those choices. All costs in the example are dimensionless.

## 1. A single response for five checks

Let the input drives be $a,b$ and use the lifted force
$x=(a,b,ab)^T$. The third coordinate is a declared interaction feature.
Let $L$ be a real three by three response operator and $B$ a real four by
three map into a shared response frame. Require

$$
S=(L+L^T)/2=B^TB,\qquad K=(L-L^T)/2,\qquad Y=Bx.
$$

Choose $C$ with $0<\beta=C^TC\le1$. A nonempty list of declared nonzero
defect vectors $d$ must satisfy $B^Td=0$ and $C^Td=0$ for each entry.
A fixed-sector comparison also requires matching previous and current
records of depth, phase $p\in[0,1)$ in turns, integer winding $w$, flux
and seam label. Compute the lifted phase $p+w$ from the record.

**Proposition 1.** For every force in the ambient three-dimensional space,

$$
q=x^TLx=\|Y\|^2\ge0,\qquad x^TKx=0.
$$

The score $f=C^TY=k_1a+k_2b+k_3ab$ has coefficients $k=B^TC$ and satisfies

$$
q-f^2=(1-\beta)q+\sum_{i<j}(C_iY_j-C_jY_i)^2 .
$$

Consequently $|f|^2\le\beta q$. A required score magnitude $s$ needs
$q\ge s^2/\beta$. Equality for nonzero $s$ is attainable in the unrestricted
response space at $Y=sC/\beta$. A given device may never reach that vector.

**Proof.** Transposition negates the real scalar $x^TKx$, hence it vanishes.
The Gram identity then gives the first formula even for singular $B$.
Expanding the six squares gives $\beta q-(C^TY)^2$. Adding the reserve
term gives the second formula. For $u$ in the span of the defects,
$\|Y+u\|^2=q+\|u\|^2$ and $C^T(Y+u)=f$ by linearity. This excludes
cancellation only in the specified subspaces. The check cannot infer
unmeasured defects. $\square$

For the normalized barrier $W=1-e^{-q}$, the elementary inequality
$e^t\ge1+t$ at $t=q,-q$ gives
$q/(1+q)\le W\le\min(q,1)$, with $W<1$ for finite $q$.
Only rational bounds are recorded. The score and $q$ are different
quantities. A change in the sign of $K$ can reverse orientation while
leaving both unchanged. Neither $k_3$ nor the winding is an entropy measurement.

**Two loss controls.** A positive check at $x=(1,0,0)$ cannot exclude
$S=\mathrm{diag}(2,2,-1)$. A declared Gram factor rules that matrix out.
Likewise $p=1/4$ with winding 0 or 1 has the same phase exponential but
different lifts. EG-5 blocks the change under a fixed-sector contract.
Two endpoint records cannot reconstruct the intervening trajectory.
A permitted transition would need its own transition model.

## 2. Necessary and sufficient robust threshold

Use two disjoint closed intervals $I_0,I_1$ in increasing order, possibly
singletons. Row $ij$ permits every $(a,b)\in I_i\times I_j$.
The observed score is $f(a,b)+\eta$ with $|\eta|\le e$. There is one
threshold $t$ and a required margin $m>0$. E-AND requires every low
row to score at most $t-m$ and row 11 to score at least $t+m$.
E-NAND complements the resulting bit. Let $\ell$ be the largest nominal
score over the three low rows and $h$ the smallest over row 11.

**Theorem 2.** For each row the corner scores give the exact minimum and
maximum. A specified threshold works iff

$$
\ell+e+m\le t\le h-e-m .
$$

A threshold exists iff $h-\ell\ge2(e+m)$. The best threshold and the
maximum remaining signed margin are

$$
t_*=(h+\ell)/2,\qquad m_*=(h-\ell)/2-e.
$$

A nonpositive $m_*$ cannot certify a bit with positive margin.

**Proof.** On a rectangle, $Y$ is a convex combination of its four corner
vectors with weights $(1-u)(1-v),(1-u)v,u(1-v),uv$ in normalized interval
coordinates. This is bilinear interpolation, including the $ab$ term.
For a point interval use weight one at its only endpoint. The score is
linear in $Y$, so its extrema are attained at corners regardless of the
coefficient signs. Convexity of squared norm also gives the exact row
maximum of $q$. Its minimum need not occur at a corner.

Take the worst positive error on a low maximizer and the worst negative
error on a high minimizer. This proves necessity and supplies witnesses
for failure. The same bounds give sufficiency everywhere. Equating the
two affine slacks maximizes their minimum. Complementation preserves
separation. $\square$

**Counterexample to nominal testing.** On the model below use $t=3/2$,
$m=3/10$, $e=0$. Drives in $\{0,1\}$ pass all four checks. The allowed
high corner $(3/4,3/4)$ instead scores $561/400<3/2$ and flips the bit.

## 3. A sharp limit for linear readouts

Let $P$ be the convex hull of the twelve low response corners and $Q$
the hull of the four high corners. These are response vectors before
decoding. By interpolation each is the convex hull of the corresponding
full response set. Put $\delta=\min_{u\in P,v\in Q}\|v-u\|$.

**Theorem 3.** A linear readout of norm at most one and a threshold giving
margin $m>0$ under error $e\ge0$ exist iff $\delta\ge2(m+e)$. When
$\delta>0$, the optimal remaining margin is $\delta/2-e$.

**Proof.** Compactness gives a nearest pair $u,v$. Every contractive $C$
has $h-\ell\le C^T(v-u)\le\delta$. If the hulls meet, positive separation
is impossible. Otherwise set $C_*=(v-u)/\delta$. Moving $u$ a fraction
of the way toward any $p\in P$ cannot decrease squared distance to $v$.
The one-sided derivative yields $(v-u)^T(p-u)\le0$. Moving $v$ toward
any $z\in Q$ likewise gives $(v-u)^T(z-v)\ge0$. Hence the support planes
orthogonal to $C_*$ have gap $\delta$. Since $v-u$ lies in the response
range, this decoder is orthogonal to every admitted defect. Theorem 2
finishes the proof. $\square$

This is the Euclidean convex separation argument. A short certificate needs
only a convex combination on each side, a unit decoder and supporting
inequalities at the sixteen corners. If $v-u=(h-\ell)C$ and the chosen
points attain their supports, the upper and lower bounds coincide.
The Python routine checks such a witness. It does not search for a rational
optimizer on every possible model. An optimum can have irrational coordinates.

**Response budget consequence.** If zero drive is permitted in row 00 then
$\ell\ge0$. A robust high response needs $f\ge2(m+e)$ and therefore
$q\ge4(m+e)^2/\beta$ at every high input. This is sharp across models
with singleton rails 0 and 1. Take $B$ with first two columns zero and
last column $2(m+e)C/\beta$, $L=B^TB$, and $t=m+e$. Choose a nonzero
defect orthogonal to $C$ and equal branch records. The bound is attained
on row 11. This algebraic budget does not set a physical heat or time scale.

## 4. Worked witness and matched comparison

Use $I_0=[0,1/4]$, $I_1=[3/4,1]$, $e=1/32$ and

$$
B=\begin{pmatrix}1&1&0\\1&-1&0\\0&0&3/5\\0&0&0\end{pmatrix},\qquad
L=\begin{pmatrix}2&1&0\\-1&2&0\\0&0&9/25\end{pmatrix},\qquad
C=(4/5,0,3/5,0)^T.
$$

The defect is the fourth basis vector. The score is
$f=4(a+b)/5+9ab/25$ and $q=2(a^2+b^2)+9a^2b^2/25$.
Both score derivatives are positive on these intervals.
The low maximum $109/100$ occurs at $(1,1/4)$ and $(1/4,1)$.
Average their response vectors to get $u=(5/4,0,3/20,0)$.
The high minimum $561/400$ occurs at $(3/4,3/4)$ with
$v=(3/2,0,27/80,0)$. Thus

$$
v-u=(1/4,0,3/16,0)=(5/16)C,\qquad
t_* =997/800,\qquad m_*=5/32-1/32=1/8 .
$$

For coordinate one alone, the extremal scores are $5/4$ and $3/2$,
giving $t_*=11/8$ and $m_*=3/32$. A conventional linear detector on
the same features $a+b$ and $3ab/5$ with weights $4/5,3/5$ computes
the identical score. The gain over the first coordinate comes from
observing the interaction. No superiority over matched linear discrimination
is implied.

## 5. Composition and scope

Let $N$ be the certified NAND table. Form $z=N(a,b)$ for **bits** $a,b$.
Then $N(N(a,z),N(b,z))=a\oplus b$ by Boolean expansion.
Call that result $s$. Apply the same four-gate construction to $s$ and
carry-in $c$. The final carry is $N(z,N(s,c))=ab\lor sc$.
These terms cannot both equal one, so the sum bit plus twice the carry
equals $a+b+c$. The second $N(s,c)$ is reused, giving nine NAND calls.

Each step assumes restoration of a valid rail and the same certified
response and memory contract. By induction the input bit labels are then
correct at every step for arbitrary in-bound errors, including correlated
ones. Without restoration the induction has no premise. Restoring a rail
has no cost model here. Summing nine normalized values of $q$ would
not measure the dissipation of an adder.

## Public foundations

- [Onsager split](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/e5c3891ea745a0097df86abd2637134f813c0be3/theorum/thermodynamics/05_onsager_compass_and_constitutive_no_go.md) and
  [native return comparison](../native-thermodynamic-curvature/ONSAGER_RETURN_CUT.md).
- [Thermodynamic cut-square identity](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/e5c3891ea745a0097df86abd2637134f813c0be3/theorum/thermodynamics/10_thermodynamic_cut_square_response_decomposition.md)
  and [response barrier](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/e5c3891ea745a0097df86abd2637134f813c0be3/theorum/thermodynamics/03_canonical_response_cost_barrier.md).
- [No-leakage theorem](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/e5c3891ea745a0097df86abd2637134f813c0be3/theorum/thermodynamics/06_onsager_hodge_no_leakage.md).
  The implementation verifies supplied finite subspaces.
- [Branch memory](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/e5c3891ea745a0097df86abd2637134f813c0be3/theorum/thermodynamics/lambda_geometry/10_lambda_holonomy_and_branch_memory.md)
  and [RT-03](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/9fc2c2e1dd3600f430682b1e7c5db00dec936ecc/theorum/recognition_topology/03_principal_holonomy_blindness_and_lifted_memory.md).
- [Reproducible model and boundaries](README.md) and [exact replay](verify.py).

The contribution is an executable joint contract and its worked certificate.
The split, Lagrange identity, convex separation and NAND construction are
standard mathematical tools. Physical calibration, source authenticity and
unrestricted thermodynamic computing remain outside this result.
