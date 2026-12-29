# ES-13–15 · What the EMK relations determine

**24 December 2026.** Remove the target accuracy, receiver gain, reconstruction loss and screen evolution rule used in [ES-8–12](PRESENT.md). What is left? Start with a visible distinction and insist only that equivalent states can be substituted for each other in later uses of that same algebra. If even this consistency is dropped, the constant record is allowed and there is no necessity to recover anything.

## ES-13 · A representation cannot forget an active branch

Use the real EMK block of [CF-1](../coherence-first-thermodynamics/THEOREM.md) with $K^2=I$, $R^2=-I$, $KR=-RK$, $K^\dagger=K$ and $R^\dagger=-R$. Put $L=RK$, $P=(I+K)/2$, $N=I-P$. The visible value is $Pw$. In the real coordinate pair $(x,z)$ take $K=\operatorname{diag}(1,-1)$, $R(x,z)=(-z,x)$. A spectator $y$ may be included as in ES-8. The upstream cut still passes $(x,y,z)$.

### Necessity from substitution

A proposed identification $w\sim w'$ must agree on the visible cut and persist under the arrows it represents. It follows that $Pw=Pw'$ and, if the primitive quarter-turn is admissible, $PRw=PRw'$. From $PR=RN$,

$$
\boxed{w=Pw-RPRw,\qquad \|Pw\|^2+\|PRw\|^2=\|w\|^2.}
$$

Thus $w=w'$ on this block. This proof needs no chosen future scalar target, probability or optimization. It only requires the action of $R$ on the proposed representation to be well defined and the distinction $P$ to remain readable. The pair $(P,PR)$ is an isometric representation of a two-step experiment. It need not be physically acquired by two simultaneous measurements. This is a short witness in the [MR-04 future quotient](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/893fdfad347d1560db506f841e1a47ae726a3250/theorum/morphic_recognition/04_future_complete_linear_recognition.md).

If the continuation class consists only of $I,K$, the same visible cut is closed while $z$ can be discarded. If the upstream cut has already erased $z$, a receiver cannot implement the full continuation class on that quotient. The algebra decides what a faithful representation must distinguish. It does not require every physical device to be faithful or to maintain a separate memory register.

### An intrinsic failure threshold

Suppose a one-dimensional real linear autonomous model attempts to realize the quarter-turn by a scalar $d$. After two steps its defect relative to the inverse sign is $|d^2+1|\ge1$ per unit input, with equality at $d=0$. More generally every odd-dimensional real matrix $D$ has a real eigenvalue $\lambda$, hence $\|D^2+I\|_{\rm op}\ge1+\lambda^2\ge1$ for any induced norm. Zero attains the bound if invertibility is relaxed. Even dimension permits exact blocks. This dimensionless threshold concerns the algebraic relation. A nonlinear encoding or a model with unreported phase is outside that calculation.

## ES-14 · Sensitivity and prediction error before choosing a detector

The invariant positive quadratic form on a single block is unique up to overall scale. Invariance under $K$ kills the off-diagonal entry and invariance under $R$ equates the diagonal ones. For any admitted $U=cI+sR$, $c^2+s^2=1$, a hidden displacement $v=Nv$ obeys

$$
\|PUv\|=|s|\|v\|,\qquad
P[P,U]^2P=s^2P=PUPUP-PU^2P .
$$

The last equality is the defect caused by compressing between two turns. The hidden-to-visible gain of $R$ is exactly one and that of $I$ is zero. No particular intermediate angle was chosen.

**Accuracy as a consequence.** Condition on a conserved norm $r$ and a visible value $x$. The possible hidden values are $\pm\sqrt{r^2-x^2}$. The next visible values have midpoint $cx$ and half-gap

$$
\boxed{E_{\rm blind}=|s|\sqrt{r^2-x^2}.}
$$

This is the smallest possible maximum absolute error of any prediction from $(x,r)$ alone, by the triangle inequality and the midpoint estimator. The ratio $E_{\rm blind}^2/(r^2-x^2)$, when defined, is the coefficient of the displayed order defect. This states what accuracy a given distinction permits. It supplies no acceptable engineering tolerance. If $r$ is unavailable and $z$ is unrestricted, the worst-case error for $s\ne0$ is infinite.

For $r=5,x=3,c=4/5,s=3/5$ the two visible futures are $0$ and $24/5$. Any one-value prediction can miss by at least $12/5$. The uncompressed continuation gives both exactly. If rapid repetitions of the quarter-turn are admitted, the worst missing fraction over that class already reaches one on the first turn.

**Why a hardware gain is still free.** For every $\lambda>0$, the record $(x,\lambda z)$ carries the same algebra with $R_\lambda=\left(\begin{smallmatrix}0&-1/\lambda\\\lambda&0\end{smallmatrix}\right)$ and metric $\operatorname{diag}(1,\lambda^{-2})$. Fixing the same Euclidean units in both ports and requiring an isometry instead forces $\lambda=1$. Algebraic compatibility with a transported calibration does not choose an instrumental scale.

### A finite precision control from the primitive orbit

Consider only the orbit of $r e_1$ under the words generated by $R,K$, for $r>0$. The four points are $\pm r e_1,\pm r e_2$. A single unit linear row with coefficients $a\ge b\ge0$ by symmetry produces $\pm ar,\pm br$. The smallest error radius at which two closed uncertainty intervals touch is

$$
m(a,b)=r\min\{b,(a-b)/2\}.
$$

No noise level was inserted. Two intervals overlap at equality. If one additionally chooses to maximize this radius, the first argument increases and the second decreases with $b$. Thus $a=3b$, $b=1/\sqrt{10}$, $m_*=r/\sqrt{10}$. The corresponding aperture is exactly

$$
\frac{1}{10}\begin{pmatrix}9&3\\3&1\end{pmatrix}
=\frac12(I+\tfrac45 K+\tfrac35 L).
$$

Exchanging axes gives the same margin at a different distance from the first cut. The four-state alphabet and the decision to maximize margin are additional choices. On the full plane one row has a kernel, and even the complete two-row record has zero uniform separation between distinct continuous labels despite being an isometry. A positive universal resolution does not follow.

## ES-15 · Native order without an imposed sensitivity

Resolve the two directions of branch transfer,

$$
A=PRN=(R-L)/2,\qquad B=NRP=(R+L)/2.
$$

They obey $A^2=B^2=0$, $AB=-P$, $BA=-N$ and $[A,B]=-K$. For $X=x_0I+x_KK+x_AA+x_BB$ and similarly $Y$, insertion of $I=P+N$ gives

$$
PXYP-PXPYP=-x_A y_B P,\qquad
\boxed{P[X,Y]P=-(x_A y_B-x_B y_A)P.}
$$

The coefficient is an oriented area in the two branch-transfer components. The response vanishes when the components are proportional, even if each step separately needs the hidden branch. The unit pair $A,B$ fixes its own normalization. No recovery target or noise model entered.

For the admissible shears $H=I+uA$ and $G=I+vB$, direct multiplication gives $P(GHG^{-1}H^{-1}-I)P=uvP$. They preserve the alternating form $R$ and generally change the positive norm. If only norm-preserving real infinitesimal controls on this block are allowed, all generators are multiples of $R$ and commute. Thus the signed order law is exact, while availability of both shears is a protocol choice. A finite commutator by itself does not define a material connection.

[ES-16–18](SELF_RESPONSE.md) test whether these constraints close the evolution of an actual screen.
