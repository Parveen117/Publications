# ES-25–27 · How small can the part outside a cut be?

**24 December 2026 · Finite real model.** [ES-13](AUTONOMY.md) tests an odd-dimensional model that tries to represent a quarter-turn internally. [ES-21](RESIDUE.md) allows arbitrarily weak ordered controls. Here we fix the algebra and normalize its tests. We ask how much response a fixed screen necessarily misses, how to recognize near equality and what changes if the screen physically intervenes.

## ES-25 · A sharp two-setting test from the primitive pair

Write $V=\mathbb R^m\oplus\mathbb R^m$ with a calibrated Euclidean norm and use the active blocks of ES-13. There are no inert spectator coordinates in $V$. The self-adjoint involutions $K,L$ anticommute. The two eigenspaces of $K$ are interchanged isometrically by $L$, so choosing an orthonormal basis on the positive side and its $L$-partners gives

$$
K=\begin{pmatrix}I&0\\0&-I\end{pmatrix},\quad
L=\begin{pmatrix}0&I\\I&0\end{pmatrix},\quad
R=LK=\tfrac12[L,K],\quad R^\top=-R,\quad R^2=-I.
$$

A separate fixed screen is the orthogonal projector $P$ onto $E$ of real dimension $k>0$. In this note $P$ replaces the specific positive aperture of ES-13. Prepare $x\in E$. For an orthogonal action $U$ set $B_U=(I-P)UP$, $T_U=PU|_E$ and $\ell_U=\|B_U\|_F^2$. Then

$$
B_U^\top B_U=P-PU^\top PUP,\qquad
\ell_U=\sum_{i=1}^k(1-\|PUe_i\|^2)
$$

for any orthonormal input basis of $E$. The right side uses only retained norms and known input normalization. For the signed involutions $K,L$ the returning amplitude after insertion of the cut is $T_U^2$, so the same loss is visible as an echo deficit. A passive readout does not itself insert a cut into the trajectory.

**Claim.** For odd $k$ there is a single unit input $x\in E$ for which

$$
\boxed{\|B_Kx\|^2+\|B_Lx\|^2\ge1.}
$$

Consequently one of the two settings loses at least half the squared norm on that input. The summed basis loss $D=\ell_K+\ell_L$ is at least one. Its per-input average over an orthonormal basis has lower bound $1/k$.

**Proof.** Form the algebraic pencil $U_\theta=\cos\theta\,K+\sin\theta\,L=e^{\theta R}K$. Anticommutation makes it an orthogonal involution. The continuous real determinant of $T_{U_\theta}$ reverses sign after $\pi$ in odd dimension. It vanishes somewhere, including the possibility that it vanishes identically. Take a unit kernel vector $x$ there. Its entire image lies outside the screen. Cauchy–Schwarz gives

$$
1=\|\cos\theta\, B_Kx+\sin\theta\, B_Lx\|^2
\le \|B_Kx\|^2+\|B_Lx\|^2.
$$

The proof uses the pencil to establish a claim about just two settings. It needs no physical interpolation between them.

**Extremes.** Keep whole two-dimensional blocks and one line $u=(\cos b,\sin b)$ on a further block. On that line the retained coefficients are $\cos(2b),\sin(2b)$, so $D=1$. At $b=\pi/8$ each setting loses exactly half on $u$ and no input loses more under either setting. At $u=(3,1)/\sqrt{10}$ the losses are $9/25,16/25$. For even $k$, whole blocks give $D=0$ with the very same nonzero commutator. An even screen made of two positive axes can instead lose both under $L$. The relevant constraint is which operators can act inside the retained space.

**Scale and controls.** A single positive aperture $(I+U)/2$ has cross block $B_U/2$ for $U=K,L$. The sum of its two squared cross-block losses at the two settings has floor $1/4$. The orthogonal-action echo formula does not apply to this aperture. Arbitrary gain changes, missing normalization, commuting replacements and extra spectators change the question. A one-dimensional invariant spectator would already defeat the odd bound. In an experiment with unit inputs and absolute errors at most $\eta_{Ui}$ on each retained **squared norm**, the estimated $D$ has error at most $\sum_{U,i}\eta_{Ui}$. An upper endpoint below one at odd rank rejects at least one model or calibration assumption. It would not identify which one failed.

## ES-26 · Stability and all screens of minimum loss

Write $P$ in the displayed two-by-two block layout. Average its four conjugates and also take their alternating component,

$$
Q=\tfrac14(P+KPK+LPL+RPR^\top)=\operatorname{diag}(S,S),\quad
S=(P_{11}+P_{22})/2,\quad
W=\tfrac14(P-KPK-LPL+RPR^\top).
$$

The real eigenvalues $\lambda_i$ of $S$ in descending order lie in $[0,1]$ with sum $k/2$. In the Frobenius inner product, conjugation by $K$ and by $L$ are commuting orthogonal involutions. Their four simultaneous sign spaces are mutually orthogonal. $Q$ has signs $(+,+)$ and $W$ has $(-,-)$. Since $\ell_U=\|P-UPU^\top\|_F^2/2$, a component contributes twice its squared norm per negative sign. This proves

$$
\boxed{D=2\|P-Q\|_F^2+2\|W\|_F^2
=4\sum_i\lambda_i(1-\lambda_i)+2\|W\|_F^2
=\ell_R+4\|W\|_F^2.}
$$

Here $\|P-Q\|_F^2=\operatorname{tr}P-\operatorname{tr}Q^2$ follows by orthogonal averaging. The alternating component measures a cost missed by testing the product $R$ alone.

### Odd rank $k=2n+1$

Let $a=\sum_{i\le n}(1-\lambda_i)$, $b=\sum_{i>n+1}\lambda_i$ and $t=\lambda_{n+1}=1/2+a-b$. Bounding the leading and trailing terms separately gives

$$
\sum_i\lambda_i(1-\lambda_i)
\ge ta+(1-t)b+t(1-t)=\tfrac14+\tfrac12(a+b).
$$

Hence $D=1$ forces $a=b=0$. For a unit eigenvector $z$ of $S$ at one, both $(z,0),(0,z)$ have projection norm one, since their squared norms after projection average to one. At zero both vanish. Thus every minimizer consists of $n$ whole blocks and a single line on one further block, up to the same orthogonal change of multiplicity basis on both sides. ES-25 proves the converse.

There is a minimizer $P_*$ with $\|P-P_*\|_F^2\le2(D-1)$. Indeed choose a unit vector of $E$ orthogonal to the leading $2n$ coordinates in this eigenbasis. Its squared tail beyond the middle block is at most the trace of $P$ there, namely $2b$. Its normalized middle component $w$ therefore satisfies $\|Pw\|^2\ge1-2b$ by overlap with that vector. If the component vanishes, any middle line works since $2b\ge1$. Include $w$ with the leading blocks in $P_*$. Now $\operatorname{tr}(PP_*)\ge2n-2a+1-2b$, giving the claim by the projector distance formula.

### Even rank $k=2n$

A commuting projector has form $\operatorname{diag}(H,H)$ since it commutes with both $K$ and $L$. For the same rank, maximize $\operatorname{tr}(HS)$ over rank-$n$ projectors $H$. In the eigenbasis of $S$, the diagonal weights of $H$ lie in $[0,1]$ and sum to $n$. The leading $n$ slots attain the maximum. The nearest commuting screen $P_0$ so obtained satisfies

$$
d^2=\|P-P_0\|_F^2=4\delta,\qquad
\delta=\sum_{i>n}\lambda_i=\sum_{i\le n}(1-\lambda_i).
$$

With a threshold $t$ between leading and trailing values, the sum of $\lambda_i(1-\lambda_i)$ is at least $t\delta+(1-t)\delta=\delta$. Full rank is immediate. Thus $d^2\le D$. For $D<2$ we have $\delta<1/2$. On each side the sum of squares of the deficits or tail values is at most $\delta^2$. This gives $D\ge8\delta(1-\delta)$ and the sharp refinement

$$
\boxed{d^2\le2\big(1-\sqrt{1-D/2}\big).}
$$

Take $P=\operatorname{diag}(uu^\top,vv^\top)$ with $u=(\cos b,\sin b)$ and $v=(\cos b,-\sin b)$, $0\le b<\pi/4$. Then $W=0$, $\delta=\sin^2 b$ and equality holds throughout. At $u=(4,3)/5$ the values are $D=1152/625$ and $d^2=36/25$.

## ES-27 · Does frequent cutting remove the deficit?

For odd $k$, $PR|_E$ is a real skew matrix of odd size. Choose a unit kernel vector $x$. Then $Rx\perp E$. The exact one-turn worst loss in amplitude is

$$
\|(I-P)e^{tR}P\|_{\rm op}=|\sin t|,
$$

since the identity has zero cross block and $x$ attains the upper bound. Small motions can have arbitrarily small loss. At $t=\pi/2$ the freely turned vector is $Rx$ and its final projection vanishes.

Insert the projection into the dynamics after each of $N$ equal turns, without renormalizing. On this same vector,

$$
(Pe^{\pi R/(2N)}P)^N x=\cos^N\!\left(\frac{\pi}{2N}\right)x,\qquad
0\le1-\cos^{2N}\!\left(\frac{\pi}{2N}\right)\le\frac{\pi^2}{4N}.
$$

The bound follows from $1-(1-z)^N\le Nz$ and $|\sin u|\le|u|$. At $N=1,2,3$ the retained squared norms are $0,1/4,27/64$. Repeated insertion can make discarded norm arbitrarily small while driving the final visible discrepancy from the freely evolving experiment toward one. Passive logging alone leaves the free trajectory unchanged. This is a finite real example of the projection mechanism compared in [Facchi and Pascazio, *Quantum Zeno dynamics*](https://arxiv.org/abs/0903.3297). It assumes no quantum measurement rule.

The dimensionless floor belongs to specified operations and a specified real representation. It neither picks a length or time unit nor establishes a lower bound on gravitational curvature. [ES-28–30](EXTRA_CHANNEL.md) ask whether a nonlinear receiver can avoid the obstruction and how many outputs suffice.
