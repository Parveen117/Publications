# IF-10 · Two equal sources and a reacting middle role

[Guide](MUTUAL.md) · [One-contact gain](GAIN.md) · [Fixed linear readout](RECOIL.md) · [Next schedule](ROUTING.md) · [Python](reciprocal.py)

Let $u=a-b$, $v=c-b$ be the two source contrasts at a shared role B. Hold one fixed and vary the length of the other, leaving its line unchanged. Does the first source feel that change? The answer discriminates two mathematically distinct continuations.

## 1. An obstruction to copying the one-way rule twice

For a nonzero record $v$, put $s=\|v\|^2$ and $P_v=I-vv^\top/s=(I-L(v))/2$. The direct receiver of IF-8 acts by $P_v$. Interchanging the records suggests putting $P_v u$ at the first end and $P_u v$ at the second. In this proposal, changing the strength of a nonzero source leaves its effect on the other record unchanged.

Ask the two responses to be derivatives of **one scalar comparison** $\phi(u,v)$. This is the reciprocity requirement on a momentum shift at fixed position. It suffices for preserving the alternating pairing of IF-9. In this class even local symmetry of the mixed derivatives is a strong condition. At $u=(1,0)^\top,v=(0,2)^\top$, the proposed duplicated receiver gives

$$
\partial_v(P_vu)-[\partial_u(P_uv)]^\top
=\begin{pmatrix}0&0\\3/2&0\end{pmatrix}.
$$

Consequently two unweighted, independently projected shifts fail this test. This says nothing against using either projection alone.

## 2. What dependence on source strength is forced?

**Reciprocity theorem.** Let $r=\|u\|^2$. On the two nonzero planes suppose the two derivatives have the calibrated receiver directions and radial weights,

$$
\nabla_u\phi=f(s)P_vu,\qquad \nabla_v\phi=g(r)P_uv.
$$

Then necessarily $f(s)=\gamma s,\ g(r)=\gamma r$ for a common real number $\gamma$, and up to a constant

$$
\boxed{\phi(u,v)=\frac{\gamma}{2}\det[u,v]^2.}
$$

**Proof.** Integrate the first equation at fixed $v$. It gives $\phi=f(s)\det[u,v]^2/(2s)+A(v)$. The second gives $g(r)\det[u,v]^2/(2r)+B(u)$. At parallel nonzero $u,v$ both derivatives vanish, so $A$ and $B$ are constant along each such radial pair. More strongly, the derivative with respect to $v$ of the first expression at $u$ parallel to $v$ is just $\nabla A(v)$ since the squared determinant and its first derivatives vanish. Thus $\nabla A(v)=0$ everywhere. Interchanging the records proves the same for $B$. Their constants agree. Comparing perpendicular inputs with arbitrary positive $r,s$ then gives $f(s)/s=g(r)/r=\gamma$. Differentiating the resulting polynomial proves sufficiency and extends both responses regularly through zero. It suffices to assume continuously differentiable radial weights. ∎

**Calibration.** Reproduce one passive receiver on a unit source, hence $f(1)=1$ and $\gamma=1$. This sets the unit of source strength and the sign by the contact of IF-8. The sign of the generator below refers to the new transmitted component minus the old one. Switching the subtraction order reverses the impulse.

The second source receives
$\nabla_v\phi=(rI-uu^\top)v=r(I-L(u))v/2$.
For a change $u_0\to u_1$ at fixed $v$, the increment matrix is

$$
\boxed{\Delta B=
\tfrac12(r_1-r_0)I+
\tfrac12\{r_0 L(u_0)-r_1 L(u_1)\}.}
$$

At fixed $r$, this is precisely IF-6 with $\lambda_{\rm eff}=r/2$. At varying $r$ the extra isotropic part has trace $r_1-r_0$. The signed constant-gain circle test of IF-6 has a narrower domain. A zero source supplies the zero matrix by the polynomial formula. It supplies no axis.

For $u=(1,0)^\top$ and $v=(0,m)^\top$, the first response is $(m^2,0)^\top$ and the second is $(0,m)^\top$. Doubling $m$ quadruples the effect on the fixed source. Replacing $v$ by a parallel vector of the same length gives zero at both ends. These are potential readings before taking an old-to-new difference.

This conclusion is conditional on the **transverse receiver** form. Subtracting $rs/4$ from $\phi$ would remove the isotropic part in each matrix. Such an interaction remains reciprocal but gives a nonzero longitudinal response on aligned records. Reciprocity alone does not demand the extra trace or the receiver calibration.

## 3. A closed update on the whole triple

Return to $q=(a,b,c)$, with conjugate records $p=(p_a,p_b,p_c)$. No source is held fixed. Take the scalar just derived at $\gamma=1$ and put $d=\det[u,v]=(Ru)^\top v$. Its gradient on the triple is

$$
G(q)=(-dRv,\ dR(v-u),\ dRu).
$$

The middle response is minus the sum of the endpoint responses. Dropping it violates the balance of the common record. With one of the schedules $F$ from IF-7, use

$$
\boxed{q^*=Fq,\qquad p^*=Fp+G(Fq)-FG(q),\qquad
q_{\rm next}=q^*+h p^*,\quad p_{\rm next}=p^*.}
$$

This combines the signed comparison of successive readings with the IF-9 completion and an optional common drift $h$. The polynomial gradient is the unique one in §2. Choosing to feed its **change** into the next record in precisely this way, the value of $h$, and the initial momenta are additional assumptions. The impulse compares the new gradient with the old gradient in the new frame. All three updated records participate in the next step. There is no external orbit prescribing one source.

**Reversal and subdivision.** Before drift, the map is conjugate to applying $F$ on both $q,p$ by the momentum translation $p\mapsto p+G(q)$. The translations cancel between subdivisions, and using $F^\top$ undoes the contact. To undo a full step first subtract $hp^*$. Each fixed branch preserves the alternating pairing, since $G$ is a gradient and the drift matrix is symmetric. After a drift successive contacts no longer telescope. In particular the construction does not manufacture a permanent force by repeatedly counting a fixed mismatch.

**Conserved quantities.** The sum of momenta is unchanged because $G$ sums to zero and each pair gate protects the common mode. The position sum advances by $h$ times that sum of momenta. Let $J$ act by $R$ on each component. Rotation invariance gives $(Jq)^\top G(q)=0$ and $JF=FJ$, so $(Jq)^\top p$ is conserved, including through drift. Exchanging A and C exchanges the two schedule branches and commutes with the gradient in the corresponding frames. The update is translation covariant, with a common constant added to all three records. A reflection of the compass frame also reverses the marked quarter turn.

**A negative control.** With $a=(1,1)$, $b=0$, $c=(1,0)$, $p=0$ and $F=F_+$, the new momentum is
$((6,0),(-3,3),(-3,-3))/4$.
Its squared size is $9/2$. Thus a preserved pairing and internal angular momentum do not imply preservation of kinetic size. No conserved physical energy, universal long-run boundedness, thermodynamic production or gravitational attraction has been deduced.

## 4. Relation to the existing two-source work

[H246](../native-two-moving-cuts/THEOREM.md) selects a continuous potential using an earlier held-axis force and prescribed inertias. Its angles label projectors whose positive lines turn at half the parameter angle. Here the determinant uses the actual signed records $u,v$, their lengths move, and the momentum receives a finite change in their projected response. At fixed lengths the sine-square dependence is familiar. The new question addressed here is whether **two copies of the old receiver** can serve as a reciprocal pair when lengths vary. [CID-D3](../native-coupling-reconstruction/THEOREM.md) already gives reasons for separating an identifiable coupling combination from individual constants.
