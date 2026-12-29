# IF-8 · Can a single EMK contact fix the coupling and its sign?

[Guide](MUTUAL.md) · [IF-6 signed update](TIDES.md) · [Backreaction](RECOIL.md) · [Python](gain.py)

Compare identical old and new lines $L,M$ in two experiments. The first reads a change of the received component. The second reads the change retained by the sender. One can also change the relative calibration of the two records. Which coefficient in $p^+-p^-=\lambda(L-M)z$ survives these choices?

## 1. A rigidity result for one direct transfer

All coordinates below are dimensionless. Suppose two equally weighted copies interact by an isometry fixing every agreement. Launch $(z,0)$, read the second output $B(L)z$ and use the new reading minus the old one as the momentum increment, with **one copy and no amplifier**. This last identification with the increment is a calibration. Require that the line is the only marker, that the contact respects all orthogonal relabelings, and that it distinguishes at least two lines.

The IF-1 agreement argument puts an orthogonal operator $W(L)$ on the difference. Thus $B=(I-W)/2$. Covariance under the reflection $L$ forces $W(L)$ to be diagonal on its positive and negative lines. The two diagonal entries are signs, and all lines are conjugate. The choices $I,-I$ give no change. The remaining choices are $W(L)=L$ and $W(L)=-L$. Equivalently the received component is one of the two orthogonal projections.

**Which sign?** Define the positive line by the record that already agrees. Require that the matched input stays entirely at the sender, so $B(L)z=0$ for $Lz=z$. Then $W(L)=L$, and

$$
\boxed{B(L)=\frac{I-L}{2},\qquad
B(M)z-B(L)z=\tfrac12(L-M)z.}
$$

Thus the **receiver gain is $+1/2$** with this calibration. This also follows immediately by using the existing IF-1 return $W=L$. Conditioned on the projection rule, there is no fit. It is precisely the derivative with respect to $z$ of the change in $\|B(L)z\|^2/2$. Measuring the other output instead gives $-1/2$ because the two outputs sum to $z$. Reversing the old and new order also flips the answer. For $L=K,M=X,z=(1,0)^\top$, the new receiver reading is $(1,-1)^\top/2$ and the old one is zero.

These statements require a marked line, a chosen output and a difference convention. Bare parity and exchange admit a line-blind contact, either projection and both signs. IF-6 alone imposes none of the single-contact normalization.

## 2. Which assumptions could a test reject?

With sender and receiver weights $m,n>0$, preserve $m\|a\|^2+n\|b\|^2$ and fix agreement. The protected common record is $(ma+nb)/(m+n)$, while $a-b$ is acted on by $L$. Solving for the second output gives

$$
b'=b+\frac{m}{m+n}(I-L)(a-b).
$$

For the same launch and output, $\lambda=m/(m+n)$ can be any number strictly between zero and one. Two equally calibrated copies whose increments add give the former IF-6 example $\lambda=1$. Choosing a drift length $h$ instead of unity changes the second difference coefficient to $h\lambda$ for constant $h$. Observing positions at equal steps then fixes only this product, even if the primitive contact is known. A rescaling of the recorded momentum changes the numerical kick and inverse drift scale in tandem. No dimensionful constant follows.

**One measurement and a sharp error test.** In a marked frame with calibrated old and new lines, set $w=(L-M)z$. For $w\ne0$, an observed kick $y$ with Euclidean error at most $\epsilon$ admits exactly those gains with

$$
\lambda_*=\frac{w^\top y}{w^\top w},\qquad
r=y-\lambda_* w,\qquad
|\lambda-\lambda_*|\le\frac{\sqrt{\epsilon^2-\|r\|^2}}{\|w\|}.
$$

Reject if $\|r\|>\epsilon$. This follows by orthogonal decomposition. If $w=0$, only $y$ consistent with zero can be accepted and the gain is undetermined. The reports for the two equal-contact signs are disjoint for $\epsilon<\|w\|/2$. At equality the zero report belongs to both. The witness above has squared threshold $1/2$.

## 3. Why a meeting time cannot tell the sign

For any fixed sequence $D_j=L_{j-1}-L_j$, each matrix is symmetric and trace-free. Therefore $RD_jR^\top=-D_j$. The transfer $Z_j$ from initial velocity to position with $Z_0=0,Z_1=I$ satisfies, in units of one drift,

$$
Z_{j+1}=(2I+\lambda D_j)Z_j-Z_{j-1},\qquad
Z_j(-\lambda)=RZ_j(\lambda)R^\top .
$$

Induction proves the second identity. Determinants and singular values of every drift interpolation are identical for opposite signs. This is blindness of an unmarked measurement. A marked direction can distinguish the two responses.

**Recalculate the IF-6 example.** Keep its original alternating source, initial state and unit drift. Hold the source independent of the probe for this comparison. For drift $j$, write $f_j(t)=\det[Z_j+t(Z_{j+1}-Z_j)]$, $0\le t\le1$. These are quadratics. At $|\lambda|=1/2$ the first two are $(t^2+4t+2)/2$ and $(5t^2+78t+91)/26$. The [exact record](mutual.json) stores all six coefficient lists in descending order. Counting roots over the rationals gives

| Magnitude of gain | First drift with a zero | Strict interval for its first zero |
|---:|---:|---:|
| $0$ | None after launch | Free solution |
| $1/2$ | 6 | $1/19<t<1/18$ |
| $1$ | 3 | $1/2<t<3/4$ |

For a direct check, evaluate each stored polynomial at its two endpoints and at its vertex if the vertex is an interior minimum. They are strictly positive on the preceding drifts. On drift six for the single contact the polynomial changes from positive to negative across the indicated bracket and stays negative at one. A nonconstant quadratic with opposite signs at zero and one has just one simple root inside. This is a comparison of discrete path laws in the earlier interpolation. It supplies no elapsed physical time and does not predict a meeting for the moving sources below.
