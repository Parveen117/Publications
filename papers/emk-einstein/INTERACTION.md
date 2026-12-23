# IF-1 · How a mismatch at AB changes the next comparison at BC

[Guide](FEEDBACK.md) · [Compass cycles](WINDING.md) · [Python](interaction.py)

## 1. What must be added at a shared role?

Use the signed exchange and parity of [RC-1](RESTORATION.md). Let $A,B,C$ index three records, each with the same internal two-role representation. Identify their frames at the comparison, transporting them first if needed. Take $W=V^\dagger U$ for the relative return of two isometric proposals, and $D_W=2I-W-W^\dagger$. Letters $A,B,C$ carry no positions or times.

A defect as a number cannot tell us how to continue. Even for given $W$, one may keep the return on an isolated register and leave all three records alone. We examine a **shared** continuation, with these explicit requirements on an equal-weight pair.

1. The operation preserves distances of complete pair records and fixes every agreement $(x,x)$.
2. Successive operations on the same pair respect composition of returns. A quarter turn remains of order four on the pair.
3. For a signed prediction, fix which direction of the quarter turn is positive on a contrast.

The first requirement fixes the common part and permits a single orthogonal operation $f(W)$ on the difference. Indeed the origin is fixed, so polarization shows preservation of all inner products. The images of an orthonormal basis form a basis, giving linearity. The agreement plane is pointwise fixed and its orthogonal complement consists exactly of $(u,-u)$. The second requirement gives a representation on that complement. A real orthogonal plane operation of order four is $R$ or $-R$, because a reflection squares to identity and a rotation of order four has cosine zero. Hence the third requirement fixes the whole cyclic action.

If the marked reflection is also used, equivariance under $K$ implies $f(K)$ commutes with $K$. It is diagonal with signs. Since $f(K)f(R)f(K)=f(R)^{-1}$ it is $\pm K$. Both choices work. The replay checks all four sign choices on the eight primitive words. We calibrate $f(R)=R,f(K)=K$. For general isometries beyond the primitive words we explicitly use $f(W)=W$. These assumptions select a faithful, lossless action on a shared difference. Bare primitive multiplication does not specify how many registers there are or which ones interact.

## 2. The update and its converse

Write $m=(a+b)/2$, $d=(a-b)/2$. The only update under this calibration is $(m+Wd,m-Wd)$. In the original roles,

$$
Z_W=(I-W)/2,\quad M_W=I-Z_W,\qquad
\boxed{a'=a-Z_W(a-b),\quad b'=b+Z_W(a-b).}
$$

Conversely the formula fixes agreement, preserves total squared size and respects composition. Its inverse uses $W^{-1}$. This is the two-channel block of [RC-2](MEMORY.md) acting on different roles. The new assumption is that the next relation actually uses the updated $b'$. Independent frame changes conjugate the full block by the corresponding block diagonal orthogonal transformation. Applying an unchanged numerical matrix to inconsistent frames is a different protocol.

The change has a strength already determined by the old discrepancy,

$$
4\|b'-b\|^2=(a-b)^\dagger D_W(a-b).
$$

Yet the sign and direction require more than $D_W$. For a next return $L$ at $BC$ the resulting third record differs from the one without the first operation by

$$
\boxed{\Delta c=Z_LZ_W(a-b),\qquad
4\|\Delta c\|^2=(Z_W(a-b))^\dagger D_L Z_W(a-b).}
$$

This is a finite intervention formula. The comparison holds the initial triple and the next operation fixed. The route $BC$ now receives a different mismatch even if its own map $L$ is unchanged. To see an actual change of the next response to a probe, vary $a$ and eliminate the shared state. The effective map from the perturbation at $A$ to the response at $C$ is $Z_L Z_W$. A rule changing the bare parameter $L$ itself requires another assumption. [IF-4](DEFLECTION.md) derives a second continuation using balance instead of this pair operation.

**Order test.** For input $(v,0,0)$, applying $AB$ first and $BC$ second, minus the reversed schedule, gives $(0,-Z_L Z_W v,Z_L Z_Wv)$. The two operations commute on all triples exactly if $Z_L Z_W=0$. Necessity follows from this input. For sufficiency, $Z_W$ and $Z_L$ are normal with range perpendicular to their fixed spaces, so the condition puts their ranges in orthogonal subspaces and $Z_W Z_L=0$ too. Expanding the blocks proves commutation.

**Exact controls.**

| First and second returns | Change at $C$ for input $(v,0,0)$ | Effect |
|---|---|---|
| $R,R$ | $-Rv/2$ | A quarter of the initial squared size reaches $C$ |
| $R,-R$ | $v/2$ | Same two even strengths, different next record |
| $K,-K$ | $0$ | Both discrepancies are nonzero operators, their active directions are orthogonal |
| $-I,-I$ | $v$ | Both operations exchange their records |

Apply $K$ at the next coupling to a fresh fourth record with $v=(1,0)^\top$. The first row above transmits squared size $1/4$ to that record, the second transmits zero. A scalar history can therefore miss a later on/off distinction.

## 3. Changing the next operator itself

Consider the next relation to be a parity comparison whose positive line is defined by the shared nonzero record $b$. This is a testable choice of how a relation is read from a state. Insist on an isometry fixing $b$ and reversing orientation. Its orthogonal complement must change sign, so the operator is unique. No angle or gain is fitted.

$$
L(b)=2\frac{bb^\top}{b^\top b}-I,\qquad
\boxed{L_{\rm next}=L\big(b+Z_W(a-b)\big).}
$$

This is a transported version of the primitive parity $K$. It is invariant under rescaling the record and covariant under orthogonal changes of frame. If both records are nonzero, the squared operator-norm change of the next relation is

$$
\|L(b')-L(b)\|_{\rm op}^2
=4\frac{\det[b,Z_W(a-b)]^2}{\|b\|^2\|b'\|^2}.
$$

To prove it put $b/\|b\|$ on the first axis and write $b'/\|b'\|=(c,s)^\top$. Squaring the symmetric difference gives $4s^2 I$. A longitudinal mismatch can therefore leave the operator unchanged even when the record changes size. If $b'=0$ there is no distinguished line. No reflection commutes with both primitive frame moves, so an equivariant rule based on zero alone must abstain or ask for another reference.

For $a=0,b=e_1$, both $W=R$ and $W=-R$ have $D_W=2I$. Their updates give $b'=(e_1\pm e_2)/2$, and the next parity changes from $K$ to $+X$ or $-X$ respectively. A fresh $e_1$ probe reads opposite answers. For $W=-I$ this same initialization leaves no line. A fixed external parity instead stays unchanged in all three trials. This distinguishes the proposed state-dependent rule from fixed coupling without invoking gravity.

## 4. Does the interaction choose a path?

On a simple chain of fresh zero records, successive returns $W_j$ transmit the **ordered** product $Z_{W_m}\cdots Z_{W_1}v$. In the circular sector $W_j=c_j I+s_jR$, $c_j^2+s_j^2=1$, this gives the exact gain

$$
\frac{\|\Delta x_{\rm end}\|^2}{\|v\|^2}
=\prod_j \frac{1-c_j}{2},\qquad v\ne0 .
$$

Testing routes on separate preparations and choosing the largest gain is a possible additional rule. It does not define an intrinsic path on an unmarked geometry. Two quarter turns on successive fresh links give squared gain $1/4$. Their product on a single link is $-I$ and gives gain one. These are operationally different preparations.

More generally, any proposed scalar transmission $p$ on a group of reversible arrows, in $[0,1]$ with $p(I)=1$ and $p(LW)=p(L)p(W)$ for arbitrary subdivisions, is identically one. Multiply by the value on the inverse. Hence a nontrivial path selection of that type must retain segmentation, additional records or some other structure. This obstruction allows a distinguished physical interaction network.

[H254](../native-common-calibration-mixed-law/THEOREM.md) selects a continuum mixed response given different hypotheses, including a focusing rule. The present finite law requires none of those equations. It does not determine a gravitational coupling or a causal order between arbitrary operations.
