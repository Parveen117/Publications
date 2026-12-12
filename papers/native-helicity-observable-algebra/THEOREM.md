# QG-H251 — What one binary matter detector generates on the coupled space

12 December 2026

H240 found a polarization reflection that every scalar spatial-loop
measurement respects in excited matter. H250 showed two preparations
invisible to those loops. Here one fixed question about matter breaks
that obstruction. Allowing complex expectations of arbitrary ordered
products of that question at different clocks suffices to distinguish
all density operators on one reduced sector.

## 1. Statement and access assumptions

Use [H250 (1)](../native-matter-cut-order/THEOREM.md) throughout.
Fix the nonzero $\lambda,k$, positive $\eta,\kappa$, even $n\ge2$
and clock origin $u_0$. Set

$$
 \mathcal H=L^2((0,\infty),d\mu)\otimes\mathbb C^{n+1},\quad
 P=|0\rangle\langle0|,\quad
 P(t)=U(t)^* P U(t),\quad U(t)=U_\lambda(u_0+t,u_0).
$$

Here $|0\rangle$ is the **all positive circular** configuration at
occupation $n$. The radial identity in $P$ is implicit. Only the
matter projector is interrogated. All other operations inside $U$
come from the coupled Hamiltonian, including the radial kinetic term.

**H251-T1.** Let $E$ contain any sequence of nonzero clock offsets
tending to zero. Then

$$
 \boxed{\quad \{P(t):t\in E\}'=\mathbb C I,\qquad
                  \{P(t):t\in E\}''=\mathcal B(\mathcal H).\quad}
                                                                    \tag{1}
$$

Thus the complex expectations of all finite products of the $P(t)$
in arbitrary order distinguish any two normal states on this sector.

One run returning one bit cannot supply these data. Repeated
single-time probabilities alone give only a linear span. Ordered
products can involve time reversal and their complex expectations
differ from the probabilities of projective measurement sequences.
[H252](../native-forward-matter-tomography/THEOREM.md) gives a separate
forward-only result on specified finite packet spaces.

## 2. Passing to clock derivatives without assuming a smooth commutant

Use the dense test space
$\mathcal D=C_c^\infty((0,\infty))\otimes\mathbb C^{n+1}$.
For any fixed order $N$ there are formally symmetric differential
operators $D_j$ preserving $\mathcal D$ such that

$$
 P(t)f=\sum_{j=0}^N \frac{t^j}{j!}D_j f+O_f(|t|^{N+1})
 \quad\text{in }\mathcal H,\qquad D_0=P.                         \tag{2}
$$

To see this, expand the forward equation $iU'=A(u_0+t)U$ on a test.
The coefficient recursion uses smooth clock derivatives of $A$ and
preserves compact support in the interior. Integrating the polynomial
residual with the unitary propagator gives the stated order of error
as in H244. For the inverse, form the formal inverse polynomial through
degree $N$ and apply it to a test. Applying $U(t)$ to its finitely many
coefficient vectors gives the original test up to order $N+1$.
Unitarity gives the same estimate for the difference from $U(t)^*$.
Boundedness of $P$ and $U$ now proves (2). Symmetry follows by expanding
both sides of the adjoint identity on tests.

Let $T$ be any bounded operator commuting with $P(t)$ for $t\in E$.
For tests $f,g$ use
$\langle P(t)g,Tf\rangle=\langle g,T P(t)f\rangle$. Comparing Taylor
coefficients along the sequence gives

$$
 \langle D_j g,Tf\rangle=\langle g,T D_j f\rangle.             \tag{3}
$$

The comparison is valid at every finite order by subtracting lower
coefficients and dividing by the next power of $t$. It never
differentiates $Tf$. Iterating (3) gives
$\langle B^\sharp g,Tf\rangle=\langle g,T B f\rangle$
for any polynomial $B$ in the $D_j$, where $\sharp$ reverses the
factors and conjugates scalars. All intermediate tests stay in
$\mathcal D$. This is a weak identity. No unbounded derivative is
asserted to be a bounded element of the algebra.

## 3. Radius and differentiation in the yes channel

Use $x=\sinh r$, $z=x^2$, $m=\sqrt n\,\beta(u_0)$ and $A=A(u_0)$.
Directly from (2),

$$
 D_1=i[A,P],\qquad
 D_2=i[\dot A,P]-[A,[A,P]] .
$$

The only nonzero entries of $D_1$ are $(D_1)_{10}=imx$ and
$(D_1)_{01}=-imx$. In particular

$$
 Z_0=m^{-2}P D_1^2 P=zP.                                      \tag{4}
$$

The next product supplies a radial derivative. With $K,V_j,\alpha$
as in H250,

$$
 \begin{aligned}
 (D_2)_{10}&=imx-[K,mx]-mx(V_1-V_0),\\
 [K,mx]&=-\alpha m(2x'\partial_r+x''+\coth r\,x'),\\
 C=P D_1 D_2 P&=(c(r)\partial_r+d(r))P,\qquad
 c(r)=-2i\alpha m^2 x x'.
 \end{aligned}                                                  \tag{5}
$$

The multiplication coefficient $d$ is obtained by multiplying the
zeroth-order part of the first line by $-imx$. Both $\alpha$ and $m$
are nonzero, and $x x'>0$ throughout the open half-line.

By (3) at $j=0$, $T$ reduces $P$. On its range let $T_0$ denote the
corresponding block. Identity (4) gives $zT_0 f=T_0 zf$ as
distributions on compact tests. The right hand side belongs to $L^2$,
so $T_0 f$ belongs to the maximal multiplication domain. Compact
interior tests are a core there by cutoff and local smoothing. By
closedness the relation extends to the domain, hence $T_0$ commutes
with the resolvents and spectral projections of $z$. The strictly
increasing $z$ generates all radial Borel sets.

This forces $T_0$ to be multiplication by a bounded function $b$.
Indeed on compact intervals the functions $T_0{\bf1}_I$ agree on
overlaps by commuting with indicators, and give the action on all
simple tests. The norm bound on smaller sets gives
$|b|\le\|T_0\|$ almost everywhere. Apply the weak identity to $C$
in (5). In distributions on the interior it says $c b' f=0$ for
every test $f$. Thus $b$ is a constant, say $\gamma$, since $c$
never vanishes there and the interval is connected. This step uses
the kinetic energy. If it is removed, all radial multipliers commute
with the pointwise propagator and detector.

## 4. Reaching every other helicity

For $0\le j\le n$ put $B_j=P D_j$. Its only possible nonzero row is
row zero, with

$$
 (B_j)_{0l}=0\ (l>j),\qquad
 (B_j)_{0j}=(-i\beta)^j x^j
              \sqrt{\frac{j!\,n!}{(n-j)!}}.                     \tag{6}
$$

Indeed $P(t)_{0l}=U_{00}(t)^* U_{0l}(t)$. Each factor of $A$ or
one of its derivatives can change the channel by at most one.
Reaching zero from $j$ in exactly $j$ powers requires $j$ successive
off-diagonal entries of the undifferentiated generator on the right
and the identity on the left. The derivative cancels the Taylor
factorial. Lower columns can contain differential operators.

Let $S=T-\gamma I$. Then $S P=P S=0$. Apply (3) for the product
$B_j$ to obtain $\langle B_j^\sharp g,Sf\rangle=0$ since $B_j f$
lies in the range of $P$. As $g$ ranges over channel-zero tests,
the vectors $B_j^\sharp g$ have support in channels $0$ through $j$.
Their $j$th components range over all compact interior tests by (6),
because division by $x^j$ is smooth there. Induction on $j$ gives
density of the span of these vectors in $\mathcal H$. Hence $S=0$.

This proves the commutant assertion. The von Neumann bicommutant
theorem gives ultraweak density of the unital star algebra of words
in $\mathcal B(\mathcal H)$. Normal expectations agreeing on all
words therefore agree everywhere. $\square$

## 5. Boundaries of the result

The answer changes if the detector cannot distinguish the handedness.
For example $P+|n\rangle\langle n|$ commutes with the nontrivial
reflection $|j\rangle\mapsto|n-j\rangle$ at all clocks. Adding
arbitrary scalar spin loops to that detector still leaves the
reflection in the commutant. At $n=0$ the positive-end projector is
the identity. A direct sum of excitation sectors also retains sector
projections. The result is for fixed parameters and occupation.

The separation is of **states** under a specified Hamiltonian. Routes
that produce the same state cannot be recovered. No finite time
resolution, stable inversion on an unrestricted space, or physical
implementation of arbitrary products has been assumed to follow
from (1).

[Sources and checks](SOURCE_MAP.md) · [Forward protocol](../native-forward-matter-tomography/THEOREM.md)
