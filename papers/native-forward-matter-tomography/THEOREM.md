# QG-H252 — Two phase changes and one arrival measurement

12 December 2026

In [H251](../native-helicity-observable-algebra/THEOREM.md) arbitrary
products of a binary matter projector generate the entire operator
algebra on a coupled sector. A physical traveller can only visit
increasing clocks. Here we give two forward protocols. In the first,
the matter carries the record itself. The second uses a coherent
two-level memory to allow an unknown radial packet in a finite space.

## 1. Matter alone for a common known envelope

Use H250's constrained helical sector and H251's notation.
Fix a normalized, known, smooth compact interior radial envelope $f$.
In the radial representation the unknown initial density operator is

$$
 |f\rangle\langle f|\otimes \rho,\qquad
 \rho\ge0,\qquad \operatorname{tr}\rho=1,\quad
 \rho\in M_{n+1}(\mathbb C).
$$

This specifies a physical invariant state after H234's angular lift.
The unknown $\rho$ is in the principal frame. The lift can correlate
shape and polarization even for a pure $\rho$. During the experiment
the full radial wavefunction evolves. There is no projection of the
Hamiltonian to the initial envelope.

**H252-T1.** Assume identically prepared runs, known evolution and
instantaneous calibrated matter phases $e^{i\theta P}$ on the
all-positive helicity channel. For every sufficiently small step $h>0$
a finite set of settings with at most **two** such phase changes and
one terminal yes/no measurement of $P$ separates all $\rho$.
No intermediate outcome, inverse propagation or auxiliary qubit is
needed. The phases preserve the shift constraint and occupation.
Their availability, timing and work budget are extra physical inputs.

Here is a schedule in offsets from $u_0$. The indices $p,q$ run from
$0$ to $n$. Omitting an operation is always allowed.

| Event | Offset | Choice |
| --- | --- | --- |
| Early phase | $p h$ | $+\pi/2$ or $-\pi/2$ |
| Middle phase | $(n+1)h$ | $0,2\pi/3,4\pi/3$ |
| Final measurement | $(n+1+q)h$ | Yes iff all quanta have positive helicity |

At $q=0$ apply the middle phase immediately before detection. The
corresponding off-diagonal Fourier coefficient vanishes exactly.
With $n=2$ the early offsets are $0,h,2h$, the common middle offset
is $3h$ and the last offsets are $3h,4h,5h$. The readout is always
the same bit. Different settings and repeated copies supply its
probabilities. The [schedule generator](schedule.py) drops the
identically zero Fourier terms at $q=0$. It lists $1+3n+6n(n+1)$
settings, giving 43 at $n=2$, with the exact combination weights.

### Extracting complex matrix entries from real probabilities

Write $P_e,P_m,P_l$ for H251's transported projectors at the three
times. For $W_\theta(B)=e^{-i\theta P_m}B e^{i\theta P_m}$,

$$
 \frac13\sum_{\theta=0,2\pi/3,4\pi/3}
             e^{i\theta}W_\theta(P_l)=P_m P_l(I-P_m)=T_{mq}.       \tag{1}
$$

Expand the exponential as $I-P_m+e^{i\theta}P_m$ to see this.
The expectations on the left are terminal yes probabilities with
the early phase omitted. With the early phase included, the same
sum returns the expectation of $e^{-i\varphi P_e}T_{mq}e^{i\varphi P_e}$.
Subtract the value for $+\pi/2$ from the one for $-\pi/2$ and divide
by $2i$. This gives $\langle[P_e,T_{mq}]\rangle$. Thus the real and
imaginary parts are obtained by fixed linear combinations of binary
probabilities. The phase changes act on the evolving state. Inserting
projective checks in their place would remove the interference.

### Why these data suffice at positive step size

Let $D_j$ denote H251's clock derivatives and $Q=I-P$. For a function
of index $q$ put
$\Delta_q^j F=h^{-j}\sum_{a=0}^j(-1)^{j-a}\binom ja F(a)$,
and likewise for $p$. In the following limits all operators are
compressed **after the full evolution** by
$J_f v=f\otimes v$. H251's test expansion and boundedness of the
undifferentiated projector factors give, for $1\le i,j\le n$,

$$
 \begin{aligned}
 P_m &\longrightarrow P,\\
 \Delta_q^j T_{mq} &\longrightarrow T_j=P D_j Q,\\
 \Delta_p^i\Delta_q^j [P_e,T_{mq}] &\longrightarrow [D_i,T_j].
 \end{aligned}                                                     \tag{2}
$$

The first expectation is a run with no phases and arrival at the
middle clock. Each error after compression is $O_f(h)$. For the
last line expand the whole product to total degree $i+j$. The two
differences kill all terms of degree less than $i$ in $p$ or $j$ in
$q$. At total degree $i+j$ only the leading terms in both indices
survive. The shared middle factor can only contribute its constant
term. This avoids multiplying estimates for unbounded derivatives
on evolved packets.

Let $\mu_s=\int x^s |f|^2d\mu>0$ and
$c_j=(-i\beta)^j\sqrt{j!n!/(n-j)!}$. By H251 (6) the compressed
$T_j$ has only row zero, supported in columns $1,\ldots,j$ with
last entry $c_j\mu_j\ne0$. Together with their adjoints and $P$,
these span the complete first row and column. In the remaining block

$$
 Q[D_i,T_j]Q=Q D_i P D_j Q .
$$

Its compression is supported in rows $1,\ldots,i$ and columns
$1,\ldots,j$, with corner entry $\bar c_i c_j\mu_{i+j}\ne0$.
Order the cells by increasing $i+j$. Subtraction of previously
determined entries recovers that whole block. This gives $(n+1)^2$
independent complex matrices, using the conjugate data for adjoints.
Their finite-step versions remain independent by continuity of the
determinant at the limit in (2). This proves T1. The limiting
coefficients prove injectivity. Exact finite-$h$ inversion uses the
calibrated **finite-$h$** matrices. $\square$

For $n=2$ the absolute determinant of the limiting coefficient
matrix in matrix-unit coordinates is

$$
 512|\beta|^{18}\mu_1^2\mu_2^3\mu_3^2\mu_4 .
$$

This follows by multiplying the triangular entries with
$|c_1|=\sqrt2|\beta|$, $|c_2|=2\beta^2$. The largest difference
in (2) divides by $h^4$. Choosing an extremely small step amplifies
noise. No useful lower bound on experimental precision follows from
nonzero rank alone.

## 2. Unknown radial data with one coherent two-level memory

A larger class allows arbitrary mixed states, including radial and
polarization correlations, supported at launch on

$$
 \mathcal K_M=\operatorname{span}\{f(r)z(r)^a:0\le a<M\}
                    \otimes\mathbb C^{n+1},\qquad z=\sinh^2r .
$$

Here $f$ is the known envelope above and $M$ is a fixed positive
integer. Evolution is again on the full space. We now assume access
to a qubit initially in $(|0\rangle+|1\rangle)/\sqrt2$ and conditional
sign changes $I-2P$ on the $|1\rangle$ branch. The qubit is neutral
under the residual shift.

**H252-T2.** A finite family of forward schedules distinguishes every
density matrix supported on $\mathcal K_M$. Each run reads only one
qubit quadrature at the end. At most $9M-6$ conditional signs per
run suffice in the construction. This is an upper bound on visits,
separate from the number of settings or copies.

### Ordered words from an arrival reading

For $0\le t_1<\cdots<t_L$ the overlap of the two qubit branches
equals the expectation of
$(I-2P(t_L))\cdots(I-2P(t_1))$ because the common final evolution
cancels. Measuring the Pauli $X$ or $Y$ of the qubit on separate
runs gives its real or imaginary part. Expanding each projector
as half the difference of the identity and the sign gives
$\langle P(t_L)\cdots P(t_1)\rangle$ by inclusion and exclusion,
using all subsets of the visit schedule. The cost can be exponential.

For any desired product $D_{a_L}\cdots D_{a_1}$ assign the $\ell$th
slot $a_\ell+1$ consecutive grid points, with the slots strictly
ordered and disjoint. Select one point per slot per run. Take the
forward difference of order $a_\ell$ within each slot. As $h\downarrow0$
this combination of ordered words tends to the desired product on
$\mathcal K_M$ after compression, with error $O(h)$. The proof is
the same total-degree cancellation as (2), using compact smooth
input vectors. The order of the **derivatives** is arbitrary although
the physical times always increase.

### Recovering the radial matrix elements

Use H251's operators $B_j=P D_j$, $Z_0=zP$ and
$C=(c\partial_r+d)P$, with $c=-2i\alpha n\beta^2 x x'$.
On tests consider the finite list

$$
 B_i^\sharp Z_0^a C^b B_j,\quad
 0\le i,j\le n,\quad 0\le a\le 2M-2,\quad 0\le b\le M-1 .           \tag{3}
$$

Zero powers are identities, and $\sharp$ denotes the formal adjoint.
Each word contains at most $3(a+b)+3$ derivatives including $D_0=P$
after collapsing adjacent $P$ factors, by H251 (4)–(5). The highest
sum of derivative orders is at most $2n+7(M-1)$. The preceding
schedule therefore implements the asserted bound on visits.

Suppose a difference of two candidate density matrices annihilates
all compressed expectations in (3). Handle its helicity blocks in
order of increasing $i+j$. In the expectation for $(i,j)$ only the
block with ket channel $j$ and bra channel $i$ remains unknown.
This is the triangular property of H251 (6). Write this block as a
finite sum of dyads with ket $f z^s$, bra $f z^t$ and coefficients
$h_{st}$, $0\le s,t<M$. Linear independence suffices here, with no
orthogonality assumption. Absorb the common nonzero constants
$\bar c_i c_j$ outside the sum.

Set $F(v,w)=\sum h_{st} v^s w^t$.
For $b=0$ the vanishing conditions are the moments of $F(z,z)$
against $z^a x^{i+j}|f|^2d\mu$. All moments through $2M-2$ vanish.
Since the polynomial has degree at most $2M-2$ and the weight is
positive on an open interval, testing against its conjugate
forces $F(z,z)=0$ identically.

Induct in $b$. Applying $(c\partial_r+d)^b$ to $x^j f z^s$ gives
the term $x^j f(c z')^b \partial_z^b z^s$ plus lower derivatives
of $z^s$ with coefficients independent of $s$. After forming the
sum, all lower terms vanish by the preceding diagonal identities.
Thus the same moment argument applies to
$(\partial_v^b F)(z,z)$ with the extra weight $(c z')^b$. This
weight has constant complex phase and strictly positive magnitude
in the interior. Removing the phase leaves a positive measure.
All these diagonal derivatives vanish through $M-1$. Taylor expansion
in $v$ around $v=w$ now gives $F=0$. This finishes both inductions.

The limiting data are therefore injective. Some finite minor has
full rank, so the corresponding forward finite differences still
separate the states for every sufficiently small positive $h$.
This proves T2. $\square$

## 3. What the receiver can establish

T1 uses two matter phases and a terminal matter question for a
known radial envelope. T2 uses a separate controlled memory for
unknown states in a finite radial space. Neither theorem assumes
that the motion preserves that finite space. Calibration of the
finite-time response, preparation of repeated copies, resolution,
control cost and stability remain separate tests. The argument
does not take $M$ to infinity or infer arbitrary travel histories
from a reconstructed final state.

[Sources and checks](SOURCE_MAP.md) · [Order and radial motion](../native-matter-cut-order/THEOREM.md)
