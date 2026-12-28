# QG-H248 — A moving zero and a passenger that reads the order of two trips

12 December 2026

**Question.** Can a system arrive with a readable record of its route
without issuing a measurement report at every stop?

**Construction.** Move a rank-two balance plane through two closed
excursions. Carry a vector in the plane by a rotation determined by
each consecutive pair of cuts. The passenger stays balanced and the
plane comes back to its starting position. The two possible orders use
the same six directed steps. At a specified separation of the control
directions, a single fixed binary receiver distinguishes the orders
perfectly. No intermediate outcome, time interval or list of step
labels enters the receiver.

This is a finite, real, positive carrier model. It specifies how to
transport a chosen cut sequence. It leaves the source of the sequence
and the physical implementation open.

## 1. What moves when zero stays zero?

Let $\Pi_j$ be an orthogonal projector and define the balance condition
$C_j v_j=(I-\Pi_j)v_j=0$. In H127's language the nonzero balanced
sector is $K_j=\operatorname{im}\Pi_j$. The cut is the projector,
the moving set is its image and zero is the reading of the defect.
A passenger is a unit vector $v_j\in K_j$.

For consecutive cuts $P,Q$ with $\|P-Q\|<1$ choose the direct rotation

$$
 B=QP+(I-Q)(I-P),\qquad
 T(Q,P)=B[I-(Q-P)^2]^{-1/2}.
$$

The positive root fixes the transport convention. Extra rotations within
the balanced or complementary sectors would be additional dynamics.

**H248-T1.** This rule is orthogonal and uses only the two adjacent
projectors. It obeys $T(Q,P)P=QT(Q,P)$ and
$T(P,Q)=T(Q,P)^{\mathsf T}$. Consequently the update

$$
 v_{j+1}=T(\Pi_{j+1},\Pi_j)v_j
$$

keeps every balanced vector balanced with its norm unchanged.

**Proof.** Multiplication gives
$B^{\mathsf T}B=BB^{\mathsf T}=I-(Q-P)^2$, positive definite by the
norm hypothesis. This product commutes with both projectors and
$BP=QB$. The polar factor gives all three identities. On a smooth
arc, substituting $Q=P+hP'+O(h^2)$ gives
$T=I+h[P',P]+O(h^2)$ by $P'P+PP'=P'$. This agrees with the CLD-1
moving-cut connection. The discrete rule needs no clock or limit.

Equivalently the **transporter itself** can carry the record.
Update $W_{j+1}=T(\Pi_{j+1},\Pi_j)W_j$ from $W_0=I$, keeping
$\Pi_j=W_j\Pi_0 W_j^{\mathsf T}$. A carried vector is one column of
this product when its input is a basis vector. For a fixed input the
onboard state consists of the current cut and vector, irrespective of
the number of steps. The proof checker also accumulates $W$ for audit.

## 2. Three steps implement one signed R36 response

In H246's marked real block set

$$
 H_x=Z\cos x+X\sin x,\qquad P_x=(I+H_x)/2,\quad Q_x=I-P_x,
$$

where $Z=\operatorname{diag}(1,-1)$ and $X$ exchanges the two basis
vectors. Work on two copies of the block, written as
$\mathbb R^2_{\rm sheet}\otimes\mathbb R^2_{\rm role}$.
Let $u=(1,0)^{\mathsf T}$ on the sheet and let $R(t)$ be the positive
planar rotation with first column $(\cos t,\sin t)^{\mathsf T}$.
The base cut is $\Pi_* = uu^{\mathsf T}\otimes I$.

For one excursion programmed by $x$ take
$t_j=j\pi/3$, $u_j=R(t_j)u$ for $j=0,1,2,3$, and set

$$
 \Pi_j(x)=uu^{\mathsf T}\otimes P_x+u_j u_j^{\mathsf T}\otimes Q_x .
$$

These four matrices are smooth and $2\pi$-periodic in $x$. They use
only the spectral projectors of $H_x$. No choice of signed eigenvector
is sent to the receiver. Both endpoint cuts are $\Pi_*$.

**H248-T2.** The three direct rotations multiply to
$W(x)=I_{\rm sheet}\otimes H_x$. The base-plane action is exactly
$H_x$. Three edges are minimal for a nonidentity closed path with
this reversible pair rule.

**Proof.** The $P_x$ sheet line is fixed. In the $Q_x$ sheet plane
each line advances by $\pi/3$. For two such lines, $B$ of section 1
is $\cos(\pi/3)R(\pi/3)$ on that plane, so its polar factor is
$R(\pi/3)$. Each edge has $\|\Pi_{j+1}-\Pi_j\|=\sqrt3/2$.
The three rotations give $R(\pi)=-I$ on the $Q_x$ plane.
The full product is therefore $I\otimes(P_x-Q_x)$. A one-edge return
is stationary. A two-edge return cancels by T1.

A projective checkpoint would implement a different process. Replacing
the three links by the three destination projections acts on the initial
$Q_x$ line by $-\cos^3(\pi/3)=-1/8$, leaving squared norm $1/64$.
The lossless passenger rule never performs that sequence of projections.

## 3. One terminal question with identical directed steps

Program excursions $A$ and $B$ at angles $a$ and $b$. Prepare and
read in the marked frame in which $H_a=Z$, $H_b=cZ+wX$ with
$\delta=b-a$, $c=\cos\delta$, $w=\sin\delta$. Launch $e_1$ in the
base plane. A word here is written in travel order, so its rightmost
matrix acts first. Both words visit exactly the same directed edges
with multiplicity. Every edge also has
$\operatorname{Tr}(\Pi_j\Pi_{j+1})=1+1/4$.

| Travel order | Map on arrival | Passenger in the base plane |
| --- | --- | --- |
| $A$ then $B$ | $H_b H_a=R(\delta)$ | $(c,w)^{\mathsf T}$ |
| $B$ then $A$ | $H_a H_b=R(-\delta)$ | $(c,-w)^{\mathsf T}$ |

**H248-T3.** Fix the receiver at departure using
$d_+=(e_1+e_2)/\sqrt2$. Under the normalized squared projection rule,

$$
 p_{A\to B}=\tfrac12+cw,\qquad p_{B\to A}=\tfrac12-cw,\qquad
 \boxed{p_{A\to B}-p_{B\to A}=\sin(2\delta).}
$$

For $\delta=\pi/4$ the answers are 1 and 0. This is a one-bit
distinction for two promised routes. For general angles the probabilities
describe repeated trials. The receiver is optimal for their absolute
gap. The difference of the two rank-one output matrices is $2cwX$,
whose eigenvalues are $\pm 2cw$. The positive eigenspace, or its
complement with the outcome labels exchanged, attains the bound.

**Reference and tolerance.** An analyzer transported by precisely
the same $W$ as the passenger gives the initial overlap $1/2$ for
both routes. A fixed receiver or a separately preserved reference is
essential. A simultaneous change of frame of the cuts, input and
receiver leaves the predictions unchanged. A physical route cannot be
treated as a pure gauge change for this receiver when its statistics
differ (H127-T3).

If every implemented link is an isometry within operator norm
$\epsilon$ of its specified link, telescoping the product gives at most
$6\epsilon$ vector error. At $\pi/4$ the ideal output is in the correct
receiver eigenspace. With exact preparation and receiver the wrong
probability is at most $\min(1,36\epsilon^2)$. This assumes a bound on
the implementation. The arrival bit alone cannot establish that bound.

## 4. Indirect readings and their limits

For repeated $A$ then $B$ trips use either the fixed diagonal receiver
or the $e_2$ receiver on independently prepared copies. With
$M=2p_{A\to B}-1$ and $p_\perp=|\langle e_2,v_{\rm out}\rangle|^2$,

$$
 M=\sin2\delta,\qquad 1-2p_\perp=\cos2\delta,\qquad
 M^2+(1-2p_\perp)^2=1.
$$

These two readings recover $\delta$ modulo $\pi$. A mixture of routes
can move the pair into the unit disk. The boundary is a consistency
check, insufficient to authenticate a particular implementation.

The squared order discrepancy of H247 is $D=4p_\perp$ and
$M^2=D(1-D/4)$. Under the separate kinetic and affine potential
assumptions of H246–H247, the predicted response is

$$
 \boxed{a''=-b''=8\kappa M.}
$$

This is a way to predict an independent acceleration reading. A
comparison that computes both sides from the same programmed angle
would be circular. Under the additional marked H205 identification
and its electrovac area equation, $M=-2\varsigma K_t/N^2$ with $N$ as
in H246. No spacetime identification is used to build the transporter.

**What a passenger cannot certify.** The distinct words $AABB$ and
$ABBA$ both give $I$ on the entire carrier because $H_x^2=I$. They
even have the same edge counts. No endpoint test on this transporter,
including a test with an unchanged reference, can distinguish them.
A device that simply prepares the claimed output can also imitate a
trusted trip. Route authentication would need independent assumptions.
The result determines a selected question about a history. CHD-1's
larger coherent history record and CRC-1's target criterion explain
why other questions may require additional memory.

## 5. Why use four real coordinates?

**H248-T4.** For a fixed rank-two base plane, four real coordinates
suffice and are necessary under the following contract. Implement
the entire $2\pi$-periodic family $H_x$ by a fixed finite number of
continuous periodic projector steps with the T1 link and no singular
adjacent pair. This is a bound for this real transport contract.

Two real coordinates leave the rank-two plane fixed. In three, one
fixed setting works by keeping the positive eigenline fixed and rotating
the negative eigenline through $\pi$ in the plane it spans with the
remaining normal. A whole continuous periodic family has an obstruction.

Indeed each three-dimensional link fixes the common line and rotates
the perpendicular plane by an angle of magnitude less than $\pi/2$.
It has a unique positive-scalar unit quaternion lift, continuous and
periodic as a function of $x$, also at the identity. Multiplying gives
a periodic lift of the endpoint. Because every link is proper and the
base action has determinant $-1$, the endpoint in a fixed basis must
be $\operatorname{diag}(H_x,-1)$. This is rotation by $\pi$ about
$v_x=(\cos(x/2),\sin(x/2),0)$. Its two unit quaternion lifts are
$\pm(0,v_x)$. Either continuous choice on $[0,2\pi]$ returns with
opposite sign. This contradicts periodicity. T2 realizes the four-real
upper bound without choosing the sign of the eigenline.

The bound does not count spacetime dimensions. A single real balanced
line already loses the sign under a squared projection reading, while
a two-dimensional balanced plane carries the relative orientation used
here. Other transport rules, an additional phase reference or a restricted
set of angles change the problem.

[Sources and checks](SOURCE_MAP.md) · [H249 quantum passenger](../native-cut-passenger-backreaction/THEOREM.md)
